from mould import *
from boss_b0 import *
from boss_b0 import _ROCK
# Theradras, Dimensius, M'uru and Entropius, Kologarn
def framed(m,b,rim_,face_,outline,at,rot=(0,0,0),thick=.05,k=.8,both=False,bow=0.,c=None):
    """a plate with a metal rim: the shape in one paint, the same smaller laid over in another"""
    O=np.array(outline,float);c=O.mean(0) if c is None else V(*c);m.plate(b,rim_,O,at,rot,thick,both,bow=bow);f=eul(rot)@V(0,0,thick*.35);m.plate(b,face_,c+(O-c)*k,V(*at)+f,rot,thick,both,bow=bow)
def edgy(face,rim,k=.1,n=40):
    """a sheet's paint: `rim` all round it, `face` within"""
    f0,r0=(x if callable(x) else flat(x) for x in(face,rim))
    def f(c):e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(c.uv[:,1]*1.5,1-c.uv[:,1]));o=mix(f0(c),r0(c),sm(k,k*.85,e));return mix(o,rgb('100808')[None],sm(k*.14,0,abs(e-k*1.05))*.8)
    return f
@boss('theradris')
def theradris():
    m=Mould('theradris',like='theradris',tris=3300,tex=1024,res=125);s=m.skin;E=m.ell
    m.shift({'hips':(0,.2,0),'chest':(0,.06,0),'lowerleg.*':(.04,-.1,0),'foot.*':(0,-.1,0),'upperarm.*':(.2,.02,-.06),'lowerarm.*':(.07,0,0),'wrist.*':(.05,0,0),'head':(0,.04,0)});m.hold('upperarm.*',(0,-6,-4));m.hold('lowerarm.*',(0,-22,16));u=m.at_('upperarm.l');w=m.at_('wrist.l')
    s(.04,2.1,'body')
    E('spine','skin',(0,.93,.1),(.55,.46,.5));E('spine','skin',(0,.78,.2),(.46,.3,.42));E('hips','skin',(0,.6,-.02),(.44,.2,.36));E('chest','skin',(0,1.32,-.02),(.43,.24,.32));E('chest','skin',(.2,1.26,.2),(.22,.17,.18),(0,14,0),both=True);E('chest','skin',(.36,1.4,-.06),(.17,.15,.17),both=True)
    m.run('upperleg.*','skin',[(.24,.62,.02),(.27,.42,.04)],[.23,.18]);m.run('lowerleg.*','skin',[(.27,.42,.04),(.26,.2,.02)],[.17,.13]);E('foot.*','skin',(.26,.2,.06),(.14,.07,.18))
    m.run('upperarm.*','skin',[u,(u+m.at_('lowerarm.l'))/2,m.at_('lowerarm.l')],[.15,.13,.1]);m.run('lowerarm.*','skin',[m.at_('lowerarm.l'),w],[.105,.085]);E('hand.*','skin',w+(.08,-.01,.0),(.1,.055,.095))
    for i in range(4):z=(i-1.5)*.05;m.run('hand.*','skin',[w+(.15,0,z),w+(.24,-.02,z*1.2),w+(.29,-.07,z*1.3)],[.03,.026,.02]);m.tube('hand.*','nail',[w+(.285,-.055,z*1.3),w+(.33,-.13,z*1.35)],[.02,.003],n=5,smooth=1)
    m.run('hand.*','skin',[w+(.05,-.03,.08),w+(.13,-.07,.14)],[.032,.024]);m.tube('hand.*','nail',[w+(.125,-.065,.135),w+(.17,-.12,.15)],[.02,.003],n=5,smooth=1)
    # her other two arms, held up behind
    A=[(.3,1.45,-.16),(.62,1.66,-.2),(.94,1.86,-.12),(1.2,1.98,-.02)];m.chain('up*',A,'chest');m.sway('up0*',(5,0,5),1);m.sway('up1*',(6,4,6),1,.8);m.run('up*+','skin',A[:3]+[(1.08,1.92,-.07)],[.15,.12,.1,.075]);E('up2*','skin',(1.14,1.95,-.04),(.1,.07,.08))
    for i in range(3):q=V(1.2,1.99+(i-1)*.03,-.02+(i-1)*.055);m.run('up2*','skin',[q,q+V(.08,.03,.02),q+V(.14,0,.05)],[.03,.026,.018]);m.tube('up2*','nail',[q+V(.135,.005,.045),q+V(.18,-.04,.08)],[.019,.003],n=5,smooth=1)
    d=nrm(V(*A[2])-V(*A[1]));c0=V(*A[2])+d*.02
    sleeve(m,'up2*','gold',c0-d*.09,c0+d*.09,[(0,.09),(.02,.155),(.18,.16),(.24,.14),(.76,.14),(.82,.16),(.98,.155),(1,.09)],n=8)
    for a in(0,75,-75):t=np.radians(a);f=nrm(np.cross(d,V(0,1,0)));f=f if f[2]>0 else -f;g=np.cross(f,d);q=f*np.cos(t)+g*np.sin(t);m.ball('up2*','gem',c0+q*.145,(.06,.05,.035) if not a else (.042,.036,.028),look=tuple(q),n=8)
    m.tube('up2*','ice',[c0+V(-.02,.02,-.1),c0+V(-.18,.2,-.32),c0+V(-.52,.42,-.62)],[.05,.055,.004],n=4,flat=.6,smooth=2,both=False);m.tube('up1*','ice',[V(.7,1.72,-.26),V(.6,1.86,-.42),V(.36,1.96,-.66)],[.035,.04,.004],n=4,flat=.6,smooth=2)
    # the head: two faces on it, one merry, one tusked and cross
    H=m.at_('head')+V(0,.06,.08);h=lambda x,y,z:tuple(H+V(x,y,z));s(.012,1.1,'head');m.cap('chest','skin',(0,1.42,.04),h(0,-.02,-.02),.18,.17);E('head','skin',h(0,.1,-.02),(.17,.18,.17))
    for a in(-36,36):
        M=eul((0,a,0));f=lambda x,y,z:tuple(H+M@V(x,y,z));R=lambda *r:(r[0],a+r[1],r[2]) if len(r)>1 else (r[0],a,0);E('head','skin',f(0,.04,.09),(.115,.13,.1),(0,a,0));E('head','skin',f(0,-.055,.11),(.085,.05,.07),(0,a,0));E('head','skin',f(0,.105,.165),(.095,.022,.03),(0,a,0));E('head','skin',f(0,.045,.19),(.03,.028,.03));m.ell('head','skin',f(.065,.02,.15),(.036,.034,.03));m.ell('head','skin',f(-.065,.02,.15),(.036,.034,.03));E('head','maw',f(0,-.03,.19),(.055,.02 if a<0 else .014,.04),(0,a,0),cut=True)
        for x in(-.045,.045):E('head','sock',f(x,.07,.185),(.028,.018,.025),cut=True);m.ball('head','eye',f(x,.07,.165),(.02,.013,.012),look=tuple(M@V(x*2,0,1)),n=6)
        m.ball('head','jewel',f(0,.135,.185),(.03,.024,.016),look=tuple(M@V(0,.2,1)),n=6)
        for x in(-.05,.05):m.tube('head','tusk',[f(x,-.07,.15),f(x*1.3,-.05,.23),f(x*1.5,.05,.27)],[.02,.018,.003],n=5,smooth=2) if a>0 else None
        for x in(-.03,0,.03):m.ball('head','tooth',f(x,-.02,.185),(.013,.009,.008),n=5)
    # hair: a great tuft tied up and blown back, a tail of it down between the shoulders
    s(.02,1.0,'hair');m.run('head','hair',[h(0,.2,0),h(0,.36,-.06),h(0,.5,-.2)],[.12,.17,.13]);m.run('head','hair',[h(0,.4,-.16),h(0,.3,-.34),h(0,.1,-.42)],[.15,.13,.07])
    R_=np.random.RandomState(3)
    for i in range(16):a=(i/15-.5)*2.5;q=V(*h(np.sin(a)*.1,.44+.05*np.cos(a),-.02-.1*(i%3)));d_=nrm(V(np.sin(a)*.7,1.0,-.35-.35*(i%3)));m.tube('head','hair',[q-d_*.05,q+d_*.11,q+d_*(.2+.09*R_.rand())],[.05,.045,.004],n=4,flat=.45,smooth=1)
    for i in range(11):t=i/10;q=V(*h((R_.rand()-.5)*.16,.42-.34*t,-.3-.14*t));m.tube('head','hair',[q,q+V((R_.rand()-.5)*.08,-.05,-.12),q+V((R_.rand()-.5)*.14,-.2,-.17)],[.05,.045,.004],n=4,flat=.5,smooth=1)
    m.tube('head','gold',[h(np.sin(a)*.175,.15+.05*abs(np.sin(a)),-.02+np.cos(a)*.165) for a in np.radians(np.linspace(70,290,8))],.026,n=5,flat=.6,up=(0,0,1),smooth=1);[m.ball('head','gem',h(x_*.18,.19,-.02),(.045,.04,.025),look=(x_,0,.1),n=8) for x_ in(1,-1)]
    m.tube('chest','ice',[(.14,1.55,-.24),(.22,1.8,-.42),(.3,2.2,-.56)],[.045,.055,.004],n=4,flat=.6,smooth=2)
    # a hide across the breast, its jewel and fringe; a skirt of yellow feathers; bangles, armbands, skulls
    P=lambda y,k_,a0,a1,n=9:[(np.sin(a)*.44*k_,y+.05*np.cos(a)*0,.0+np.cos(a)*.37*k_) for a in np.radians(np.linspace(a0,a1,n))]
    m.sheet('chest','fur',[P(1.42,.97,-100,100),P(1.3,1.12,-100,100),P(1.15,1.1,-100,100)],thick=.03,step=(16,3),rim=lambda t:1-.22*abs(np.sin(t*13))-.12*sm(.16,.0,abs(t-.5)));m.sheet('chest','fur',[P(1.42,-.97,-85,85),P(1.33,-1.0,-85,85),P(1.24,-1.0,-85,85)],thick=.03,step=(12,2))
    m.ball('chest','gem',(0,1.27,.44),(.065,.065,.04),look=(0,0,1),n=10);m.tube('chest','bone_',[(np.sin(a)*.07,1.27+np.cos(a)*.07,.43) for a in np.linspace(0,2*PI,9)],.015,n=4,smooth=1)
    for x in(-.05,0,.05):m.tube('chest','fur',[(x*.5,1.21,.45),(x,1.14,.47),(x*1.3,1.05,.47)],[.03,.026,.004],n=4,flat=.5,smooth=1)
    for i in range(9):a=np.radians(-64+16*i);m.sheet('hips','plume',[[(np.sin(a+q)*.44,.64,.04+np.cos(a+q)*.44) for q in(-.13,0,.13)],[(np.sin(a+q)*.5,.54,.04+np.cos(a+q)*.5) for q in(-.13,0,.13)],[(np.sin(a+q)*.52,.42+.06*abs(np.sin(a)),.04+np.cos(a+q)*.52) for q in(-.1,0,.1)]],thick=.015,step=(2,3),rim=lambda t:.7+.3*np.sin(t*PI))
    m.sheet('hips','loin',[[(x,.68,-.38) for x in(-.3,0,.3)],[(x*.6,.55,-.4) for x in(-.3,0,.3)],[(x*.25,.4,-.33) for x in(-.3,0,.3)]],thick=.02,step=(4,3))
    e=m.at_('lowerarm.l')
    for q in(.08,.19):m.tube('lowerarm.*','bone_',[e+V(q+.02*np.cos(a*2),np.cos(a)*.155,np.sin(a)*.155) for a in np.linspace(0,2*PI,7)],[.026]*7,n=5,smooth=1)
    for z in(-.07,.06):skull(m,'lowerarm.*',e+V(.0,.17,z),(-.3,1,.2),.06,n=7)
    sleeve(m,'upperarm.*','vine',u+V(.12,0,0),u+V(.2,0,0),[(0,.12),(.1,.15),(.9,.145),(1,.11)],n=9)
    # clogs of planks, bark at the knees
    m.box('foot.*','wood',(.26,.12,.05),(.2,.055,.2),(0,0,0),(1.05,1.05),.1,both=False);m.box('foot.*','wood',(.26,.04,.05),(.13,.05,.13),(0,0,0),(1.15,1.15),.1)
    for q in(.08,-.08):m.box('foot.*','gold',(.26+q,.13,.05),(.014,.06,.206),bevel=.1)
    m.box('lowerleg.*','wood',(.3,.4,.2),(.1,.1,.03),(-18,12,8));m.box('lowerleg.*','wood',(.44,.37,.08),(.03,.09,.09),(0,0,14));spike(m,'lowerleg.*','bone_',(.33,.42,.22),(.38,.47,.34),.025,5)
    sk=cracked('8a8c7c','3a3c32',n=5.5,w=.045,edge=.45,k=.55,wander=.7)
    m.coat('theradris',skin=lambda c:sk(c)*(1.05-.2*sm(.3,.7,fbm(c.P*5+3,3)))[:,None],nail=flat('1c4a44','0c2422'),gold=metal('a8781c','402406',lit=1.25),gem=lambda c:mix(rgb('06201c')[None],rgb('5ca888')[None],sm(.25,1,c.L[:,2])*.4+sm(.4,.1,np.hypot(c.L[:,0]-.2,c.L[:,1]-.4))),ice=lambda c:mix(rgb('4a8480')[None],rgb('c4e4e0')[None],sm(0,1,c.uv[:,1])*.7+.3*(c.N[:,1]>.2)),maw=flat('2a1010'),sock=flat('10281c'),eye=flat('30f090'),jewel=flat('10a870','40f0b0'),tusk=flat('6ca8a4','c0dcd8'),tooth=flat('c8c8b0'),hair=fur('70421a','2c1606',k=.8,way=(.3,1,.3),fine=26),fur=fur('70481c','241004',k=.9,way=(1,.3,1),fine=20),bone_=bone('c0a860','6a4a18'),plume=lambda c:mix(rgb('a09020')[None],rgb('2c2c0c')[None],np.maximum(sm(.05,.02,abs(c.uv[:,0]-.5)),sm(.86,.97,c.uv[:,1]))),loin=cloth('501c08','200802',fold=.5),vine=cracked('2c4a1c','0c1608',n=9,w=.06),wood=wood('6e4a1e','241204',n=8),skull=skullbone('8c6c40','2c1408') if 0 else skullbone())
    m.kind(eye='glow',jewel='glow');count(m);m.fine(head=1.8);return m
