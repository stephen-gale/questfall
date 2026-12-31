"""Scaled, shelled and stranger pets: the frogs, the snakes, the turtle, the cockroach, the dragons' young, the plants, Willy, the zergling..."""
from petkit import *

def surf(p,part,m,fn,nu,nv,both=False,flip=False,rev=False):
    """a skin through fn(u,v) -> a place (arrays 0..1): shells, caps, pumpkins"""
    def make():
        u,w=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));G=np.stack(fn(u,w),-1);N=nrm(np.cross(np.gradient(G,axis=1)+1e-9,np.gradient(G,axis=0)+1e-9))
        if not flip:N=-N
        f=[]
        for i in range(nv):
            for j in range(nu):x=i*(nu+1)+j;y=x+nu+1;f+=[(x,x+1,y),(x+1,y+1,y)]
        c=np.linalg.norm(N,axis=-1)<.5;N[c]=nrm(G[c]-G.reshape(-1,3).mean(0))
        from petkit import _face
        return _face(G.reshape(-1,3),N.reshape(-1,3),np.array(f),np.stack([u,w],-1).reshape(-1,2),None,0.,(1-w if rev else w).reshape(-1))
    p._hard(part,m,both,make)
def by(f,a,b):
    """one paint turning into another by f(c), 0 to 1"""
    a,b=(x if callable(x) else flat(x) for x in(a,b));return lambda c:mix(a(c),b(c),clip(f(c),0,1))
def blots(a,b,n=6,at=.3,seed=0.,edge=None,top=None):
    """round dark blots `b` over paint `a`; `top`: only where it faces up past this"""
    a,b=(x if callable(x) else flat(x) for x in(a,b))
    def f(c):
        q=c.P/c.S*n+seed;d=cells(q,'near')+.18*(fbm(q*3)-.5);k=sm(at+.07,at-.03,d)
        if top is not None:k=k*sm(top-.15,top+.15,c.N[:,1])
        return mix(a(c),b(c),k)
    return f

class Local:
    """what's made between `with` and its end is made round 0,0,0 facing +Z, then put at `o`, turned `rot`, `k` times the size: heads"""
    def __init__(s,p,o,k=1.,rot=(0,0,0)):s.p,s.o,s.k,s.R=p,V(*o),k,eul(rot)
    def __enter__(s):s.g,s.h,s.old=len(s.p.groups),len(s.p.hard),s.p.groups;s.p.groups=[];return s
    def w(s,q):return tuple(s.R@V(*q)*s.k+s.o)
    def __exit__(s,*a):
        for g in s.p.groups:
            g['melt']*=s.k
            for q in g['l']:
                for n in'cab':
                    if n in q:q[n]=s.R@q[n]*s.k+s.o
                for n in('r','ra','rb','soft'):
                    if n in q:q[n]=q[n]*s.k
                if 'R' in q:q['R']=s.R@q['R']
                if q.get('flat') is not None:q['flat']=(*(s.R@V(*q['flat'][:3])),q['flat'][3])
        s.p.groups=s.old+s.p.groups
        for h in s.p.hard[s.h:]:h['v']=h['v']@s.R.T*s.k+s.o;h['n']=h['n']@s.R.T
    def at(s,f):
        """a paint (or an `over`) told its places as they were made"""
        def g(c,*a):return f(C(**{**c.__dict__,'P':(c.P-s.o)@s.R/s.k,'N':c.N@s.R}),*a)
        return g
def even(Q,n):
    Q=curve(np.array(Q,float),12);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))];t=np.linspace(0,d[-1],n);return np.stack([np.interp(t,d,Q[:,i]) for i in range(3)],1)
def spine(p,nm,Q,k,parent='root'):
    """joints nm0.. along Q, hung from its k-th place, bending both ways from there"""
    n=len(Q)-1;p.bone(nm+'hub',tuple(Q[k]),parent)
    for i in range(k,n):p.bone(f'{nm}{i}',tuple(Q[i]),nm+'hub' if i==k else f'{nm}{i-1}')
    for i in range(k-1,-1,-1):p.bone(f'{nm}{i}',tuple(Q[i+1]),nm+'hub' if i==k-1 else f'{nm}{i+1}')
def ripple(t,nm,n,k,amp,lag,front=.6,axis=1,at=0.):
    o={}
    for i in range(k,n):z=[0,0,0];z[axis]=amp*1.05**(i-k)*S(t-lag*(i-k)+at);o[f'{nm}{i}']=tuple(z)
    for i in range(k-1,-1,-1):z=[0,0,0];z[axis]=-amp*front*S(t+lag*(k-i)+at);o[f'{nm}{i}']=tuple(z)
    return o
def coils(a,ink,belly,bline,edge=None,ub=.75,nu=14,nv=60,blot=.5,nb=44,wide=.4,chev=0.,row=None,seed=0.):
    """a long body as a tube: overlapping scales over the back, dark blotches, belly plates (`ub`: which way round the belly is; `row`: a row of bigger scales, that colour, beside it)"""
    a,i,b,l=map(rgb,(a,ink,belly,bline));e=a*.35 if edge is None else rgb(edge)
    def f(c):
        u,v=c.uv.T;x=abs(((u-ub+.5)%1)-.5)*2;r=np.floor(v*nv);s=u*nu+.5*(r%2);fx=s-np.floor(s)-.5;fl=v*nv-r;arc=fl-(.95-1.5*fx*fx);h=_h2(r,np.floor(s)%nu)
        o=a[None]*(.75+.5*h)[:,None];o=mix(o,i[None],sm(.5-.06,.5+.06,fbm(c.P*13+seed,2)+blot-.5+.12*(h-.5)));o=o*(.8+.45*fl)[:,None];o=mix(o,e[None],sm(-.3,0,arc)*.85)
        if row is not None:
            k=sm(wide+.3,wide+.24,x);r2=v*nv*.62;z=r2+x*2.2;g=(z%1);w=rgb(row)[None]*(.5+.75*g)[:,None];w=mix(w,rgb(row)[None]*.25,sm(.14,.0,g));o=mix(o,w,k)
        z=(v*nb+x*chev)%1;w=mix(l[None],b[None],sm(.02,.35,z));w=mix(w,clip(b*1.35,0,1)[None],sm(.55,.9,z)*.7);w=mix(w,l[None],sm(.92,1,z));return mix(o,w,sm(wide+.03,wide-.03,x))
    return f
def _h2(a,b):
    from petkit import _h
    return _h(np.stack([a,b,a*0+5],-1).astype(int))
def spiral(a,b,n=5,tip=None):
    """a horn wound with two colours"""
    a,b=rgb(a),rgb(b);t=b if tip is None else rgb(tip)
    def f(c):u,v=c.uv.T;s=np.sin((v*n+u)*2*PI);return mix(mix(a[None],b[None],sm(-.3,.4,s)),t[None],sm(.7,1,v))
    return f

@pet
def comp_frog():
    p=Pet('comp_frog',4300,res=110)
    p.bone('hips',(0,.32,-.3));p.bone('chest',(0,.33,.02),'hips');p.bone('head',(0,.44,.18),'chest');p.bone('throat',(0,.34,.32),'head')
    p.bone('fore*',(.16,.33,.14),'chest');p.bone('foreL*',(.265,.29,.1),'fore*');p.bone('foreF*',(.265,.06,.15),'foreL*')
    p.bone('hind*',(.17,.33,-.36),'hips');p.bone('hindL*',(.3,.3,-.1),'hind*');p.bone('hindF*',(.27,.1,-.52),'hindL*')
    p.skin(.026,1)
    p.ell('hips','coat',(0,.345,-.27),(.235,.17,.225));p.ell('hips','coat',(0,.45,-.27),(.12,.085,.17));p.ell('chest','coat',(0,.345,.02),(.215,.18,.25));p.ell('chest','coat',(0,.47,.06),(.13,.085,.2));p.ell('chest','coat',(0,.24,-.02),(.13,.12,.18));p.ell('hips','coat',(0,.34,-.46),(.07,.06,.05));p.ell('hips','coat',(0,.47,-.33),(.09,.08,.1))
    # arms
    p.cap('fore*','leg',(.15,.33,.14),(.265,.295,.1),.062,.05);p.cap('foreL*','leg',(.265,.29,.1),(.268,.07,.17),.05,.034);p.ell('foreF*','leg',(.28,.032,.215),(.05,.03,.06))
    for a in((.25,.02,.42),(.35,.02,.45),(.45,.02,.37)):p.cap('foreF*','toe',(.28,.032,.215),a,.026,.009)
    # hind legs
    p.cap('hind*','thigh',(.17,.35,-.38),(.3,.31,-.1),.1,.07);p.cap('hindL*','thigh',(.3,.3,-.1),(.27,.12,-.52),.066,.042);p.cap('hindF*','leg',(.27,.1,-.52),(.38,.036,-.25),.043,.034)
    for a in((.37,.018,-.01),(.5,.018,-.02),(.61,.018,-.11)):p.cap('hindF*','toe',(.38,.034,-.25),a,.032,.009)
    p.ell('hindF*','web',(.45,.018,-.17),(.08,.012,.085))
    p.skin(.015,.75)
    p.ell('head','head',(0,.49,.24),(.215,.125,.19));p.ell('head','head',(0,.47,.36),(.17,.085,.13));p.ell('head','head',(.1,.45,.32),(.125,.05,.14),both=True);p.ell('head','head',(0,.46,.45),(.08,.05,.07));p.ell('throat','throat',(0,.375,.27),(.17,.1,.16));p.ell('throat','throat',(0,.3,.18),(.145,.12,.14))
    p.cap('head','head',(.08,.53,.37),(.17,.615,.3),.05,.046,both=True);p.cap('head','head',(.17,.615,.3),(.2,.665,.25),.045,.012,both=True);p.cap('head','head',(.17,.61,.29),(.13,.52,.13),.045,.05,both=True);p.ell('head','head',(0,.525,.4),(.045,.03,.07))
    p.ball('head','eye',(.1,.555,.28),(.05,.047,.036),look=(.85,.1,.5),both=True,sit=.5)
    p.ball('head','nostril',(.035,.5,.36),(.011,.008,.006),look=(.3,.5,1),both=True,sit=.5,n=8)
    def one(a,ink,belly,leg,legink,toe,eye_,mask,lid,ink2=None,n=10.5,k=.45):
        sk=skinned(a,k=.35,b=ink2 or None);bk=by(lambda c:sm(.3,-.2,c.N[:,1]+.4*(c.P[:,1]-.33)/.1+.35*(fbm(c.P*9)-.5)),blots(sk,ink,n,k,top=.05),skinned(belly,k=.25))
        hd=by(lambda c:sm(.455,.425,c.P[:,1]+.03*fbm(c.P*30)-.03),by(lambda c:sm(.3,.6,fbm(c.P*9+4)+.9*(c.P[:,1]-.56))*.9,sk,ink),skinned(belly,mask,k=.35))
        lg=by(lambda c:sm(.45,.62,fbm(c.P*8+2))*.85,skinned(leg,k=.4),legink)
        return dict(coat=bk,head=hd,throat=skinned(belly,mask,k=.42),leg=lg,thigh=by(lambda c:sm(.2,-.5,c.N[:,1]),by(lambda c:sm(.42,.6,fbm(c.P*7+9,2)),skinned(leg,k=.5),legink),skinned(belly,k=.3)),toe=by(lambda c:sm(.2,1,c.uv[:,1]),skinned(leg,k=.4),toe),web=toe,eye=eye(eye_,slit=1.5,size=.5,iris_at=.8),lid=lid,nostril='1c120a')
    p.coat('woodfrog',**one('7e6e2c','28260a','d8bc8c','6c6428','30260c','b89a4c','e0a020','a8704c','4a4218'))
    p.coat('jubling',**one('d4601a','a8320c','b4c4e8','4a68b4','1c2c70','b8bce0','f0b428','7078b0','6a2410',ink2='c04a10',k=.16))
    p.coat('lifeliketoad',**one('80783a','24280c','d8c090','62602a','2c260c','b09a50','d88818','a87850','42401a'))
    p.coat('mojo',**one('5c8cc4','0c1e34','a4dce8','2c5c7c','081e2c','60a4bc','e8c030','5c98b0','163450'))
    def lines(c,o):
        m=line(c,[(0,.432,.5),(.09,.428,.475),(.17,.425,.4),(.215,.43,.3),(.225,.415,.22)],.0065);return shadeby(o,clip(m*c.m('head','throat'),0,1),.75)
    p.over(lines)
    def idle(t):return dict(throat=(0,0,0,0,-.012*S(3*t),.012*S(3*t)),head=(-3*S(t),6*S(t),0),chest=(1.5*S(t),0,0),**{'fore*':(-1.5*S(t),0,0)})
    p.clip('Idle',3.4,idle)
    def hop(t):
        a=max(0,S(t));g=max(0,-S(t));f=max(0,S(t+.6));return {'root':(-16*S(t+.7)*a,0,0,0,.3*a,0),'hips':(0,0,0,0,-.03*g,0),'chest':(-6*a+3*g,0,0),'head':(8*a,0,0),'hind*':(62*f,0,0),'hindL*':(-50*f,0,0),'hindF*':(78*f,0,0),'fore*':(-34*a,0,0),'foreL*':(14*a,0,0),'foreF*':(30*a,0,0)}
    p.clip('Run',.7,hop)
    return p

@pet
def comp_snake():
    p=Pet('comp_snake',1300)
    Q=[(0,.412,.47),(-.02,.335,.4),(-.07,.25,.345),(-.14,.16,.31),(-.21,.085,.24),(-.22,.052,.13),(-.13,.05,.03),(.0,.05,-.04),(.12,.05,-.13),(.18,.045,-.25),(.13,.036,-.37),(.0,.026,-.44),(-.13,.015,-.46)]
    R=[.02,.036,.042,.05,.058,.062,.063,.061,.055,.046,.034,.021,.004];n=len(Q)-1;k=5
    p.bone('hub',(Q[k][0],Q[k][1],Q[k][2]))
    for i in range(k,n):p.bone(f's{i}',Q[i],'hub' if i==k else f's{i-1}')
    for i in range(k-1,-1,-1):p.bone(f's{i}',Q[i+1],'hub' if i==k-1 else f's{i+1}')
    order=[b for b in p.bones if b[0][0]!='s'];p.bone('head',(0,.415,.43),'s0');p.bone('jaw',(0,.4,.45),'head');p.bone('tongue',(0,.405,.6),'head')
    p.tube('s+','body',Q,R,14,up=(0,1,0),smooth=5,flat=.92)
    p.skin(.01)
    p.ell('head','head',(0,.425,.46),(.052,.038,.062));p.ell('head','head',(0,.42,.53),(.045,.028,.066));p.ell('head','head',(.034,.418,.455),(.032,.027,.045),both=True);p.ell('jaw','chin',(0,.395,.52),(.041,.016,.072));p.cap('head','head',(0,.365,.415),(0,.415,.455),.034,.036);p.cap('head','head',(.02,.449,.5),(.036,.444,.45),.012,.014,both=True);p.ell('head','head',(0,.42,.575),(.03,.02,.025))
    p.ball('head','eye',(.02,.436,.485),(.0125,.0125,.009),look=(.9,.25,.35),both=True,sit=.45,n=12);p.ball('head','nostril',(.01,.428,.57),(.005,.004,.003),look=(.6,.4,1),both=True,sit=.5,n=6)
    p.tube('tongue','tongue',[(0,.404,.58),(0,.403,.63),(0,.4,.66)],[.005,.004,.003],5,flat=.5);p.tube('tongue','tongue',[(0,.4,.655),(.012,.401,.675),(.022,.405,.69)],[.003,.0025,.001],4,both=True)
    def skin_(a,edge,ink,belly,bline,line_,dia=1.,back=None):
        a,e,i,b,bl,l=map(rgb,(a,edge,ink,belly,bline,line_));L=1.55
        def f(c):
            u,v=c.uv.T;x=abs(((u-.25+.5)%1)-.5)*2;y=v*L  # x 0 along the back, 1 down the belly
            g=lambda n,m:(np.abs(((x*n+y*m)%1)-.5)*2,np.abs(((x*n-y*m)%1)-.5)*2)
            d1,d2=g(4.,52);sc=np.minimum(d1,d2);o=a[None]*(.85+.3*sm(.15,.8,np.maximum(d1,d2)*.5+sc*.5))[:,None];o=mix(o,e[None],sm(.3,.08,sc)*.8)
            big=np.abs((y*15)%1-.5)*2;D=sm(.09,-.03,x*1.1+big*.55-.55)*dia*sm(.03,.08,v);o=mix(o,i[None]*(.75+.5*sc)[:,None],D*.85);D2=sm(.09,-.0,abs(x*1.1+big*.55-.55)-.03)*dia;o=mix(o,l[None],D2*.7*sm(.1,.3,sc))
            if back is not None:o=mix(o,rgb(back)[None]*(.8+.3*sc)[:,None],sm(.5,.05,x)*.6)
            B=sm(.52,.6,x);s=np.abs((y*42)%1-.5)*2;bb=mix(b[None],bl[None],sm(.72,.95,s)*.8);return mix(o,bb,B)
        return f
    def hd(a,plate,belly,mask,k=.8):
        a,l,b,m=map(rgb,(a,plate,belly,mask))
        def f(c):
            d=cells(c.P*V(60,60,42)+3.3);o=mix(l[None],a[None]*(.85+.3*sm(.05,.4,d))[:,None],sm(.02,.12,d));o=mix(o,b[None],sm(.409,.399,c.P[:,1])*sm(.35,-.15,c.N[:,1])*np.maximum(sm(.44,.47,c.P[:,2]),sm(.0,-.5,c.N[:,1])));s=line(c,[(.05,.43,.5),(.066,.42,.45),(.062,.41,.4)],.011);return mix(o,m[None],s*k)
        return f
    p.coat('blackkingsnake',body=skin_('34365c','0a0a18','14162c','2c3658','0c0e1c','4c5688',.55),head=hd('363a62','0c0c1a','343e60','10101e'),chin=flat('38426a'),eye=eye('8a90b8',slit=.4,size=.6,iris_at=.95),nostril='05050a',tongue='c03048')
    p.coat('brownsnake',body=skin_('8c3c20','3c140c','40120c','d0a048','7c5018','d88c50'),head=hd('8e4020','4c180e','d8a854','40120c'),chin=flat('e0b05c'),eye=eye('90480c',slit=.7,size=.75,iris_at=.95),nostril='2a0c06',tongue='301014')
    p.coat('albinosnake',body=skin_('dcd6c8','a89c88','c0a888','ece8dc','b0a898','b89878',.55,back='a49e92'),head=hd('e2dccf','a89a86','f0ece2','a08a74',.7),chin=flat('f0ece2'),eye=eye('d82014',slit=.5,size=.45,iris_at=.95,pupil='500404'),nostril='6a5040',tongue='d86070')
    p.over(lambda c,o:shadeby(o,line(c,[(0,.405,.605),(.03,.406,.575),(.044,.41,.52),(.058,.404,.47),(.062,.412,.44)],.0035)*c.m('head','chin'),.8))
    N=len(Q)-1
    def sway(t,amp,lag,up=0):
        o={}
        for i in range(k,n):o[f's{i}']=(0,amp*1.05**(i-k)*S(t-lag*(i-k)),0)
        for i in range(k-1,-1,-1):o[f's{i}']=(up*S(t+.5*(k-i)),amp*.55*S(t+lag*(k-i)),0)
        return o
    lick=lambda t:dict(tongue=(18*S(9*t),0,0,0,0,(-.075+.08*sm(.35,.7,S(2*t)))))
    p.clip('Idle',3.8,lambda t:both(sway(t,3.5,.9,2.5),dict(head=(3*S(t+1),9*S(t),0),jaw=(2+2*S(2*t),0,0)),lick(t)),32)
    p.clip('Run',.95,lambda t:both(sway(t,21,.95,2),dict(root=(0,0,0,.03*S(t),0,0),head=(0,-8*S(t+2.6),0)),lick(t)))
    return p

