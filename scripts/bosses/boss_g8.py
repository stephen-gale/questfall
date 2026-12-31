from boss_g4 import *
from boss_g3 import figure,face,facepaint,hand,flame,edged,strands
from boss_g2 import spikes
# ---- people of our own: the Maiden, Archaedas, the val'kyr, Shaffar, Attumen, the trolls
UP=((0,1,0),(0,0,1))
def wrap(m,b,p,rows,a0=-PI,a1=PI,n=13,step=(16,4),**k):
    """a garment round a body: rows (y, half width, half depth, how far forward) from the top; y may be a function of the angle (0 front, + his left)"""
    f=lambda v,a:v(a) if callable(v) else v
    m.sheet(b,p,[[(np.sin(a)*f(rx,a),f(y,a),f(z,a)+np.cos(a)*f(rz,a)) for a in np.linspace(a0,a1,n)] for y,rx,rz,z in rows],step=step,**{'thick':.02,**k})
def furred(m,b,at,n,r,l,p='furry',k=8,squash=1.,out=.35,both=False):
    """a trim of fur round a limb: tufts hanging along `n`"""
    n=nrm(V(*n));B=eul(base(n));A=np.linspace(-PI,PI,k*2+1);O=[B@V(np.sin(a),0,np.cos(a)*squash) for a in A];m.sheet(b,p,[[V(*at)-n*l*.25+o*r*.92 for o in O],[V(*at)+n*l*.15+o*r*(1.08+out*.5) for o in O],[V(*at)+n*l+o*r*(1+out) for o in O]],step=(k*2,2),thick=.0012,rim=lambda u:1-.32*abs(((u*k)%1)-.5)*2,both=both)
def cuffs(m,b,p,at,to,rs,k=8,sq=(1,1),crease=25,both=False):
    """a sleeve of plate from `at` to `to`: rs [(share of the way, radius)...]"""
    at,to=V(*at),V(*to);l=np.linalg.norm(to-at);m.lathe(b,p,[(r,t*l) for t,r in rs],at,base(to-at),k,both,crease,sq)
def filigree(a,d,ink,n=4.,w=.02):
    g=gold(a,d,.4);I=rgb(ink)
    def f(c):q=c.P/c.S*V(1,1,1);o=g(c);z=fbm(q*n*4+.5*fbm(q*n*9,2)[:,None],2);return mix(o,I[None],sm(w*1.6,w*.6,abs(z-.5))*.75)
    return f
def draped(a,d,n=16,tilt=.6,trim=None,hem=.12,ink=None):
    """cloth pulled across a body: many fine folds running slantwise; a worked hem"""
    A,D=rgb(a),rgb(d);t=None if trim is None else trim if callable(trim) else gold(trim)
    def f(c):
        q=c.P/c.S;s=np.sin((q[:,1]*n+tilt*n*q[:,0]+.5*fbm(q*6,2))*2*PI);o=mix(A[None],D[None],sm(.2,1,s)*.65)*(.85+.3*fbm(q*40,2))[:,None];o=mix(o,clip(A*1.5+.03,0,1)[None],sm(-.5,-1,s)*.4);o=mix(o,D[None],sm(.1,-.9,c.N[:,1])*.3)
        if t is not None:
            e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0])*1.3,1-c.uv[:,1]);o=mix(o,D[None]*.4,sm(hem*1.2,hem,e));w=t(c)
            if ink is not None:z=fbm(q*V(34,34,34)+2,2);w=mix(w,rgb(ink)[None],sm(.045,.015,abs(z-.5))*sm(hem*.85,hem*.75,e)*sm(.12*hem,.25*hem,e))
            o=mix(o,w,sm(hem*1.02,hem*.95,e))
        return o
    return f
def grip(m,W,d,n,r,p,nails=None,curl=.7,b='hand.*',fingers=3,long=1.,soft=True):
    """a hand from the wrist: along `d`, its palm facing `n`; `r` half its breadth"""
    W=V(*W);d=nrm(V(*d));n=nrm(V(*n)-d*(V(*n)@d));z=np.cross(d,n);F=lambda a,b_,c:W+d*a*r+n*b_*r+z*c*r
    if soft:m.cap(b,p,F(.3,0,0),F(1.15,.05,0),r*.72,r*.8,flat=(*n,.62))
    else:m.ball(b,p,F(.8,0,0),(r*.95,r*1.1,r*.6),E(np.stack([z,d,n],1)),n=8)
    for i in range(fingers):
        c=(i-(fingers-1)/2)*1.7/fingers;P=[F(1.4,.05,c),F(2.1*long,.25*curl,c*1.1),F(2.55*long,.95*curl,c*1.08)];rr=1.05*r/fingers
        if soft:m.run(b,p,P,[rr*.95,rr*.85,rr*.65])
        else:m.tube(b,p,P,[rr*.95,rr*.9,rr*.5],6,smooth=1)
        if nails:m.tube(b,nails,[P[2],P[2]+(d*.25+n*.35)*r],[rr*.6,.003],4,smooth=1)
    s=1 if (z@V(0,0,1))>0 else -1;P=[F(.5,.1,s*.7),F(1.05,.45,s*1.25),F(1.55*long,.8,s*1.1)]
    if soft:m.run(b,p,P,[r*.38,r*.34,r*.26])
    else:m.tube(b,p,P,[r*.38,r*.36,r*.2],6,smooth=1)
