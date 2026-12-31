"""Scaled, shelled and stranger pets: the frogs, the snakes, the turtle, the cockroach, the dragons' young, the plants, Willy, the zergling..."""
from petkit import *

def surf(p,part,m,fn,nu,nv,both=False,flip=False):
    """a skin through fn(u,v) -> a place (arrays 0..1): shells, caps, pumpkins"""
    def make():
        u,w=np.meshgrid(np.linspace(0,1,nu+1),np.linspace(0,1,nv+1));G=np.stack(fn(u,w),-1);N=nrm(np.cross(np.gradient(G,axis=1)+1e-9,np.gradient(G,axis=0)+1e-9))
        if not flip:N=-N
        f=[]
        for i in range(nv):
            for j in range(nu):x=i*(nu+1)+j;y=x+nu+1;f+=[(x,x+1,y),(x+1,y+1,y)]
        c=np.linalg.norm(N,axis=-1)<.5;N[c]=nrm(G[c]-G.reshape(-1,3).mean(0))
        from petkit import _face
        return _face(G.reshape(-1,3),N.reshape(-1,3),np.array(f),np.stack([u,w],-1).reshape(-1,2),None,0.,w.reshape(-1))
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

@pet
def comp_frog():
    p=Pet('comp_frog',4300,res=110)
    p.bone('hips',(0,.32,-.3));p.bone('chest',(0,.33,.02),'hips');p.bone('head',(0,.44,.18),'chest');p.bone('throat',(0,.34,.32),'head')
    p.bone('fore*',(.16,.33,.14),'chest');p.bone('foreL*',(.265,.29,.1),'fore*');p.bone('foreF*',(.265,.06,.15),'foreL*')
    p.bone('hind*',(.17,.33,-.36),'hips');p.bone('hindL*',(.3,.3,-.1),'hind*');p.bone('hindF*',(.27,.1,-.52),'hindL*')
    p.skin(.026,1)
    p.ell('hips','coat',(0,.345,-.27),(.235,.17,.225));p.ell('hips','coat',(0,.45,-.27),(.12,.085,.17));p.ell('chest','coat',(0,.345,.02),(.215,.18,.25));p.ell('chest','coat',(0,.47,.06),(.13,.085,.2));p.ell('chest','coat',(0,.24,-.02),(.13,.12,.18));p.ell('hips','coat',(0,.34,-.46),(.07,.06,.05));p.ell('hips','coat',(0,.47,-.33),(.09,.08,.1))
    # arms
    p.cap('fore*','leg',(.15,.33,.14),(.265,.295,.1),.062,.05);p.cap('foreL*','leg',(.265,.29,.1),(.265,.07,.14),.05,.034);p.ell('foreF*','leg',(.28,.032,.18),(.05,.03,.06))
    for a in((.25,.02,.38),(.35,.02,.41),(.45,.02,.33)):p.cap('foreF*','toe',(.28,.032,.18),a,.026,.009)
    # hind legs
    p.cap('hind*','thigh',(.17,.35,-.38),(.3,.31,-.1),.1,.07);p.cap('hindL*','thigh',(.3,.3,-.1),(.27,.12,-.52),.066,.042);p.cap('hindF*','leg',(.27,.1,-.52),(.38,.036,-.2),.043,.034)
    for a in((.36,.018,.07),(.49,.018,.05),(.61,.018,-.05)):p.cap('hindF*','toe',(.38,.034,-.2),a,.032,.009)
    p.ell('hindF*','web',(.44,.018,-.12),(.085,.012,.09))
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
    p.coat('jubling',**one('e8721c','a8320c','b4c4e8','4a68b4','1c2c70','b8bce0','f0b428','7078b0','6a2410',ink2='c04a10',k=.16))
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
            d=cells(c.P*V(60,60,42)+3.3);o=mix(l[None],a[None]*(.85+.3*sm(.05,.4,d))[:,None],sm(.02,.12,d));o=mix(o,b[None],sm(.409,.399,c.P[:,1]));s=line(c,[(.05,.43,.5),(.066,.42,.45),(.062,.41,.4)],.011);return mix(o,m[None],s*k)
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
    p.clip('Run',.95,lambda t:both(sway(t,15,.95,2),dict(root=(0,0,0,.03*S(t),0,0),head=(0,-8*S(t+2.6),0)),lick(t)))
    return p