@pet
def comp_speedy():
    p=Pet('comp_speedy',3000,res=110)
    p.bone('body',(0,.28,-.05));p.bone('shell',(0,.36,-.08),'body');p.bone('neck',(0,.3,.24),'body');p.bone('head',(0,.33,.36),'neck');p.bone('jaw',(0,.29,.38),'head')
    p.bone('fore*',(.2,.28,.2),'body');p.bone('hind*',(.2,.28,-.27),'body');T=[(0,.22,-.36),(0,.2,-.48),(0,.23,-.6),(0,.29,-.71)];p.chain('tail',T,'body')
    p.skin(.028,1)
    p.ell('body','skin',(0,.23,-.02),(.215,.145,.32));p.ell('body','skin',(0,.17,.02),(.12,.1,.25));p.ell('body','skin',(0,.2,-.33),(.12,.085,.12));p.run('tail+','skin',T,[.085,.065,.04,.008],flat=(1,0,0,.75));p.cap('neck','skin',(0,.27,.16),(0,.31,.35),.125,.088);p.ell('body','skin',(0,.31,.17),(.16,.085,.13))
    for q,z,s in(('fore*',.22,1),('hind*',-.28,.95)):p.cap(q,'skin',(.17,.25 if z<0 else .28,z),(.275,.22 if z<0 else .24,z+.01),.075,.076);p.cap(q,'leg',(.275,.225,z+.01),(.27,.06,z+.02),.077,.068);p.ell(q,'leg',(.27,.035,z+.03),(.08,.035,.086))
    for q,z in(('fore*',.22),('hind*',-.28)):
        for a in(-5,38,82):
            s,c_=np.sin(np.radians(a)),np.cos(np.radians(a));o=V(.27,0,z+.03);d=V(s*.082,0,c_*.088);p.tube(q,'claw',[tuple(o+d*1.04+V(0,.012,0)),tuple(o+d*1.0+V(0,.05,0)),tuple(o+d*.9+V(0,.095,0))],[.021,.017,.001],6,flat=.6,up=tuple(d))
    # head, its mouth wide open
    p.skin(.013,.75);G0=len(p.groups)-1;H0=len(p.hard)
    p.ell('head','face',(0,.365,.42),(.1,.075,.105));p.ell('head','face',(0,.36,.51),(.082,.058,.075));p.ell('head','face',(.056,.385,.43),(.045,.04,.05),both=True);p.ell('head','face',(0,.35,.55),(.066,.036,.035));p.ell('head','face',(.055,.325,.47),(.04,.02,.075),both=True);p.cap('head','face',(0,.32,.33),(0,.345,.4),.08,.08)
    p.cap('jaw','jawm',(0,.275,.38),(0,.205,.515),.09,.084,flat=(0,.88,.48,.34));p.ell('jaw','jawm',(.045,.245,.45),(.03,.02,.07),rot=(27,0,0),both=True)
    p.ell('head','mouth',(0,.303,.5),(.068,.022,.085),rot=(6,0,0),cut=True);p.ell('jaw','mouth',(0,.262,.475),(.056,.026,.085),rot=(28,0,0),cut=True)
    p.ball('jaw','tongue',(0,.245,.475),(.04,.015,.07),rot=(28,0,0),n=12)
    p.ball('head','eye',(.05,.39,.45),(.027,.027,.018),look=(.85,.2,.5),both=True,sit=.5)
    p.ball('head','nostril',(.024,.375,.53),(.013,.018,.006),look=(.25,.45,1),both=True,sit=.55,n=8)
    O=V(0,.3,.33);Z=1.14
    for q in p.groups[G0]['l']:
        for n in'cab':
            if n in q:q[n]=O+(q[n]-O)*Z
        for n in('r','ra','rb'):
            if n in q:q[n]=q[n]*Z
    for h in p.hard[H0:]:h['v']=O+(h['v']-O)*Z
    un=lambda f:lambda c,*a:f(C(**{**c.__dict__,'P':O+(c.P-O)/Z}),*a)
    # shell: a keeled dome with a turned-down lip, tipped up at the front
    def rim(a,w):  # a: round it, w: how far out (1 the lip)
        x=np.sin(a)*w;z=np.cos(a)*w;ax=abs(np.sin(a));X=x*.375;Z=-.075+z*.385;return X,Z,ax
    def shell(u,w):
        a=u*2*PI;r=np.minimum(w/.68,1);X,Z,ax=rim(a,np.where(w<.68,r*.86,.86+.14*sm(.66,.84,w)));h=np.sqrt(clip(1-(r*.985)**2.3,0,1))*.235;base=.315+(Z+.075)*.2+.05*np.cos(a)**6*(np.cos(a)>0)*r-.055*ax**2*r
        keel=.02*np.exp(-(X/.05)**2)*(1-r**3);lip=np.where(w>.68,.012*sm(.68,.8,w)-.052*sm(.84,1.,w),0);return X,base+h*(1-.12*ax)+keel+lip,Z
    surf(p,'shell','shell',shell,30,15);surf(p,'shell','under',lambda u,w:(lambda q:(q[0]*.985,q[1]-.012,q[2]*.985+.0))(shell(u,.5+.5*w)),24,5,flip=True)
    def under(u,w):
        a=u*2*PI;X,Z,ax=rim(a,.985-w*.55);base=.335+(Z+.075)*.2+.05*np.cos(a)**6*(np.cos(a)>0)*(1-w)-.055*ax**2*(1-w);return X,base-.052-.02*w,Z
    surf(p,'shell','under',under,24,2,flip=True)
    G='7c7c2c'
    def shellp(c):
        u,v=c.uv.T;q=np.stack([c.P[:,0]*1.0,c.P[:,2],c.P[:,1]*.9],-1)*6.2+V(.5,.35,.2);d=cells(q)+.12*(fbm(c.P*22)-.5);i=cells(q,'id');n=cells(q,'near');o=mix(rgb('7c5c34')[None],rgb('5c3e1e')[None],sm(.3,.7,fbm(c.P*V(9,30,9)))*.6+.3*i);o=mix(o,rgb('6c4424')[None],sm(.4,.1,n)*.7);o=mix(o,rgb('b08c50')[None]*(.8+.4*fbm(c.P*30))[:,None],sm(.13,.03,d))
        lip=sm(.66,.7,v);g=fbm(np.stack([np.sin(u*2*PI)*9,np.cos(u*2*PI)*9,v*2],-1),2);L=mix(rgb('94703e')[None],rgb('6c4a24')[None],sm(.4,.7,g)*.8);L=mix(L,rgb('b8925a')[None],sm(.8,.86,v)*sm(.95,.88,v)*.7);o=mix(o,L,lip);return shadeby(o,sm(.05,.0,abs(v-.69)),.6)
    sk=skinned(G,'4e541a',under='969038',k=.5,pores=12);sk2=by(lambda c:sm(.25,.62,fbm(c.P*V(16,5,5)))*.45,sk,'9a9640')
    plates=lambda c:(lambda o,k:mix(o,rgb('8c7a34')[None]*(.8+.4*cells(c.P*22,'id'))[:,None],k))(mix(sk(c),rgb('444c18')[None],sm(.1,.02,cells(c.P*22))*.5*sm(.12,.2,c.P[:,1])),sm(.2,.28,c.P[:,1])*sm(.3,.7,abs(c.N[:,0])+c.N[:,1])*.5)
    fc=by(lambda c:sm(.35,.31,c.P[:,1])*.7+sm(.5,.58,c.P[:,2])*.45,skinned('868a3c','5a6226',k=.4,pores=14),'b8b47c')
    p.coat('speedy',skin=by(lambda c:sm(.16,.24,c.P[:,1])*sm(.22,.27,abs(c.P[:,0])),sk2,plates),leg=by(lambda c:sm(.05,.01,c.P[:,1])*.6,plates,'3a4a18'),claw=bone('fff0c4','c89848'),face=un(fc),jawm=skinned('9c9c54','747a30',k=.3,pores=14),mouth=by(lambda c:sm(.42,.5,c.P[:,2]),'7a2420','c05c50'),tongue=skinned('d87068','b04c48',k=.3),eye=eye('6a3a10',size=.7,iris_at=.88,rim='140e06'),nostril='1c2a0c',shell=shellp,under=wood('a87444','7c5028',way=0))
    def lines(c,o):
        c0=c;c=un(lambda c:c)(c0);lip=line(c,[(0,.318,.59),(.05,.318,.565),(.08,.31,.5),(.1,.32,.43),(.1,.335,.4)],.005)*c.m('face')+line(c,[(.102,.335,.41),(.1,.35,.385)],.004)*c.m('face');c=c0;cl=0
        for z in(.25,-.25):
            for a in(-5,38,82):s,k=np.sin(np.radians(a)),np.cos(np.radians(a));cl=cl+line(c,[(.27+s*.088,.0,z+k*.094),(.27+s*.08,.105,z+k*.085)],.028)
        return shadeby(o,clip(lip+cl*c.m('leg')*.75,0,1),.75)
    p.over(lines)
    def idle(t):return both(dict(body=(1*S(t),0,0),neck=(-4*S(t),6*S(t),0),head=(-3*S(2*t),5*S(t),5*S(t+1)),jaw=(-7+7*S(2*t),0,0)),wave(t*2,'tail',3,7,.6))
    p.clip('Idle',3.0,idle)
    p.clip('Run',.72,lambda t:both(trot(t,amp=26),dict(body=(3*S(2*t),0,5*S(t),0,.018+.018*S(2*t),0),neck=(-5*S(2*t),0,0),jaw=(-4*S(2*t)-4,0,0),shell=(1.5*S(2*t+1),0,2*S(t+1))),wave(t,'tail',3,12,.6)))
    return p

@pet
def comp_cockroach():
    p=Pet('comp_cockroach',1150)
    p.bone('body',(0,.24,0));p.bone('head',(0,.27,.36),'body');p.bone('wing*',(.02,.36,.2),'body');A=[(.045,.31,.47),(.1,.36,.62),(.17,.4,.8),(.25,.4,.98),(.33,.37,1.14)];p.chain('ant*',A,'head')
    L=[('la',.24,[(.1,.19,.24),(.2,.23,.33),(.26,.12,.41),(.33,.012,.56)]),('lb',.04,[(.12,.19,.06),(.26,.24,.07),(.33,.12,.0),(.45,.012,-.02)]),('lc',-.16,[(.11,.19,-.12),(.25,.25,-.2),(.33,.14,-.36),(.44,.012,-.56)])]
    for n,z,q in L:p.bone(n+'*',q[0],'body');p.bone(n+'k*',q[1],n+'*')
    p.skin(.018)
    p.ell('body','belly',(0,.24,-.14),(.15,.11,.33));p.ell('body','belly',(0,.25,.14),(.14,.09,.14))
    p.skin(.01,.6);p.ell('head','head',(0,.265,.4),(.075,.09,.055),rot=(20,0,0));p.ell('head','head',(0,.2,.41),(.042,.045,.035));p.cap('head','jawm',(.02,.17,.41),(.012,.14,.43),.014,.008,both=True);p.cap('head','jawm',(.035,.19,.42),(.05,.14,.46),.009,.006,both=True)
    p.ball('head','eye',(.04,.29,.41),(.034,.045,.024),look=(.8,.35,.6),both=True,sit=.5,n=12)
    # shield over the neck
    def shield(u,w):a=u*2*PI;r=w;X=np.sin(a)*r*(.165+.012*np.cos(a));Z=.265+np.cos(a)*r*(.135-.02*(np.cos(a)<0));return X,.385-.085*r**2.4-.012*np.cos(a)*r,Z
    surf(p,'body','shield',shield,22,7);surf(p,'body','under',lambda u,w:(np.sin(u*2*PI)*(1-w)*.16,.3-.02*w-.012*np.cos(u*2*PI)*(1-w),.265+np.cos(u*2*PI)*(1-w)*.125),16,2)
    # wing cases, long, past the tail
    p.sheet('wing*','wing',[[(-.025,.375,.17),(.06,.375,.18),(.13,.345,.17),(.158,.29,.14)],[(-.03,.392,-.05),(.07,.388,-.05),(.15,.345,-.06),(.182,.27,-.08)],[(-.02,.375,-.32),(.07,.372,-.33),(.145,.33,-.32),(.172,.268,-.3)],[(.02,.335,-.6),(.055,.335,-.63),(.1,.32,-.61),(.13,.3,-.56)]],thick=.014,step=(8,12))
    for i in range(6):
        z=.12-i*.09;w=.148-.004*i*i*.35;p.tube('body','rib',[(w*.55,.155,z-.02),(w*.98,.2,z),(w*1.05,.265,z+.012)],[.012,.02,.016],5,both=True,flat=.55,up=(1,0,0),smooth=2)
    p.tube('body','rib',[(.05,.24,-.44),(.085,.25,-.54),(.11,.27,-.63)],[.014,.01,.002],5,both=True,smooth=2)
    for n,z,q in L:
        p.tube(n+'*','leg',q[:2],[.026,.036],7,flat=.6);p.tube(n+'k*','leg',[q[1],tuple((V(*q[1])+V(*q[2]))/2+V(.01,.005,0)),q[2]],[.026,.028,.017],7,flat=.7,smooth=2);p.tube(n+'k*','foot',[q[2],tuple((V(*q[2])+V(*q[3]))/2+V(0,-.02,0)),q[3]],[.014,.011,.005],5,smooth=3)
        a,b=V(*q[1]),V(*q[2]);d=nrm(b-a)
        for i in range(4):
            for s in(1,-1):o=a+(b-a)*(.25+.22*i);w=nrm(np.cross(d,(0,1,0)))*s+d*.7+V(0,-.35,0);p.tube(n+'k*','spine',[tuple(o),tuple(o+nrm(w)*.055)],[.009,.001],4,cap=False)
    p.tube('ant*+','ant',A,[.012,.009,.007,.005,.002],5,smooth=3)
    def wing(c):
        u,v=c.uv.T;q=np.stack([u*6,v*2,u*0],-1);g=np.sin((u*9+v*1.2+fbm(q)*.8)*2*PI);o=mix(rgb('341b08')[None],rgb('5c340c')[None],sm(-.2,.95,g)*.7);o=mix(o,rgb('7e480c')[None],sm(.55,.8,u)*sm(1,.85,u)*sm(1.,.5,v)*.9);o=mix(o,rgb('6c4210')[None],sm(.75,1,v)*.6);x=abs(((v*16+u*2)%1)-.5)*2;return shadeby(o,sm(.9,1,x)*.35+sm(.05,.0,u)*.8,.6)
    def shd(c):
        x,z=c.P[:,0]/.165,(c.P[:,2]-.265)/.135;r=np.hypot(x,z);b=np.hypot((abs(x)-.38)/.36,(z+.05)/.55)+.25*(fbm(c.P*20)-.5);o=mix(rgb('8a5014')[None],rgb('1c0e06')[None],sm(1.1,.75,b));o=mix(o,rgb('9c6018')[None],sm(.8,.95,r));return shadeby(o,sm(.12,.0,abs(x))*.5*(r<.8),.5)
    leg=by(lambda c:sm(.35,.65,fbm(c.P*22)),'5c340e','2c1606')
    p.coat('cockroach',belly=lambda c:mix(rgb('a4600f')[None],rgb('2e1606')[None],clip(sm(.55,.95,abs(((c.P[:,2]*11)%1)-.5)*2)+sm(.5,.75,fbm(c.P*13))*.5,0,1)),head=by(lambda c:sm(.55,.7,fbm(c.P*18)),'1c100a','4a2c12'),jawm='6a3a10',eye=lambda c:mix(rgb('0c0806')[None],rgb('58402c')[None],sm(.3,.0,np.linalg.norm(c.L-nrm(V(.3,.5,.7)),axis=1))),shield=shd,under='6a3c10',wing=wing,rib=by(lambda c:sm(.3,.8,c.uv[:,1]),'3a1c08','b06a14'),leg=leg,foot=bands('6a3c10','241206',5),spine='3a1e08',ant=bands('4a2a10','1e1006',18,.5))
    def ants(t,a=1):return wave(t,'ant*',4,7*a,.8,0)
    def gait(t,a):
        o={}
        for i,(n,z,q) in enumerate(L):o[n+'*']=(lambda i:lambda s:(0,a*S(t+(PI if (i+(s>0))%2 else 0)),s*a*.55*max(0,K(t+(PI if (i+(s>0))%2 else 0)))))(i)
        return o
    p.clip('Idle',2.6,lambda t:both(ants(t),{'ant0*':lambda s:(9*S(2*t+s),s*12*S(t+s),0),'body':(1.2*S(t),0,0,0,.006*S(2*t),0),'head':(5*S(3*t),0,0),'wing*':lambda s:(-1.5*max(0,S(4*t)),0,s*(1.5+1.5*S(4*t))*max(0,S(t))),'la*':lambda s:(0,(6*max(0,S(2*t)) if s>0 else 0),0)}))
    p.clip('Run',.36,lambda t:both(gait(t,20),ants(t,.7),{'body':(0,2.5*S(t),2*S(t),0,.01*S(2*t),0)}))
    return p