def flesh(a,b,under=None,k=.3):return skinned(a,b,under,k=k,pores=75)
def pelt(a,d,n=9):
    """a fringe of fur on a sheet: locks from root to tip, dark at the root"""
    A,D=rgb(a),rgb(d)
    def f(c):u,v=c.uv.T;w=fbm(np.stack([u*n*7,v*2.2,v*0],-1),3);return mix(mix(D[None],A[None],sm(.3,.68,w)*sm(-.2,.6,v)),A[None]*1.35,sm(.6,.8,w)*sm(.4,1,v)*.7)
    return f
def upfire(m,b,at,to,w,p,n=2):
    """light streaming from `at` to `to`"""
    at,to=V(*at),V(*to);d=nrm(to-at);X=nrm(np.cross(d,(0,.3,1)));Z=np.cross(d,X)
    for i in range(n):x=X*np.cos(i*PI/n)+Z*np.sin(i*PI/n);m.sheet(b,p,[[at+(to-at)*t+x*w*r*q for q in(-1,0,1)] for t,r in((0,.3),(.15,.5),(.45,.5),(.75,.28),(1,.05))],step=(4,6),thick=.001)
@boss('maidenvirtue')
def maidenvirtue():
    m=Mould('maidenvirtue',tris=3000,tex=1024,res=120);m.shift({'upperarm.*':(.07,.02,0),'head':(0,.05,.02)})
    pose(m,{'hips':UP,'spine':UP,'chest':UP,'head':((0,1,.03),(0,0,1)),'upperarm.*':(.34,-.94,.0),'lowerarm.*':((.16,-.96,.22),(-1,0,0)),'hand.*':((.05,-.97,.2),(-1,0,0)),'upperleg.*':(.03,-1,.02),'lowerleg.*':(.03,-1,-.02)})
    m.skin(.03,1.7,'body');figure(m,'f',dict(lowerarm='sleeve',lowerleg='gold',foot='gold'),b=.86,hands=False);C=V(0,2.34,.05);k=.18;grip(m,m.at_('wrist.l'),(1,0,0),(0,-1,0),.062,'skin',None,.5,soft=False,fingers=4)
    m.skin(.012,.8,'head');T=face(m,C,k,'f',p='skin',eyes='eye');facepaint(m,T,k,lips='8a7c70',lid='4a443c',brow='6a6258',shade=.35)
    m.skin(.02,.8,'hair');m.ell('head','hair',T(0,.42,-.16),(.74*k,.68*k,.8*k))
    for s in(1,-1):
        m.run('head','hair',[T(s*.06,1.0,.2),T(s*.5,.82,.5),T(s*.74,.35,.42),T(s*.72,-.2,.28),T(s*.58,-.62,.3)],[.04,.045,.042,.04,.015]);m.run('head','hair',[T(s*.1,1.05,-.1),T(s*.68,.6,.05),T(s*.78,.0,-.02),T(s*.66,-.55,.0),T(s*.5,-.8,.1)],[.045,.05,.05,.045,.015]);m.run('head','hair',[T(s*.45,.5,-.6),T(s*.5,-.1,-.6),T(s*.36,-.72,-.45)],[.06,.06,.02])
    m.run('head','hair',[T(.05,.95,.4),T(-.38,.78,.68),T(-.62,.35,.62),T(-.6,-.05,.56)],[.035,.035,.03,.008]);m.run('head','hair',[T(0,.4,-.8),T(0,-.2,-.72),T(0,-.8,-.5)],[.075,.07,.02])
    # corset of deep green between gold bands; gold belt over a grey sash; a collar of gold
    wrap(m,'spine','goldw',[(1.76,.19,.16,.01),(1.65,.185,.15,0),(1.54,.23,.175,0)],step=(14,3),thick=.03);wrap(m,'hips','goldt',[(1.56,.25,.18,0),(1.5,.285,.205,0),(1.46,.29,.21,0)],step=(14,2),thick=.03);wrap(m,'hips','grey',[(1.47,.285,.205,0),(1.4,.305,.22,0)],step=(14,2),thick=.03)
    m.lathe('chest','goldt',[(.16,2.1),(.12,2.14),(.105,2.2),(.115,2.215)],(0,0,-.01),n=12,crease=50,squash=(1,.95))
    # the skirt: drawn across from her right hip to her left ankle, open on the right
    m.chain('gown',[(0,1.4,0),(0,.95,0),(0,.45,0)],'hips');m.sway('gown0',(1.5,0,1),1);m.sway('gown1',(3,0,2),1,.9)
    hem=lambda a:.86-.36*sm(-1.4,1.0,a)*sm(3.6,2.2,a)
    wrap(m,'gown+','skirt',[(1.43,.3,.22,0),(1.24,.335,.25,0),(lambda a:1.0-.1*sm(-1.2,.8,a)*sm(3.9,2.4,a),.335,.25,.01),(hem,.32,.265,.02)],-1.0,4.35,n=15,step=(20,8),thick=.02)
    # shoulders of layered gold; sleeves banded; the greaves and shoes
    S,E1,W=(V(*m.at_(n)) for n in('upperarm.l','lowerarm.l','wrist.l'))
    for i,(x,r,y) in enumerate(((.0,.125,.03),(.05,.14,.015),(.11,.13,-.01))):m.lathe('upperarm.*',('orange','goldt','goldt')[i],[(r*1.02,-.06),(r*1.08,-.02),(r*.85,.05),(r*.4,.09),(0,.095)],S+V(x-.02,y+.02,0),(0,0,-(28+20*i)),10,crease=70,squash=(1,1.02))
    for t,r in((.06,.077),(.38,.074),(.58,.068),(.93,.058)):q=E1+(W-E1)*t;m.lathe('lowerarm.*','goldt',[(r*.95,-.022),(r*1.1,-.012),(r*1.1,.012),(r*.95,.022)],q,(0,0,-90),9,crease=40)
    K,F=V(*m.at_('lowerleg.l')),V(*m.at_('foot.l'));lx=K[0]
    m.lathe('lowerleg.*','goldp',[(.082,.2),(.09,.3),(.115,.45),(.115,.58),(.105,.68),(.12,.74),(.1,.76)],(lx,0,.0),n=10,crease=40);m.lathe('lowerleg.*','goldt',[(.11,.7),(.128,.72),(.125,.75),(.1,.77)],(lx,0,0),n=10,crease=40);m.lathe('lowerleg.*','green',[(.09,.14),(.088,.22)],(lx,0,-.01),n=9)
    for y in(.92,1.02):m.lathe('upperleg.*','goldt' if y>1 else 'green2',[(.125,-.045),(.135,0),(.13,.045)],(lx*.98,y-.03,.01),n=9,crease=40)
    loft(m,'foot.*','goldp',[oct_((lx,.0,.06),.1,.21,.5),oct_((lx,.035,.06),.105,.215,.5),oct_((lx,.1,.02),.09,.15,.5),oct_((lx,.19,-.02),.08,.09,.5)],50);m.sheet('foot.*','goldt',[[(lx+np.sin(a)*.1,.115-.05*np.cos(a),.05+np.cos(a)*.16) for a in(-1.2,-.6,0,.6,1.2)],[(lx+np.sin(a)*.09,.19,-.0+np.cos(a)*.1) for a in(-1.2,-.6,0,.6,1.2)]],step=(6,2),thick=.02)
    bare=flesh('9a9586','6a665a',k=.35);gr=cloth('17443a','071814',fold=.5);gt=gold('94641a','3a2004');hm=draped('1c463c','081a15',9,.5,gold('8a5e18','2e1a04'),.1,'3a2204')
    def body_(c):  # her corset, painted on: it fits as her skin does
        q=c.P;x=abs(q[:,0]);o=mix(bare(c),rgb('b4b0a0')[None],sm(.2,.9,c.N[:,1]*.6+c.N[:,2]*.4)*.45);top=1.985+.035*np.cos(x*26)*(q[:,2]>.05)-.03*(q[:,2]<0);on=(q[:,1]<2.2)*(x<.3)*(q[:,1]>1.5);g=gr(c)*(.8+.4*np.sin(q[:,1]*150+np.sin(x*20))**2)[:,None]
        o=mix(o,g,sm(top,top-.006,q[:,1])*on);o=mix(o,gt(c),np.maximum(sm(.02,.014,abs(q[:,1]-top)),0)*on);return mix(o,rgb('1a0e04')[None],sm(.007,.003,abs(q[:,1]-top+.021))*on)
    def drawn(c):  # cloth pulled round from her right hip in fine folds
        q=c.P;o=hm(c);e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0])*1.3,1-c.uv[:,1]);a=np.arctan2(q[:,1]-1.6,.42+q[:,0]+abs(q[:,2])*.4);s=np.sin(a*48+3*fbm(q*4,2));g=mix(rgb('1e4c42')[None],rgb('0a1f1a')[None],sm(.0,1,s)*.55);g=mix(g,rgb('3a7466')[None],sm(-.4,-1,s)*.35)*(.85+.3*fbm(q*30,2))[:,None];return mix(o,g,sm(.108,.118,e))
    m.coat('maidenvirtue',skin=body_,hair=strands('9a9484','4a463c',22),eye=eye('9a968a','6a665c',white='a8a498',size=.35,rim='4a463c'),green=draped('143c34','061612',18,.2),green2=cloth('123a32','05140f'),sleeve=draped('143c34','061612',14,1.2),skirt=drawn,grey=cloth('3a4456','141822',fold=.7),
      gold=gold('8a6018','321c04'),goldt=gold('94641a','3a2004'),goldw=filigree('8a5c16','321c04','4a2804',3.4,.03),goldp=filigree('94681a','3a2204','5a360a',1.5,.022),orange=filigree('7a3e10','2a1204','b8842a',4,.04))
    m.fine(head=2.2);return m
