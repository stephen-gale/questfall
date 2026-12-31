from boss_c0 import *
# Lord Kazzak and Kaz'rogal (one body), Azrethok, a doomguard; Taragaman
def tribal(line='b0904c',dark='0a0705',k=5.,trim=None,wu=.05,wv=.09,mid=None):
    """black plate licked with gold flames: bands that swirl, thick and thin; `mid`: a plain black belt across its middle"""
    a,d=rgb(line),rgb(dark);t=a if trim is None else rgb(trim)
    def f(c):
        u,v=c.uv.T;x=abs(u-.5)*2;z=v*0;n=fbm(np.stack([x*2.6,v*2.2,z+3],-1),2);w=abs(((x*k*.55+v*k*.42+n*2.6)%1)-.5)*2;th=.38+.3*fbm(np.stack([x*4,v*4,z+9],-1),2);g=sm(th+.1,th-.08,w);o=mix(d[None],a[None]*(.45+.8*sm(th,0,w))[:,None],g)
        if mid is not None:o=mix(o,d[None]*.7,sm(.18,.15,abs(v-mid)));o=mix(o,t[None],sm(.035,.015,abs(abs(v-mid)-.2)))
        e=np.minimum(np.minimum(u,1-u)/wu if wu else 9.,np.minimum(v,1-v)/wv);o=mix(o,d[None],sm(1.9,1.4,e));return mix(o,t[None]*(.6+.5*fbm(c.P/c.S*40,2))[:,None],sm(1.15,.9,e))
    return f
def mane(m,b,path,k,mat='hair',seed=3):
    """a ridge of dark locks: [(at, way, how long)]"""
    R=np.random.RandomState(seed)
    for at,w,L in path:
        at=V(*at);w=nrm(V(*w))
        for q in(-1,0,1):d=nrm(w+V(q*.45+R.uniform(-.1,.1),0,R.uniform(-.15,.15)));m.tube(b,mat,[at+V(q*.035*k,0,0)-d*.03,at+d*L*.55+V(q*.03,0,0),at+d*L+V(q*.03,-.02,-.03)],[.045*k,.035*k,.003],n=4,smooth=1)