# ---- the eastern dragons
_EAST=[(0,.735,.2),(0,.66,.115),(0,.555,.02),(0,.4,-.035),(0,.25,-.05),(0,.15,-.14),(0,.14,-.28),(0,.24,-.39),(0,.42,-.44),(0,.6,-.45),(0,.78,-.43),(0,.92,-.39)]
@pet
def comp_easterndragon():
    p=Pet('comp_easterndragon',1200,res=90)
    Q=even(_EAST,12);k=5;spine(p,'s',Q,k);N=11;H=Local(p,(0,.74,.2),1.18,(16,0,0))
    p.bone('head',(0,.74,.2),'s0');p.bone('jaw',H.w((0,-.01,.02)),'head');M=[(0,.86,.2),(0,.88,.08),(0,.76,-.06),(0,.6,-.16),(0,.46,-.24)];p.chain('mane',M,'head')
    p.bone('fore*',(.05,.57,.05),'s2');p.bone('foreL*',(.135,.53,.03),'fore*');p.bone('hind*',(.05,.27,-.05),'shub');p.bone('hindL*',(.12,.2,.0),'hind*');W=[(.07,.27,-.08),(.1,.22,-.2),(.09,.1,-.32),(.07,.07,-.5)];p.chain('silk*',W,'hind*')
    p.tube('s+','body',Q,[.05,.054,.06,.058,.057,.06,.058,.052,.044,.034,.022,.004],14,up=(0,0,1),smooth=3)
    with H:
        p.skin(.011,1)
        p.ell('head','face',(0,.035,.025),(.058,.055,.07));p.cap('head','face',(0,.035,.06),(0,.014,.155),.046,.031);p.ell('head','face',(.046,.012,.035),(.026,.034,.045),both=True);p.cap('head','brow',(.02,.066,.115),(.05,.088,.03),.013,.016,both=True);p.ell('head','face',(.018,.03,.17),(.016,.014,.018),both=True);p.ell('head','face',(0,.0,.165),(.026,.016,.016));p.cap('head','face',(0,.0,-.04),(0,.02,.02),.045,.05)
        p.cap('jaw','jaw',(0,-.03,.02),(0,-.07,.135),.036,.022,flat=(0,.95,.35,.6));p.ell('jaw','jaw',(.036,-.03,.03),(.018,.028,.035),both=True);p.ell('jaw','jaw',(0,-.08,.14),(.02,.016,.018))
        p.ball('jaw','tongue',(0,-.045,.09),(.018,.007,.05),rot=(18,0,0),n=8)
        p.ball('head','eye',(.03,.05,.07),(.024,.024,.016),look=(.8,.22,.62),both=True,sit=.42,n=12);p.ball('head','aura',(.056,.053,.088),.045,both=True,n=10)
        for x,z,l,a in((.022,.163,.045,.008),(.036,.115,.017,.006),(.041,.09,.017,.006),(.045,.065,.015,.006)):p.tube('head','tooth',[(x,-.002-(.012 if l<.03 else 0),z),(x*1.03,-.008-l*.6,z+.002),(x*.98,-.006-l,z-.004)],[a,a*.7,.0008],5,both=True,smooth=2,cap=False)
        for x,z,l in((.0165,.142,.034),(.028,.1,.016),(.033,.075,.015)):p.tube('jaw','tooth',[(x,-.062+(.142-z)*.33,z),(x*1.05,-.062+(.142-z)*.33+l,z+.004)],[.007,.0008],5,both=True,cap=False)
        p.tube('head','horn',[(.032,.075,-.0),(.056,.125,-.03),(.07,.18,-.035),(.068,.23,-.022),(.062,.265,-.0)],[.017,.0155,.012,.007,.001],8,both=True,smooth=3)
        for d,l in(((.9,.35,-.75),.13),((1,.05,-.6),.12),((.9,-.3,-.6),.09)):  # fins behind the cheeks
            o=V(.05,.015,.0);d=nrm(V(*d));p.tube('head','fin',[tuple(o),tuple(o+d*l*.5+V(0,.008,0)),tuple(o+d*l)],[.01,.026,.001],5,both=True,flat=.25,up=(.3,1,0),smooth=2)
        for a,b,c_ in(((.02,-.085,.13),(.045,-.115,.1),(.06,-.12,.03)),((.03,-.06,.07),(.065,-.09,.04),(.085,-.085,-.03))):p.tube('jaw','barb',[a,b,c_],[.007,.005,.0008],5,both=True,smooth=3)
        for x,h in((0,.055),(.02,.045),(.038,.03)):p.tube('head','mane',[(x,.075,.075),(x*1.1,.075+h,.05),(x*1.3,.07+h*1.2,-.01)],[.006,.017,.012],6,both=x>0,flat=.45,up=(0,1,0),smooth=3)
    for x,dx,dy,l in((.0,0,.0,1.),(.028,.025,-.012,1.15),(.055,.06,-.04,.9),(.012,.0,-.06,1.05)):
        P=[tuple(V(*q)*(1,1,1)+V(x+dx*i*.5,dy,0)) for i,q in enumerate(M)];P=[P[0]]+[tuple(V(*P[0])+(V(*q)-V(*P[0]))*l) for q in P[1:]];p.tube('mane+','mane',P,[.02,.042,.036,.02,.001],5,both=x>0,flat=.3,up=(0,1,.4),smooth=2)
    p.skin(.014,.8)
    p.ell('fore*','limb',(.05,.565,.045),(.045,.05,.045));p.cap('fore*','limb',(.06,.56,.045),(.135,.525,.03),.036,.028);p.cap('foreL*','limb',(.135,.525,.03),(.13,.49,.14),.029,.021);p.ell('foreL*','limb',(.13,.487,.16),(.026,.018,.03))
    p.ell('hind*','limb',(.05,.255,-.04),(.043,.058,.056));p.cap('hind*','limb',(.065,.25,-.03),(.115,.2,.01),.038,.03);p.cap('hindL*','limb',(.115,.2,.01),(.115,.11,-.045),.027,.018);p.ell('hindL*','limb',(.115,.085,-.025),(.027,.019,.038))
    for i,x in enumerate((-.02,-.002,.018)):
        p.tube('foreL*','claw',[(.13+x*.9,.492,.18),(.13+x*1.35,.488,.21),(.13+x*1.5,.462,.228)],[.01,.0085,.0008],5,smooth=2);p.tube('hindL*','claw',[(.115+x*.9,.085,.0),(.115+x*1.35,.078,.03),(.115+x*1.5,.05,.042)],[.0105,.009,.0008],5,smooth=2)
    for d,l in(((.75,.55,-.55),.24),((.9,.25,-.5),.27),((.95,-.02,-.35),.24),((.85,-.3,-.3),.18),((.55,.75,-.6),.17)):  # fans at the elbows
        o=V(.13,.53,.025);d=nrm(V(*d));p.tube('foreL*','fin',[tuple(o),tuple(o+d*l*.4),tuple(o+d*l+V(0,.012,0))],[.013,.027,.001],5,flat=.22,up=(-.35,.5,.8),smooth=2)
    for dx,l in((0,1.),(.022,.7)):p.tube('silk*+','silk',[tuple(V(*W[0])+(V(*q)-V(*W[0]))*l+V(dx*i,.01*i*(dx>0),0)) for i,q in enumerate(W)],[.03,.036,.022,.001],5,flat=.3,up=(0,1,0),smooth=2)
    p.kind(eye='glow',aura='halo')
    def one(a,ink,belly,bline,jaw,ma,mb,mt,h1,h2,ey,ring,au,limb,seed=0.):
        hair=lambda c:(lambda u,v:mix(mix(rgb(mb)[None],rgb(ma)[None],sm(.0,.9,np.sin(u*4*PI+v*4)*.5+.5)),rgb(mt)[None],sm(.55,1,v)*.8))(*c.uv.T)
        sc=scales(limb,ink,n=48,lit=.1);jw=skinned(jaw,ink,k=.3);R=rgb(ring)
        fc=H.at(lambda c:(lambda o:mix(mix(o,jw(c),sm(.02,-.02,c.P[:,1]+.25*(c.P[:,2]-.08))*sm(.13,.09,c.P[:,2])*sm(-.03,.03,c.P[:,2])*.75),rgb('5a1410')[None],sm(-.45,-.8,c.N[:,1])*sm(.05,.07,c.P[:,2])*sm(.05,.04,abs(c.P[:,0]))))(mix(sc(c),rgb(ink)[None],sm(.5,.62,fbm(c.P*22,2))*.6)))
        return dict(body=coils(a,ink,belly,bline,ub=.25,nu=16,nv=74,blot=.43,nb=62,chev=.7,wide=.36,seed=seed),face=fc,brow=by(lambda c:sm(.4,.6,fbm(c.P*40)),limb,h1),jaw=H.at(lambda c:mix(jw(c),rgb('7a2420')[None],sm(.35,.7,c.N[:,1])*sm(.045,.06,c.P[:,2]))),tongue='c04848',eye=lambda c:(lambda a_:mix(mix(rgb(ink)[None]*.3,rgb(ey)[None]*.75,sm(.42,.36,a_)),R[None]*.9,sm(.3,.25,a_)*sm(.17,.21,a_))*(1-.45*sm(.16,.1,a_))[:,None])(np.arccos(clip(c.L[:,2],-1,1))/PI),aura=au,tooth=bone('fff4dc','e8c8a8'),horn=spiral(h1,h2,5),fin=quill(ma,mt,shaft=mb,tip_at=.6),barb=bone(mb,h1),mane=hair,silk=hair,limb=lambda c:mix(sc(c),jw(c),sm(.1,-.7,c.N[:,1])*.5),claw=bone('5a5058','0c080c'))
    p.coat('tinygreendragon',**one('0f7a34','073a22','b8682c','3c1406','1c9c7c','a8a820','3c5c10','c8b83c','c8783c','401408','28b8f0','c0f4ff','06222e','128040'))
    p.coat('tinyreddragon',**one('b81412','400608','a88838','2c1c08','d0401c','bc8a20','48701c','d8a838','8c6a34','2a1c10','ffc814','fff6a0','2c2006','b01410',seed=3.))
    p.coat('essence',**one('0f5a90','0a2240','6c4cc0','1a0e4c','2030d0','5c2cb0','1c1470','9030b8','3a3cb0','180c40','5838f0','e8c8ff','1a0c40','1464a0',seed=6.))
    p.coat('spirit',**one('80581c','32240a','9c24b8','300840','b8b024','c02430','600c20','e04838','8030b0','300c48','38e818','d8ffa0','0c2a06','90641c',seed=9.))
    def idle(t,b=1.):return both(ripple(t,'s',N,k,5*b,.75,.5),ripple(t,'s',N,k,2.5*b,.75,.5,0,1.),{'root':(0,0,0,0,.02*S(t),0),'head':(3*S(t+.6),7*S(t+2.2),2*S(t)),'jaw':(-5+5*S(2*t),0,0),'fore*':lambda s:(8*S(t+s*.8),0,s*5*S(t+1)),'foreL*':lambda s:(-10*S(t+s*.8+.5),0,0),'hind*':lambda s:(7*S(t+s*1.2+2),0,0),'hindL*':lambda s:(8*S(t+s+2.4),0,0)},wave(t,'mane',4,4*b,.7,0),wave(t,'mane',4,4*b,.7),wave(t,'silk*',3,7*b,.7,0))
    p.clip('Idle',3.2,idle)
    p.clip('Run',1.1,lambda t:both(idle(t,1.9),{'root':(14,0,0),'head':(-12,0,0)}))
    return p

@pet
def comp_celestial():
    p=Pet('comp_celestial',1050,res=90)
    Q=even(_EAST,12);k=5;spine(p,'s',Q,k);N=11;H=Local(p,(0,.74,.2),1.3,(16,0,0))
    p.bone('head',(0,.74,.2),'s0');p.bone('jaw',H.w((0,-.01,.02)),'head');p.bone('fore*',(.05,.57,.05),'s2');p.bone('foreL*',(.12,.53,.06),'fore*');p.bone('hind*',(.05,.27,-.05),'shub');p.bone('hindL*',(.11,.2,.0),'hind*')
    W=[(.075,.78,.28),(.17,.76,.17),(.21,.56,-.05),(.2,.32,-.3),(.23,.2,-.6)];p.chain('rib*',W,'head')
    p.tube('s+','body',Q,[.05,.054,.06,.055,.052,.06,.052,.044,.036,.028,.018,.004],10,up=(0,0,1),smooth=3)
    p.tube('s+','thread',Q,[.006]*11+[.003],4,smooth=2)
    for i,r_ in((0,.018),(1,.015),(2,.024),(3,.013),(4,.013),(5,.024),(6,.015),(7,.02),(8,.014),(9,.02),(10,.014),(11,.014)):b=f's{min(i,N-1)}';p.ball(b,'star',tuple(Q[i]),r_,n=6);(p.ball(b,'aura',tuple(Q[i]),r_*2.7,n=8) if r_>.016 else 0)
    with H:
        p.skin(.011,1)
        p.ell('head','ghost',(0,.035,.025),(.056,.052,.07));p.cap('head','ghost',(0,.035,.06),(0,.014,.155),.045,.031);p.ell('head','ghost',(.044,.012,.035),(.026,.034,.045),both=True);p.ell('head','ghost',(.018,.03,.17),(.016,.014,.018),both=True);p.cap('jaw','ghost',(0,-.03,.02),(0,-.066,.135),.036,.022,flat=(0,.95,.35,.6));p.ell('jaw','ghost',(0,-.078,.14),(.02,.018,.018))
        p.ball('head','star',(.054,.047,.09),.014,both=True,n=8);p.ball('head','aura',(.056,.047,.092),.05,both=True,n=8);p.ball('head','star',(0,.03,.185),.009,n=8)
        for x,z,l in((.022,.16,.03),(.036,.11,.015)):p.tube('head','star',[(x,.0,z),(x,-.006-l,z)],[.006,.0008],4,both=True,cap=False)
        # the crown: a mask over brow and skull, then a flared collar rising to a point behind
        p.sheet('head','plate',[[(-.022,.057,.165),(0,.064,.17),(.022,.057,.165)],[(-.056,.056,.118),(0,.092,.12),(.056,.056,.118)],[(-.076,.03,.04),(0,.112,.05),(.076,.03,.04)],[(-.082,-.008,-.03),(0,.112,-.02),(.082,-.008,-.03)]],thick=.022,step=(10,8),bulge=.014)
        p.sheet('head','plate',[[(-.08,-.05,-.005),(-.055,.07,-.012),(0,.1,-.015),(.055,.07,-.012),(.08,-.05,-.005)],[(-.105,-.03,-.05),(-.075,.095,-.055),(0,.135,-.055),(.075,.095,-.055),(.105,-.03,-.05)],[(-.12,.02,-.085),(-.098,.15,-.105),(0,.15,-.09),(.098,.15,-.105),(.12,.02,-.085)]],thick=.024,step=(14,6))
        for x,y,l in((0,.02,1.),(.03,.0,.9),(.055,-.03,.75),(.02,.0,.6)):p.tube('head','wisp',[(x,.095+y,.05),(x*1.4,.125+y,-.01),(x*2.1,.145+y+.01*l,-.1),(x*2.6,.135+y+.05*l,-.1-.16*l)],[.01,.019,.013,.001],5,both=x>0,flat=.3,up=(0,1,0),smooth=3)
    p.sheet('shub','plate',[[(-.11,.24,.0),(-.09,.36,-.075),(0,.4,-.115),(.09,.36,-.075),(.11,.24,.0)],[(-.095,.19,-.07),(-.08,.28,-.13),(0,.315,-.16),(.08,.28,-.13),(.095,.19,-.07)],[(-.07,.13,-.16),(-.06,.2,-.21),(0,.235,-.235),(.06,.2,-.21),(.07,.13,-.16)],[(-.012,.19,-.34),(-.008,.2,-.345),(0,.205,-.35),(.008,.2,-.345),(.012,.19,-.34)]],thick=.024,step=(14,10))
    p.skin(.014,.8)
    p.ell('fore*','ghost',(.045,.565,.045),(.04,.045,.045));p.cap('fore*','ghost',(.055,.56,.045),(.125,.525,.05),.032,.025);p.cap('foreL*','ghost',(.125,.525,.05),(.125,.5,.17),.026,.018);p.ell('foreL*','ghost',(.125,.495,.19),(.025,.016,.03));p.ell('hind*','ghost',(.05,.255,-.035),(.045,.06,.055));p.cap('hind*','ghost',(.065,.25,-.03),(.11,.195,.01),.042,.032);p.cap('hindL*','ghost',(.11,.195,.01),(.11,.1,-.04),.029,.018);p.ell('hindL*','ghost',(.11,.08,-.02),(.026,.018,.036))
    for i,x in enumerate((-.018,0,.018)):p.tube('foreL*','ghostc',[(.125+x,.497,.205),(.125+x*1.4,.485,.235),(.125+x*1.5,.465,.245)],[.009,.007,.001],5,smooth=2);p.tube('hindL*','ghostc',[(.11+x,.08,.005),(.11+x*1.4,.07,.035),(.11+x*1.5,.05,.045)],[.009,.007,.001],5,smooth=2)
    for b,o,L in(('foreL*',(.12,.53,.03),(((.6,.5,-.7),.2),((.8,.1,-.6),.22),((.8,-.3,-.45),.17))),('hindL*',(.11,.2,-.02),(((.5,.1,-.8),.17),((.6,-.3,-.7),.16)))):
        for d,l in L:o_=V(*o);d=nrm(V(*d));p.tube(b,'wisp',[tuple(o_),tuple(o_+d*l*.45),tuple(o_+d*l+V(0,.02,0))],[.013,.026,.001],5,flat=.22,up=(-.35,.5,.8),smooth=3)
    for i in(2,3,7,8,9):t_=nrm(Q[i+1]-Q[i-1]);b_=V(0,-t_[2],t_[1]);b_=b_*(1 if b_@(0,0,-1)>0 or i>5 else -1);o=Q[i];p.tube(f's{i}','wisp',[tuple(o+b_*.03),tuple(o+b_*.09+t_*.02),tuple(o+b_*.13+t_*.09)],[.014,.018,.001],5,flat=.25,up=(1,0,0),smooth=3)
    p.tube('rib*+','ribbon',W,[.012,.017,.017,.013,.003],5,flat=.7,up=(0,1,0),smooth=2);p.tube('rib*+','ribbon',[tuple(V(*q)*(.62,1,1)+V(.02,-.055-.03*i,-.02*i)) for i,q in enumerate(W)],[.01,.015,.015,.011,.003],5,flat=.7,up=(0,1,0),smooth=2)
    p.kind(body='clear',ghost='clear',ghostc='clear',wisp='ghost',ribbon='clear',thread='glow',star='glow',aura='halo')
    def neb(c):
        u,v=c.uv.T;q=c.P*17;n=fbm(q+fbm(q+5)[:,None]*1.6,3);o=mix(rgb('2c1a98')[None],rgb('5274e8')[None],sm(.42,.56,n));o=mix(o,rgb('a8c8ff')[None],sm(.035,.0,abs(n-.6))*.9);o=mix(o,rgb('34086a')[None],sm(.47,.38,n));e=np.minimum(np.minimum(u,1-u)*1.5,np.minimum(v,1-v));g=mix(rgb('6a5020')[None],rgb('d8b458')[None],sm(.35,.7,fbm(c.P*40)));o=mix(o,g,sm(.1,.075,e));return shadeby(o,sm(.03,.0,abs(e-.105)),.8)
    gh=lambda c:mix(mix(rgb('1c6cb0')[None],rgb('58b8f0')[None],sm(.35,.65,fbm(c.P*14))),rgb('b0ecff')[None],sm(.6,.75,fbm(c.P*20+4))*.8)
    p.coat('celestialdragon',body=gh,ghost=gh,ghostc='a8e4ff',wisp=lambda c:mix(rgb('3890d0')[None],rgb('a0e4f8')[None],sm(.2,1,c.uv[:,1])),plate=neb,thread='b8f0ff',star='f4fcff',aura='1a5c90',ribbon=lambda c:mix(rgb('0c6a70')[None],rgb('38e0d4')[None],sm(.3,.0,abs(c.uv[:,0]-.5))))
    def idle(t,b=1.):return both(ripple(t,'s',N,k,5*b,.75,.5),ripple(t,'s',N,k,2.5*b,.75,.5,0,1.),{'root':(0,0,0,0,.025*S(t),0),'head':(3*S(t+.6),7*S(t+2.2),2*S(t)),'jaw':(-4+4*S(2*t),0,0),'fore*':lambda s:(8*S(t+s*.8),0,s*5*S(t+1)),'hind*':lambda s:(8*S(t+s*1.2+2),0,0)},wave(t,'rib*',4,5*b,.8,0),wave(t,'rib*',4,5*b,.8,1))
    p.clip('Idle',3.6,idle);p.clip('Run',1.2,lambda t:both(idle(t,1.9),{'root':(14,0,0),'head':(-12,0,0)}))
    return p