# ---- the void: Dimensius, Entropius, M'uru
def dusk(a='0a0818',edge='3010a0',spark='c8b8ff',at=-.1):
    """black that takes no light but at its lower edges; a few sparks deep in it"""
    a,e,s=map(rgb,(a,edge,spark))
    def f(c):k=sm(at,-.95,c.N[:,1])*.75+sm(.62,.75,fbm(c.P/c.S*7,3))*.35;o=mix(a[None],e[None],clip(k,0,1));return mix(o,s[None],sm(.05,.025,cells(c.P/c.S*26,'near'))*sm(.55,.6,noise(c.P/c.S*9))*.8)
    return f
@boss('dimensius')
def dimensius():
    m=Mould('dimensius',like='voidwalker',tris=3400,tex=1024,res=120);s=m.skin;E=m.ell;m.shift({'chest':(0,.08,0),'upperarm.*':(.17,0,-.02),'lowerarm.*':(.03,0,0)});m.hold('upperarm.*',(0,-10,-8));m.hold('lowerarm.*',(0,-24,6));u=m.at_('upperarm.l');e=m.at_('lowerarm.l');w=m.at_('wrist.l')
    s(.04,1.9,'body');E('chest','void',(0,1.46,-.06),(.36,.28,.29));E('chest','void',(0,1.62,-.1),(.26,.18,.24));E('spine','void',(0,1.18,-.03),(.24,.24,.2));m.chain('tail',[(0,1.0,-.02),(0,.72,-.05),(0,.4,-.06),(0,.14,-.02),(0,.0,.03)],'hips');m.run('tail+','void',[(0,1.05,-.02),(0,.72,-.05),(0,.4,-.06),(0,.14,-.02),(0,.0,.03)],[.19,.14,.09,.045,.01]);[m.sway(f'tail{i}',(5,0,7),1,i*.7) for i in range(4)]
    E('upperarm.*','void',u,(.17,.16,.17));m.run('upperarm.*','void',[u,e],[.13,.09]);m.run('lowerarm.*','void',[e,(e+w)/2,w],[.09,.11,.075]);E('hand.*','void',w+(.08,0,0),(.09,.05,.085))
    for i in range(4):z=(i-1.5)*.055;m.tube('hand.*','claw',[w+V(.13,0,z),w+V(.24,-.01,z*1.4),w+V(.33,-.08,z*1.5),w+V(.36,-.2,z*1.4)],[.034,.032,.024,.003],n=5,smooth=2)
    m.tube('hand.*','claw',[w+V(.05,-.02,.07),w+V(.13,-.06,.16),w+V(.18,-.17,.17)],[.033,.027,.003],n=5,smooth=2)
    H=V(0,1.44,.26);h=lambda a,b,c:tuple(H+V(a,b,c));s(.02,1.,'head');E('head','core',h(0,.02,0),(.15,.17,.15));E('head','core',h(0,-.04,.09),(.1,.11,.1));E('head','core',h(0,.07,.1),(.1,.03,.05),(18,0,0));m.ball('head','eye',h(.045,.015,.175),(.026,.02,.02),look=(.2,0,1),both=True,n=6);m.ball('head','haze',h(0,.0,.05),.26,n=9)
    # the carapace over his back, drawn to a point; the shoulders' hooked plates; the long shield on his breast
    def shell(y,r,z,a0=-108,a1=108):return [(np.sin(a)*r,y-.06*np.cos(a)*0,z-np.cos(a)*r*.92) for a in np.radians(np.linspace(a0,a1,7))]
    m.sheet('chest','shell',[shell(1.93,.08,-.02),shell(1.86,.26,.0),shell(1.66,.395,-.02),shell(1.4,.41,-.03),shell(1.14,.33,-.03)],thick=.035,step=(16,7),rim=lambda t:.72+.28*sm(.2,.0,abs(t-.5))+.06*abs(np.sin(t*19)))
    m.tube('chest','rim',[(0,1.86,.24),(0,1.97,.02),(0,1.92,-.2)],[.05,.075,.03],n=4,flat=.6,smooth=2)
    for y,dy,dz,r in((1.7,.0,0,.0),):
        m.sheet('chest','shell',[[(.22,1.84,z) for z in(.3,.1,-.12,-.3)],[(.42,1.86,z*1.1) for z in(.3,.1,-.12,-.3)],[(.62,1.7,z*1.1) for z in(.28,.1,-.12,-.28)],[(.7,1.45,z) for z in(.24,.1,-.12,-.24)]],both=True,thick=.04,step=(10,5),rim=lambda t:.8+.2*abs(np.sin(t*PI*2.5)))
    m.tube('chest','horn',[(.56,1.76,.08),(.7,1.92,.06),(.68,2.16,.0)],[.08,.075,.004],n=4,flat=.5,up=(0,0,1),smooth=2,both=True);m.tube('chest','horn',[(.4,1.86,.12),(.5,1.96,.12),(.49,2.1,.1)],[.06,.05,.004],n=4,flat=.5,smooth=2,both=True)
    m.tube('chest','horn',[(.44,2.14,.02),(.5,2.26,.0),(.56,2.46,-.04)],[.03,.055,.004],n=4,flat=.5,smooth=1)  # (one shard hangs in the air by itself)
    O=[(-.26,.2),(-.16,.24),(-.13,.07),(0,-.02),(.13,.07),(.16,.24),(.26,.2),(.19,.05),(.22,-.07),(.12,-.2),(0,-.3),(-.12,-.2),(-.22,-.07),(-.19,.05)];framed(m,'chest','rim','red',np.array(O)*(1.4,1.3),(0,1.33,.37),(-14,0,0),.06,.78,bow=.08,c=(0,-.04));O=[(-.1,.12),(0,.05),(.1,.12),(.07,-.05),(0,-.2),(-.07,-.05)];framed(m,'spine','rim','red',np.array(O)*1.3,(0,.93,.33),(6,0,0),.05,.7)
    red=cracked('64201e','280a0c',n=6,w=.05,edge=.5,k=.5);m.coat('dimensius',void=dusk('0a0816','2410a0'),claw=flat('0c0a18','2a1c60'),core=lambda c:mix(rgb('0a08a0')[None],rgb('0404 40'.replace(' ',''))[None],sm(.35,.7,fbm(c.P*6,3))),eye=flat('ffd8f0'),shell=edgy(red,metal('8c8480','4a3c3c'),.15),red=red,rim=metal('8c8480','4a3c3c',lit=1.2),horn=lambda c:mix(rgb('5c1c1c')[None],rgb('2c0c10')[None],sm(.3,1,c.uv[:,1])),haze=flat('080840'))
    m.kind(core='glow',eye='glow',haze='halo');count(m);m.fine(head=1.3);return m
