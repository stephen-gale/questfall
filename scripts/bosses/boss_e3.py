from boss_e2 import *
# The stone and the sand of Ahn'Qiraj: Moam, an obsidian destroyer (a lion's body, a man's trunk, a winged golden head), and Ossirian, the hawk-headed
def obsid(a='1e1a3a',lit='4c4676',dark='07060f',n=9):
    """black volcanic glass, knapped: facets, each its own shade, bright along their edges"""
    a,l,d=rgb(a),rgb(lit),rgb(dark)
    def f(c):
        q=c.P/c.S*n;i=cells(q,'id');e=cells(q);g=fbm(q*.6+3,2);o=mix(d[None],a[None]*1.5,np.clip(i*.9+.5*(g-.4),0,1));o=mix(o,l[None],sm(.10,.03,e)*sm(.35,.75,i)*.75);return mix(o,d[None],sm(.05,.0,e)*sm(.4,.2,i)*.8)
    return f
def gold(a='a87418',d='3c1c06',n=7,red=None):
    """beaten gold, chased with curling lines (over `red` if there's one beneath)"""
    a,d=rgb(a),rgb(d);r=d if red is None else rgb(red)
    def f(c):
        A=np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1)/c.S*n;w=abs(fbm(A+7,2)-.5);k=sm(.03,.085,w) if red is None else sm(.055,.03,w);g=fbm(c.P/c.S*22,2);o=mix(r[None],a[None]*(.7+.65*g)[:,None],k);return mix(o,clip(a*1.7+.08,0,1)[None],sm(.62,.75,g)*k*.6)
    return f