def doom(name,like,az=False,coats=()):
    m=Mould(name,like=like,tris=2400,res=130);m.strict=1;m.hold('upperarm.*',(0,0,-10));m.hold('lowerarm.*',(0,-14,0));m.hold('spine',(6,0,0));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;L=W[0]-E[0];y=S[1]
    m.skin(.03,3.,'body');torso(m,waist=.74,w=1.2,deep=1.1,seat='brief');m.ell('chest','skin',(0,y-.0,-.08),(.36,.24,.26));arm(m,k=1.3,delt=1.05);l=leg(m,'skin',1.08,hock=.17,knee=.13,hoof=None,calf=1.05)
    fingers(m,'skin','claw',k=1.35,n=3 if not az else 4,long=1.05,cl=.9);hoof(m,k=1.2,h=.26,ln_=1.0)
    for i in range(10):t=i/10*2*PI;m.tube('foot.*','hair' if not az else 'fur',[(l.x+np.sin(t)*.08,.42,-.06+np.cos(t)*.08),(l.x+np.sin(t)*.135,.3,-.04+np.cos(t)*.14),(l.x+np.sin(t)*.155,.17,-.02+np.cos(t)*.17)],[.05,.05,.004],n=4,smooth=1)
    # his head, low and forward, bull-horned, a heavy jaw full of teeth
    s=.4;C=H+(0,.02,.21);m.cap('head','skin',H+(0,-.05,-.05),C,.19,.15);p=face(m,C,s,ear=None,jaw=1.25,brow=1.7,nose=1.35,gaunt=1.2,eye_r=1.2,cranium=.85);m.ell('head','skin',p(0,-.18,.3),V(.19,.15,.17)*s);m.ell('head','maw',p(0,-.25,.45),V(.15,.085 if az else .06,.07)*s,cut=True)
    for x_ in(-.115,-.065,-.02,.02,.065,.115):
        for q in(1,-1):m.tube('head','tooth',[p(x_,-.25+q*(.09 if az else .06),.44-abs(x_)*.5),p(x_*.95,-.25+q*.012,.465-abs(x_)*.5)],[.025*s,.003],n=4,smooth=1)
    if az:
        m.tube('head','horn',[p(.16,.24,.05),p(.48,.14,.12),p(.76,.26,.28),p(.84,.6,.4),p(.74,.98,.42)],[.13*s,.12*s,.1*s,.07*s,.004],n=7,smooth=3,both=True);m.tube('head','fur',[p(0,-.4,.36),p(0,-.7,.42),p(0,-1.05,.3)],[.09*s,.08*s,.004],n=5,smooth=2)
    else:
        m.tube('head','horn',[p(.12,.25,.02),p(.5,.32,.08),p(.86,.12,.35),p(.95,-.08,.8),p(.86,-.06,1.2)],[.16*s,.17*s,.14*s,.1*s,.075*s],n=7,smooth=3,both=True);m.tube('head','tip',[p(.875,-.065,1.14),p(.84,-.045,1.26),p(.78,.02,1.42)],[.085*s,.07*s,.004],n=6,smooth=1,both=True)
        for x_,L_ in((-.2,.5),(-.07,.72),(.07,.72),(.2,.5)):m.tube('head','hair',[p(x_,-.32,.3),p(x_*1.3,-.38-L_*.45,.42),p(x_*1.1,-.35-L_,.36)],[.075*s,.065*s,.004],n=5,smooth=1)
        for a_,b_ in((.0,.0),):m.tube('chest','braid',[(.17,y+.06,.33),(.2,y-.2,.43),(.21,y-.5,.4),(.2,y-.82,.38),(.21,y-1.02,.37)],[.035,.034,.03,.032,.004],n=5,smooth=1,both=True)
    N=[((0,p(0,.42,.2)[1],p(0,0,.2)[2]),(0,1,.35),.17),((0,p(0,.45,-.0)[1],p(0,0,-.02)[2]),(0,1,.1),.2),((0,p(0,.4,-.3)[1],p(0,0,-.3)[2]),(0,1,-.1),.2),((0,y+.22,-.12),(0,1,-.35),.19),((0,y+.14,-.27),(0,.8,-.9),.19),((0,y+.0,-.35),(0,.3,-1),.17),((0,y-.13,-.37),(0,-.2,-1),.16),((0,y-.26,-.36),(0,-.6,-1),.16)]
    mane(m,'chest',[(a,(b[0],b[1]*.6,b[2]-.3),c*1.6) for a,b,c in N[3:]]+[((0,y-.38,-.34),(0,-.8,-1),.24)],2.1);mane(m,'head',N[:3],.9 if az else 1.2,mat='hair')
    # armour licked with gold
    for q in(1,-1):
        side='l' if q>0 else 'r';P=lambda x,yy,z:((.42+x)*q,y+yy,z+.12)
        m.sheet('chest','plate',[[P(-.18,.1,.3),P(-.15,.27,.17),P(-.14,.3,-.02),P(-.15,.22,-.22)],[P(.1,.05,.32),P(.12,.27,.18),P(.13,.3,-.03),P(.1,.2,-.24)],[P(.26,-.12,.24),P(.33,.1,.14),P(.35,.12,-.04),P(.3,.05,-.2)]] if not az else [[P(-.1,.0,.26),P(-.04,.26,.2),P(-.02,.32,-.02),P(-.05,.24,-.2)],[P(.08,-.0,.27),P(.16,.24,.2),P(.18,.3,-.03),P(.12,.2,-.2)],[P(.18,-.06,.22),P(.32,.16,.14),P(.35,.2,-.03),P(.28,.12,-.16)]],thick=.045,step=(6,6))
        if not az and q>0:
            m.tube('chest','tip',[P(-.12,.2,.32),P(.04,.34,.34),P(.18,.5,.24)],[.045,.04,.004],n=6,smooth=2);m.tube('chest','tip',[P(.06,.06,.34),P(.24,.18,.3),P(.42,.26,.16)],[.045,.04,.004],n=6,smooth=2)
        if not az and q<0:shell(m,'upperarm.r','plate',(-E[0]+.02,E[1],E[2]),(-S[0]-.1,S[1]-.0,S[2]),.2,.24,step=(14,3),thick=.035)
    if az:shell(m,'upperarm.*','band',E+(-.04,0,0),E+(-.13,0,0),.17,.185,step=(12,2),thick=.03);m.ball('upperarm.*','gem',E+(-.09,.19,.03),(.035,.02,.03),n=6)
    shell(m,'lowerarm.*','cuff',W+(-.02,0,0),E+(.0,0,0),.2,.25,mid=.2,up=(0,1,0),step=(16,4),thick=.045,rim=lambda t:.8+.2*abs(np.cos(t*PI*2))**2)
    if az:shell(m,'chest','plate',(0,y-.2,.12),(0,y+.2,.02),.4,.27,mid=.4,span=(-95,95),step=(12,4),thick=.04,flat=1.05)
    # belt, loincloth, tail
    shell(m,'spine','belt',(0,hy+.0,0),(0,hy+.24*u+.06,.02),.335,.345,step=(18,3),thick=.045,flat=.86 if 0 else 1.,rim=(lambda t:.8+.2*abs(np.cos(t*PI))**4) if az else None);z=.335
    m.plate('hips','loin',[(-.24,.05),(.24,.05),(.17,-.17),(.06,-.32),(-.06,-.32),(-.17,-.17)],(0,hy+.0,z-.05),(-4,0,0),thick=.05,bow=.08);m.plate('hips','loin',[(-.22,.05),(.22,.05),(.05,-.26),(-.05,-.26)],(0,hy+.0,-z+.03),(4,180,0),thick=.05,bow=.08)
    if az:m.ball('spine','gem2',(0,hy+.31*u+.03,z+.015),(.105,.105,.05),n=12);[m.ball('spine','gem',(q*.12,hy+.12,-z-.02),(.035,.035,.03),n=6) for q in(1,-1)]
    t0=[(0,hy-.0,-.26),(0,hy-.26,-.62),(0,hy-.58,-.98),(0,hy-.74,-1.3),(.0,hy-.6,-1.68)] if not az else[(0,hy-.0,-.26),(0,hy-.18,-.55),(0,hy-.4,-.8),(0,hy-.62,-1.05),(0,hy-.82,-1.25)];m.chain('tail',t0,'hips');m.tube('tail+','skin',t0,[.11,.085,.06,.045,.004] if not az else[.13,.12,.09,.06,.004],n=7,smooth=2)
    for i in range(3):m.sway(f'tail{i+1}',(0,9,0),1,i*.7)
    if not az:a_,b_=V(*t0[2]),V(*t0[3]);m.tube('tail2','band',[a_*.35+b_*.65,a_*-.1+b_*1.1],[.066,.062],n=7,smooth=1)
    if az:
        x=l.x;K=r.K[1];shell(m,'upperleg.*','plate',(x,K+.02,.12),(x+.02,K+.3,.12),.2,.23,span=(-70,100),step=(10,3),thick=.04,rim=lambda t:.55+.45*(1-abs(t-.55)*1.8));shell(m,'lowerleg.*','plate',(x,K*.55,-.1),(x,K+.03,.06),.2,.23,span=(-140,140),step=(14,3),thick=.04,rim=lambda t:.8+.2*abs(np.cos(t*PI*2)))
    # wings
    R=m.at_('wing.l');ap=(.42,2.72,-.28)
    f=[[ap,(.95,2.88,-.6),(1.75,2.4,-.95),(2.3,1.35,-1.1)],[ap,(.9,2.5,-.6),(1.4,1.8,-.95),(1.75,.3,-1.2)],[ap,(.66,2.05,-.48),(.78,1.5,-.66),(.74,.62,-.76)],[ap,(.36,2.3,-.24),(.24,1.9,-.24),(.24,1.5,-.32),(.3,1.1,-.42)]] if not az else[[ap,(.8,3.15,-.7),(1.35,3.2,-1.1),(1.9,2.7,-1.35)],[ap,(.95,2.78,-.7),(1.5,2.4,-1.15),(1.9,1.3,-1.4)],[ap,(.68,2.2,-.55),(.9,1.75,-.85),(.98,1.05,-1.05)],[ap,(.4,2.3,-.26),(.27,1.9,-.26),(.27,1.6,-.36),(.42,1.35,-.5)]]
    wing(m,f,[(*R,.11),(.24,2.05,-.24,.1),(.38,2.4,-.28,.075),(*ap,.085)],r=.058,claws=[((.42,2.76,-.26),(.12,2.76,.08) if not az else(.02,2.78,.0),.075,(.0,.1,.03))],claw='horn',scal=.12,tat=.12,seg=5,low=6,tn=4)
    m.kind(glow='glow')
    for n,c in dict(coats).items():
        m.coat(n,skin=skinned(c['skin'],c['dk'],pores=30,k=.3),brief=flat('0c0806'),loin=bands('0c0907','14100c',n=3),plate=tribal(c['gold'],trim=c['trim']),cuff=tribal(c['gold'],trim=c['trim'],mid=.5,wu=0,k=7),belt=tribal(c['gold'],trim=c['trim'],wu=0,k=16,wv=.12),band=bands('a8905c','241008',n=4),horn=bone(c['horn'],'0a0c0a',rings=9 if not az else 0),tip=bone('86785e','2c2218'),claw=bone('343a48','0a0a10'),hoof=bone('1a1c20','0a0a0e'),hair=hair('15140f','3c3a34'),fur=hair(c['fur'],c['furl']),tooth=bone('c8bc98','5c4a30'),maw=flat('3a0806'),glow='38c02a',gem='1c8a74',gem2=lambda k:mix(rgb('0a3c36')[None],rgb('2aa88c')[None],sm(.2,.9,.5+.5*np.cos(np.arctan2(k.L[:,0],k.L[:,1])*12))*sm(1.05,.3,np.hypot(k.L[:,0],k.L[:,1]))),braid=bands(c['skin'],'140a06',n=5,at=.86),bone_=skinned(c['bone'],c['bd'],k=.5),mem=webbed(c['mem'],c['md'],c['mt'],n=3))
        m.over(flesh(m,('skin',),c['dk'],c['lt']),only=[n]);m.over(faced(m,p,s,('skin',),c['dk'],c['lt'],socket='1a0a04',k=1.),only=[n])
        def feet(k,col,c=c):P=k.P;g=k.m('skin');q=sm(.75,.3,P[:,1])*(P[:,2]>-.35);col=mix(col,rgb(c['fur'])[None]*(.7+.8*fbm(P*V(40,6,40)))[:,None],g*q*.85);h=sm(E[0]+.75*L,W[0]+.12,abs(P[:,0]))*(P[:,1]>y-.6);return mix(col,rgb(c['dk'])[None],g*h*.55)
        m.over(feet,only=[n])
    m.fine(head=1.7);return m