def flags(m,b,L,w=.02,deep=.07):
    """flat shapes of night, a thread of light round each: outlines in x and y"""
    for O,z in L:
        O=np.array(O,float);m.plate(b,'night',O,(0,0,z),(0,0,0),deep,True,bevel=.45);Q=np.vstack([O,O[:1]]);m.tube(b,'thread',np.c_[Q,np.full(len(Q),z+deep*.32)],w,n=3,smooth=1,both=True)
def spiral(b,m,c,r,z,w=.02,k=1.6,turn=1):m.tube(b,'thread',[(c[0]+np.cos(a*turn)*r*(1-a/(k*2*PI)*.8),c[1]+np.sin(a)*r*(1-a/(k*2*PI)*.8),z) for a in np.linspace(0,k*2*PI,13)],w,n=3,smooth=1,both=True)
@boss('entropius')
def entropius():
    m=Mould('entropius',like='entropius',tris=3600,tex=1024,res=130);s=m.skin;E=m.ell;m.hold('upperarm.*',(0,-6,-10));m.hold('lowerarm.*',(0,-16,6));u=m.at_('upperarm.l');e=m.at_('lowerarm.l');w=m.at_('wrist.l')
    s(.03,2.,'body');E('chest','void',(0,1.78,-.02),(.34,.26,.24));E('chest','void',(0,1.92,-.06),(.42,.13,.2));E('spine','void',(0,1.46,.0),(.22,.24,.18));E('hips','void',(0,1.18,-.01),(.17,.17,.15));m.chain('tail',[(0,1.1,-.02),(0,.8,-.06),(0,.5,-.04),(0,.12,.04)],'hips');m.run('tail+','void',[(0,1.12,-.02),(0,.8,-.06),(0,.5,-.04),(0,.12,.04)],[.15,.1,.055,.008]);[m.sway(f'tail{i}',(5,0,6),1,i*.7) for i in range(3)]
    E('upperarm.*','void',u+(.02,0,0),(.17,.15,.17));m.run('upperarm.*','void',[u,(u+e)/2,e],[.13,.1,.075]);m.run('lowerarm.*','void',[e,e+(.16,0,0),w],[.08,.11,.065]);E('hand.*','void',w+(.1,0,0),(.11,.05,.09));m.tube('lowerarm.*','void',[e+V(.1,.06,-.04),e+V(-.02,.14,-.1),e+V(-.16,.2,-.14)],[.05,.04,.003],n=4,smooth=1)
    for i in range(4):z=(i-1.5)*.055;m.tube('hand.*','claw',[w+V(.17,0,z),w+V(.3,0,z*1.4),w+V(.44,-.06,z*1.5),w+V(.5,-.2,z*1.4)],[.034,.03,.022,.003],n=5,smooth=2)
    m.tube('hand.*','claw',[w+V(.06,-.02,.07),w+V(.17,-.06,.17),w+V(.25,-.18,.18)],[.032,.026,.003],n=5,smooth=2)
    H=m.at_('head')+V(0,.1,.1);h=lambda a,b,c:tuple(H+V(a,b,c));s(.012,1.,'head');m.cap('head','void',(0,1.96,.02),h(0,-.05,-.02),.1,.085);E('head','face',h(0,.05,0),(.115,.14,.13));E('head','face',h(0,-.05,.07),(.075,.09,.07));E('head','face',h(0,.09,-.09),(.09,.11,.12));E('head','sock',h(.05,.03,.12),(.045,.022,.04),(0,0,18),both=True,cut=True);m.ball('head','eye',h(.05,.03,.105),(.045,.02,.02),(0,0,18),both=True,n=6);m.tube('head','eye',[h(-.11,.085,.06),h(0,.055,.135),h(.11,.085,.06)],[.004,.022,.004],n=4,smooth=2);m.ball('head','haze',h(0,.03,.08),.3,n=8)
    # his ribs: a lit cage; two lit blades of the shoulders
    m.sheet('chest','ribs',[[(np.sin(a)*.23,1.95,.04+np.cos(a)*.2) for a in np.radians(np.linspace(-68,68,7))],[(np.sin(a)*.33,1.8,.0+np.cos(a)*.27) for a in np.radians(np.linspace(-60,60,7))],[(np.sin(a)*.25,1.58,.02+np.cos(a)*.22) for a in np.radians(np.linspace(-60,60,7))],[(np.sin(a)*.05,1.32,.05+np.cos(a)*.15) for a in np.radians(np.linspace(-60,60,7))]],thick=.02,step=(10,8))
    m.sheet('chest','blade',[[(.05,2.02,-.2),(.2,2.08,-.14),(.42,2.04,-.08)],[(.07,1.93,-.29),(.24,1.95,-.28),(.46,1.93,-.2)],[(.08,1.78,-.28),(.22,1.78,-.27),(.36,1.8,-.22)]],both=True,thick=.02,step=(5,4))
    # the two pairs of banners behind him: a hook with a curl in it, a blade under
    m.bone('flag*',(.2,2.0,-.26),'chest');m.sway('flag*',(4,3,5),1,.6);U=[(.14,2.0),(.24,2.2),(.16,2.42),(.22,2.72),(.5,2.94),(1.02,2.98),(.84,2.82),(1.1,2.72),(.8,2.68),(.86,2.52),(.66,2.4),(.5,2.42),(.44,2.28),(.5,2.12),(.36,1.94)];flags(m,'flag*',[(U,-.34)],.018,.06);spiral('flag*',m,(.58,2.62),.16,-.3,.016)
    flags(m,'flag*',[([(.3,1.98),(.62,2.06),(1.18,1.98),(.92,1.9),(1.02,1.74),(.72,1.76),(.56,1.68),(.5,1.82),(.32,1.84)],-.32)],.016,.05);m.ball('flag*','haze',(.6,2.45,-.32),(.62,.7,.18),both=True,n=8);m.ball('hips','haze',(0,.55,0),(.4,.6,.4),n=8)
    def ribs(c):u_=(c.uv[:,0]-.5)*2;v=c.uv[:,1]*11;q=abs(((v+1.4*abs(u_)+.25*np.sin(abs(u_)*14))%1)-.5)*2;q2=abs(((abs(u_)*5+.5*np.floor(v+1.4*abs(u_)))%1)-.5)*2;k=np.maximum(sm(.5,.95,q),sm(.7,1,q2)*.7);o=mix(rgb('581c94')[None],rgb('f0c4ff')[None],k);return mix(o,rgb('100820')[None],sm(.75,1.,abs(u_))*.9)
    m.coat('entropius',void=dusk('08061a','2c10b0'),claw=flat('0c0820','3018a0'),face=lambda c:mix(rgb('0c0a70')[None],rgb('3c50f0')[None],sm(.4,.65,fbm(c.P*8,3))),sock=flat('4060ff'),eye=flat('f0f0ff'),ribs=ribs,blade=lambda c:mix(rgb('6024d0')[None],rgb('e8a0f0')[None],sm(.35,.7,fbm(c.P*7,3))),night=lambda c:mix(mix(rgb('240c80')[None],rgb('5c20c0')[None],sm(.4,.65,fbm(c.P*4,3))),rgb('b04890')[None],sm(.6,.75,fbm(c.P*6+5,2))*.6),thread=flat('9048f0'),haze=flat('180850'))
    m.kind(face='glow',eye='glow',ribs='glow',blade='glow',thread='glow',night='glow',haze='halo');count(m);m.fine(head=1.7);return m