@pet
def comp_wyrm():
    p=Pet('comp_wyrm',850,res=100)
    Q=even([(0,.125,.4),(0,.125,.26),(0,.14,.08),(0,.17,-.12),(0,.215,-.3),(0,.225,-.44),(0,.21,-.58)],10);k=3;spine(p,'s',Q,k);N=9;H=Local(p,(0,.13,.385),1.1,(4,0,0))
    p.bone('head',(0,.125,.4),'s0');p.bone('jaw',H.w((0,-.012,.02)),'head');p.bone('barb*',H.w((.03,-.02,.1)),'head');p.bone('wing*',(.05,.2,.03),'s2');p.bone('fin*',(.045,.1,.0),'s2')
    p.tube('s+','body',Q,[.055,.074,.082,.081,.075,.064,.051,.037,.022,.006],14,up=(0,1,0),smooth=3,flat=1.05)
    with H:
        p.skin(.009,1)
        p.ell('head','bone',(0,.025,.045),(.058,.042,.06));p.cap('head','bone',(0,.025,.06),(0,.004,.155),.044,.027);p.brick('head','bone',(0,.012,.15),(.024,.012,.024),soft=.01);p.cap('head','bone',(.02,.052,.115),(.052,.062,.04),.013,.016,both=True);p.ell('head','bone',(.017,.018,.165),(.012,.011,.015),both=True);p.ell('head','bone',(.044,.0,.05),(.024,.026,.045),both=True)
        p.cap('jaw','jaw',(0,-.026,.02),(0,-.036,.14),.043,.026,flat=(0,1,.1,.62));p.ell('jaw','jaw',(0,-.034,.155),(.019,.02,.016))
        p.ball('head','eye',(.03,.03,.085),(.017,.0135,.012),look=(.75,.25,.75),both=True,sit=.38,n=12);p.ball('head','aura',(.047,.035,.1),.034,both=True,n=8)
        p.ball('head','gem',(0,.052,.085),(.016,.02,.01),look=(0,.8,.6),sit=.35,n=10)
        for z,x,l in((.16,.02,.024),(.14,.026,.013),(.122,.031,.013),(.104,.035,.014),(.086,.038,.012)):p.tube('head','tooth',[(x,-.004,z),(x*1.04,-.006-l,z+.002)],[.0065,.0006],4,both=True,cap=False)
        for z,x,l in((.15,.018,.02),(.131,.024,.011),(.113,.029,.011)):p.tube('jaw','tooth',[(x,-.03,z),(x*1.05,-.03+l,z+.002)],[.006,.0006],4,both=True,cap=False)
        # horns: a long pair, a short pair within, spikes at the cheeks
        p.tube('head','horn',[(.036,.058,.035),(.07,.115,-.005),(.11,.185,-.07),(.13,.25,-.17)],[.018,.021,.014,.001],7,both=True,flat=.75,up=(0,0,1),smooth=3)
        p.tube('head','horn',[(.014,.06,.04),(.026,.11,.015),(.038,.165,-.015)],[.012,.011,.001],6,both=True,smooth=2)
        p.tube('head','horn',[(0,.055,.03),(0,.125,-.02),(0,.2,-.09),(0,.265,-.19)],[.013,.015,.011,.001],6,flat=.7,up=(0,0,1),smooth=2)
        p.tube('head','horn',[(.05,.01,.02),(.095,.0,-.03),(.145,-.005,-.1)],[.014,.013,.001],6,both=True,flat=.6,up=(0,1,0),smooth=2)
        # skin between the horns and down the neck, and the pale blades of the jaw
        p.sheet('head','web',[[(.036,.055,.03),(.05,.03,.0),(.05,.005,-.03)],[(.075,.12,-.01),(.085,.085,-.07),(.07,.03,-.09)],[(.125,.24,-.16),(.1,.14,-.21),(.065,.045,-.2)]],both=True,thick=.006,step=(8,6),rim=lambda u:1-.22*np.sin(u*2*PI)**2)
        p.sheet('head','web',[[(0,.055,.03),(0,.05,-.03),(0,.045,-.09)],[(0,.16,-.05),(0,.13,-.1),(0,.09,-.15)],[(0,.255,-.18),(0,.19,-.24),(0,.12,-.24)]],thick=.006,step=(8,6),rim=lambda u:1-.22*np.sin(u*2*PI)**2)
        p.sheet('head','blade',[[(.045,.018,.07),(.05,-.012,.08)],[(.075,.012,-.01),(.07,-.045,.02)],[(.13,.01,-.16),(.12,-.012,-.14)]],both=True,thick=.012,step=(3,5))
        p.tube('barb*','barb',[(.022,-.03,.13),(.05,-.055,.13),(.075,-.075,.07),(.085,-.06,-.02),(.085,-.03,-.07)],[.0055,.006,.005,.004,.0006],5,both=True,flat=.5,smooth=3)
    # the frill down the back, the fan round the tail
    P=Q;T=nrm(np.gradient(P,axis=0));up=nrm(np.stack([0*T[:,0],-T[:,2],T[:,1]],1));up=up*np.sign(up[:,1:2]);R=np.array([.05,.066,.074,.074,.068,.058,.047,.035,.022,.006])
    hi=np.array([.03,.06,.075,.075,.075,.08,.085,.09,.095,.1]);lo=np.array([.0,.0,.0,.0,.0,.03,.075,.08,.085,.09]);back=lambda j:T[min(j,9)]*(.0+.004*j*j*.35)
    sc=lambda n:lambda u:1-.42*np.sin(u*n*PI)**2
    p.sheet('s+','frill',[[tuple(P[j]+up[j]*R[j]*.8) for j in range(10)],[tuple(P[j]+up[j]*(R[j]+hi[j])+T[j]*(.05+.012*j)) for j in range(10)]],thick=.006,step=(33,2),rim=sc(11),along='u')
    p.sheet('s+','frill',[[tuple(P[j]-up[j]*R[j]*.8) for j in range(10)],[tuple(P[j]-up[j]*(R[j]*.8+lo[j]+.004)+T[j]*(.012+.012*j)*(lo[j]>0)) for j in range(10)]],thick=.006,step=(33,2),rim=sc(11),along='u')
    p.sheet('s8','web',[[tuple(P[8]+up[8]*.02),tuple(P[9]),tuple(P[8]-up[8]*.02)],[tuple(P[9]+up[9]*.13+T[9]*.13),tuple(P[9]+T[9]*.2),tuple(P[9]-up[9]*.12+T[9]*.13)]],thick=.006,step=(12,4),rim=lambda u:1-.25*np.sin(u*3*PI)**2)
    # the wing pair high behind the head, the small pair under it
    W=[(.05,.2,.03),(.13,.29,-.02),(.22,.4,-.09)];p.tube('wing*','horn',W,[.016,.019,.003],6,flat=.7,smooth=3)
    p.tube('wing*','horn',[W[0],(.13,.25,-.07),(.23,.33,-.2)],[.013,.014,.001],6,flat=.7,smooth=2);p.tube('wing*','horn',[W[0],(.1,.2,-.11),(.18,.22,-.24)],[.011,.011,.001],5,flat=.7,smooth=2)
    p.sheet('wing*','web',[[W[0]]*4,[(.13,.285,-.02),(.13,.25,-.07),(.1,.2,-.11),(.07,.19,-.13)],[(.215,.395,-.09),(.23,.33,-.2),(.18,.22,-.24),(.09,.19,-.22)]],thick=.006,step=(12,6),rim=lambda u:1-.24*np.sin(u*3*PI)**2)
    p.tube('fin*','horn',[(.045,.1,.0),(.1,.04,-.05),(.15,-.0,-.13)],[.012,.012,.001],6,flat=.6,smooth=2);p.sheet('fin*','web',[[(.045,.1,.0),(.045,.1,-.06)],[(.15,.005,-.12),(.08,.07,-.16)]],thick=.006,step=(5,4),rim=lambda u:1-.25*np.sin(u*PI)**2)
    p.kind(eye='glow',aura='halo',web='clear',frill='clear',blade='clear')
    def one(a,ink,row,belly,bline,bn,bn2,rib,mem,thin,horn,seed=0.):
        w=membrane(mem,rib,edge=rib,n=3,thin=thin)
        def fr(c):u,v=c.uv.T;g=abs(((u*11)%1)-.5)*2;m=fbm(np.stack([u*60,v*6,u*0],-1),2);o=mix(rgb(mem)[None],rgb(thin)[None],clip(m*.9+.35*v,0,1));o=mix(o,rgb(mem)[None]*.55,sm(.25,.0,g)*sm(.7,.1,v)*.8);return mix(o,mix(rgb(rib),V(1,1,1),.35)[None],sm(.6-.2*(1-v),.75-.2*(1-v),g))
        return dict(body=coils(a,ink,belly,bline,ub=.75,nu=11,nv=34,blot=.3,nb=30,wide=.3,chev=.5,row=row,seed=seed),bone=by(lambda c:sm(.55,.8,fbm(c.P*30))*.45,by(lambda c:sm(.3,.7,fbm(c.P*V(14,60,14)))*.7,bn,bn2),rib),jaw=by(lambda c:sm(.3,.7,fbm(c.P*40)),mix(rgb(mem)*.8,rgb(bn),.45),bn2),eye=eye('30c8f0',size=.0,iris_at=1.3,rim='0c5c80',core='70e0ff'),aura='0a4058',gem=by(lambda c:sm(.2,.9,c.L[:,1]),'14246c','5c8cf0'),tooth='ece4d0',horn=by(lambda c:sm(.2,.0,c.uv[:,1])*.6,by(lambda c:sm(.35,.7,fbm(c.P*V(40,8,40)))*.6,horn,mix(rgb(horn),V(1,1,1),.2)),rib),web=w,frill=fr,blade=lambda c:mix(rgb(mem)[None],rgb('d8f0ff')[None],sm(.3,.7,fbm(c.P*20))),barb=lambda c:mix(rgb(mem)[None],rgb(thin)[None],c.uv[:,1]))
    p.coat('manawyrmling',**one('1a4030','0a1c14','5c8484','587c80','1c3438','2c3018','14160a','8c9848','2c7ccc','a0e4ff','2c3818'))
    p.coat('shimmeringwyrmling',**one('34364a','14141e','2f7c70','2c7468','102c2c','3c382f','181512','c0aeb0','2c86e0','b4ecff','343230',seed=4.))
    def idle(t,b=1.):return both(ripple(t,'s',N,k,6*b,.7,.7),ripple(t,'s',N,k,2*b,.7,.5,0,1.),{'root':(0,0,0,0,.018*S(t),0),'head':(3*S(t+.6),5*S(t+2.),3*S(t)),'jaw':(3+3*S(2*t),0,0),'barb*':lambda s:(8*S(2*t),s*6*S(t),0),'fin*':lambda s:(0,0,s*10*S(t*2+1))},flap(2*t,'wing*',10*b,-3))
    p.clip('Idle',3.,idle);p.clip('Run',.95,lambda t:both(idle(t,2.2),{'root':(-3,0,3*S(t))}))
    return p

@pet
def comp_onyxian():
    p=Pet('comp_onyxian',1600,res=110)
    p.bone('hips',(0,.56,-.1));p.bone('chest',(0,.72,.02),'hips');p.bone('neck',(0,.84,.07),'chest');H=Local(p,(0,.94,.13),1.06,(6,0,0));p.bone('head',(0,.93,.12),'neck');p.bone('jaw',H.w((0,-.02,.0)),'head')
    p.bone('fore*',(.085,.71,.07),'chest');p.bone('foreL*',(.12,.62,.08),'fore*');p.bone('hind*',(.08,.56,-.09),'hips');p.bone('hindL*',(.13,.46,-.03),'hind*');p.bone('hindF*',(.13,.35,-.08),'hindL*')
    T=[(0,.5,-.17),(0,.39,-.245),(0,.27,-.28),(0,.15,-.285),(0,.03,-.26)];p.chain('tail',T,'hips')
    E,WR,F1,F2,F3,AT=(.2,.92,-.12),(.36,1.03,-.11),(.88,.9,-.2),(.7,.62,-.24),(.44,.54,-.22),(.07,.58,-.17)
    p.bone('wing*',(.06,.85,-.05),'chest');p.bone('wingT*',WR,'wing*')
    p.skin(.022,1)
    p.ell('hips','skin',(0,.565,-.085),(.095,.11,.1));p.ell('chest','skin',(0,.7,.0),(.1,.12,.1));p.ell('chest','skin',(0,.63,-.02),(.095,.12,.1));p.cap('neck','skin',(0,.78,.02),(0,.93,.1),.075,.066);p.ell('chest','skin',(.06,.83,-.04),(.05,.04,.05),both=True)
    p.run('tail+','skin',T,[.066,.044,.028,.022,.01]);p.ell('tail2','skin',(0,.16,-.29),(.04,.06,.03));p.ell('tail3','skin',(0,.09,-.28),(.034,.05,.026))
    p.cap('fore*','skin',(.085,.71,.06),(.125,.62,.08),.038,.027);p.cap('foreL*','skin',(.125,.62,.08),(.115,.6,.165),.026,.019);p.ell('foreL*','skin',(.115,.595,.18),(.03,.018,.027))
    p.ell('hind*','skin',(.085,.53,-.08),(.055,.075,.07));p.cap('hind*','skin',(.09,.54,-.08),(.135,.455,-.03),.055,.036);p.cap('hindL*','skin',(.135,.455,-.03),(.13,.35,-.085),.034,.026);p.ell('hindF*','skin',(.132,.325,-.05),(.046,.034,.062))
    for x in(-.028,0,.028):
        p.tube('hindF*','claw',[(.132+x,.32,-.0),(.132+x*1.25,.305,.035),(.132+x*1.3,.268,.045)],[.017,.0135,.001],5,smooth=2);p.tube('foreL*','claw',[(.115+x*.7,.592,.2),(.115+x*.9,.578,.222),(.115+x*.9,.55,.222)],[.01,.008,.0008],5,smooth=2)
    with H:
        p.skin(.013,.95)
        p.ell('head','face',(0,.045,.015),(.088,.08,.09));p.ell('head','face',(0,.018,.125),(.072,.046,.1));p.ell('head','face',(0,.03,.2),(.052,.034,.035));p.ell('head','face',(.028,.05,.21),(.021,.019,.024),both=True);p.ell('head','face',(.055,.0,.05),(.036,.036,.06),both=True);p.cap('head','brow',(.024,.08,.13),(.086,.105,.05),.02,.027,both=True);p.cap('head','brow',(.086,.105,.05),(.09,.07,-.01),.026,.03,both=True)
        p.cap('jaw','jawm',(0,-.05,.01),(0,-.068,.16),.07,.054,flat=(0,.98,.12,.5));p.ell('jaw','jawm',(0,-.068,.185),(.04,.026,.028));p.ell('jaw','jawm',(.052,-.045,.05),(.03,.026,.06),rot=(8,0,0),both=True)
        p.ball('jaw','glow',(0,-.034,.095),(.064,.016,.088),rot=(8,0,0),n=12);p.ball('head','glow',(0,-.02,.05),(.078,.02,.06),n=12);p.ball('jaw','haze',(0,-.035,.15),(.085,.035,.08),n=10)
        p.ball('head','eye',(.045,.05,.07),(.032,.03,.02),look=(.84,.1,.54),both=True,sit=.5)
        for z,x,l in((.2,.032,.042),(.155,.047,.02),(.125,.056,.02),(.095,.061,.02)):p.tube('head','tooth',[(x,-.006,z),(x*1.05,-.014-l*.5,z+.004),(x,-.01-l,z)],[.011 if l>.03 else .009,.007,.0008],5,both=True,smooth=1,cap=False)
        for z,x,l in((.18,.036,.05),(.135,.05,.02),(.1,.057,.02)):p.tube('jaw','tooth',[(x,-.058+(.17-z)*.1,z),(x*1.15,-.058+(.17-z)*.1+l,z+.004)],[.011 if l>.03 else .009,.0008],5,both=True,cap=False)
        p.tube('head','horn',[(.07,.085,-.02),(.13,.095,-.045),(.19,.105,-.03),(.23,.135,-.0),(.24,.175,.02)],[.033,.03,.023,.014,.001],8,both=True,smooth=2);p.tube('head','horn',[(.068,.0,-.02),(.1,-.015,-.06),(.13,-.01,-.095)],[.019,.014,.001],6,both=True,smooth=2)
        for z,y,h in((.09,.085,.045),(.045,.115,.062),(-.01,.115,.07),(-.06,.085,.065),(-.1,.03,.055)):p.tube('head','crest',[(0,y-.02,z+.012),(0,y+h*.5,z-.006),(0,y+h,z-.035)],[.024,.016,.001],6,flat=.5,up=(1,0,0),smooth=2)
    for b,at,d,h in(('chest',(0,.86,-.02),(0,.6,-.8),.065),('chest',(0,.78,-.085),(0,.45,-.9),.07),('chest',(0,.69,-.1),(0,.35,-.95),.07),('hips',(0,.6,-.165),(0,.3,-1),.065),('hips',(0,.52,-.2),(0,.3,-1),.055),('tail0',(0,.43,-.265),(0,.3,-1),.05),('tail1',(0,.33,-.295),(0,.25,-1),.04)):o=V(*at);d=nrm(V(*d));p.tube(b,'spike',[tuple(o),tuple(o+d*h*.5+V(0,-.004,0)),tuple(o+d*h*1.25+V(0,-.02,0))],[.027,.016,.001],5,flat=.55,up=(1,0,0),smooth=2)
    for y,x in((.19,.03),(.13,.034),(.075,.026)):p.tube('tail3' if y<.15 else 'tail2','thorn',[(x*.6,y,-.285),(x+.07,y+.02,-.3)],[.017,.0008],5,both=True,cap=False);p.tube('tail3' if y<.15 else 'tail2','thorn',[(0,y,-.3),(0,y+.02,-.39)],[.017,.0008],5,cap=False)
    # wings: an arm, three fingers, skin between
    p.tube('wing*','arm',[(.05,.84,-.04),E,WR],[.032,.026,.022],7,smooth=3);p.tube('wingT*','arm',[WR,(.38,1.09,-.09)],[.017,.001],5)
    for F,a in((F1,(.63,1.0,-.14)),(F2,(.56,.86,-.18)),(F3,(.42,.8,-.18))):p.tube('wingT*','arm',[WR,a,F],[.02,.012,.001],6,smooth=3)
    m=lambda a,b,k,dz=0:tuple(V(*a)*(1-k)+V(*b)*k+V(0,0,dz))
    p.sheet('wingT*','wing',[[WR,WR,WR],[(.63,1.0,-.14),(.56,.86,-.18),(.42,.8,-.18)],[F1,F2,F3]],thick=.008,step=(12,6),rim=lambda u:1-.26*np.sin(u*2*PI)**2)
    p.sheet('wing*','wing2',[[WR,E,(.05,.84,-.04)],[(.42,.8,-.18),(.23,.76,-.17),(.06,.72,-.12)],[F3,(.25,.54,-.22),AT]],thick=.008,step=(7,6),rim=lambda u:1-.2*np.sin(u*PI)**2)
    p.kind(glow='glow',haze='halo')
    sk=skinned('3c2522','180e14',k=.85,pores=30)
    def body(c):
        o=sk(c);y=c.P[:,1];b=sm(.1,.65,c.N[:,2])*sm(.075,.045,abs(c.P[:,0]))*sm(.02,.08,y)*sm(.92,.86,y);z=np.abs(((y+abs(c.P[:,0])*.4)*26)%1-.5)*2;w=mix(rgb('74402f')[None],rgb('3c1a1a')[None],sm(.7,.98,z));o=mix(o,w,b);o=mix(o,rgb('34204c')[None]*(.7+.6*fbm(c.P*20))[:,None],sm(-.35,-.8,c.N[:,2])*sm(.07,.02,abs(c.P[:,0]))*.8);return mix(o,rgb('5c3a30')[None],sm(.3,.7,fbm(c.P*9+3))*.35*(1-b))
    hd=H.at(lambda c:(lambda o:mix(mix(o,rgb('c8781c')[None],sm(.012,.0,abs(c.P[:,1]+.02-.1*(.1-c.P[:,2])*0))*0),rgb('1c0c0c')[None],sm(-.4,-.85,c.N[:,1])*sm(.02,.05,c.P[:,2])))(by(lambda c:sm(.35,.68,fbm(c.P*V(18,30,18))),sk,'4e302a')(c)))
    p.coat('onyxianwhelpling',skin=body,face=hd,brow=skinned('2c1c2a','120a14',k=.7,pores=30),jawm=by(lambda c:sm(.2,.65,c.N[:,1]),by(lambda c:sm(.3,.7,fbm(c.P*24)),'5a3a30','2c1818'),'c05c10'),glow=lambda c:mix(rgb('ff9a18')[None],rgb('e04c08')[None],sm(.35,.65,fbm(c.P*28))),haze='4a2006',eye=eye('e8a41c',size=.3,iris_at=1.05,core='f4d860',rim='3a2010'),tooth='f4e8d0',horn=lambda c:mix(mix(rgb('2c2632')[None],rgb('6c6470')[None],sm(.2,.7,fbm(c.P*V(30,50,50)))),rgb('f0e8dc')[None],sm(.6,.85,c.uv[:,1])),crest=lambda c:mix(rgb('7c1c20')[None],rgb('ff7834')[None],sm(.1,.9,c.uv[:,1])),spike=lambda c:mix(rgb('34205c')[None],rgb('7a52c0')[None],sm(.2,1,c.uv[:,1])),thorn=lambda c:mix(rgb('4a2c78')[None],rgb('d0b8f8')[None],sm(.2,.9,c.uv[:,1])),claw=bone('4a4048','120c10'),arm=skinned('3a221e','1c1014',k=.6,pores=30),wing=membrane('46225f','140820',edge='200e34',n=2,thin='7c469c'),wing2=membrane('46225f','140820',edge='200e34',n=1,thin='7c469c'))
    fl=lambda t,a,m:flap(t,'wing*',a,m,'wingT*',a*.55,.9)
    legs=lambda t,b:{'fore*':lambda s:(6*S(t+s*.5),0,0),'foreL*':lambda s:(-6*S(t+s*.5),0,0),'hind*':lambda s:(b+6*S(t+s*.9),0,0),'hindL*':lambda s:(-4*S(t+s),0,0),'hindF*':lambda s:(b*.8+5*S(t+s+.6),0,0)}
    p.clip('Idle',1.5,lambda t:both(fl(t,28,-6),legs(t,0),{'root':(0,0,0,0,-.035*S(t-.5),0),'chest':(2*S(t),0,0),'neck':(-3*S(t),0,0),'head':(3*S(t),6*S(t),0),'jaw':(3*S(t+1),0,0)},wave(t,'tail',4,6,.7),wave(t,'tail',4,3,.6,0)))
    p.clip('Run',.75,lambda t:both(fl(t,36,-4),legs(t,26),{'root':(24,0,0,0,-.04*S(t-.5),0),'neck':(-12,0,0),'head':(-10+3*S(t),0,0),'jaw':(3*S(t+1),0,0),'tail0':(14,0,0)},wave(t,'tail',4,7,.8),wave(t,'tail',4,4,.6,0)))
    return p