@boss('moamm')
def moam():
    m=Mould('moamm',like='obsidian',tris=2400,res=140);m.grain=3.;s=m.skin;m.hold('upperarm.*',(0,0,-10));m.shift({'head':(0,.06,.04)})
    s(.035,1,'body')
    # the lion's barrel, haunches and chest
    m.run('barrel','glass',[(0,1.12,.02),(0,1.05,-.45),(0,1.12,-.98)],[.31,.27,.29]);m.ell('barrel','glass',(0,1.3,-.92),(.24,.18,.3));m.ell('hips','glass',(0,1.25,.04),(.29,.3,.26))
    m.cap('leg_fl_0','glass',(.23,1.05,.08),(.27,.62,.12),.17,.12);m.cap('leg_fl_1','glass',(.27,.62,.12),(.27,.2,.06),.115,.08);m.ell('leg_fl_2','glass',(.27,.1,.14),(.12,.1,.17))
    m.cap('leg_fr_0','glass',(-.23,1.05,.08),(-.27,.62,.12),.17,.12);m.cap('leg_fr_1','glass',(-.27,.62,.12),(-.27,.2,.06),.115,.08);m.ell('leg_fr_2','glass',(-.27,.1,.14),(.12,.1,.17))
    for q,x in(('l',1),('r',-1)):
        m.ell(f'leg_h{q}_0','glass',(x*.24,1.02,-1.02),(.17,.32,.28),(14,0,0));m.cap(f'leg_h{q}_0','glass',(x*.27,.85,-1.0),(x*.27,.52,-1.12),.15,.1);m.cap(f'leg_h{q}_1','glass',(x*.27,.52,-1.18),(x*.27,.18,-1.12),.1,.075);m.ell(f'leg_h{q}_2','glass',(x*.27,.1,-1.05),(.115,.1,.17))
        for i in(-1,0,1):
            for b,z in((f'leg_f{q}_2',.28),(f'leg_h{q}_2',-.91)):m.tube(b,'claw',[(x*.27+i*.07,.1,z-.04),(x*.27+i*.075,.09,z+.05),(x*.27+i*.08,.01,z+.13)],[.05,.042,.004],n=5,smooth=1)
        m.tube(f'leg_f{q}_1','band',[(x*.27+.125*np.sin(a),.25,.07+.125*np.cos(a)) for a in np.linspace(0,2*PI,9)],.075,n=4,flat=.5,up=(0,0,1) if 0 else (0,1,0),smooth=1) if 0 else m.lathe(f'leg_f{q}_1','band',[(.1,.17),(.13,.18),(.125,.25),(.135,.32),(.1,.33)],(x*.27,0,.07),n=9)
    # the man's trunk: broad shoulders, a cut belly, arms ending in claws
    m.ell('chest','glass',(0,2.0,-.0),(.32,.24,.2));m.ell('chest','glass',(.15,2.06,.08),(.17,.13,.14),both=True);m.ell('chest','glass',(.32,2.14,-.0),(.15,.13,.14),both=True);m.cap('spine','glass',(0,1.85,.02),(0,1.45,.02),.21,.2);m.cap('chest','glass',(0,2.15,0),(0,2.36,.03),.13,.12)
    m.cap('upperarm.*','glass',(.36,2.13,0),(.65,2.13,-.01),.12,.085);m.cap('lowerarm.*','glass',(.65,2.13,-.01),(.8,2.13,0),.08,.1);m.cap('lowerarm.*','glass',(.8,2.13,0),(1.0,2.13,0),.1,.065);m.ell('hand.*','glass',(1.1,2.12,.0),(.1,.055,.08))
    for q in(-.06,-.0,.06):m.tube('hand.*','claw',[(1.14,2.12,q),(1.24,2.1,q*1.3),(1.27,2.0,q*1.3)],[.034,.03,.004],n=5,smooth=1)
    m.tube('hand.*','claw',[(1.06,2.1,.07),(1.13,2.06,.15),(1.16,1.99,.15)],[.034,.028,.004],n=5,smooth=1)
    # his belt of gold, a buckle down the middle
    m.lathe('spine','band',[(.2,1.42),(.235,1.43),(.225,1.52),(.235,1.62),(.2,1.63)],(0,0,.02),n=14);m.box('spine','goldp',(0,1.52,.25),(.045,.12,.025));
    # the head: a golden cat's mask and a nemes falling to the breast, dark plumes behind
    H=V(0,2.46,.12);s(.013,.55,'head');m.ell('head','goldm',H,(.135,.15,.15));m.ell('head','goldm',H+(0,-.05,.13),(.085,.065,.09));m.ell('head','goldm',H+(0,.03,.14),(.045,.04,.08));m.ell('head','goldm',H+(.055,-.045,.17),(.045,.035,.04),both=True);m.ell('head','goldm',H+(0,-.13,.13),(.06,.03,.08));m.ell('head','maw',H+(0,-.095,.2),(.055,.02,.06),cut=True);m.ell('head','goldm',H+(.07,.07,.1),(.05,.02,.04),(0,0,-16),both=True)
    m.ball('head','eye',H+(.06,.035,.1),(.026,.014,.02),look=(.4,.05,.9),both=True,n=8,sit=.4);m.ball('head','claw',H+(0,.0,.2),(.028,.02,.02),n=8)
    for x in(.03,):m.tube('head','fang',[H+(x,-.07,.215),H+(x,-.125,.215)],[.012,.002],n=5,smooth=1,both=True)
    A=np.radians(np.linspace(62,298,9));rg=lambda y,r_,rz,z:[H+(r_*np.sin(a),y,z+rz*np.cos(a)) for a in A]
    m.sheet('head','nemes',[rg(.17,.07,.08,-.02),rg(.09,.17,.17,-.02),rg(-.06,.2,.18,-.03),rg(-.2,.24,.19,-.03),rg(-.34,.27,.2,-.02)],step=(14,6),thick=.035)
    m.sheet('head','nemes',[[H+(.13,-.06,.06),H+(.24,-.04,-.0)],[H+(.13,-.22,.13),H+(.27,-.22,.02)],[H+(.05,-.44,.19),H+(.2,-.42,.12)],[H+(.02,-.6,.18),H+(.07,-.58,.17)]],step=(3,6),thick=.035,both=True);m.tube('head','goldp',[H+(.15*np.sin(a),.125,.0+.16*np.cos(a)) for a in np.radians(np.linspace(-100,100,9))],.035,n=5,smooth=1)
    for y,z,l,up in((.17,-.02,.3,.75),(.06,-.16,.34,.25),(-.12,-.18,.36,.05)):
        for x in((0,) if z>-.1 else(-.09,.09)):d=nrm(V(x*1.5,up,-1.0 if up<.7 else -.25));m.tube('head','plume',[H+(x,y,z),H+(x,y,z)+d*l*.5+(0,.03,0),H+(x,y,z)+d*l],[.05,.065,.004],n=6,flat=.4,up=(1,0,0),smooth=2)
    # wings: a black arm, coverts in rows, and long gold-tipped feathers
    root,el,wr=V(.2,1.3,-.55),V(.62,1.42,-1.0),V(.98,2.62,-1.28)
    m.tube('wing.*','glass2',[root-(.1,0,0),(root+el)/2-(0,.12,0),el,(el+wr)/2+(.02,0,.05),wr],[.15,.14,.13,.1,.06],n=7,flat=.6,up=(1,0,.3),smooth=2)
    def feather(at,to,w,p,th=.02):
        at,to=V(*at),V(*to);d=nrm(to-at);sd=nrm(np.cross(d,V(1,0,.35)));L=np.linalg.norm(to-at);R=[]
        for t,k in((0,.55),(.3,1),(.72,1.05),(.9,.8),(1,.06)):R.append([at+d*L*t+sd*w*k*q+V(.02*(1-q*q),0,0) for q in(-1,0,1)])
        m.sheet('wing.*',p,R,step=(2,4),thick=.001)
    N=13
    for i in range(N):  # (from the elbow up the hand, then the longest off its top)
        t=i/(N-1);at=el*(1-t)+wr*t+(0,-.02,-.02);a=np.radians(-62+86*t);L=.55+1.0*t**.8;feather(at,at+V(.12+.3*t,np.sin(a)*L,-np.cos(a)*L),.085+.02*t,'feather')
    for i in range(11):
        t=i/10;at=el*(1-t)+wr*t+(.045,.0,.03);a=np.radians(-66+80*t);L=.34+.32*t;feather(at,at+V(.1+.1*t,np.sin(a)*L,-np.cos(a)*L),.08,'covert')
    for i in range(7):
        t=i/6;at=root*(1-t)+el*t+(.05,.1,0);feather(at,at+V(.1,-.42,-.1-.12*t),.085,'covert')
    # the tail: long, jointed, a spear's head on it
    m.tube('tail_0','tail',[(0,1.22,-1.12),(0,1.36,-1.32),(0,1.34,-1.52)],[.1,.075,.06],n=6,smooth=2);m.tube('tail_1','tail',[(0,1.34,-1.5),(0,1.18,-1.8),(0,.92,-2.15),(0,.68,-2.5)],[.06,.052,.045,.04],n=6,smooth=2);m.tube('tail_1','claw',[(0,.7,-2.47),(0,.63,-2.58),(0,.46,-2.85)],[.035,.1,.004],n=4,flat=.8,smooth=1)
    m.coat('moamm',glass=obsid(n=15),glass2=obsid(n=14),claw=obsid('14122a','5c5684',n=12),tail=lambda c:mix(obsid(n=12)(c),rgb('06050c')[None],sm(.7,.95,abs(((c.uv[:,1]*7)%1)-.5)*2)*.7),band=gold(red='6c1c08',n=20),goldp=gold(n=12),goldm=gold('a8782a','3c1c06',n=11),nemes=lambda c:mix(gold('b88420',red='7c200a',n=16)(c),rgb('c89a30')[None],np.maximum(sm(.86,.92,c.uv[:,1]),sm(.86,.93,abs(c.uv[:,0]*2-1)))),plume=blade('14122a','1c1836','50487c',ridge=.6),maw=flat('1c0604'),fang=bone(),eye=ember('3080d0','90d0ff'),
        feather=lambda c:fth(c),covert=quill('16132c','2c2850',shaft='4c4676',tip_at=.8))
    def f(c,col):
        k=c.m('goldm');col=shadeby(col,k*line(c,[H+(.0,.06,.2),H+(.05,.075,.17),H+(.12,.1,.08)],.013),.8);col=shadeby(col,k*spot(c,H+(.06,.035,.13),(.045,.03,.05)),.8);col=shadeby(col,k*line(c,[H+(0,-.02,.24),H+(.0,-.07,.24),H+(.06,-.09,.21)],.009),.8)
        for y in(-.05,-.03):col=shadeby(col,k*line(c,[H+(.06,y,.21),H+(.12,y+.02,.13)],.006),.6)
        g=c.m('glass');P=c.P
        for y in(1.72,1.82):col=shadeby(col,g*line(c,[(0,y,.24),(.16,y+.03,.2)],.012),.7)
        col=shadeby(col,g*line(c,[(0,1.95,.24),(.12,1.94,.23),(.27,2.02,.15)],.016),.75);return shadeby(col,g*line(c,[(0,1.7,.24),(0,2.12,.23)],.01),.7)
    m.over(f);m.lift.update(feather=.5,covert=.5);m.fine(head=1.9);m.kind(eye='glow');return m