@boss('muru')
def muru():
    m=Mould('muru',like='muru',tris=600,tex=1024,res=90);k=.0117;X=lambda L:[(x*k,.25+(1340-y)*k) for x,y in L]
    m.skin(.01,1.,'core');m.ell('hips','core',(0,1.8,0),(.07,.24,.08))
    # the crown: an arch, a yoke, a long pin
    m.tube('head','night',[(np.sin(a)*.34,3.42+np.cos(a)*.26,0) for a in np.radians(np.linspace(-96,96,9))],[.012,.05,.075,.085,.09,.085,.075,.05,.012],n=5,flat=.7,up=(0,0,1),smooth=1);m.tube('head','thread',[(np.sin(a)*.3,3.4+np.cos(a)*.25,.06) for a in np.radians(np.linspace(-90,90,7))],.014,n=3,smooth=1)
    flags(m,'head',[(X([(0,1064),(34,1062),(28,1070),(12,1074),(7,1082),(9,1100),(6,1118),(8,1132),(0,1146)]),0)],.014,.1)
    # great curled plates, blades under them, hooks at the sides, long shanks below
    flags(m,'wing.*',[(X([(16,1098),(24,1088),(46,1084),(68,1090),(54,1100),(66,1110),(52,1114),(58,1128),(40,1130),(48,1142),(28,1148),(12,1162),(8,1146),(16,1130),(8,1114)]),-.02)],.018,.12);spiral('wing.*',m,((32)*k,.25+(1340-1112)*k),.13,.05,.017)
    flags(m,'wing.*',[(X([(10,1170),(22,1160),(40,1160),(60,1146),(52,1166),(34,1174),(20,1176)]),.04)],.014,.09);flags(m,'wing.*',[(X([(64,1140),(78,1128),(98,1112),(86,1138),(72,1150)]),-.06)],.012,.07)
    flags(m,'wing.*',[(X([(22,1186),(44,1182),(62,1188),(76,1200),(74,1218),(62,1228),(80,1240),(96,1262),(70,1250),(54,1240),(34,1258),(40,1238),(54,1222),(62,1210),(52,1200),(36,1200)]),.03)],.016,.11);spiral('wing.*',m,(58*k,.25+(1340-1209)*k),.1,.1,.014,1.2)
    flags(m,'low.*',[(X([(6,1200),(18,1214),(24,1250),(28,1290),(20,1282),(10,1290),(8,1250)]),.02),(X([(30,1236),(40,1262),(44,1296),(34,1276)]),-.03)],.014,.1)
    R=np.random.RandomState(4)
    for i in range(14):y=1.0-.8*R.rand();x=.1+.35*R.rand();r=.02+.03*R.rand()*y;rock(m,'low.*','night',(x,y,.1*(R.rand()-.5)),(r,r*1.4,r),(0,R.rand()*90,0),n=7)
    for y,z,l,a in((2.45,.62,.34,42),(2.05,.34,.24,60),(2.45,-.62,.34,-42),(2.05,-.34,.24,-60)):m.plate('hips','night',[(0,l),(.05,l*.3),(.07,-.1),(.02,-l*.55),(0,-.4*l),(-.03,-l*.6),(-.07,-.1),(-.05,l*.3)],(0,y,z),(a,90,0) if 0 else (0,90,a),.06,bevel=.45)
    # the heart: a lit crystal, smaller ones hung round it
    m.lathe('hips','heart',[(.004,-.62),(.07,-.3),(.12,0),(.07,.2),(.03,.34),(.004,.6)],(0,1.85,0),n=6)
    for x,y,l in((.17,2.0,.16),(.2,1.7,.2),(.1,2.32,.14)):m.lathe('hips','heart',[(.004,-l),(.035,0),(.004,l*.8)],(x,y,.02),(0,0,-10),n=5,both=True)
    for x,y in((.12,2.18),(.26,1.9)):m.ball('hips','heart',(x,y,.05),.03,both=True,n=6)
    m.ball('hips','haze',(0,1.85,0),(.62,.62,.35),n=9);m.ball('head','haze2',(0,2.6,0),(.95,1.0,.3),n=9)
    m.coat('muru',core=flat('ffe0ff'),night=lambda c:mix(mix(rgb('0c0828')[None],rgb('2a1668')[None],sm(.42,.65,fbm(c.P*3.4,3))),rgb('a050c8')[None],sm(.035,.01,abs(fbm(c.P*V(3,2,3)+8,3)-.5))*.55),thread=flat('4c2499'),heart=lambda c:mix(rgb('7c34c4')[None],rgb('ffe8ff')[None],sm(.35,.95,1-abs(c.uv[:,1]-.5)*1.7+.3*(fbm(c.P*9,2)-.5))),haze=flat('38186c'),haze2=flat('0c0630'))
    m.kind(core='glow',heart='glow',thread='glow',haze='halo',haze2='halo');count(m);return m