def leaf(p,part,m,o,d,up,l,w,both=False,cup=.0,droop=0.,step=(4,6),thick=.01,shape=(.25,.9,1.,.55,.04)):
    """a leaf from `o` along `d`, `l` long and `w` wide (half), its face to `up`; `cup` its sides raised, `droop` how far its tip falls"""
    o,d=V(*o),nrm(V(*d));u=V(*up);x=nrm(np.cross(u,d));u=nrm(np.cross(d,x));R=[]
    for i,k in enumerate(shape):t=i/(len(shape)-1);c=o+d*l*t+V(0,-droop*t*t,0);R.append([tuple(c-x*w*k+u*cup*k),tuple(c),tuple(c+x*w*k+u*cup*k)])
    p.sheet(part,m,R,both=both,thick=thick,step=step)

@pet
def comp_netherray():
    p=Pet('comp_netherray',2300,res=90)
    p.bone('body',(0,.4,.05));p.bone('head',(0,.6,.24),'body');p.bone('wing*',(.22,.6,.12),'body');p.bone('wingT*',(.43,.5,.17),'wing*');T=[(0,.09,-.1),(0,.13,-.26),(0,.22,-.44),(0,.3,-.62),(0,.35,-.8)];p.chain('tail',T,'body');F=[(.03,.1,-.12),(.13,.16,-.3),(.24,.25,-.44),(.31,.33,-.56),(.33,.36,-.72)];p.chain('feel*',F,'body')
    p.skin(.03,1)
    p.ell('body','skin',(0,.55,.14),(.235,.13,.1),rot=(-10,0,0));p.ell('body','skin',(.13,.55,.1),(.14,.11,.06),both=True);p.ell('body','skin',(0,.4,.085),(.21,.18,.09),rot=(12,0,0));p.ell('body','skin',(0,.24,.0),(.12,.15,.07),rot=(22,0,0));p.cap('body','skin',(0,.2,-.02),(0,.08,-.1),.07,.05)
    p.skin(.012,.55)
    p.ell('head','face',(0,.62,.26),(.075,.055,.075));p.ell('head','face',(0,.59,.31),(.045,.04,.045));p.cap('head','face',(.03,.655,.3),(.085,.675,.2),.02,.026,both=True);p.ell('head','face',(0,.675,.24),(.03,.03,.05))
    p.ball('head','eye',(.03,.625,.29),(.022,.015,.012),look=(.6,.25,.8),both=True,sit=.4,n=10);p.ball('head','eye',(0,.67,.26),(.013,.02,.009),look=(0,.5,.9),sit=.4,n=8);p.ball('head','aura',(0,.63,.33),.09,n=8)
    for x,y,l in((.012,.565,.05),(.03,.57,.065),(.046,.585,.05)):p.tube('head','fang',[(x,y,.335),(x*1.25,y-l*.55,.35),(x*.9,y-l,.33)],[.011,.009,.001],5,both=True,smooth=2)
    # great pale plates over the brow and shoulders, their rims standing free
    p.sheet('body','shell',[[(.02,.7,.2),(.045,.66,.05),(.07,.52,-.01),(.06,.36,-.035)],[(.12,.71,.2),(.18,.68,.08),(.2,.53,.02),(.14,.33,.0)],[(.21,.66,.2),(.29,.65,.13),(.285,.5,.09),(.17,.3,.04)]],both=True,thick=.03,bulge=-.05,step=(9,6))
    p.sheet('head','shell',[[(.0,.7,.2),(.0,.7,.3)],[(.07,.72,.18),(.055,.69,.3)],[(.15,.685,.18),(.1,.645,.31)]],both=True,thick=.025,step=(4,4))
    # six overlapping plates down the spine
    for i,(y,z,w,a) in enumerate(((.685,.14,.075,10),(.62,.05,.08,38),(.535,-.0,.08,62),(.45,-.03,.074,70),(.365,-.06,.066,66),(.28,-.085,.054,62))):
        t=np.radians(a);d=V(0,-np.sin(t),-np.cos(t));n_=V(0,np.cos(t),-np.sin(t));c=V(0,y,z)+n_*.022
        p.sheet('body','plate',[[tuple(c+V(x*w,0,0)-n_*abs(x)*.03) for x in(-1,0,1)],[tuple(c+d*.07+V(x*w*1.1,0,0)+n_*(.018-.035*abs(x))) for x in(-1,0,1)],[tuple(c+d*(.12-.03*abs(x))+V(x*w*.85,0,0)+n_*(.022-.03*abs(x))) for x in(-1,0,1)]],thick=.02,step=(6,4))
    # the drooping side blades
    p.tube('wing*','blade',[(.2,.61,.13),(.32,.62,.15),(.43,.5,.18)],[.035,.05,.045],8,flat=.4,up=(0,.3,1),smooth=3);p.tube('wingT*','blade',[(.42,.52,.178),(.475,.36,.2),(.485,.24,.2),(.46,.12,.18)],[.045,.038,.024,.001],8,flat=.4,up=(0,.1,1),smooth=3)
    p.tube('tail+','skin2',T,[.05,.032,.024,.02,.016],8,smooth=3,flat=.8)
    p.sheet('tail3','fluke',[[(-.012,.29,-.6),(0,.3,-.6),(.012,.29,-.6)],[(-.075,.34,-.74),(0,.335,-.74),(.075,.34,-.74)],[(-.06,.36,-.86),(0,.345,-.86),(.06,.36,-.86)],[(-.004,.36,-1.0),(0,.36,-1.0),(.004,.36,-1.0)]],thick=.022,step=(6,8))
    p.tube('feel*+','skin2',F,[.02,.014,.011,.009,.007],6,smooth=3)
    for i in range(4):leaf(p,'feel3*','tuft',(.325,.345,-.63),((.9,.2,-.7),(-.6,.3,-.8),(.35,.55,-.9),(.2,-.2,-1))[i],(0,1,.2),.15,.03,step=(2,4),thick=.012)
    p.kind(eye='glow',aura='halo')
    def skin(c):
        x,y,z=c.P.T;o=mix(rgb('1c1236')[None],rgb('32204e')[None],sm(.35,.7,fbm(c.P*V(16,7,12))));o=mix(o,rgb('4c3a78')[None],sm(.12,.02,cells(c.P*20))*.35);f=sm(.1,.6,c.N[:,2]);q=np.hypot(x/.16,(y-.45)/.17)+.35*(fbm(c.P*V(22,9,9)+2)-.5);g=sm(1.15,.35,q)*f;o=mix(o,rgb('7a68e0')[None],g);return mix(o,rgb('ece4ff')[None],sm(.75,.1,q)*f*.95)
    bl=lambda c:mix(mix(rgb('12142e')[None],rgb('2a2e58')[None],sm(.3,.7,fbm(c.P*V(40,8,20)))),rgb('5c6cb0')[None],sm(.9,.99,abs(np.cos(c.uv[:,0]*2*PI)))*.4)
    def shell(c):
        u,v=c.uv.T;o=mix(rgb('66749a')[None],rgb('aab6cc')[None],sm(.3,.75,fbm(c.P*V(14,8,14))));o=mix(o,rgb('50608c')[None],sm(.55,.75,fbm(c.P*V(30,9,20)+3))*.6);o=mix(o,rgb('a83c9c')[None],sm(.62,.67,fbm(c.P*9+7))*sm(1,.8,v)*.9);o=mix(o,rgb('f0ecd8')[None],sm(.86,.96,v)*.8);return shadeby(o,sm(.06,.02,abs((v*3)%1-.5))*.5,.5)
    pl=lambda c:mix(mix(rgb('5c1c60')[None],rgb('b84cac')[None],sm(.1,.8,c.uv[:,1])*(.6+.5*fbm(c.P*30))),rgb('e49cd8')[None],sm(.82,.97,c.uv[:,1])*.8)
    p.coat('netherrayfry',skin=skin,skin2=skinned('241c4c','120c28',k=.6,pores=40),face=by(lambda c:sm(.4,.65,fbm(c.P*30)),'3a2c5c','140e24'),eye='d8c0ff',aura='3c2c80',fang=bone('d8c49c','50382c'),shell=shell,plate=pl,blade=bl,fluke=by(lambda c:sm(.5,.58,fbm(c.P*V(16,16,8)+1)),by(lambda c:sm(.12,.0,abs(c.uv[:,0]-.5))*.8,'22265c','5c6cb0'),'8c2c84'),tuft=lambda c:mix(rgb('5c1c54')[None],rgb('e07cc8')[None],sm(.1,.9,c.uv[:,1])))
    W=lambda t,a:{'wing*':lambda s:(0,0,s*(a*S(t)-4)),'wingT*':lambda s:(0,0,s*a*.9*S(t-.9))}
    p.clip('Idle',2.6,lambda t:both(W(t,11),{'root':(0,0,0,0,-.03*S(t-.4),0),'body':(4*S(t+1),0,2*S(t)),'head':(3*S(t),7*S(t),0)},wave(t,'tail',4,6,.8,0),wave(t,'tail',4,6,.8),wave(t,'feel*',4,7,.7,0),wave(t,'feel*',4,6,.7)))
    p.clip('Run',1.,lambda t:both(W(t,24),{'root':(16,0,0,0,-.04*S(t-.4),0),'body':(6*S(t+1),0,0),'head':(-10+3*S(t),0,0)},wave(t,'tail',4,9,.8,0),wave(t,'tail',4,5,.8),wave(t,'feel*',4,10,.7,0)))
    return p