def fth(c):
    u,v=c.uv.T;k,b,g=rgb('100c1c'),rgb('3c1c20'),rgb('c89a2c');n=fbm(np.stack([u*3,v*9,v*0],-1),2);o=mix(k[None],b[None],sm(.25,.55,v+.2*(n-.5)));o=mix(o,g[None]*(.75+.5*n)[:,None],sm(.6,.72,v+.15*(n-.5)+.1*abs(u*2-1)));o=o*(1-.35*sm(.6,1,abs(u*2-1)))[:,None];o=mix(o,rgb('e8cc70')[None],sm(.12,.04,abs(u*2-1))*sm(.5,.8,v)*.7);return o*(1-.25*sm(.75,1,abs(np.sin((v*22+abs(u-.5)*5)))))[:,None]

@boss('ossiriann')
def ossirian():
    m=Mould('ossiriann',like='anubisath',tris=1650,res=135);m.grain=2.5;s=m.skin;m.hold('upperarm.*',(0,0,-6));m.hold('hand.*',(0,0,8));m.shift({'upperarm.*':(.08,.08,0),'head':(0,.04,.12)})
    s(.028,1,'body')
    m.ell('chest','blue',(0,1.82,.0),(.42,.26,.23));m.ell('chest','blue',(.18,1.84,.1),(.2,.15,.13),both=True);m.ell('chest','blue',(0,1.6,.02),(.31,.24,.2));m.cap('spine','blue',(0,1.5,.02),(0,1.25,.0),.24,.24);m.ell('hips','blue',(0,1.05,0),(.28,.18,.2))
    m.ell('upperarm.*','blue',(.52,1.92,.03),(.2,.18,.18));m.cap('upperarm.*','blue',(.55,1.89,.03),(.86,1.89,.02),.145,.11);m.cap('lowerarm.*','blue',(.86,1.89,.02),(1.02,1.89,.03),.11,.135);m.cap('lowerarm.*','blue',(1.02,1.89,.03),(1.3,1.89,.04),.135,.08)
    m.ell('hand.*','blue',(1.36,1.88,.04),(.11,.06,.1))
    for i,q in enumerate((-.075,-.025,.025,.075)):m.tube('hand.*','blueh',[(1.41,1.89,.04+q),(1.52,1.88,.04+q*1.2),(1.55,1.8,.04+q*1.2)],[.036,.036,.026],n=5,smooth=1);m.tube('hand.*','talon',[(1.545,1.81,.04+q*1.2),(1.56,1.76,.04+q*1.2),(1.54,1.7,.04+q*1.2)],[.024,.02,.003],n=4,smooth=1)
    m.tube('hand.*','blueh',[(1.32,1.86,.1),(1.4,1.83,.17),(1.46,1.78,.17)],[.042,.036,.02],n=5,smooth=1)
    m.cap('upperleg.*','leg',(.18,1.05,0),(.245,.56,.03),.14,.115);m.cap('lowerleg.*','leg',(.25,.54,.02),(.25,.2,-.03),.12,.095)
    # his neck and the hawk's head: a flat crown, a hooked black beak
    m.cap('chest','blue',(0,1.95,.02),(0,2.1,.14),.16,.13)
    H=V(0,2.16,.2);s(.012,.5,'head');m.ell('head','blueface',H,(.135,.15,.17));m.ell('head','blueface',H+(0,.05,.03),(.14,.09,.15));m.cap('head','blueface',H+(0,-.12,-.05),H+(0,-.2,-.1),.12,.13);m.ell('head','blueface',H+(.08,.055,.1),(.06,.028,.08),(0,20,-14),both=True)
    m.tube('head','beak',[H+(0,.02,.1),H+(0,.035,.19),H+(0,.0,.29),H+(0,-.075,.335),H+(0,-.13,.31)],[.072,.07,.052,.03,.004],n=7,smooth=3);m.tube('head','beak',[H+(0,-.045,.1),H+(0,-.06,.2),H+(0,-.075,.27)],[.065,.05,.008],n=6,smooth=2)
    m.ball('head','eye',H+(.09,.02,.1),(.042,.024,.026),look=(.65,.0,.75),both=True,n=8,sit=.42)
    # the pleated stole: from the brow's sides over his shoulders to the waist, chains of gold along it
    for x0,x1,p in((.15,.4,'linen'),):
        path=[(1.52,.24),(1.72,.31),(1.92,.29),(2.1,.2),(2.2,.02),(2.12,-.17),(1.95,-.25),(1.74,-.26)]
        m.sheet('chest',p,[[(x0+(x1-x0)*t+(.03 if y>1.9 else 0)*(t-.5),y-.12*t**2*(y>1.95),z-.07*t*t*np.sign(z)) for t in(0,.33,.66,1)] for y,z in path],step=(6,12),thick=.045,both=True)
        for t in(0,1):m.tube('chest','chain',[(x0+(x1-x0)*t+(.03 if y>1.9 else 0)*(t-.5),y-.12*t**2*(y>1.95)+.012,z-.07*t*t*np.sign(z)+.012*np.sign(z)) for y,z in path],.027,n=4,smooth=1,both=True)
    m.sheet('head','linen',[[H+(.1,.13,.05),H+(.08,.15,-.1)],[H+(.155,-.0,.03),H+(.18,.0,-.14)],[H+(.17,-.17,.02),H+(.25,-.14,-.16)]],step=(3,4),thick=.03,both=True)
    m.tube('chest','chain',[(.14*np.sin(a),1.96-.12*np.cos(a),.23+.03*np.cos(a)) for a in np.linspace(-1.7,1.7,7)],.026,n=5,smooth=1);m.ball('chest','jewel',(0,1.8,.29),(.055,.07,.03),n=9)
    # the disc of the sun behind his head, between two golden horns, and its light
    D=V(0,2.36,-.19);m.lathe('chest','disc',[(0,.028),(.15,.028),(.17,.02)],D,(76,0,0),n=16);m.lathe('chest','disc',[(.17,-.02),(.15,-.028),(0,-.028)],D,(76,0,0),n=16)
    e=eul((-14,0,0));m.tube('chest','chain',[D+e@V(.185*np.sin(a),.185*np.cos(a),0) for a in np.linspace(0,2*PI,17)],.03,n=5,smooth=1)
    m.tube('chest','horn',[D+(.13,-.2,.0),D+(.24,-.1,.0),D+(.28,.06,.0),D+(.25,.26,.03),D+(.29,.44,.05),D+(.31,.62,.06)],[.045,.055,.05,.038,.025,.003],n=6,smooth=2,both=True)
    for i in range(14):
        a=2*PI*i/14+.1;L=.62 if i%2 else .42;d=e@V(np.sin(a),np.cos(a),0);sd=e@V(np.cos(a),-np.sin(a),0);o=D+(0,0,-.05);m.sheet('chest','rays',[[o+d*.16-sd*.035,o+d*.16+sd*.035],[o+d*L*.5-sd*.05,o+d*L*.5+sd*.05],[o+d*L-sd*.02,o+d*L+sd*.02]],step=(2,3),thick=.001)
    m.ball('chest','aura',D+(0,0,.0),(.42,.42,.02),(-14,0,0),n=12)
    # feathers down the backs of his arms
    for b,x0,x1,L0,L1,k in(('upperarm.*',.5,.84,.3,.44,6),('lowerarm.*',.8,1.26,.48,.24,8)):
        for i in range(k):
            t=(i+.5)/k;x=x0+(x1-x0)*t;L=L0+(L1-L0)*t;sd=V(.066,0,0);d=nrm(V(.35 if b[0]=='u' else .12,-.12,-1.));at=V(x,1.92,-.06);m.sheet(b,'feather',[[at-sd*.7,at+(0,.015,0),at+sd*.7],[at+d*L*.6-sd,at+d*L*.6+(0,.02,0),at+d*L*.6+sd],[at+d*L-sd*.12,at+d*L,at+d*L+sd*.12]],step=(2,4),thick=.001)
    # bands on the arms; the glyphed belt; linen kilt and its apron
    for b,x,r_ in(('upperarm.*',.72,.16),('lowerarm.*',1.24,.115)):m.tube(b,'glyph',[(x,1.89+r_*np.cos(a),.03+r_*np.sin(a)) for a in np.linspace(0,2*PI,11)],.045,n=4,flat=.35,up=(0,0,1) if 0 else (1,0,0),smooth=1) if 0 else m.sheet(b,'glyph',[[(x-.05,1.89+r_*np.cos(a),.03+r_*np.sin(a)) for a in np.linspace(0,2*PI,11)],[(x+.05,1.89+r_*.95*np.cos(a),.03+r_*.95*np.sin(a)) for a in np.linspace(0,2*PI,11)]],step=(12,1),thick=.03)
    m.sheet('spine','belt',[[(.29*np.sin(a),1.46+.02*np.cos(a),.0+.27*np.cos(a)) for a in np.linspace(-PI,PI,13)],[(.3*np.sin(a),1.36,.0+.275*np.cos(a)) for a in np.linspace(-PI,PI,13)],[(.3*np.sin(a),1.26-.03*np.cos(a),.0+.28*np.cos(a)) for a in np.linspace(-PI,PI,13)]],step=(18,2),thick=.04)
    w=lambda a:1+.05*np.sin(a*9)
    m.sheet('hips','kilt',[[(.27*np.sin(a),1.3,.25*np.cos(a)) for a in np.linspace(-PI,PI,25)],[(.4*np.sin(a)*w(a),1.05,.32*np.cos(a)*w(a)) for a in np.linspace(-PI,PI,25)],[(.47*np.sin(a)*w(a),.68+.05*np.cos(a),.38*np.cos(a)*w(a)) for a in np.linspace(-PI,PI,25)]],step=(26,3),thick=.025)
    m.sheet('hips','apron',[[(x,1.29,.3-abs(x)*.3) for x in(-.1,0,.1)],[(x*1.9,1.0,.36-abs(x)*.45) for x in(-.1,0,.1)],[(x*2.2,.7,.41-abs(x)*.6) for x in(-.1,0,.1)],[(x*1.7,.62,.41-abs(x)*.5) for x in(-.1,0,.1)]],step=(6,6),thick=.025)
    # legs bound in gilt straps, great sandals on thick soles
    for b,y0,y1,r0,r1 in(('lowerleg.*',.52,.42,.14,.135),('lowerleg.*',.42,.28,.135,.12)):
        for sg in(1,-1):m.tube(b,'strap',[(.25+r0*1.02*np.sin(a),(y0+y1)/2+sg*(y0-y1)*.5*np.cos(a),.0+r0*1.02*np.cos(a)) for a in np.linspace(0,2*PI,11)],.032,n=4,flat=.45,smooth=1)
    m.tube('lowerleg.*','strap',[(.25+.15*np.sin(a),.57,.02+.15*np.cos(a)) for a in np.linspace(0,2*PI,11)],.036,n=5,smooth=1)
    m.box('foot.*','sole',(.27,.035,.08),(.13,.035,.27),(0,8,0),bevel=.3);m.tube('foot.*','sandal',[(.25,.22,-.05),(.25,.13,-.04),(.265,.12,.1),(.28,.09,.26),(.285,.075,.33)],[.1,.115,.12,.11,.06],n=8,flat=.85,smooth=2)
    for q in(-.07,-.02,.03,.075):m.ball('toes.*','toe',(.285+q,.09,.315-abs(q)*.4),(.028,.026,.045),n=6)
    B,Bd,Bl=rgb('0c4c94'),rgb('062450'),rgb('2090b8');G=rgb('9c7420')
    m.coat('ossiriann',blue=skinned(B,Bd,pores=16,k=.5),blueh=ramp((-.8,Bd),(.6,Bl*.8)),blueface=skinned(B*.95,Bd,pores=20),beak=ramp((0,'101c38'),(1,'04060e'),by='v'),talon=bone('8c8468','2c2820'),eye=ember('30e8e0','b0fff0'),leg=skinned('28406c','121c38',pores=14,k=.7),
        linen=lambda c:mix(rgb('8c8478')[None],rgb('c8c0b0')[None],sm(.2,.8,abs(((c.uv[:,0]*4)%1)-.5)*2)*(.6+.6*fbm(c.P*8))),chain=lambda c:mix(rgb('4c300a')[None],G[None]*1.25,sm(.15,.7,abs(np.sin(c.uv[:,1]*PI*26+c.uv[:,0]*3)))),disc=lambda c:mix(rgb('a02c08')[None],rgb('c85414')[None],fbm(c.P*9)),horn=bone('b88a28','6c4410'),jewel=gem_('0c8c84'),rays=fade(fire('c87818','ffe0a0','702004'),tip=.35),aura=flat('5c300c'),
        feather=quill('0c4684','8c1418',shaft='1c80a8',tip_at=.84),glyph=glyph(G),belt=glyph(G),kilt=lambda c:mix(mix(rgb('6c5c44')[None],rgb('c0b8a4')[None],sm(.1,.9,.5+.5*np.sin(c.uv[:,0]*2*PI*9+1.2))*(.7+.5*fbm(c.P*6))*sm(1.25,.4,c.uv[:,1])+.1),G[None]*.85,sm(.93,.95,c.uv[:,1])),
        apron=lambda c:apr(c,G),strap=metal('6c5420','2c1c08',k=.7),sole=stone('6c5c3c','342a18'),sandal=lambda c:mix(rgb('5c4c24')[None],rgb('20180a')[None],sm(.75,.95,abs(((c.uv[:,1]*5)%1)-.5)*2)*.8+.4*sm(.4,.7,fbm(c.P*9))),toe=skinned('6c5c30','342810'))
    def f(c,col):
        P=c.P=c.P-V(0,.12,0)*(c.P[:,1:2]>1.05);x=abs(P[:,0]);y=P[:,1];z=P[:,2];k=c.m('blue');n=fbm(np.stack([x,y,z],-1)*5,2);col=mix(col,Bl[None],k*sm(.35,.9,c.N[:,1]*.6+c.N[:,2]*.5+.5*(n-.4))*.6)
        for p_ in([(0,1.93,.3),(.2,1.72,.24),(.33,1.8,.16)],[(0,1.58,.24),(.2,1.6,.2)],[(0,1.7,.25),(.17,1.71,.21)],[(0,1.9,.26),(0,1.45,.25)],[(.16,1.65,.2),(.18,1.45,.2)]):col=shadeby(col,k*line(c,p_,.012),.65)
        gl=sm(.016,.007,abs(np.sin(x*8+1.5*np.sin(y*7))*.12+(z-.02)*1.-.05*np.sin(x*21)))*(x>.45)+sm(.014,.006,abs(x-.13-.08*np.sin(y*9)))*(z<-.05)*(x<.4);col=mix(col,(G*1.15)[None],np.clip(k*gl,0,1)*.8)
        q=c.m('blueface');col=mix(col,(Bl*1.1)[None],q*sm(.3,.9,c.N[:,1])*.7);col=shadeby(col,q*np.maximum(spot(c,H+(.1,.015,.12),(.07,.04,.08)),line(c,[H+(.1,-.0,.14),H+(.12,-.09,.06)],.016)),.8);return col
    m.over(f);taller(m,(0,0),(.15,.15),(1.0,1.12),(4,4.12));m.fine(head=1.9);m.kind(eye='glow',rays='light',aura='halo');return m