@pet
def comp_speedy():
    p=Pet('comp_speedy',3700,res=110)
    p.bone('body',(0,.28,-.05));p.bone('shell',(0,.36,-.08),'body');p.bone('neck',(0,.3,.24),'body');p.bone('head',(0,.33,.36),'neck');p.bone('jaw',(0,.29,.38),'head')
    p.bone('fore*',(.2,.28,.2),'body');p.bone('hind*',(.2,.28,-.27),'body');T=[(0,.22,-.36),(0,.2,-.48),(0,.23,-.6),(0,.29,-.71)];p.chain('tail',T,'body')
    p.skin(.028,1)
    p.ell('body','skin',(0,.235,-.05),(.215,.15,.36));p.ell('body','skin',(0,.17,.02),(.12,.1,.25));p.ell('body','skin',(0,.24,-.34),(.14,.11,.12));p.run('tail+','skin',T,[.085,.065,.04,.008],flat=(1,0,0,.75));p.cap('neck','skin',(0,.27,.18),(0,.31,.35),.105,.085)
    for q,z,s in(('fore*',.22,1),('hind*',-.28,.95)):p.cap(q,'skin',(.17,.28,z),(.275,.24,z+.01),.075,.08);p.cap(q,'leg',(.275,.225,z+.01),(.27,.06,z+.02),.077,.068);p.ell(q,'leg',(.27,.035,z+.03),(.08,.035,.086))
    for q,z in(('fore*',.22),('hind*',-.28)):
        for a in(-5,38,82):
            s,c_=np.sin(np.radians(a)),np.cos(np.radians(a));o=V(.27,0,z+.03);d=V(s*.082,0,c_*.088);p.tube(q,'claw',[tuple(o+d*1.04+V(0,.012,0)),tuple(o+d*1.0+V(0,.05,0)),tuple(o+d*.9+V(0,.095,0))],[.021,.017,.001],6,flat=.6,up=tuple(d))
    # head, its mouth wide open
    p.skin(.013,.75)
    p.ell('head','face',(0,.365,.42),(.1,.075,.105));p.ell('head','face',(0,.36,.51),(.082,.058,.075));p.ell('head','face',(.056,.385,.43),(.045,.04,.05),both=True);p.ell('head','face',(0,.35,.55),(.066,.036,.035));p.ell('head','face',(.055,.325,.47),(.04,.02,.075),both=True);p.cap('head','face',(0,.32,.33),(0,.345,.4),.08,.08)
    p.cap('jaw','jawm',(0,.275,.38),(0,.205,.515),.088,.07,flat=(0,.88,.48,.36));p.ell('jaw','jawm',(.045,.245,.45),(.03,.02,.07),rot=(27,0,0),both=True)
    p.ell('head','mouth',(0,.303,.5),(.068,.022,.085),rot=(6,0,0),cut=True);p.ell('jaw','mouth',(0,.262,.475),(.056,.026,.085),rot=(28,0,0),cut=True)
    p.ball('jaw','tongue',(0,.245,.475),(.04,.015,.07),rot=(28,0,0),n=12)
    p.ball('head','eye',(.05,.39,.45),(.027,.027,.018),look=(.85,.2,.5),both=True,sit=.5)
    p.ball('head','nostril',(.024,.375,.53),(.013,.018,.006),look=(.25,.45,1),both=True,sit=.55,n=8)
    # shell: a keeled dome with a turned-down lip, tipped up at the front
    def rim(a,w):  # a: round it, w: how far out (1 the lip)
        x=np.sin(a)*w;z=np.cos(a)*w;ax=abs(np.sin(a));X=x*.36;Z=-.075+z*.385;return X,Z,ax
    def shell(u,w):
        a=u*2*PI;r=np.minimum(w/.68,1);X,Z,ax=rim(a,np.where(w<.68,r*.86,.86+.14*sm(.66,.84,w)));h=np.sqrt(clip(1-(r*.985)**2.3,0,1))*.255;base=.345+(Z+.075)*.2+.085*np.cos(a)**6*(np.cos(a)>0)*r-.095*ax**2*r
        keel=.02*np.exp(-(X/.05)**2)*(1-r**3);lip=np.where(w>.68,.012*sm(.68,.8,w)-.052*sm(.84,1.,w),0);return X,base+h*(1-.12*ax)+keel+lip,Z
    surf(p,'shell','shell',shell,36,22,flip=False)
    def under(u,w):
        a=u*2*PI;X,Z,ax=rim(a,1-w*.6);base=.345+(Z+.075)*.2+.085*np.cos(a)**6*(np.cos(a)>0)*(1-w)-.095*ax**2*(1-w);return X,base-.04-.01*w,Z
    surf(p,'shell','under',under,36,3,flip=True)
    G='7c7c2c'
    def shellp(c):
        u,v=c.uv.T;q=np.stack([c.P[:,0]*1.0,c.P[:,2],c.P[:,1]*.9],-1)*6.2+V(.5,.35,.2);d=cells(q)+.12*(fbm(c.P*22)-.5);i=cells(q,'id');n=cells(q,'near');o=mix(rgb('7c5c34')[None],rgb('5c3e1e')[None],sm(.3,.7,fbm(c.P*V(9,30,9)))*.6+.3*i);o=mix(o,rgb('6c4424')[None],sm(.4,.1,n)*.7);o=mix(o,rgb('b08c50')[None]*(.8+.4*fbm(c.P*30))[:,None],sm(.13,.03,d))
        lip=sm(.66,.7,v);g=fbm(np.stack([np.sin(u*2*PI)*9,np.cos(u*2*PI)*9,v*2],-1),2);L=mix(rgb('94703e')[None],rgb('6c4a24')[None],sm(.4,.7,g)*.8);L=mix(L,rgb('b8925a')[None],sm(.8,.86,v)*sm(.95,.88,v)*.7);o=mix(o,L,lip);return shadeby(o,sm(.05,.0,abs(v-.69)),.6)
    sk=skinned(G,'4e541a',under='969038',k=.5,pores=12);sk2=by(lambda c:sm(.25,.62,fbm(c.P*V(16,5,5)))*.45,sk,'9a9640')
    plates=lambda c:(lambda o,k:mix(o,rgb('8c7a34')[None]*(.8+.4*cells(c.P*22,'id'))[:,None],k))(mix(sk(c),rgb('444c18')[None],sm(.1,.02,cells(c.P*22))*.5*sm(.12,.2,c.P[:,1])),sm(.2,.28,c.P[:,1])*sm(.3,.7,abs(c.N[:,0])+c.N[:,1])*.5)
    fc=by(lambda c:sm(.35,.31,c.P[:,1])*.7+sm(.5,.58,c.P[:,2])*.45,skinned('868a3c','5a6226',k=.4,pores=14),'b8b47c')
    p.coat('speedy',skin=by(lambda c:sm(.16,.24,c.P[:,1])*sm(.22,.27,abs(c.P[:,0])),sk2,plates),leg=by(lambda c:sm(.05,.01,c.P[:,1])*.6,plates,'3a4a18'),claw=bone('fff0c4','c89848'),face=fc,jawm=skinned('9c9c54','747a30',k=.3,pores=14),mouth=by(lambda c:sm(.42,.5,c.P[:,2]),'7a2420','c05c50'),tongue=skinned('d87068','b04c48',k=.3),eye=eye('6a3a10',size=.7,iris_at=.88,rim='140e06'),nostril='1c2a0c',shell=shellp,under=wood('a87444','7c5028',way=0))
    def lines(c,o):
        lip=line(c,[(0,.318,.59),(.05,.318,.565),(.08,.31,.5),(.1,.32,.43),(.1,.335,.4)],.005)*c.m('face')+line(c,[(.102,.335,.41),(.1,.35,.385)],.004)*c.m('face');cl=0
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
    p=Pet('comp_cockroach',1500)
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
        u,v=c.uv.T;q=np.stack([u*6,v*2,u*0],-1);g=np.sin((u*9+v*1.2+fbm(q)*.8)*2*PI);o=mix(rgb('341b08')[None],rgb('5c340c')[None],sm(-.2,.95,g)*.7);o=mix(o,rgb('9a580e')[None],sm(.55,.8,u)*sm(1,.85,u)*sm(1.,.5,v)*.9);o=mix(o,rgb('6c4210')[None],sm(.75,1,v)*.6);x=abs(((v*16+u*2)%1)-.5)*2;return shadeby(o,sm(.9,1,x)*.35+sm(.05,.0,u)*.8,.6)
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