@boss('archaedus')
def archaedus():
    m=Mould('archaedus',tris=3400,tex=1024,res=120);m.shift({'upperarm.*':(.04,.06,0),'hand.*':(.0,0,0),'head':(0,.03,.08)})
    pose(m,{'hips':UP,'spine':((0,1,.02),(0,0,1)),'chest':((0,1,.05),(0,0,1)),'head':((0,1,.05),(0,0,1)),'upperarm.*':(.5,-.85,.05),'lowerarm.*':((.3,-.8,.42),(-1,0,0)),'hand.*':((.05,-.9,.4),(-1,0,0)),'upperleg.*':(.13,-1,.04),'lowerleg.*':(.06,-1,-.03)},more=('2H_Melee_Idle',))
    m.skin(.045,2,'body');figure(m,'m',dict(foot='skin',torso='tunic',waist='tunic',hips='pants',upperleg='pants'),b=.76,hands=False);C=V(0,2.24,.16);k=.185;grip(m,m.at_('wrist.l'),(1,0,0),(0,-1,0),.115,'skin',None,.75,soft=False,fingers=4)
    m.skin(.012,.8,'head');T=face(m,C,k,'m',p='skin',eyes='eye',brow=1.3);facepaint(m,T,k,lips='3a382e',lid='16160f',brow='23221a')
    m.run('head','beard',[T(0,-.62,.5),T(0,-.95,.5),T(0,-1.35,.42)],[.05,.05,.012]);m.run('head','beard',[T(.3,-.35,.5),T(.32,-.75,.42),T(.2,-1.1,.4)],[.03,.03,.01],both=True)
    # the hood, deep over his brow, its point behind lit by a stone
    A=np.linspace(-2.75,2.75,13);R=lambda a,r,y,z,rz=None:(np.sin(a)*r,y,z-np.cos(a)*(rz or r))
    m.sheet('head','cowl',[[R(a,.07,2.5-.0*abs(a),.12,.12) for a in A],[R(a,.2,2.44-.02*abs(a),.12,.19) for a in A],[R(a,.225,2.28,.13,.21) for a in A],[R(a,.2,2.06,.1,.2) for a in A]],step=(18,6),thick=.05)
    m.tube('head','cowl',[(0,2.46,.35),(.11,2.43,.35),(.185,2.3,.31),(.19,2.15,.27),(.17,2.02,.25)],[.045,.045,.04,.035,.02],6,both=True,smooth=2);m.ball('head','cowl',(0,2.47,.17),(.17,.08,.2),n=10);m.tube('head','cowl',[(0,2.48,.0),(0,2.5,-.14),(0,2.55,-.2)],[.1,.06,.02],6,smooth=2);m.lathe('head','gem',[(0,-.05),(.04,0),(0,.07)],(0,2.56,-.21),(-40,0,0),5,crease=20)
    m.sheet('chest','cowl',[[R(a,.2,2.12,.02,.2) for a in np.linspace(-1.75,1.75,9)],[R(a,.36,2.06,.0,.24) for a in np.linspace(-1.75,1.75,9)],[R(a,.34-.1*np.cos(a),2.0-.3*max(0,np.cos(a)),.0,.33) for a in np.linspace(-1.75,1.75,9)]],step=(12,5),thick=.05)
    # the robe, open down the front between two worked borders
    m.chain('robe',[(0,1.45,0),(0,1.15,0),(0,.85,0)],'hips');m.sway('robe0',(1.5,0,1),1);m.sway('robe1',(3,0,2),1,.8)
    a1=2*PI-.42;wrap(m,'chest','robe',[(2.12,.34,.18,0),(1.9,.42,.3,.01),(1.65,.39,.29,.01),(1.42,.4,.29,.0)],.42,a1,step=(18,6),thick=.04);wrap(m,'robe+','robe2',[(1.44,.4,.29,.0),(1.2,.45,.32,.0),(.86,.52,.37,.0)],.42,a1,step=(18,5),thick=.03,rim=lambda u:1-.05*np.sin(u*17)**2)
    for s in(1,-1):
        m.sheet('chest','border',[[(s*.13,2.13,.2),(s*.26,2.14,.13)],[(s*.12,1.8,.33),(s*.26,1.8,.27)],[(s*.14,1.45,.31),(s*.28,1.45,.25)]],step=(2,6),thick=.04);m.sheet('robe+','border',[[(s*.14,1.47,.31),(s*.28,1.47,.25)],[(s*.15,1.2,.33),(s*.31,1.2,.27)],[(s*.18,.84,.37),(s*.36,.88,.3)]],step=(2,5),thick=.03)
    wrap(m,'hips','belt',[(1.52,.41,.31,0),(1.4,.42,.315,0)],step=(16,1),thick=.05);m.lathe('hips','iron',[(.08,0),(.08,.03),(.04,.05),(0,.05)],(0,1.46,.3),base((0,0,1)),8,crease=25);m.sheet('hips','pants',[[(-.13,1.42,.27),(.13,1.42,.27)],[(-.13,1.1,.24),(.13,1.1,.24)],[(-.03,.9,.14),(.03,.9,.14)]],step=(4,4),thick=.02)
    # shoulders of carved stone in tiers; bracers between banded rings
    S,E1,W=(V(*m.at_(n)) for n in('upperarm.l','lowerarm.l','wrist.l'))
    for i,(x,r,y) in enumerate(((-.02,.2,.08),(.08,.195,.04),(.17,.165,-.01))):m.lathe('upperarm.*','carved',[(r*1.0,-.07),(r*1.08,-.03),(r*.88,.05),(r*.4,.1),(0,.105)],S+V(x,y,0),(0,0,-(18+17*i)),8,crease=25,squash=(1,1.0))
    cuffs(m,'upperarm.*','band',S+V(.15,0,0),S+V(.27,0,0),[(0,.15),(.3,.165),(.7,.16),(1,.13)],8)
    cuffs(m,'lowerarm.*','bracer',E1+V(-.0,0,0),W-V(.02,0,0),[(0,.165),(.5,.155),(1,.13)],9,crease=50)
    for t,r in((.05,.19),(.9,.16)):q=E1+(W-E1)*t;cuffs(m,'lowerarm.*','band',q-V(.05,0,0),q+V(.05,0,0),[(0,r*.85),(.1,r*1.05),(.9,r*1.05),(1,r*.85)],10,crease=30)
    m.lathe('hand.*','iron',[(.028,-.015),(.036,0),(.028,.015)],V(*m.at_('wrist.l'))+V(.2,.0,.035),(0,0,-90),7)
    # knee plates with runes, thongs crossed down the shins, sandals
    K,F=V(*m.at_('lowerleg.l')),V(*m.at_('foot.l'));lx=K[0]
    m.plate('lowerleg.*','knee',[(-.15,.12),(-.06,.15),(.06,.15),(.15,.12),(.17,-.02),(.1,-.15),(0,-.19),(-.1,-.15),(-.17,-.02)],(lx,K[1]+.1,.155),(-4,6,0),thick=.06,bow=.06,bevel=.3);m.lathe('upperleg.*','thong',[(.14,-.035),(.15,0),(.14,.035)],(lx,K[1]+.14,.0),n=9)
    for h in(0,PI):
        m.tube('lowerleg.*','thong',[(lx+np.sin(h+t*1.6*PI)*(.172-.06*t),K[1]-.04-t*.42,-.0+np.cos(h+t*1.6*PI)*(.18-.06*t)) for t in np.linspace(0,1,8)],[.03]*8,4,.35,up=(0,1,0),smooth=1);m.tube('lowerleg.*','thong',[(lx+np.sin(h-t*1.6*PI)*(.172-.06*t),K[1]-.04-t*.42,-.0+np.cos(h-t*1.6*PI)*(.18-.06*t)) for t in np.linspace(0,1,8)],[.03]*8,4,.35,up=(0,1,0),smooth=1)
    m.skin(.03,.4,'feet');m.ell('foot.*','skin',(lx+.01,.09,.1),(.11,.075,.2))
    for i in range(5):m.ell('foot.*','skin',(lx-.075+.04*i,.06,.27-.012*abs(i-1)),(.026,.035,.045))
    loft(m,'foot.*','thong',[oct_((lx+.01,0,.08),.13,.25,.5),oct_((lx+.01,.04,.08),.125,.245,.5)],40);m.tube('foot.*','thong',[(lx-.11,.04,.14),(lx-.05,.16,.12),(lx+.06,.16,.12),(lx+.13,.04,.14)],[.028]*4,4,.45,up=(0,0,1),smooth=2);m.tube('foot.*','thong',[(lx-.1,.04,.0),(lx,.2,.05),(lx+.11,.04,.0)],[.028]*3,4,.45,up=(0,0,1),smooth=2)
    ch=[[(.5,.06),(.85,.12),(.5,.18),(.15,.12),(.5,.06)]]+[[(.5,.06+k*.11),(.85,.12+k*.11),(.5,.18+k*.11),(.15,.12+k*.11),(.5,.06+k*.11)] for k in range(1,8)]
    st=stone('5a564a','23211a',7);S2=stone('4a463a','1a1812',7)
    def robes(a,d):
        A,D=rgb(a),rgb(d)
        def f(c):q=c.P/c.S;s=np.sin(np.arctan2(q[:,0],q[:,2])*15+2.5*fbm(q*V(9,3,9),2));o=mix(A[None],D[None],sm(-.2,1,s)*.7)*(.7+.6*fbm(q*V(40,14,40),2))[:,None];return mix(o,rgb('4a3420')[None],sm(.56,.75,fbm(q*6+4,3))*.4)
        return f
    m.coat('archaedus',tunic=curls(robes('46423a','1c1a14'),'16140e',[[(0,.1),(1,.1)]],.01,.3),skin=lambda c:mix(st(c),rgb('4a3826')[None],sm(.58,.74,fbm(c.P*3+3,3))*.4)*1.12,beard=strands('3a382e','14130e',40),cowl=robes('302e24','0c0b08'),robe=robes('35332a','100f0b'),robe2=robes('3a372c','110f0a'),pants=robes('36342a','0f0e0a'),border=curls(cloth('24221b','0a0a07'),'6a6658',ch,.03,mirror=False,edge='121009'),belt=curls(metal('2a271f','0c0b08'),'7a7462',[[(x,.5),(x+.03,.25),(x+.06,.5),(x+.03,.75),(x,.5)] for x in np.linspace(0,.94,12)],.028,mirror=False,edge='5a5546'),
      band=curls(metal('24221c','0a0a07'),'8a8470',[[(x,.35),(x+.05,.65)] for x in np.linspace(0,.9,9)],.05,mirror=False,edge='5a5546'),carved=curls(S2,'1c1a14',[[(.0,.3),(.3,.2),(.6,.35),(1,.25)],[(0,.62),(1,.6)],[(.2,.42),(.5,.5),(.8,.42)]],.035,.9),bracer=stone('4a4436','1c1810',12),knee=edged(curls(S2,'14130e',[[(0,.6),(.15,.4),(.3,.62)],[(.35,.35),(.45,.62),(.62,.42),(.55,.7)],[(0,.25),(.4,.22)]],.035),'6a6656',.09),thong=metal('26241c','0b0a07'),iron=metal('5a5648','1c1a14'),gem=cut_stone('1a7a82','8af0f0'),eye=glowing('4ab0b0','b0fff8'))
    m.kind(eye='glow');m.fine(head=2);return m