def glyph(G):
    def f(c):
        u,v=c.uv.T;k=max(4,round(16));s_=u*k;i=np.floor(s_);x=s_-i;y=(v-.5)*1.3+.5;h=_hh(i);a=abs(x-.5);b=abs(y-.5);p=np.where(h<.33,abs(np.maximum(a,b)-.28),np.where(h<.66,np.minimum(abs(a-.2)+(b>.3),abs(b-.26)+(a>.25)),abs(a+b-.3)));o=mix(rgb('0c4c40')[None],rgb('1c8068')[None],fbm(c.P*9));o=mix(o,(G*1.2)[None],sm(.075,.04,p)*(b<.36));return mix(o,G[None]*(.8+.5*fbm(c.P*20,2))[:,None],sm(.36,.39,abs(v-.5)))
    return f
def _hh(i):return np.mod(np.sin(i*12.9898)*43758.5453,1)
def apr(c,G):
    u,v=c.uv.T;a=abs(u*2-1);s_=abs(((v*3.2-a*.9)%1)-.5)*2;o=mix(rgb('4c4a1c')[None],rgb('8c8440')[None],sm(.2,.9,s_)*(.5+.7*fbm(c.P*7)));return mix(o,G[None],np.maximum(sm(.84,.88,a),sm(.93,.96,v)))