# ---- Kologarn: a titan of stone to the belt, in the gulf
@boss('kologarn')
def kologarn():
    m=Mould('kologarn',like='kologarn',tris=3100,tex=1024,res=135);m.strict=1;_ROCK[0]=200;s=m.skin;E=m.ell;m.hold('upperarm.*',(0,-24,8));m.hold('lowerarm.*',(0,-34,14));u=m.at_('upperarm.l');e=m.at_('lowerarm.l');w=m.at_('wrist.l')
    s(.035,2.,'body');E('chest','skin',(0,.98,-.03),(.62,.34,.34));E('chest','skin',(.24,.98,.17),(.27,.2,.17),(0,8,0),both=True);E('chest','skin',(0,1.18,-.1),(.42,.16,.24));E('spine','skin',(0,.62,.0),(.45,.3,.3));E('spine','skin',(.1,.66,.2),(.12,.1,.1),both=True);E('spine','skin',(.1,.5,.2),(.12,.09,.1),both=True);E('hips','leg',(0,.24,0),(.47,.22,.33));E('upperarm.*','skin',u+(.04,.02,0),(.24,.25,.25))
    s(.025,2.,'arm');m.run('upperarm.*','skin',[u+(.1,0,0),(u+e)/2+(.02,.03,0),e],[.2,.22,.16]);m.run('lowerarm.*','skin',[e,e+(.22,.02,0),w],[.17,.22,.15]);E('hand.*','skin',w+(.17,0,.0),(.2,.1,.19))
    for i in range(4):z=(i-1.5)*.1;m.run('hand.*','skin',[w+V(.32,0,z),w+V(.46,-.02,z*1.08),w+V(.55,-.11,z*1.08),w+V(.54,-.2,z)],[.062,.057,.05,.04])
    m.run('hand.*','skin',[w+V(.1,-.04,.16),w+V(.24,-.1,.26),w+V(.34,-.16,.25)],[.07,.06,.045])
    # his arms are stones of their own, broken off at the shoulder: raw rock where the left one meets it
    for i,(y,z) in enumerate(((.26,.02),(.2,.2),(.06,.27),(-.12,.22),(.2,-.17),(.04,-.26),(-.14,-.18))):rock(m,'chest','raw',(.62+.03*(i%2),1.02+y*.92,z*.95),(.09,.1,.1),(20*i,30*i,0),n=11)
    # the right shoulder's great plate: carved, gilt, tabs hung from its rim
    def pad(y,r,x,a0=-100,a1=100):return [(x,y+np.cos(a)*r*.55,np.sin(a)*r) for a in np.radians(np.linspace(a0,a1,7))]
    m.sheet('chest','carved',[pad(1.12,.3,-.36),pad(1.17,.37,-.56),pad(1.12,.38,-.78),pad(.98,.35,-.96)],thick=.05,step=(14,6));m.tube('chest','gold',[V(*q)+V(-.01,0,0) for q in pad(.985,.36,-.965)],.03,n=5,smooth=1);m.tube('chest','gold',[V(*q)+V(.0,.01,0) for q in pad(1.125,.31,-.36)],.03,n=5,smooth=1)
    for i in range(5):q=V(*pad(.98,.37,-.98,-80,80)[[0,1,3,5,6][i]]);m.box('chest','gold',q+V(-.02,-.08,0),(.02,.075,.05),(0,0,-8));m.ball('chest','gold',q+V(-.045,-.08,0),.022,n=5)
    # the red sash: up over the right breast and round the back, a gold clasp each side; the belt
    sash=lambda r,y0:[(np.sin(a)*.5*r-.03,y0-.14*np.sin(a)*1.6+.02*np.sin(a*3),np.cos(a)*.35*r) for a in np.radians(np.linspace(0,360,17))]
    m.sheet('chest','sash',[[V(*q)+V(0,.12,0) for q in sash(1.0,.74)],[V(*q)+V(0,.02,0) for q in sash(1.12,.74)],[V(*q)+V(0,-.1,0) for q in sash(1.02,.7)]],thick=.05,step=(30,4));m.sheet('chest','sash',[[(-.36,1.22,.24),(-.46,1.1,.3),(-.55,.98,.3)],[(-.3,1.02,.42),(-.4,.96,.42),(-.52,.88,.34)],[(-.24,.82,.4),(-.36,.78,.38),(-.47,.76,.28)]],thick=.05,step=(5,6));m.sheet('chest','sash',[[(-.34,1.2,-.3),(-.46,1.1,-.3),(-.56,.98,-.28)],[(-.26,1.0,-.38),(-.4,.94,-.36),(-.52,.88,-.32)],[(-.2,.84,-.36),(-.34,.8,-.34),(-.46,.78,-.26)]],thick=.05,step=(5,6))
    disc(m,'chest','coin',(-.4,.93,.42),-14,.115,.05,10);disc(m,'chest','coin',(-.38,.95,-.4),190,.1,.05,10)
    for y0,y1,r,p in((.2,.46,.555,'belt'),(.44,.5,.575,'gold'),(.16,.22,.575,'gold')):m.lathe('hips',p,[(r-.05,y0),(r,y0+.015),(r,y1-.015),(r-.05,y1)],n=22,squash=(1,.76))
    disc(m,'hips','coin',(0,.33,.43),0,.17,.06,12);disc(m,'hips','coin',(.33,.33,.37),40,.085,.05,8,both=True)
    # the lip of the gulf he stands in
    for i in range(13):a=i*2*PI/13;r=.86+.1*np.sin(i*2.3);rock(m,'root','stone',(np.sin(a)*r,.07,np.cos(a)*r*.9),(.17+.05*np.sin(i*1.7),.1+.05*np.sin(i*3.1),.14),(0,np.degrees(a),0),(.7,.7),n=14)
    # bracers
    for a_,b_,r in((.12,.44,.0),):sleeve(m,'lowerarm.*','carved',e+(a_,.01,0),e+(b_,.01,0),[(0,.18),(.03,.245),(.5,.262),(.97,.225),(1,.16)],n=12);[sleeve(m,'lowerarm.*','gold',e+(x-.025,.01,0),e+(x+.025,.01,0),[(0,.2),(.1,q),(.9,q),(1,.18)],n=12) for x,q in((a_+.02,.268),(b_-.02,.25))]
    m.ball('lowerarm.*','gold',e+(.28,.27,0),(.08,.02,.08),n=8)
    # the head
    H=V(0,1.36,.12);h=lambda a,b,c:tuple(H+V(a,b,c));s(.012,1.4,'head');m.cap('head','skin',(0,1.12,.0),h(0,-.05,-.04),.17,.16);E('head','skin',h(0,.05,-.02),(.17,.23,.18));E('head','skin',h(0,-.08,.05),(.13,.13,.12));E('head','skin',h(0,.095,.14),(.135,.026,.04));E('head','skin',h(.075,-.02,.12),(.045,.035,.04),both=True);m.run('head','skin',[h(0,.08,.165),h(0,-.015,.2)],[.026,.036]);E('head','skin',h(0,-.09,.155),(.05,.014,.022));E('head','sock',h(.06,.05,.165),(.04,.022,.035),(0,0,10),both=True,cut=True);m.ball('head','eye',h(.06,.048,.142),(.032,.017,.016),(0,0,10),both=True,n=6);m.tube('head','hair',[h(.012,.085,.185),h(.07,.115,.175),h(.14,.115,.11)],[.018,.024,.006],n=4,smooth=2,both=True)
    locks=lambda q,k=1.,sm_=2,p='hair',b='head':m.tube(b,p,q,[.03*k,.055*k,.045*k,.004],n=5,flat=.6,smooth=sm_)
    for i,x in enumerate((-.12,-.08,-.04,0,.04,.08,.12)):z=.17-abs(x)*.6;l=.5-abs(x)*1.7;locks([h(x*.8,-.12,z-.03),h(x*1.2,-.2,z+.03),h(x*1.0,-.12-l*.62,z+.05),h(x*.4+.02*(-1)**i,-.13-l,z+.03)],1.05)
    for x in(-1,1):
        locks([h(x*.01,-.055,.2),h(x*.06,-.075,.2),h(x*.1,-.15,.17),h(x*.13,-.27,.15)],.62)
        for j,(z,l,q) in enumerate(((.09,.44,.17),(.02,.52,.2),(-.06,.55,.21),(-.13,.5,.17))):locks([h(x*.05,.27-.01*j,z),h(x*(q+.01),.14,z),h(x*(q+.05),-.1,z-.02),h(x*(q+.08+.03*(j%2)),.24-l*1.15,z-.02)],1.35)
    for x in(-.1,0,.1):locks([h(x*.5,.27,-.06),h(x,.1,-.21),h(x*1.3,-.12,-.24),h(x*1.4,-.32,-.22)],1.6)
    pale=lambda c:mix(mix(rgb('8c7a5a')[None],rgb('a8987c')[None],sm(.35,.65,fbm(c.P*4,3))),rgb('4c3c26')[None],sm(.03,.012,abs(fbm(c.P*V(2.4,1.8,2.4)+3,2)-.5))*.65)
    def carve(a,l):
        a,l=rgb(a),rgb(l)
        def f(c):q=c.P/c.S*5;q=q+.8*(np.stack([noise(q),noise(q+9),noise(q+23)],-1)-.5);d=cells(q*V(1.2,.8,1.2),'near');r=abs(((d*3.2)%1)-.5)*2;n=fbm(c.P*9,3);return mix(a[None]*(.75+.5*n)[:,None],mix(l[None],a[None]*.25,(r>.5)*1.),sm(.62,.9,abs(r*2-1))*.0+sm(.25,.08,abs(r-.5))*.75)
        return f
    co=coin('96701c','3a2408','6a4a10');m.coat('kologarn',skin=pale,leg=carve('2e2018','564434'),carved=carve('33241a','6a523c'),belt=carve('2a2018','5a4630'),raw=cracked('5a2e18','24100a',n=7,w=.05),stone=mossy() if 0 else cracked('4a4238','1c1814',n=6,w=.05,edge=.5),gold=metal('9a741c','402808',lit=1.25),coin=co,sash=cloth('6e120c','2a0404',fold=.8),sock=flat('1c1410'),eye=flat('40b0ff'),hair=fur('9c8c68','4c4028',k=.75,way=(.2,1,.2),fine=26))
    def over(c,col):  # carved lines over breast and belly; the folds a sculptor cuts
        P=c.P;k=c.m('skin')
        for L in([(0,1.16,.3),(0,.46,.33)],[(.02,.86,.38),(.2,.8,.36),(.44,.88,.26)],[(-.02,.86,.38),(-.2,.8,.36),(-.44,.88,.26)],[(-.2,.6,.33),(0,.58,.35),(.2,.6,.33)]):col=mix(col,rgb('4a3a24')[None],k*line(c,L,.014)*.75)
        return mix(col,rgb('4a3a24')[None],k*spot(c,h(.06,.06,.17),V(.05,.035,.05))*.6)
    m.over(over);m.kind(eye='glow');count(m);m.fine(head=1.8);return m