def fallen(m,wa,wb):
    """a val'kyr: `wa`, `wb` her wings' joints"""
    m.shift({'upperarm.*':(.03,0,0),'head':(0,.02,.03)})
    pose(m,{'hips':UP,'spine':UP,'chest':UP,'head':((0,1,.05),(0,0,1)),'upperarm.*':(.36,-.93,-.03),'lowerarm.*':((.12,-.95,.3),(-1,0,0)),'hand.*':((.05,-.97,.2),(-1,0,0)),'upperleg.*':(.06,-1,.05),'lowerleg.*':(.02,-1,-.06)})
    m.skin(.03,1.6,'body');figure(m,'f',dict(foot='skin'),b=.84,hands=False);grip(m,m.at_('wrist.l'),(1,0,0),(0,-1,0),.058,'skin',None,.6,soft=False,fingers=4);C=V(0,2.33,.05);k=.185
    m.skin(.012,.7,'head');T=face(m,C,k,'f',eyes='eye');facepaint(m,T,k,lips='1a3a8a',lid='101830',brow='101830')
    # helm: a silver dome with a nosepiece and two tall ears; long hair before and behind
    m.sheet('head','helm',[[T(np.sin(a)*.2,.98,np.cos(a)*.2-.1) for a in np.linspace(-1.9,1.9,9)],[T(np.sin(a)*.66,.72,np.cos(a)*.72-.05) for a in np.linspace(-1.9,1.9,9)],[T(np.sin(a)*.76,.2,np.cos(a)*.84-.02) for a in np.linspace(-1.9,1.9,9)],[T(np.sin(a)*.72,-.02-.16*np.exp(-(a/.25)**2)-.18*sm(1.2,1.9,abs(a)),np.cos(a)*.86-.0) for a in np.linspace(-1.9,1.9,9)]],step=(16,5),thick=.03);m.lathe('head','helm',[(.16*k/.185,0),(.09,.02),(0,.03)],T(0,.93,-.08),n=8)
    for s in(1,-1):m.sheet('head','helm',[[T(s*.72,.15,.3),T(s*.8,.2,-.1)],[T(s*.88,.6,.15),T(s*.92,.55,-.2)],[T(s*.8,1.35,-.1),T(s*.81,1.3,-.14)]],step=(2,4),thick=.03);m.tube('head','helm',[T(s*.05,.5,.82),T(s*.4,.42,.78),T(s*.72,.3,.45)],[.012,.02,.012],4,smooth=1)
    m.skin(.02,.8,'hair');m.ell('head','hair',T(0,.3,-.42),(.72*k,.78*k,.6*k));m.run('chest','hair',[(0,2.42,-.1),(0,2.2,-.16),(0,1.98,-.19),(0,1.72,-.2)],[.12,.135,.12,.03],flat=(0,0,1,.6))
    for s in(1,-1):m.run('chest','hair',[(s*.13,2.3,.02),(s*.15,2.14,.08),(s*.11,2.03,.17),(s*.09,1.95,.2)],[.05,.055,.05,.02])
    # breastplate of silver blades to a point; a belt with a skull, a hanging sheath; bands at arm and leg; greaves
    for s in(1,-1):
        m.sheet('chest','silver',[[(0,2.0,.16),(s*.1,2.02,.17),(s*.2,2.04,.1)],[(0,1.88,.2),(s*.1,1.89,.235),(s*.21,1.9,.12)],[(0,1.75,.19),(s*.08,1.77,.2),(s*.16,1.8,.12)],[(0,1.62,.17),(s*.02,1.64,.17),(s*.06,1.7,.15)]],step=(5,6),thick=.035)
        for y,l in((1.98,.25),(1.88,.24)):m.tube('chest','silver',[(s*.03,y-.06,.225),(s*.13,y,.22),(s*l,y+.06,.1)],[.012,.022,.004],4,smooth=1)
    wrap(m,'chest','linen',[(1.93,.2,.145,0),(1.84,.2,.15,0)],step=(12,1));wrap(m,'spine','linen',[(1.64,.17,.13,.0),(1.56,.165,.125,0),(1.47,.2,.15,0)],step=(12,2));m.skin(.008,.25,'badge');m.ell('hips','bone',(0,1.5,.16),(.04,.04,.025));m.ell('hips','bone',(0,1.46,.165),(.025,.025,.018));m.ell('hips','pit',(.016,1.5,.182),(.012,.012,.012),both=True,cut=True)
    m.sheet('hips','linen',[[(-.1,1.46,.145),(0,1.46,.16),(.1,1.46,.145)],[(-.05,1.36,.145),(0,1.35,.15),(.05,1.36,.145)],[(-.01,1.26,.1),(0,1.26,.1),(.01,1.26,.1)]],step=(4,3),thick=.015);m.sheet('hips','linen',[[(-.12,1.46,-.13),(0,1.46,-.15),(.12,1.46,-.13)],[(-.02,1.28,-.13),(0,1.28,-.14),(.02,1.28,-.13)]],step=(4,2),thick=.015)
    m.tube('hips','dark',[(.12,1.48,.16),(.2,1.38,.17),(.25,1.2,.17),(.27,1.0,.14),(.27,.86,.12)],[.03,.055,.045,.03,.003],5,.5,smooth=2);spikes(m,'hips',[((.17,1.42,.18),(.12,1.36,.24),.025),((.24,1.36,.17),(.32,1.37,.19),.025)],'silver')
    S,E1,W,L,K,F=(V(*m.at_(n)) for n in('upperarm.l','lowerarm.l','wrist.l','upperleg.l','lowerleg.l','foot.l'))
    m.lathe('upperarm.*','silver',[(.075,-.04),(.085,0),(.06,.05),(0,.07)],S+V(.03,.02,0),(0,0,-35),7,crease=25)
    for a,e,t,r,b in((S,E1,.5,.078,'upperarm.*'),(S,E1,.75,.072,'upperarm.*'),(E1,W,.12,.07,'lowerarm.*'),(E1,W,.36,.069,'lowerarm.*'),(E1,W,.6,.063,'lowerarm.*'),(E1,W,.85,.055,'lowerarm.*')):m.lathe(b,'linen',[(r,-.028),(r*1.12,0),(r,.028)],a+(e-a)*t,(0,0,-90+(8 if t<.6 else -8)),8,crease=60)
    for a,e,t,r,b in((L,K,.32,.118,'upperleg.l'),(L,K,.88,.083,'upperleg.*'),(K,F,.3,.09,'lowerleg.*'),(K,F,.6,.075,'lowerleg.*')):m.lathe(b,'linen',[(r,-.03),(r*1.08,0),(r,.03)],(a+(e-a)*t)*(V(1,1,1)),(0,0,6),9,crease=60)
    m.sheet('lowerleg.*','silver',[[K+V(x*.07,.1-.06*abs(x),.12-.03*abs(x)) for x in(-1,0,1)],[K+V(x*.095,-.06,.14-.05*abs(x)) for x in(-1,0,1)],[K+V(x*.02,-.29,.1) for x in(-1,0,1)]],step=(4,4),thick=.025)
    # cold fire at her hands and feet, and rising round her
    for b,p in(('hand.*',V(*m.at_('hand.l'))+V(.06,0,0)),):m.ball(b,'cold',p,(.15,.15,.15),n=7)
    m.ball('foot.*','cold',F+V(0,-.06,.03),(.15,.2,.17),n=7)
    for s in(1,-1):
        g='foot.l' if s>0 else 'foot.r';upfire(m,g,(s*F[0],F[1]-.2,.03),(s*F[0],F[1]+.55,-.02),.38,'coldfire');upfire(m,'lowerarm.l' if s>0 else 'lowerarm.r',V(s*(W[0]+.2),W[1],0),V(s*(W[0]-.24),W[1],0),.3,'coldfire')
    m.lathe('hips','column',[(.34,.35),(.3,.9),(.32,1.6),(.36,2.5)],n=10)
    # the wings, folded back from two silver-shod shoulders: long pale primaries, a row of shorter ones, dark within
    Rt=[(.12,2.12,-.16),(.32,2.42,-.26)];lead=[(.32,2.44,-.26),(.5,2.2,-.55),(.62,1.6,-.95),(.58,.75,-1.5)];trail=[(.14,2.2,-.18),(.16,1.85,-.32),(.2,1.45,-.42),(.3,1.2,-.6)]
    L_,Tr=curve(np.array(lead),None,7),curve(np.array(trail),None,7);jag=lambda u:1-.12*(1-abs(((u*7)%1)-.5)*2)-.42*(1-u)**1.6
    m.tube(wa,'wingbone',[(.06,2.02,-.13),(.2,2.2,-.2),(.32,2.42,-.26)],[.045,.05,.05],6,smooth=2,both=True)
    up,lo=V(.32,2.44,-.26),V(.14,2.1,-.17)
    rows=[]
    for t in(0,.33,.66,1.):
        A_=up*(1-t)**1+0;r=[]
        for u in np.linspace(0,1,7):
            root=lo*(1-u)+up*u;tip=V(.2,1.28,-.5)*(1-u)**1.2+V(.56,.62,-1.5)*(1-(1-u)**1.2);bulge=V(.34*u+.05,.12*u,.05)*np.sin(t*PI)*.9;r.append(root*(1-t)+tip*t+bulge)
        rows.append(r)
    m.sheet(wa,'feather',rows,step=(14,8),thick=.02,rim=jag,both=True);m.sheet(wa,'coverts',[[p+V(.02,0,.012) for p in r] for r in [rows[0],[rows[0][i]*.6+rows[1][i]*.4+V(.03,.03,.0) for i in range(7)],[rows[1][i]*.8+rows[2][i]*.2+V(.02,.02,0) for i in range(7)]]],step=(12,4),thick=.012,rim=lambda u:1-.12*(1-abs(((u*8)%1)-.5)*2),both=True)
    m.tube(wa,'shaft',[up+V(.01,0,0),rows[1][-1]+V(.01,.01,0),rows[2][-1],rows[3][-1]],[.045,.04,.026,.004],5,both=True)
    m.lathe(wa,'wsilver',[(.05,-.06),(.085,-.02),(.075,.04),(.0,.06)],(.32,2.44,-.26),(-20,0,-15),6,both=True,crease=20)
    for to,r in(((.52,2.5,-.3),.045),((.34,2.62,-.42),.04),((.16,2.5,-.2),.04),((.42,2.56,-.12),.03)):m.tube(wa,'wsilver',[(.32,2.44,-.26),V(.32,2.46,-.26)*.45+V(*to)*.55+V(0,.03,0),to],[r,r*.8,.003],5,smooth=1,both=True)