@pet
def comp_sporebat():
    p=Pet('comp_sporebat',1500,res=90)
    p.bone('body',(0,.8,.03));p.bone('head',(0,.8,.24),'body');p.bone('wing*',(.05,.82,.06),'body');T=[(0,.63,-.07),(0,.5,-.08),(0,.38,-.06),(0,.27,-.04)];p.chain('stem',T,'body')
    B=[[(0,.33,-.05),(-.07,.25,-.08),(-.16,.17,-.13),(-.2,.1,-.2)],[(0,.36,-.055),(.06,.26,-.14),(.13,.18,-.25),(.17,.11,-.33)],[(0,.3,-.045),(.02,.2,-.01),(.04,.1,-.0),(.05,.03,-.02)]]
    for i,b in enumerate(B):p.chain(f'b{"abc"[i]}',b,'stem2')
    p.skin(.018,1)
    p.run('body','back',[(0,.76,.24),(0,.85,.13),(0,.86,.02),(0,.76,-.055),(0,.64,-.07)],[.045,.055,.058,.05,.034]);p.run('stem+','stem',T,[.034,.024,.022,.022])
    p.ell('head','head',(0,.75,.285),(.036,.034,.06),rot=(28,0,0));p.ell('head','head',(0,.728,.335),(.024,.021,.034),rot=(24,0,0));p.ell('head','head',(0,.785,.27),(.022,.03,.045))
    p.ball('head','eye',(.02,.755,.315),(.013,.013,.009),look=(.9,.2,.4),both=True,sit=.45,n=10)
    p.tube('head','horn',[(.02,.79,.27),(.035,.83,.24),(.038,.86,.19)],[.012,.009,.001],5,both=True,smooth=2)
    # the kite of its wings: dark over, alight beneath
    A=[[(0,.79,.27),(0,.885,.13),(0,.89,.0),(0,.77,-.085),(0,.6,-.085)],[(.1,.8,.22),(.13,.865,.12),(.13,.85,.0),(.1,.74,-.07),(.045,.6,-.08)],[(.21,.785,.17),(.24,.81,.1),(.23,.78,.02),(.17,.69,-.04),(.075,.58,-.075)],[(.33,.725,.12),(.33,.72,.09),(.29,.7,.03),(.2,.64,-.02),(.09,.56,-.07)]]
    p.sheet('wing*','wing',A,thick=.02,step=(12,8))
    low=[[tuple(V(*q)+V(0,-.02,.012)) for q in r_] for r_ in A];p.sheet('wing*','under',[[tuple(V(*q)*(.97,1,1)) for q in r_] for r_ in low],thick=.004,step=(12,8))
    p.tube('wing*','rim',[(.0,.785,.275),(.1,.8,.225),(.21,.785,.175),(.33,.725,.12)],[.014,.017,.015,.004],6,smooth=3)
    for n,b in zip('abc',B):
        p.tube(f'b{n}+','stem',b,[.017,.012,.01,.012],6,smooth=3);e=V(*b[-1]);d=nrm(e-V(*b[-2]));p.tube(f'b{n}2','bulb',[tuple(e-d*.02),tuple(e+d*.03),tuple(e+d*.075),tuple(e+d*.105)],[.012,.032,.03,.003],8,smooth=3);p.ball(f'b{n}2','aura',tuple(e+d*.045),.085,n=8)
    for y,x,z in((.55,.1,-.1),(.46,-.09,-.12),(.42,.06,.0),(.36,-.05,.02)):p.tube('stem1' if y<.5 else 'stem0','stem',[(0,y,-.075),(x*.6,y-.03,(z-.07)*.5-.03),(x,y-.09,z)],[.012,.008,.007],5,smooth=2);p.ball('stem1' if y<.5 else 'stem0','bulb',(x,y-.1,z),(.013,.018,.013),n=6)
    # the lure's light before its face
    p.ball('head','lure',(0,.74,.41),.022,n=8);p.ball('head','lamp',(0,.74,.42),.12,n=10)
    for a in range(0,360,60):
        t=np.radians(a+12);d=V(np.cos(t),np.sin(t),.15);l=.13+.05*((a//60)%2);x=V(-np.sin(t),np.cos(t),0)*.014;o=V(0,.74,.41);p.sheet('head','ray',[[tuple(o-x),tuple(o+x)],[tuple(o+d*l-x*.6),tuple(o+d*l+x*.6)]],thick=.001,step=(2,3))
    p.kind(under='glow',bulb='glow',aura='halo',lure='glow',lamp='halo',ray='light')
    def under(c):
        x,y,z=abs(c.P[:,0]),c.P[:,1],c.P[:,2];u,v=c.uv.T;n=fbm(c.P*V(10,16,16)+3);r=np.sin(v*26+fbm(c.P*20)*7)*.5+.5;o=mix(rgb('d83c34')[None],rgb('f47a30')[None],sm(.35,.7,n+.25*r));o=mix(o,rgb('ffc860')[None],sm(.25,.0,v)*.75);k=sm(.5,.72,v+.25*(n-.5));o=mix(o,rgb('18b890')[None],k);o=mix(o,rgb('70f0c0')[None],k*sm(.55,.7,r)*.6);return mix(o,rgb('14503c')[None],sm(.88,1,v)*.9)
    tp=by(lambda c:sm(.35,.65,fbm(c.P*V(9,9,18))),skinned('4c2638','2a1424',k=.6,pores=18),'2f4c34')
    p.coat('tinysporebat',back=tp,wing=lambda c:shadeby(mix(tp(c),rgb('3c7850')[None],sm(.72,.95,c.uv[:,1])*.8),sm(.1,.0,abs(((c.uv[:,0]*6+c.uv[:,1])%1)-.5))*.8,.45),under=under,rim=by(lambda c:sm(.4,.65,fbm(c.P*20)),'4a7c4c','24402c'),stem=by(lambda c:sm(.4,.65,fbm(c.P*V(30,10,30))),'5c2c3c','2c1420'),head=by(lambda c:sm(.42,.6,fbm(c.P*22)),skinned('4c8c5c','1c4c38',k=.5,pores=30),'6c7434'),horn=bone('a8a060','2c4028'),eye=eye('f0b028',size=.5,iris_at=1.),bulb=lambda c:mix(rgb('f01898')[None],rgb('ff70d0')[None],sm(.2,.8,c.uv[:,1])),aura='7a0c50',lure='fff0b0',lamp='7c3004',ray=fade('d06810',.8,.2))
    W=lambda t,a:{'wing*':lambda s:(0,0,s*(a*S(t)+4))}
    D=lambda t,b:both(*(wave(t+i,f'b{n}',3,7*b,.8,0) for i,n in enumerate('abc')),*(wave(t+i*2,f'b{n}',3,6*b,.8,2) for i,n in enumerate('abc')),wave(t,'stem',3,4*b,.8,0),wave(t,'stem',3,4*b,.8,2))
    p.clip('Idle',2.4,lambda t:both(W(t,14),D(t,1),{'root':(0,0,0,0,-.035*S(t-.4),0),'body':(3*S(t+1),0,0),'head':(4*S(t),6*S(t),0)}))
    p.clip('Run',.85,lambda t:both(W(t,26),D(t,1.4),{'root':(10,0,0,0,-.045*S(t-.4),0),'body':(5*S(t+1),0,0),'stem0':(12,0,0),'head':(-6,0,0)}))
    return p

_ARM=[(.035,.455,.01),(.13,.39,.05),(.25,.365,.08),(.38,.38,.11),(.5,.44,.16),(.47,.54,.23)]
def _lasher(p,neck):
    """the lashers' body: a ring of root leaves, a split bell of a stem, two thorned arms"""
    p.bone('stem',(0,.1,0));p.bone('waist',(0,.3,0),'stem');p.chain('neck',neck,'waist');p.bone('leg0',(.0,.04,.12));p.bone('leg1*',(.1,.04,.03));p.bone('leg2*',(.07,.04,-.09));p.chain('arm*',_ARM,'waist')
    p.skin(.016,1)
    p.cap('stem','bell',(0,.07,-.0),(0,.2,-.0),.13,.095);p.cap('stem','bell',(0,.19,0),(0,.33,0),.095,.058);p.cap('waist','bell',(0,.32,0),(0,.47,-.01),.058,.042)
    for a in range(0,360,45):t=np.radians(a+22);p.cap('stem','bell',(np.sin(t)*.125,.04,np.cos(t)*.125),(np.sin(t)*.06,.3,np.cos(t)*.06),.036,.016)
    p.ell('stem','pit',(0,.14,.135),(.026,.105,.05),rot=(-12,0,0),cut=True)
    for i in range(6):p.ball('stem','seed',(.008*(-1)**i,.075+i*.027,.098-i*.007),.0155,n=6)
    # flat root leaves, and stiffer ones that rise and turn over
    for b,a,l in(('leg0',12,.5),('leg1*',62,.52),('leg2*',118,.5),('leg2*',165,.44)):
        t=np.radians(a);d=V(np.sin(t),0,np.cos(t));x=V(d[2],0,-d[0]);q=[(.07,.075,.075),(.2,.05,.095),(.34,.022,.06),(l,.012,.003)]
        p.sheet(b,'root',[[tuple(d*k+V(0,y*.25,0)-x*w),tuple(d*k+V(0,y+.028*(w>.02),0)),tuple(d*k+V(0,y*.25,0)+x*w)] for k,y,w in q],thick=.018,step=(4,5))
    for b,a in(('leg1*',38),('leg1*',90),('leg2*',142)):
        t=np.radians(a);d=V(np.sin(t),0,np.cos(t));x=V(d[2],0,-d[0]);q=[(.085,.05,.03),(.17,.115,.075),(.26,.165,.055),(.42,.165,.002)]
        p.sheet(b,'blade',[[tuple(d*k+V(0,y+.03,0)-x*w),tuple(d*k+V(0,y,0)),tuple(d*k+V(0,y+.03,0)+x*w)] for k,y,w in q],thick=.013,step=(2,5))
    p.run('neck+','stalk',neck,[.045,.04,.037,.036,.034][:len(neck)])
    p.tube('arm*+','arm',_ARM,[.031,.026,.023,.02,.014,.001],6,smooth=4)
    A=curve(np.array(_ARM,float),4)
    for i,k in enumerate((4,6,8,10,12,14,16)):
        o=A[k];t_=nrm(A[k+1]-A[k-1]);w=nrm(np.cross(t_,V(0,.3,1)))*(1 if i%2 else -1);w=nrm(w+V(0,0,(-1)**(i//2)*.5));p.tube(f'arm{min(4,k//4)}*','thorn',[tuple(o+w*.008),tuple(o+w*.045+t_*.012)],[.011,.0008],5,cap=False)
def _lift(f,a,b):g=by(f,a,b);return lambda c:clip(g(c)*(1+1.1*sm(.1,-.6,c.N[:,1])*sm(.7,.2,c.uv[:,1]))[:,None]+.07*sm(.6,.1,c.uv[:,1])[:,None],0,1)
def _sway(t,b=1.):return both(wave(t,'arm*',5,5*b,.7,2),wave(t+.8,'arm*',5,6*b,.7),{'arm0*':lambda s:(0,s*0+9*b*S(t+s),s*7*b*S(t+s*1.4)),'stem':(0,0,1.5*S(t)),'waist':(2*S(t+.5),0,2.5*S(t+.4))},wave(t+.7,'neck',3,2.5,.5,0),wave(t,'neck',3,3,.5,2))
def _creep(t):
    """root leaves lifting in turn, the stem lurching after them"""
    o={'root':(5+3*S(2*t),0,4*S(t),0,.012+.012*S(2*t),0),'leg0':(-10*max(0,S(2*t)),0,0)}
    for i,n in enumerate(('leg1*','leg2*')):o[n]=(lambda i:lambda s:(0,s*0+12*S(t+(0 if s>0 else PI)+i*1.4),s*13*max(0,K(t+(0 if s>0 else PI)+i*1.4))))(i)
    return both(o,_sway(t,1.7))
def _vein(a,b,rib,n=5):
    a,b,l=map(rgb,(a,b,rib))
    def f(c):
        u,v=c.uv.T;s=np.sin((abs(u-.5)*2*n+fbm(c.P*V(18,18,18))*1.2)*2*PI);o=mix(a[None],b[None],sm(-.3,.6,s)*.7+.3*sm(.4,.7,fbm(c.P*9)));o=mix(o,l[None],sm(.06,.015,abs(u-.5))*.8);return shadeby(o,sm(.12,.0,np.minimum(u,1-u))*.8,.5)
    return f

@pet
def comp_lashling():
    p=Pet('comp_lashling',1000,res=100);N=[(0,.45,-.01),(0,.55,-.075),(0,.655,-.085),(0,.71,-.02)];_lasher(p,N+[(0,.71,.05)])
    p.bone('bloom',(0,.71,.05),'neck3');p.bone('beak',(0,.71,.1),'bloom')
    C_=(0,.715,.06)
    def petal(a,l,w,z,m='petal',back=0.,sh=(.14,.78,1.12,1.02,.5)):  # (a: which way it lies, degrees from up)
        t=np.radians(a);d=V(np.sin(t),np.cos(t),0);x=V(d[1],-d[0],0);R=[]
        for i,k in enumerate(sh):f=i/(len(sh)-1);c=V(*C_)+d*l*f+V(0,0,z+.05*np.sin(f*PI)*.6-back*f*f);R.append([tuple(c+x*w*k*q+V(0,0,-.02*q*q*k)) for q in(-1,-.5,0,.5,1)])
        p.sheet('bloom',m,R,both=a not in(0,),thick=.012,step=(8,9),rim=lambda u:.86+.14*np.sqrt(max(0,1-(2*u-1)**2)))
    petal(0,.27,.125,-.012,back=.03);petal(80,.35,.185,.022,back=.05);petal(152,.2,.07,-.02,back=.03,sh=(.2,.8,1.1,.8,.1))
    # the throat: curled white lips, an orange beak with a red tip
    for a in(35,100,150):t=np.radians(a);d=V(np.sin(t),np.cos(t),.9);leaf(p,'beak','lip',(np.sin(t)*.02,.715+np.cos(t)*.02,.08),tuple(d),(np.sin(t),np.cos(t),-.4),.105,.032,both=True,step=(3,5),cup=.012,shape=(.5,1,1.1,.8,.15))
    p.tube('beak','beak',[(0,.735,.07),(0,.765,.14),(0,.765,.21),(0,.72,.27),(0,.675,.29)],[.04,.036,.027,.016,.001],8,flat=.8,smooth=3);p.tube('beak','beak',[(0,.695,.08),(0,.67,.14),(0,.655,.2)],[.026,.021,.002],7,smooth=3)
    for x in(.022,):p.tube('beak','beak',[(x,.72,.09),(.055,.73,.15),(.06,.75,.19)],[.016,.011,.001],5,both=True,smooth=2)
    def pt(c):
        q=c.P-V(*C_);x,y=abs(q[:,0]),q[:,1];r=np.hypot(x,y);an=np.arctan2(x,y);n=fbm(np.stack([an*3,r*4,r*0],-1)*2.2,2);o=mix(rgb('8c0c54')[None],rgb('d8488c')[None],sm(.04,.13,r+.05*(n-.5)));o=mix(o,rgb('f0a8b0')[None],sm(.13,.24,r+.08*(n-.5)));o=mix(o,rgb('f4dea4')[None],sm(.22,.32,r+.08*(n-.5)))
        g=np.stack([an*r*38+3,r*30,r*0+(c.P[:,0]>0)],-1);d=cells(g,'near');i=cells(g,'id');sp=sm(.46,.3,d)*sm(.34,.16,r+.05*(i-.5))*sm(.03,.07,r);o=mix(o,rgb('a80c3c')[None],sp*.95);o=o*(1-.2*sm(.1,.0,abs(np.sin(an*18)))*sm(.05,.2,r))[:,None];return o
    S_=by(lambda c:sm(.12,.38,c.P[:,1]+.06*(fbm(c.P*14)-.5)),_ribs('a43c78','6c1840','d078b0'),_ribs('8c5a1c','54300e','b88434'))
    p.coat('lashling',bell=S_,pit='4c0c1c',seed=by(lambda c:sm(.2,.8,c.L[:,1]),'8c1c20','d86048'),root=by(lambda c:sm(.75,1,c.uv[:,1])*.6,_vein('b02444','741230','d86c9c'),'5c1020'),blade=_lift(lambda c:sm(.35,1,c.uv[:,1]),_vein('8c4c50','5c2c30','b87c6c'),'5a5424'),stalk=_ribs('8c5a1c','54300e','b88434'),arm=by(lambda c:sm(.45,.9,c.uv[:,1]),_ribs('8c5a1c','54300e','b07c34'),'b0303c'),thorn=bone('f09880','9c3428'),petal=pt,lip=by(lambda c:sm(.25,.0,c.uv[:,1]),'f4f0e4','d88cb0'),beak=lambda c:mix(mix(rgb('c86414')[None],rgb('f0a030')[None],sm(.3,.7,fbm(c.P*30))),rgb('d02030')[None],sm(.55,.95,c.uv[:,1])))
    hd=lambda t,b=1:dict(bloom=(4*S(t+.8)*b,9*S(t),4*S(t+1)*b),beak=(5*S(3*t),0,0))
    p.clip('Idle',3.4,lambda t:both(_sway(t),hd(t)));p.clip('Run',.9,lambda t:both(_creep(t),hd(t,1.6)))
    return p
def _ribs(a,b,l,n=9):
    """a stalk's long fibres"""
    a,b,l=map(rgb,(a,b,l));return lambda c:(lambda s,m:mix(mix(a[None],b[None],sm(-.1,.9,s)*.8),l[None],sm(-.6,-.95,s)*.7*m))(np.sin(np.arctan2(c.P[:,0],c.P[:,2]+1e-6)*n+fbm(c.P*V(8,5,8))*3),.5+fbm(c.P*30)*.5)

@pet
def comp_squashling():
    p=Pet('comp_squashling',1000,res=100);N=[(0,.45,-.01),(0,.49,-.03),(0,.53,-.035),(0,.57,-.01)];_lasher(p,N+[(0,.6,.02)])
    p.bone('head',(0,.58,.0),'neck3');O=V(0,.765,.045);ax=V(.305,.215,.275)
    def pump(th,ph,k=1.):  # (th: round it from the front, ph: up from its middle; degrees)
        t,f=np.radians(th),np.radians(ph);r=1-.075*(1-abs(np.cos(t*4.5+PI/2))**.6)*np.cos(f)**.5;r=r*(1-.2*sm(62,90,abs(ph)));cf=np.sign(np.cos(f))*abs(np.cos(f))**.85
        return O[0]+np.sin(t)*cf*ax[0]*r*k,O[1]+np.sin(f)*ax[1]*r*k,O[2]+np.cos(t)*cf*ax[2]*r*k
    surf(p,'head','squash',lambda u,v:pump(u*360-180,90-v*180),36,13)
    # the carving: light through eyes, nose and a jagged grin, each laid just proud, its cut flesh round it
    def hole(top,bot,a0,a1,n,k=1.012,m='fire',grow=0.):
        T=lambda x:np.interp(x,np.linspace(0,1,len(top)),top);B=lambda x:np.interp(x,np.linspace(0,1,len(bot)),bot);d=a1-a0;return surf(p,'head',m,lambda u,v:(lambda a,y0,y1:pump(a,y0+(y1-y0)*v,k))(a0-grow+(d+2*grow)*u,T(u)+grow*1.2,B(u)-grow*1.2),n,4)
    up=[13,-7,2,-12,-4,-17,-9,-17,-4,-12,2,-7,13];dn=[8,-22,-16,-34,-26,-40,-31,-40,-26,-34,-16,-22,8]
    E_=[24,22,17,11],[24,13,8,11]
    for m,k,g in(('flesh',1.006,2.4),('fire',1.013,0)):
        hole(up,dn,-66,66,24,k,m,g);hole(E_[1][::-1] and [12,17,24,30],[12,9,12,30],15,46,6,k,m,g);hole([30,24,17,12],[30,12,9,12],-46,-15,6,k,m,g);hole([-1,9,-1],[-1,-3,-1],-7,7,4,k,m,g*.8)
    p.ball('head','lamp',tuple(O+V(0,-.03,.29)),(.2,.11,.06),n=10)
    p.tube('head','top',[(0,.955,.02),(.0,1.0,.02),(-.02,1.06,.0),(-.045,1.1,-.02)],[.058,.036,.033,.042],8,smooth=3)
    for a in range(0,360,60):t=np.radians(a+20);leaf(p,'head','collar',(np.sin(t)*.05,.575,.02+np.cos(t)*.05),(np.sin(t),.12,np.cos(t)),(0,1,0),.3 if a%120 else .24,.085,droop=.12,step=(4,6),cup=.015,shape=(.3,.95,.75,1.,.02))
    p.kind(fire='glow',lamp='halo')
    def sq(c):
        q=(c.P-O)/ax;t=np.degrees(np.arctan2(q[:,0],q[:,2]));g=abs(np.cos(np.radians(t)*4.5+PI/2));o=mix(rgb('b04814')[None],rgb('cc681c')[None],sm(.35,.7,fbm(c.P*V(14,7,14))));bk=sm(60,130,abs(t));d=cells(c.P*V(17,17,17));o=mix(o,rgb('8c3410')[None],bk*sm(.13,.03,d)*.5);o=mix(o,rgb('ec9a40')[None],bk*sm(.3,.5,d)*.3);o=mix(o,rgb('6c220a')[None],sm(.35,.0,g)*.75);return mix(o,rgb('7c7a24')[None],sm(.82,1,q[:,1])*.7+sm(-.85,-1,q[:,1])*.6)
    fire_=lambda c:(lambda y:mix(rgb('ffb814')[None],rgb('e05204')[None],clip(sm(.1,.9,y)*.65+.6*(fbm(c.P*22)-.4),0,1)))(1-c.uv[:,1])
    G=_ribs('4c5028','20260e','7c7c44')
    p.coat('squashling',bell=by(lambda c:sm(.09,.03,cells(c.P*26,'near')-.12)*.5,G,'8c9050'),pit='340c08',seed=by(lambda c:sm(.2,.8,c.L[:,1]),'6c1c10','b04a28'),root=by(lambda c:sm(.7,1,c.uv[:,1])*.6,_vein('4a5226','262c12','80823c'),'5c3414'),blade=_lift(lambda c:sm(.6,1,c.uv[:,1])*.8,_vein('525c28','2a3012','8c8c40'),'8c4c18'),stalk=G,arm=_ribs('3c4022','181c0c','6c6c3c'),thorn=bone('d08c54','5c3018'),squash=sq,flesh=by(lambda c:sm(.4,.65,fbm(c.P*40)),'5c1e08','8c3410'),fire=fire_,lamp='5c2404',top=_ribs('4c4a20','20200c','80783c',6),collar=by(lambda c:sm(.55,.95,c.uv[:,1]+.3*(fbm(c.P*20)-.5)),_vein('56602a','2c3412','9c9a4c'),'b8601c'))
    hd=lambda t,b=1:dict(head=(3*S(t+.8)*b,10*S(t),5*S(t+1)*b))
    p.clip('Idle',3.2,lambda t:both(_sway(t),hd(t)));p.clip('Run',.9,lambda t:both(_creep(t),hd(t,1.5)))
    return p

@pet
def comp_wasteling():
    p=Pet('comp_wasteling',600)
    p.bone('b0',(0,.04,0));p.bone('b1',(0,.2,-.02),'b0');p.bone('b2',(0,.38,-.05),'b1')
    def dome(u,w):
        a=u*2*PI;r=np.minimum(w/.86,1);sk=sm(.8,1,w);wob=1+.035*np.sin(3*a+1)*r+(.05*np.sin(7*a)+.035*np.sin(11*a+2))*sk;R=(np.sin(r*PI/2)**.85*.86+.16*sk)*wob
        x=np.sin(a)*R*.5;z=np.cos(a)*R*(.56+.12*(np.cos(a)>0)*np.cos(a)**2);y=.46*np.cos(r*PI/2)**.72*(1+.04*np.sin(3*a+1)*r)-.06*r*np.cos(a)*(r<1)*np.cos(r*PI/2)+.028*(1-sk)*(w>.8)+.012
        return x,np.maximum(y,.004),z-.04-.05*(1-r)
    surf(p,'b+','slime',dome,56,26,rev=True)
    surf(p,'b0','under',lambda u,w:(np.sin(u*2*PI)*.46*(1-w),0*u+.003,np.cos(u*2*PI)*.5*(1-w)-.04),24,2,flip=True)
    B=[(.2,.1,.47,.085),(.31,.17,.33,.07),(-.05,.13,.56,.05),(-.27,.13,.38,.062),(-.36,.08,.3,.026),(.44,.13,.02,.09),(.4,.22,-.17,.06),(-.45,.12,-.06,.075),(-.33,.24,-.27,.05),(.12,.1,-.6,.085),(-.08,.2,-.53,.06),(.02,.42,-.32,.036),(-.24,.4,.02,.03),(.26,.36,.12,.034)]
    for i,(x,y,z,r_) in enumerate(B):p.bone(f'u{i}',(x,y,z),'b1' if y>.3 else 'b0');p.ball(f'u{i}','bubble',(x,y,z),r_,n=12 if r_>.05 else 8);p.ball(f'u{i}','glint',(x+r_*.38,y+r_*.55,z+r_*(.66 if z>-.1 else -.66)),r_*.13,n=6)
    for x,y,z,r_ in((.21,.105,.49,.04),(.45,.14,.04,.035),(-.45,.125,-.05,.032),(.12,.11,-.62,.036)):p.ball('b0','core',(x,y,z),r_,n=8)
    p.kind(bubble='clear',glint='glow')
    def slime(c):
        u,v=c.uv.T;q=c.P;n=fbm(q*V(5,12,5));o=mix(rgb('0c4c2c')[None],rgb('1c7c3c')[None],sm(.3,.7,fbm(q*V(4,6,4)+2)));sh=np.exp(-((q[:,1]-.3-.05*np.sin(u*4*PI+1))/.045)**2);o=mix(o,rgb('58b070')[None],sh*.6*sm(.35,.6,fbm(q*3+5)+.12));o=mix(o,rgb('0a3824')[None],sm(.4,.48,q[:,1])*.6)
        low=sm(.22,.1,q[:,1]+.05*(n-.5));s=np.sin((q[:,1]*46+np.sin(u*6*PI)*1.2+fbm(q*V(3,6,3))*5)*1.6);st=mix(rgb('0c5a28')[None],rgb('4cc830')[None],sm(-.4,.6,s));st=mix(st,rgb('b4f85c')[None],sm(.72,.98,s)*.8);o=mix(o,st,low);return mix(o,rgb('5cc83c')[None],sm(.95,1,v)*.6)
    def bub(c):
        a=1-abs(c.L[:,2]*0+(c.L*nrm(V(0,.3,1))).sum(1));o=mix(rgb('108c1c')[None],rgb('5cf020')[None],sm(-.4,.8,c.L[:,1]));o=mix(o,rgb('c8ff70')[None],sm(.55,.9,c.L[:,1])*.6);return mix(o,rgb('066018')[None],sm(.25,.05,abs(c.L[:,1]+.35))*.6)
    p.coat('toxicwasteling',slime=slime,under='0c4020',bubble=bub,glint='f4ffe0',core=lambda c:mix(rgb('0c5c24')[None],rgb('6cd838')[None],sm(-.5,.9,c.L[:,1])))
    def bob(t,k):return {f'u{i}':(0,0,0,.012*S(t+i*2.1),k*(.022*S(t*(1+i%2)+i*1.7)+.012),.01*K(t+i*1.3)) for i in range(len(B))}
    p.clip('Idle',3.,lambda t:both(bob(t,1),{'b1':(2*S(t),0,3*S(t+1),0,.018*S(2*t),0),'b2':(3*S(t+.6),0,5*S(t+.6),0,.022*S(2*t-.6),0),'b0':(0,1.5*S(t),0)}))
    p.clip('Run',1.,lambda t:both(bob(t,1.3),{'root':(0,3*S(t),0,0,0,.05*S(2*t)),'b1':(6+7*S(2*t),0,4*S(t),0,.03*S(2*t+1),.03*S(2*t)),'b2':(7+10*S(2*t-.7),0,6*S(t-.4),0,.035*S(2*t+.4),.04*S(2*t-.5))}))
    return p

@pet
def comp_willy():
    p=Pet('comp_willy',2500,res=100)
    p.bone('body',(0,.6,0));p.bone('eyeb',(0,.715,.212),'body');p.bone('jaw',(0,.37,.12),'body')
    p.skin(.026,1)
    p.ell('body','skin',(0,.57,-.03),(.385,.2,.36));p.ell('body','skin',(0,.7,-.02),(.27,.2,.26));p.ell('body','skin',(0,.83,-.01),(.17,.12,.17));p.ell('body','skin',(0,.71,.14),(.215,.205,.17));p.ell('body','skin',(0,.4,.02),(.25,.18,.24));p.ell('body','skin',(0,.38,.15),(.165,.13,.15))
    p.cap('body','skin',(.07,.535,.3),(.2,.6,.27),.034,.04,both=True);p.cap('body','skin',(.03,.905,.2),(.16,.86,.18),.03,.04,both=True)
    p.ell('body','mouth',(0,.405,.29),(.092,.052,.09),cut=True);p.ell('body','pucker',(0,.66,-.41),(.04,.05,.07),cut=True)
    for i in range(12):t=np.radians(i*30);p.cap('body','skin',(np.cos(t)*.058,.66+np.sin(t)*.07,-.35),(np.cos(t)*.115,.66+np.sin(t)*.135,-.315),.013,.02)
    # the one great eye, in its socket
    p.ball('eyeb','eye',(0,.715,.212),(.172,.172,.172),look=(0,.03,1),n=20)
    p.sheet('body','lid',[[(np.sin(a)*.138,.715+np.cos(a)*.138,.325) for a in np.linspace(-PI/2-.35,PI/2+.35,7)],[(np.sin(a)*.18,.72+np.cos(a)*.182,.335-.02*abs(np.sin(a))) for a in np.linspace(-PI/2-.35,PI/2+.35,7)],[(np.sin(a)*.205,.72+np.cos(a)*.2,.235-.05*abs(np.sin(a))) for a in np.linspace(-PI/2-.35,PI/2+.35,7)]],thick=.022,step=(14,4),bulge=.006)
    p.sheet('body','lid',[[(np.sin(a)*.138,.715+np.cos(a)*.138,.325) for a in np.linspace(PI-1.25,PI+1.25,7)],[(np.sin(a)*.18,.712+np.cos(a)*.178,.33-.02*abs(np.sin(a))) for a in np.linspace(PI-1.25,PI+1.25,7)],[(np.sin(a)*.225,.705+np.cos(a)*.2,.26-.06*abs(np.sin(a))) for a in np.linspace(PI-1.25,PI+1.25,7)]],thick=.026,step=(12,4),bulge=.012)
    # lips, a tongue and one great tooth
    p.tube('body','lip',[(-.13,.385,.265),(-.085,.445,.32),(-.03,.475,.345),(0,.462,.35),(.03,.475,.345),(.085,.445,.32),(.13,.385,.265)],[.01,.028,.034,.028,.034,.028,.01],8,smooth=3);p.tube('jaw','lip',[(-.13,.385,.265),(-.075,.345,.315),(0,.33,.335),(.075,.345,.315),(.13,.385,.265)],[.01,.026,.032,.026,.01],8,smooth=3)
    p.brick('jaw','tooth',(.012,.392,.312),(.042,.043,.026),rot=(-8,0,3),soft=.018) if 0 else p.box('jaw','tooth',(.014,.395,.31),(.04,.046,.025),rot=(-6,0,3),bevel=.4)
    p.ball('jaw','tongue',(-.052,.378,.285),(.045,.022,.05),n=10);p.ball('jaw','tongue',(.075,.375,.27),(.035,.02,.045),n=8)
    # a horny cap, its rim split; knobs round the shoulders
    p.lathe('body','cap',[(.185,-.045),(.15,.0),(.09,.035),(.035,.06),(0,.068)],c=(0,.945,-.01),n=9,squash=(1,1),crease=25)
    for a,y in((68,.6),(98,.68),(122,.56),(48,.74)):
        t=np.radians(a);d=nrm(V(np.sin(t),.25,np.cos(t)));o=p.onto((0,y,-.02),tuple(d));p.tube('body','knob',[tuple(o-d*.015),tuple(o+d*.02+V(0,.006,0)),tuple(o+d*.045+V(0,.022,0))],[.03,.018,.001],6,both=True,smooth=2)
    # tapering ringed feelers all round beneath
    F=[(22,.2,.34,.2),(48,.25,.4,.24),(74,.29,.42,.2),(100,.3,.42,.24),(126,.28,.42,.21),(152,.22,.42,.28),(172,.1,.36,.3),(62,.14,.3,.17),(120,.14,.3,.2)]
    for i,(a,r_,y,l) in enumerate(F):
        t=np.radians(a);d=V(np.sin(t),0,np.cos(t));o=d*r_+V(0,y,-.02);c=(-1)**i*.25;x=V(d[2],0,-d[0]);q=[tuple(o),tuple(o+d*.045+V(0,-l*.33,0)),tuple(o+d*.05+x*c*l*.2+V(0,-l*.68,0)),tuple(o+d*.02+x*c*l*.5+V(0,-l,0))];p.chain(f'f{"abcdefghi"[i]}*',q,'body');p.tube(f'f{"abcdefghi"[i]}*+','feeler',q,[.058,.046,.03,.001],6,both=False,smooth=2)
    def sk(c):
        x,y,z=c.P.T;n=fbm(c.P*V(6,6,6),3);o=mix(rgb('54464e')[None],rgb('7c6c78')[None],sm(.3,.7,n));o=mix(o,rgb('3c2e30')[None],sm(.55,.36,y+.08*(n-.5)));fo=np.sin((y*20+np.sin(x*22)*1.1+fbm(c.P*8)*5)*1.7);o=mix(o,o*.62,sm(.55,.98,fo)*sm(.62,.46,y)*.8);bk=sm(.02,-.2,z);rd=np.sin((np.hypot(x,y-.66)*17+fbm(c.P*5)*2)*2.4);o=mix(o,mix(rgb('381c1e')[None],rgb('5c3234')[None],sm(-.6,.6,rd)),bk*sm(.36,.5,y)*.9)
        d=cells(c.P*V(11,11,11)+3,'near');o=mix(o,o*.55,sm(.24,.14,d)*sm(.5,.62,y)*(1-bk)*.7);w=abs(fbm(c.P*V(14,30,14)+9,2)-.5);return shadeby(o,sm(.02,.0,w)*.3,.4)
    def ey(c):
        L=c.L;x,y,z=L.T;a=np.arccos(clip(z,-1,1));an=np.arctan2(y,x);o=mix(rgb('e8d4b0')[None],rgb('b87c68')[None],sm(.75,1.15,a));vn=abs(fbm(np.stack([an*4,a*3,a*0],-1),2)-.5);o=mix(o,rgb('b03030')[None],sm(.035,.0,vn)*sm(.65,.95,a)*.7);i=mix(rgb('e84038')[None],rgb('980c14')[None],sm(.15,.6,a));i=i*(.75+.45*_h2(np.floor((an+PI)*9),np.floor(a*7)))[:,None];o=mix(o,i,sm(.64,.61,a));o=mix(o,rgb('3c0408')[None],sm(.05,.0,abs(a-.62))*.9);p_=np.hypot(x/.085,y/.36);o=mix(o,rgb('240206')[None],sm(1.1,.95,p_));o=mix(o,rgb('c02c28')[None],sm(.25,.0,abs(p_-1.35))*.6);g=np.hypot(x-.26,y-.24);return mix(o,V(1,1,1)[None],sm(.1,.075,g)+sm(.04,.03,np.hypot(x+.2,y+.24))*.6)
    p.coat('willy',skin=sk,mouth='2c0a10',pucker='1c0c0e',eye=ey,lid=by(lambda c:sm(.3,.7,fbm(c.P*V(18,18,18))),'786674','4c3c48'),lip=by(lambda c:sm(.35,.7,fbm(c.P*V(40,14,14))),'8c3048','541828'),tooth=lambda c:mix(mix(rgb('d8d4c4')[None],rgb('908c80')[None],sm(.4,.7,fbm(c.P*V(60,10,60)))),rgb('6c6450')[None],sm(.37,.355,c.P[:,1])*.8),tongue=skinned('d86c64','a84440'),cap=wood('54301c','2c180e',way=1),knob=bone('7c6068','5c4c58'),feeler=lambda c:(lambda v:mix(mix(rgb('5c4a54')[None],rgb('8c4a40')[None],sm(.3,.95,v)),rgb('2c1c20')[None],sm(.35,.95,np.sin(v*46+c.P[:,0]*8))*.7*sm(1,.75,v)))(c.uv[:,1]))
    def fl(t,b):return both(*(both(wave(t+i*1.9,f'f{n}*',3,7*b,.8,0),wave(t+i*1.3+1,f'f{n}*',3,5*b,.8,2)) for i,n in enumerate('abcdefghi')))
    p.clip('Idle',3.4,lambda t:both(fl(t,1),{'root':(0,0,0,0,.025*S(t),0),'body':(2*S(t+1),3*S(t),2.5*S(t)),'eyeb':(5*S(2*t+1),14*S(t)+5*S(3*t),0),'jaw':(3+3*S(2*t),0,0)}))
    p.clip('Run',1.1,lambda t:both(fl(t,1.6),{'root':(10,0,0,0,.035*S(t),0),'body':(3*S(t+1),0,4*S(t)),'eyeb':(-6,6*S(t),0),'jaw':(4+4*S(2*t),0,0)},{f'f{n}0*':(16,0,0) for n in 'abcdefghi'}))
    return p

@pet
def comp_zergling():
    p=Pet('comp_zergling',2700,res=110)
    p.bone('hips',(0,.34,-.2));p.bone('chest',(0,.36,.08),'hips');p.bone('neck',(0,.37,.2),'chest');p.bone('head',(0,.38,.28),'neck');p.bone('jaw',(0,.3,.27),'head')
    p.bone('fore*',(.13,.3,.14),'chest');p.bone('foreL*',(.23,.2,.13),'fore*');p.bone('hind*',(.12,.32,-.18),'hips');p.bone('hindL*',(.22,.22,-.12),'hind*');p.bone('claw*',(.1,.42,.04),'chest');p.bone('clawL*',(.18,.72,-.01),'claw*');p.bone('tusk*',(.11,.33,.22),'chest');T=[(0,.3,-.36),(0,.22,-.48),(0,.13,-.6),(0,.07,-.72)];p.chain('tail',T,'hips')
    p.skin(.022,1)
    p.ell('hips','skin',(0,.33,-.18),(.135,.145,.21));p.ell('chest','skin',(0,.35,.05),(.145,.145,.19));p.ell('chest','skin',(0,.43,-.02),(.085,.08,.2));p.ell('chest','skin',(.085,.37,.1),(.075,.095,.1),both=True);p.cap('neck','skin',(0,.36,.14),(0,.37,.28),.12,.095);p.run('tail+','skin',T,[.115,.075,.042,.006])
    p.cap('fore*','skin',(.12,.31,.13),(.235,.225,.1),.078,.058);p.cap('foreL*','skin',(.235,.215,.1),(.245,.085,.2),.05,.044);p.ell('foreL*','skin',(.245,.07,.22),(.055,.045,.06))
    p.ell('hind*','skin',(.12,.3,-.2),(.085,.115,.1));p.cap('hind*','skin',(.15,.28,-.16),(.23,.21,-.1),.08,.058);p.cap('hindL*','skin',(.23,.2,-.1),(.235,.08,-.22),.048,.042);p.ell('hindL*','skin',(.235,.065,-.2),(.052,.042,.062))
    p.ell('claw*','skin',(.105,.42,.05),(.055,.05,.06));p.cap('claw*','skin',(.11,.43,.04),(.165,.6,-.02),.043,.03);p.cap('claw*','skin',(.165,.6,-.02),(.185,.72,-.015),.034,.047);p.cap('clawL*','skin',(.185,.73,-.01),(.21,.86,.02),.046,.034);p.ell('clawL*','skin',(.212,.865,.035),(.036,.045,.05))
    p.cap('tusk*','skin',(.1,.32,.2),(.16,.27,.29),.05,.036)
    p.skin(.013,.8)
    p.cap('head','face',(0,.385,.24),(0,.415,.42),.105,.085,flat=(0,1,0,.92));p.cap('head','face',(0,.415,.42),(0,.42,.58),.08,.055,flat=(0,1,0,.8));p.ell('head','face',(.075,.37,.3),(.045,.055,.08),both=True);p.cap('head','ridge',(.03,.46,.36),(.02,.452,.56),.018,.013,both=True);p.cap('head','ridge',(.055,.455,.28),(.075,.43,.4),.022,.016,both=True);p.ell('head','face',(0,.44,.6),(.032,.022,.024))
    p.cap('jaw','jawm',(0,.27,.26),(0,.175,.46),.085,.06,flat=(0,.9,.43,.55));p.ell('jaw','jawm',(0,.155,.505),(.05,.026,.035));p.ell('jaw','jawm',(.065,.28,.27),(.035,.055,.055),both=True)
    p.ball('head','gullet',(0,.31,.27),(.075,.085,.06),n=12);p.ball('jaw','tongue',(0,.232,.4),(.034,.014,.1),rot=(25,0,0),n=10)
    p.ball('head','eye',(.055,.43,.41),(.017,.013,.011),look=(.85,.35,.4),both=True,sit=.4,n=10)
    N_=10
    for i in range(N_):  # teeth all along both jaws
        f=i/(N_-1);x=.018+.062*np.sin(min(1,f*1.35)*PI/2);z=.605-.26*f**1.35;l=(.095,.07,.105,.075,.09,.07,.085,.06,.06,.045)[i];p.tube('head','tooth',[(x*.95,.402-.01*f,z),(x*1.12,.395-l*.55,z+.008),(x*.97,.395-l,z-.004)],[.0125,.0095,.0008],5,both=True,smooth=1,cap=False)
        if i<8:x=.014+.055*np.sin(min(1,f*1.35)*PI/2);z2=.525-.2*f**1.3;y=.17+.47*(.525-z2);l=(.075,.055,.08,.055,.065,.05,.05,.04)[i];p.tube('jaw','tooth',[(x,y,z2),(x*1.12,y+l*.5,z2+.012),(x,y+l,z2+.01)],[.011,.0085,.0008],5,both=True,smooth=1,cap=False)
    # scythes: the great pair overhead, the lesser pair by its jaws; hoofed claws
    def blade(b,q,w):p.tube(b,'bone',q,w,7,both=False,flat=.42,up=(1,0,0),smooth=3)
    blade('clawL*',[(.212,.845,-.02),(.218,.925,.05),(.212,.945,.17),(.2,.9,.32),(.19,.835,.44)],[.042,.062,.052,.034,.001]);blade('tusk*',[(.155,.28,.26),(.17,.235,.36),(.15,.225,.48),(.11,.27,.6)],[.045,.052,.036,.001])
    for b,o in(('foreL*',(.245,.05,.24)),('hindL*',(.235,.045,-.17))):
        for dx,l,y in((-.036,.17,.05),(.036,.17,.05)):p.tube(b,'bone',[(o[0]+dx*.8,y+.02,o[2]-.03),(o[0]+dx*1.25,y+.015,o[2]+l*.35),(o[0]+dx*1.1,y-.022,o[2]+l*.75),(o[0]+dx*.4,.006,o[2]+l*1.15)],[.036,.043,.03,.001],7,both=False,flat=.75,up=(0,1,0),smooth=2)
        p.tube(b,'bone',[(o[0]+.02,.075,o[2]-.06),(o[0]+.025,.035,o[2]-.13)],[.026,.001],5)
    for i in range(9):  # horny scutes along the back and tail
        z=.16-i*.085;w=(0,.045)[i%2]
        for x in((0,) if i%2==0 else(.05,)):
            o=p.onto((x,.3 if z>-.4 else .22 if z>-.5 else .175,z),(x*1.2,1,0));b='chest' if z>-.05 else 'hips' if z>-.38 else 'tail0' if z>-.5 else 'tail1';p.tube(b,'scute',[tuple(o+V(0,-.012,.03)),tuple(o+V(0,.018,-.008)),tuple(o+V(0,.026,-.055))],[.026,.022,.001],5,both=x>0,flat=.6,up=(0,1,0),smooth=2)
    fl_=skinned('6c1a22','380a12',k=.8,pores=17)
    def flesh(c):
        x,y,z=c.P.T;o=fl_(c);s=np.sin((fbm(c.P*V(15,15,8),2)*9+y*22+z*8)*1.5);o=mix(o,rgb('9c4c50')[None],sm(.4,.95,s)*.4);o=mix(o,rgb('2e060c')[None],sm(-.55,-.98,s)*.6);tp=sm(.25,.75,c.N[:,1])*sm(.34,.42,y+.45*np.maximum(0,-z-.2))*sm(.17,.12,abs(x));d=cells(c.P*V(26,18,16)+1,'near');o=mix(o,rgb('dcb88c')[None],tp*sm(.33,.18,d)*.85);return mix(o,rgb('5c0c18')[None],sm(-.3,-.8,c.N[:,1])*.6)
    bn=lambda c:(lambda v,n:mix(mix(rgb('6c4a24')[None],rgb('c8a868')[None],sm(.02,.5,v+.2*(n-.5))),rgb('f0e4bc')[None],sm(.55,1,v)))(c.uv[:,1],fbm(c.P*V(40,14,14)))
    fc=lambda c:mix(mix(flesh(c),rgb('d8a878')[None],sm(.5,.62,fbm(c.P*V(20,20,9)+6))*sm(.42,.45,c.P[:,1])*.5),rgb('2c0408')[None],sm(-.3,-.75,c.N[:,1])*sm(.28,.36,c.P[:,2]))
    p.coat('zergling',skin=flesh,face=fc,ridge=by(lambda c:sm(.4,.65,fbm(c.P*30)),'a83c40','d8a478'),jawm=by(lambda c:sm(.25,.7,c.N[:,1]),flesh,'2c0408'),gullet='1c0206',tongue=skinned('a83440','601420'),eye=eye('f0a020',slit=.4,size=.5,iris_at=1.),tooth=bone('f4e8c4','a07c48'),bone=bn,scute=bone('ecd4a4','8c4c34'))
    SC=lambda t,b:{'claw*':lambda s:(5*b*S(t+s*.7),s*3*S(t),-s*4*b*S(t+s*.5)),'clawL*':lambda s:(9*b*S(t+s*.7-.7),0,0),'tusk*':lambda s:(4*b*S(2*t+s),s*7*b*S(2*t),0)}
    p.clip('Idle',2.2,lambda t:both(SC(t,1),{'chest':(1.5*S(t),0,0),'hips':(0,0,0,0,-.008-.008*S(t),0),'neck':(3*S(t),5*S(t),0),'head':(-4*S(2*t),4*S(t+.5),4*S(t)),'jaw':(-7+8*S(2*t),0,0)},wave(t,'tail',3,8,.7)))
    p.clip('Run',.5,lambda t:both(trot(t,amp=34),{'foreL*':lambda s:(18*max(0,K(t+(0 if s>0 else PI))),0,0),'hindL*':lambda s:(18*max(0,K(t+(PI if s>0 else 0))),0,0),'root':(4*S(2*t),0,0,0,.03+.022*S(2*t),0),'chest':(0,4*S(t),0),'neck':(-5*S(2*t),0,0),'jaw':(-3+5*S(2*t),0,0)},SC(t,1.6),wave(t,'tail',3,11,.7)))
    return p

def _elemental(name,hot=False):
    p=Pet(name,2000,res=100)
    p.bone('body',(0,.55,0));p.bone('chest',(0,.68,0),'body');p.bone('head',(0,.8,.14),'chest');p.bone('arm*',(.29,.77,-.0),'chest');p.bone('armL*',(.35,.58,.04),'arm*');p.bone('hand*',(.375,.42,.12),'armL*');T=[(0,.44,-.01),(0,.33,-.015),(0,.21,-.01),(0,.1,0),(0,.01,.01)];p.chain('tail',T,'body')
    p.skin(.03,1)
    p.ell('chest','glow',(0,.8,-.05),(.27,.15,.17));p.ell('chest','glow',(0,.89,-.04),(.12,.1,.13));p.ell('chest','glow',(.24,.8,-.03),(.13,.125,.13),both=True);p.ell('chest','glow',(0,.67,.0),(.2,.17,.15));p.ell('body','glow',(0,.5,0),(.14,.14,.105));p.run('tail+','glow',T,[.105,.085,.062,.036,.004])
    p.cap('arm*','glow',(.29,.77,-.01),(.35,.6,.03),.095,.07);p.cap('armL*','glow',(.35,.59,.03),(.375,.44,.11),.066,.052)
    p.skin(.014,.7)
    p.ell('head','face',(0,.81,.14),(.115,.09,.12));p.ell('head','face',(0,.785,.23),(.08,.055,.075));p.cap('head','face',(.02,.845,.265),(.1,.87,.2),.022,.03,both=True);p.ell('head','face',(0,.75,.24),(.06,.03,.06));p.ell('head','face',(0,.8,.295),(.024,.02,.024))
    p.cap('head','face',(0,.73,.2),(0,.65,.2),.05,.012);p.cap('head','face',(.05,.735,.19),(.06,.66,.17),.035,.01,both=True)
    p.ball('head','eye',(.045,.81,.24),(.034,.017,.012),look=(.45,.05,.9),both=True,sit=.4,n=12);p.ball('head','aura',(.045,.812,.3),.055,both=True,n=8)
    p.skin(.012,.6);p.ell('hand*','hand',(.38,.375,.14),(.05,.055,.05))
    for x,z,l in((-.032,.03,.12),(.0,.045,.14),(.034,.032,.125)):p.tube('hand*','hand',[(.38+x,.365,.13+z),(.38+x*1.7,.305,.18+z),(.38+x*2.,.25-l*.3,.2+z*1.1),(.38+x*1.8,.2-l*.4,.165+z)],[.026,.027,.02,.001],6,both=False,smooth=2)
    p.tube('hand*','hand',[(.345,.38,.15),(.3,.335,.2),(.285,.27,.21)],[.024,.022,.001],6,smooth=2)
    # carved bracers with raised corners and set stones
    def cuff(k,m,g):
        A,B=V(.352,.6,.03),V(.378,.415,.125);d=nrm(B-A);x=nrm(np.cross(V(0,0,1),d));y=np.cross(d,x)
        def f(u,w):
            a=u*2*PI;h=1-w;r=(.088+.03*h**1.5)*k;pt_=np.maximum(0,np.cos(a*2))**3*.055*h**3;L_=(w*.205-pt_-g);return tuple(A[i]+x[i]*np.cos(a)*r+y[i]*np.sin(a)*r+d[i]*L_ for i in range(3))
        return f
    surf(p,'armL*','brace',cuff(1.,0,0),24,8,both=True,flip=True);surf(p,'armL*','brin',cuff(.9,0,-.004),16,3,both=True)
    f_=cuff(1.03,0,0)
    for u,w,s_ in((0.,.33,.034),(0.,.72,.022),(.25,.45,.03),(.13,.68,.02),(.38,.68,.02),(.75,.45,.028)):
        c_=V(*[float(q) for q in f_(np.array(u),np.array(w))]);A,B=V(.352,.6,.03),V(.378,.415,.125);ax=A+(B-A)*clip((c_-A)@(B-A)/((B-A)@(B-A)),0,1);n_=nrm(c_-ax);p.ball('armL*','setting',tuple(c_-n_*.004),(s_*1.25,s_*1.35,.01),look=tuple(n_),n=8);p.ball('armL*','gem',tuple(c_+n_*.004),(s_*.85,s_,s_*.75),look=tuple(n_),n=6)
    # vapour round its foot
    for i,(x,y,z,r_) in enumerate(((.0,.1,.02,.2),(.2,.09,.08,.17),(-.21,.1,.04,.18),(.1,.13,-.16,.18),(-.12,.12,-.15,.17),(-.06,.08,.2,.15),(.33,.07,-.05,.12),(-.34,.07,-.06,.12),(.06,.24,.02,.13))):p.bone(f'm{i}',(x,y,z));p.ball(f'm{i}','mist' if i%2 else 'mist2',(x,y,z),(r_*1.45,r_*1.05,r_*1.45),n=8)
    p.kind(glow='glow',face='glow',hand='glow',eye='glow',aura='halo',mist='halo',mist2='halo',gem='glow')
    def body(c):
        x,y,z=c.P.T;n=fbm(c.P*V(26,5,26),3);o=mix(rgb('1c1cb8')[None],rgb('2c6cf0')[None],sm(.32,.62,n+.1*np.maximum(0,c.N[:,2])));o=mix(o,rgb('48b4f8')[None],sm(.52,.78,n+.12*c.N[:,2]*(y<.8))*.8);o=mix(o,rgb('9c4cf0')[None],sm(.74,.86,y+.1*(n-.5)));o=mix(o,rgb('f8b8f4')[None],sm(.85,.96,y+.22*(n-.5)));o=mix(o,rgb('5a3cd0')[None],sm(.3,.12,y)*.8);w=np.sin((x*30+np.sin(y*14)*2+n*8));o=o*(1-.28*sm(.2,.95,w))[:,None];return o*(.72+.3*c.N[:,1]*.5+.2*clip(c.N[:,2],0,1)+.0)[:,None]
    def fc(c):o=mix(body(c),rgb('38a0f4')[None],.55*sm(.88,.8,c.P[:,1]));o=mix(o,rgb('101070')[None],spot(c,(.05,.812,.29),(.055,.034,.06))*.6);return mix(o,rgb('0c1060')[None],line(c,[(0,.768,.32),(.05,.765,.28),(.085,.775,.22)],.006)*.8)
    def br(c):
        u,v=c.uv.T;n=fbm(c.P*V(22,22,22),3);o=mix(rgb('2c3830')[None],rgb('56685a')[None],sm(.3,.7,n));s=np.sin(u*24*PI*.5+np.sin(v*9)*3.);o=mix(o,rgb('141c18')[None],sm(.75,.98,abs(s))*.7);o=mix(o,rgb('a8b0b0')[None],sm(.14,.07,v)+sm(.9,.95,v));return shadeby(o,sm(.03,.0,abs(v-.16))+sm(.03,.0,abs(v-.87)),.6)
    p.coat('kirintorfamiliar',glow=body,face=fc,hand=lambda c:mix(rgb('48a8f8')[None],rgb('2424b4')[None],clip(sm(.34,.2,c.P[:,1])+.5*(fbm(c.P*V(30,10,30))-.4),0,1)),eye='f8fcff',aura='4c8cd8',brace=br,brin='10141c',setting=metal('98a0a0'),gem=lambda c:mix(rgb('b01cb8')[None],rgb('ff9cf8')[None],sm(-.2,.9,c.L[:,1]+c.L[:,0]*.4)),mist='2a2650',mist2='3c2c54')
    if hot:
        p.coats.clear();a_,y_,r_=rgb('d05c04'),rgb('f0a818'),rgb('a82402')
        def body(c):
            x,y,z=c.P.T;n=fbm(c.P*V(17,5,17),3);o=mix(a_[None],y_[None],sm(.3,.66,n+.16*c.N[:,1]+.12*c.N[:,2]));o=mix(o,r_[None],sm(.62,.46,n+.1*c.N[:,2])*.55*sm(.9,.6,y));o=mix(o,rgb('ffd860')[None],sm(.86,.98,y+.2*(n-.5))*.5);o=mix(o,rgb('c82c04')[None],sm(.42,.24,y));return mix(o,rgb('241008')[None],sm(.27,.12,y+.05*n))
        def fc(c):o=body(c);o=mix(o,rgb('c8480c')[None],spot(c,(.05,.812,.29),(.055,.03,.06))*.75);return mix(o,rgb('5a0c02')[None],np.maximum(line(c,[(0,.768,.32),(.05,.765,.28),(.085,.775,.22)],.011),0))
        def br(c):
            u,v=c.uv.T;n=fbm(c.P*22,3);o=mix(rgb('5a3018')[None],rgb('9c5c2c')[None],sm(.3,.7,n));t=np.sin(u*24*PI*.5+np.sin(v*9)*3.);o=mix(o,rgb('2a120a')[None],sm(.7,.98,abs(t))*.75);return mix(o,rgb('e0a838')[None],sm(.14,.07,v)+sm(.9,.95,v))
        p.coat('scorchling',glow=body,face=fc,hand=lambda c:mix(rgb('ffb020')[None],rgb('ff5a08')[None],clip(sm(.34,.2,c.P[:,1])+.5*(fbm(c.P*V(30,10,30))-.4),0,1)),eye='fffbe0',aura='a83c08',brace=br,brin='2a0c04',setting=metal('d8a038'),gem=lambda c:mix(rgb('d03010')[None],rgb('ffb080')[None],sm(-.2,.9,c.L[:,1]+c.L[:,0]*.4)),mist='5c1804',mist2='301008',flame=lambda c:fade(fire('c83c04','e08c20','801000'),.6,.45,.12)(c)*sm(.97,.62,c.uv[:,1])[:,None])
        rs=np.random.RandomState(5);p.kind(flame='light')
        for i,(b,x,y,z,h,w) in enumerate((('chest',0,.92,-.08,.42,.17),('chest',.17,.87,-.06,.36,.14),('chest',-.17,.87,-.06,.38,.14),('chest',.29,.8,-.05,.3,.11),('chest',-.29,.8,-.05,.28,.11),('head',0,.88,.08,.24,.1),('arm*',.33,.72,-.04,.24,.08),('body',.1,.5,-.1,.3,.1),('body',-.1,.5,-.1,.3,.1))):
            for a in(0,PI/2):
                d=V(np.cos(a),0,np.sin(a))*w;e=V(rs.uniform(-.05,.05),0,-.06);rows=[[tuple(V(x,y-.06,z)+d*k*.7) for k in(-1,0,1)],[tuple(V(x,y+h*.4,z)+e*.6+d*k) for k in(-1,0,1)],[tuple(V(x,y+h,z)+e*1.7+d*k*.7) for k in(-1,0,1)]]
                p.sheet(b,'flame',rows,thick=.001,step=(4,6))
    fog=lambda t,b:{f'm{i}':(0,0,0,.03*b*S(t+i*1.7),.018*S(t+i*2.3),.03*b*K(t+i*1.7)) for i in range(9)}
    ar=lambda t,b:{'arm*':lambda s:(6*b*S(t+s*.8),0,s*(3+4*S(t+s*.4))),'armL*':lambda s:(-20-6*b*S(t+s*.8-.6),0,0),'hand*':lambda s:(8*S(t+s-1),0,0)}
    p.clip('Idle',3.,lambda t:both(ar(t,1),fog(t,1),{'root':(0,0,0),'body':(1.5*S(t),0,2*S(t),0,.022*S(t),0),'chest':(2*S(t-.4),0,0),'head':(3*S(t),8*S(t),0)},wave(t,'tail',4,5,.7,2)))
    p.clip('Run',1.,lambda t:both(ar(t,1.8),fog(t,1.4),{'body':(16,0,3*S(t),0,.03*S(t),0),'head':(-14,4*S(t),0),'tail0':(10,0,0)},wave(t,'tail',4,8,.8,2),wave(t,'tail',4,5,.8,0)))
    return p
@pet
def comp_familiar():return _elemental('comp_familiar')
@pet
def comp_scorchling():return _elemental('comp_scorchling',True)