DOOM=dict(skin='8c5e1e',dk='341606',lt='d09a40',gold='846c38',trim='84765c',horn='2e322c',fur='4a2a12',furl='1c120a',bone='9a6418',bd='3c2008',mem='3c120e',md='160605',mt='6c2c1e')
@boss('kazzek','kazrogal')
def kazzek():return doom('kazzek','kazzek',coats=[('kazzek',DOOM),('kazrogal',dict(DOOM,skin='8e5c20',mem='44140e'))])
@boss('azrethok')
def azrethok():return doom('azrethok','azrethok',az=True,coats=[('azrethok',dict(DOOM,skin='76300e',dk='260a04',lt='ac5a28',gold='86692f',trim='8c7a48',horn='26262a',fur='3a140a',furl='160604',bone='6e2e12',bd='240c06',mem='3c3236',md='0c090a',mt='6a5c60'))])
@boss('taragamon')
def taragamon():
    m=Mould('taragamon',tris=2600,res=130);m.strict=1;m.hold('upperarm.*',(0,0,-8));m.hold('spine',(5,0,0));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;y=S[1];L=W[0]-E[0]
    m.skin(.03,3.,'body');torso(m,waist=.56,w=1.02,seat='mail');arm(m,k=.98,delt=1.1,fore='mail');fist(m,'plate2',k=1.2);x=r.T[0];K=r.K[1];m.run('upperleg.*','mail',[(x,r.T[1]-.03,0),(x+.02,K+.25,.05),(x+.02,K,.05)],[.21,.19,.15]);m.run('lowerleg.*','mail',[(x+.02,K,.05),(x+.03,.15,0)],[.15,.13])
    s=.38;C=H+(0,.12,.12);p=face(m,C,s,ear=None,eyes=None,jaw=1.4,brow=1.2,gaunt=1.1);m.ell('head','skin',p(0,-.32,.14),V(.24,.17,.24)*s)
    m.ball('head','helm',p(0,.12,-.02),V(.38,.4,.44)*s,n=12);m.plate('head','cream',[(-.36,.2),(-.2,.1),(0,.34),(.2,.1),(.36,.2),(.4,-.02),(.3,-.22),(.16,-.06),(.07,-.3),(-.07,-.3),(-.16,-.06),(-.3,-.22),(-.4,-.02)] and [(a*s*.95,b*s) for a,b in((-.36,.2),(-.2,.08),(0,.32),(.2,.08),(.36,.2),(.4,-.02),(.3,-.24),(.16,-.08),(.07,-.3),(-.07,-.3),(-.16,-.08),(-.3,-.24),(-.4,-.02))],p(0,.06,.4),(-6,0,0),thick=.035,bow=-.1);m.ball('head','slit',p(.15,.03,.47),V(.08,.03,.03)*s,both=True,n=6)
    m.tube('head','spine',[p(0,.42,.05),p(0,.72,.42),p(0,1.1,.55),p(0,1.62,.42)],[.15*s,.13*s,.1*s,.004],n=5,smooth=1)
    # the great spines of his back, crooked like claws
    for a,k,b,rr in(((.12,y+.12,-.2),(.14,y+.62,-.26),(.12,y+1.42,.12),.1),((-.26,y+.1,-.2),(-.3,y+.36,-.32),(-.42,y+.82,-.08),.07),((.36,y+.08,-.2),(.42,y+.36,-.34),(.58,y+.8,-.1),.07)):a,k,b=V(*a),V(*k),V(*b);m.tube('chest','spine',[a,k,k*.55+b*.45+(0,.06,-.02),b],[rr*1.15,rr,rr*.62,.004],n=5,smooth=1)
    crown=lambda n,lo=.55,pw=1.3:(lambda t:lo+(1-lo)*np.maximum((1-abs(t-.5)*2.6),.75*(1-abs(((t*n)%1)-.5)*2)).clip(0,1)**pw)
    # right arm in bronze from shoulder to wrist, its flame-crested pauldron; left arm bare to the elbow; crowned bracers, gauntlets with pale knuckles
    Q=lambda q:(q[0]*-1,q[1],q[2])
    m.sheet('chest','plate',[[Q((.42,y-.16,.36)),Q((.64,y-.12,.4)),Q((.84,y-.2,.34))],[Q((.4,y+.1,.36)),Q((.62,y+.16,.42)),Q((.86,y+.1,.34))],[Q((.42,y+.44,.27)),Q((.52,y+.72,.24)),Q((.78,y+.2,.24))]],thick=.05,step=(8,6))
    shell(m,'upperarm.r','bronze',Q((.84,y,.05)),Q((.42,y+.03,.03)),.23,.32,mid=.29,step=(12,3),thick=.05);shell(m,'upperarm.r','bronze',Q((.92,y,.05)),Q((.64,y+.0,.05)),.22,.27,step=(12,2),thick=.04)
    shell(m,'lowerarm.r','bronze',Q((W[0]-.02,y,.05)),Q((E[0]+.02,y,.05)),.18,.32,mid=.24,step=(12,3),thick=.045);shell(m,'lowerarm.r','plate',Q((E[0]+.16,y,.05)),Q((E[0]-.12,y,.05)),.25,.3,up=(0,1,0),step=(18,3),thick=.04,rim=crown(3))
    shell(m,'lowerarm.l','plate',W+(-.05,0,0),E+(-.2,0,0),.2,.33,mid=.27,up=(0,1,0),step=(24,4),thick=.05,rim=crown(3,.35));shell(m,'lowerarm.l','bronze',W+(.02,0,0),W+(-.1,0,0),.17,.2,step=(12,2),thick=.04)
    for i in range(4):zz=r.A[2]+(i-1.5)*w*.15;m.ball('hand.*','cream',(r.G[0]+.03,r.A[1]+.075,zz),(.06,.05,.04),n=6)
    shell(m,'hand.*','cream',r.A+(.04,0,0),r.A+(.17,0,0),.12,.15,span=(-85,85),up=(0,1,0),step=(8,2),thick=.03)
    # a crowned belt over ribbed mail, thighs under pale-edged plates, crowned knees, greaves in tiers, boots
    m.lathe('spine','plate2',[(.3,-.12),(.33,-.1),(.32,.04)],(0,hy+.12,0),n=18,squash=(1,.86));shell(m,'spine','plate',(0,hy+.12,.0),(0,hy+.42,.02),.31,.35,step=(24,4),thick=.045,rim=lambda t:.5+.5*np.maximum((1-abs(((t*2)%1)-.5)*3.2),.7*(1-abs(((t*8)%1)-.5)*2)).clip(0,1)**1.2)
    shell(m,'upperleg.*','plate',(x+.03,K+.2,.07),(x+.06,r.T[1]+.1,.05),.2,.27,span=(-60,130),step=(12,4),thick=.045,rim=lambda t:.55+.45*(1-abs(t-.42)*2).clip(0,1))
    shell(m,'lowerleg.*','plate',(x+.02,K-.14,.05),(x+.02,K+.44,.13),.23,.36,mid=.27,step=(20,4),thick=.05,rim=crown(5,.4,1.2))
    for y0,y1,r0,r1,mt in((.4,.2,.23,.27,'plate2'),(.32,.13,.22,.27,'bronze')):shell(m,'lowerleg.*',mt,(x+.02,y0+.05,.03),(x+.02,y1,.03),r0*.9,r1,step=(12,2),thick=.045,rim=lambda t:.72+.28*(1-abs(((t*2)%1)-.5)*2))
    for a,b in((0,.0),):
        m.sheet('foot.*','plate2',[[(x+.02+np.sin(t)*q,yy,.04+np.cos(t)*q*(1.0 if np.cos(t)<0 else zk)) for t in np.linspace(0,2*PI,13)] for yy,q,zk in((.24,.17,1.1),(.12,.21,1.6),(.0,.225,1.75))],step=(12,2),thick=.03)
    m.plate('foot.*','bronze',[(-.13,.0),(.13,.0),(.15,.14),(0,.26),(-.15,.14)],(x+.02,.1,.3),(-62,0,0),thick=.03,both=False)
    sk,dk,lt='27343a','080e12','6a868a'
    red=plated('5c1410','8e7c58','180404',wu=.05,wv=.13,k=.7)
    def flamed(c):
        o=red(c);u_,v=c.uv.T;x_=abs(((u_*3)%1)-.5)*2;return mix(o,rgb('a07868')[None],sm(.05,.015,abs(v-.62+.3*x_))*.55)
    m.coat('taragamon',skin=skinned(sk,dk,pores=30,k=.4),mail=bands('5a1610','260806',n=13,at=.7),plate=flamed,plate2=plated('5e160f','2c0a08','140303',wu=.03,wv=.1,k=.8),bronze=plated('4a3822','6e5a3a','140d06',wu=.05,wv=.12,k=.8),helm=metal('5a120e','1c0404',k=.7),cream=bone('86744e','3a2a14'),slit=flat('140403'),spine=lambda c:mix(bone('501410','180504')(c),rgb('4a4a50')[None],sm(.25,.0,abs(((c.uv[:,0]*2)%1)-.5))*.5*sm(1.,.3,c.uv[:,1])))
    m.over(flesh(m,('skin',),dk,lt,legs=False));m.over(faced(m,p,s,('skin',),dk,lt,k=.9));m.over(grade(m,.75));m.fine(head=1.8);return m