def kyrcoat(m,name,skin,hair,silver,fa,fb,fc,linen):
    def plume(c):
        u=c.uv[:,0]*(7);x=abs(u%1-.5)*2;v=c.uv[:,1];o=mix(rgb(fb)[None],rgb(fa)[None],sm(.05,.7,v+.2*(c.uv[:,0]-.5)));g=fbm(c.P*V(40,10,10),2);o=o*(.78+.44*g)[:,None];o=mix(o,rgb(fc)[None],sm(.78,.98,x)*.75);return mix(o,clip(rgb(fa)*1.25,0,1)[None],sm(.1,.03,x)*.5)
    m.coat(name,skin=lambda c:mix(flesh(*skin)(c),rgb(skin[0])[None]*1.25,sm(.1,.9,c.N[:,2]*.6+c.N[:,1]*.3)*.5),hair=strands(*hair,30),helm=metal(*silver),silver=curls(metal(*silver),silver[1],[[(0,.35),(1,.15)],[(0,.62),(1,.42)],[(0,.88),(1,.73)]],.013,.6,False),wsilver=metal(*silver),dark=metal('3a2a28','120c0c'),bone=bone('8a8a7a','2a2a24'),pit=flat('0a0a10'),linen=curls(cloth(*linen),linen[1],[[(0,.33),(1,.36)],[(0,.68),(1,.64)]],.06,.6,False),wingbone=metal(fb,fc),shaft=metal(fa,fb),feather=plume,coverts=lambda c:mix(plume(c),rgb(fb)[None],sm(.9,.1,c.uv[:,1])*.45),
      eye=glowing('2a6ae0','a0d8ff'),cold=flat('0c5a66'),coldfire=fade(fire('0c6a78','2a98a4','063840'),tip=.5,root=.3),column=lambda c:rgb('0a3840')[None]*(sm(.45,.7,fbm(np.stack([np.arctan2(c.P[:,0],c.P[:,2])*4,c.P[:,1]*.7,c.P[:,1]*0],-1)+4,2))*sm(0,.3,c.uv[:,1])*sm(1,.55,c.uv[:,1])*.7)[:,None])
LIGHT=(('7ab0c0','42708a'),('9a8060','4c3824'),('7e7678','2c2628'),'c4d0d0','5a5878','3a3a56',('28424a','0e1a20'));DARK=(('7a98a8','3a4a68'),('241a22','0a0608'),('45433e','161412'),'26262c','121216','060608',('2c3a5a','0e1222'))
@boss('fjola','eydis')
def fjola():
    m=Mould('fjola',tris=2500,tex=1024,res=110);fallen(m,'wing.*','wing.*');kyrcoat(m,'fjola',*LIGHT);kyrcoat(m,'eydis',*DARK);m.kind(eye='glow',cold='halo',coldfire='light',column='light');m.fine(head=2);return m
@boss('svalna')
def svalna():
    m=Mould('svalna',like='valkyr',tris=2500,tex=1024,res=110);fallen(m,'wing_a.*','wing_a.*');kyrcoat(m,'svalna',*LIGHT);m.kind(eye='glow',cold='halo',coldfire='light',column='light');m.fine(head=2);return m
