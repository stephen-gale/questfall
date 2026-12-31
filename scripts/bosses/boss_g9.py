from boss_g8 import *
# ---- on other people's bones: hands and limbs that go where the joints do
def trollhead(m,C,k,p='skin',b='head',tilt=0):
    """a troll's long face: hooked nose, heavy brow, jaw with tusks, tall ears"""
    R=eul((tilt,0,0));T=lambda *a:V(*C)+R@(V(*a)*k);e=lambda c,r,rot=(0,0,0),both=False,cut=False,q=p:m.ell(b,q,T(*c),V(*r)*k,(rot[0]+tilt,rot[1],rot[2]),both=both,cut=cut)
    e((0,.25,-.15),(.58,.62,.8));e((0,-.1,.2),(.5,.55,.55));e((0,-.6,.4),(.42,.3,.42));e((0,-.85,.55),(.24,.17,.22));e((.34,-.12,.45),(.2,.15,.24),(0,0,-20),True);e((0,.22,.58),(.46,.12,.17));e((.27,.03,.66),(.15,.09,.1),(0,15,0),True,True)
    m.run(b,p,[T(0,.15,.68),T(0,-.08,.95),T(0,-.3,1.02),T(0,-.38,.85)],[.09*k,.11*k,.13*k,.08*k]);e((0,-.6,.78),(.3,.03,.1),cut=True,q='pit');m.ball(b,'eye',T(.27,.02,.57),(.1*k,.07*k,.06*k),both=True,n=6)
    m.tube(b,'tusk',[T(.24,-.7,.7),T(.4,-.75,1.0),T(.46,-.45,1.25),T(.38,-.1,1.32)],[.09*k,.1*k,.075*k,.004],6,smooth=2,both=True)
    m.sheet(b,'ear',[[T(.5,.22,.1),T(.56,.05,-.05),T(.5,-.15,.0)],[T(.95,.55,-.25),T(.98,.3,-.35),T(.8,.1,-.2)],[T(1.35,1.25,-.55),T(1.36,1.22,-.57),T(1.33,1.2,-.55)]],both=True,step=(4,5),thick=.08*k);return T
def trollbody(m,S,E1,W,mats,t=1.):
    """a stooped body on the joints as they lie: long arms, a deep chest pushed forward, bent legs, two-toed feet"""
    P=lambda k:mats.get(k,'skin');Hp,K,F,L=(V(*m.at_(n)) for n in('hips','lowerleg.l','foot.l','upperleg.l'));c=V(0,S[1],S[2])
    m.skin(.05,1.7,'body');m.ell('hips',P('hips'),Hp+V(0,.02,-.01),(.22*t,.14,.16*t));m.cap('spine',P('waist'),Hp+V(0,.08,-.01),c+V(0,-.3,-.06),.17*t,.2*t);m.ell('chest',P('chest'),c+V(0,-.16,-.02),(.32*t,.24,.22*t));m.cap('chest',P('chest'),c+V(-.26,-.03,-.03),c+V(.26,-.03,-.03),.13*t,.13*t);m.ell('chest',P('chest'),c+V(0,-.02,-.13),(.27*t,.2,.13))
    m.run('upperarm.*',P('upperarm'),[S,(S+E1)/2,E1],[.115*t,.1*t,.075*t]);m.run('lowerarm.*',P('lowerarm'),[E1,(E1+W)/2,W],[.075*t*t,.074*t*t,.056*t]);m.run('upperleg.*',P('upperleg'),[L+V(.02,0,0),(L+K)/2+V(.02,0,.02),K],[.14*t,.125*t,.09*t]);m.run('lowerleg.*',P('lowerleg'),[K,(K+F)/2+V(0,0,-.02),F],[.085*t,.08*t,.065*t])
    m.cap('foot.*','skin',F+V(0,-.04,.0),F+V(.01,-.08,.12),.08,.085)
    for s in(-1,1):m.cap('foot.*','skin',F+V(s*.05,-.09,.12),F+V(s*.075,-.1,.27),.062,.056);m.tube('foot.*','nail',[F+V(s*.075,-.1,.31),F+V(s*.08,-.12,.36)],[.035,.01],5,smooth=1)
    m.ell('foot.*','skin',F+V(0,-.1,-.07),(.06,.045,.07))
@boss('drakuru')
def drakuru():
    m=Mould('drakuru',like='mossflayer',tris=3300,tex=1024,res=120);m.shift({'hips':(0,.55,-.04),'chest':(0,-.13,.03),'upperarm.*':(.17,.06,.0),'lowerarm.*':(.03,0,0),'wrist.*':(.03,0,0),'head':(0,.03,.21),'upperleg.*':(.0,-.08,0),'lowerleg.*':(.06,-.16,.14),'foot.*':(.03,-.31,-.14)})
    pose(m,{'hips':UP,'spine':UP,'chest':UP,'head':((0,1,.0),(0,0,1)),'upperarm.*':(.42,-.9,.02),'lowerarm.*':((.1,-.95,.32),(-.8,0,-.55)),'hand.*':((-.12,-.95,.3),(-.85,0,-.4))})
    S,E1,W=(V(*m.at_(n)) for n in('upperarm.l','lowerarm.l','wrist.l'));H=V(*m.at_('head'));K,F,L=(V(*m.at_(n)) for n in('lowerleg.l','foot.l','upperleg.l'))
    trollbody(m,S,E1,W,dict(hips='hide',waist='hide',upperleg='hide',lowerleg='hide',lowerarm='hide'));m.run('chest','skin',[(0,S[1]-.02,S[2]+.05),(0,S[1]+.0,S[2]+.16),H+V(0,.0,.02)],[.15,.12,.1]);grip(m,W,(1,0,0),(0,-1,0),.1,'skin',None,.8,soft=False)
    m.skin(.012,.8,'head');T=trollhead(m,H+V(0,.09,.09),.2,tilt=4)
    # a jerkin of boiled hide with a deep neck edged in fur, a steel plate at the belly; plates down the back
    y=S[1];z=S[2]
    m.sheet('chest','leather',[[(np.sin(a)*.3,y+.1-.02*abs(a),z-.05-np.cos(a)*.22) for a in np.linspace(-2.1,2.1,11)],[(np.sin(a)*.36,y-.1,z-.04-np.cos(a)*.27) for a in np.linspace(-2.45,2.45,11)],[(np.sin(a)*.3,y-.36,z-.05-np.cos(a)*.24) for a in np.linspace(-PI,PI,11)]],step=(18,5),thick=.05)
    m.sheet('chest','furry',[[(s_*.0+x*.3,y+.13-.0*abs(x),z+.07) if 0 else (np.sign(x)*(.1+.19*(1-abs(x))),y-.27+.4*(1-abs(x)),z+.225-.15*(1-abs(x))) for x in xs] for s_,xs in((0,(-.05,-.3,-.6,-.98)),)]*1+[[(np.sign(x)*(.16+.2*(1-abs(x))),y-.29+.4*(1-abs(x)),z+.23-.15*(1-abs(x))) for x in(-.05,-.3,-.6,-.98)]],step=(8,1),thick=.04,both=True)
    m.plate('chest','steel',[(-.2,.05),(-.1,.09),(0,.05),(.1,.09),(.2,.05),(.17,-.05),(.07,-.1),(-.07,-.1),(-.17,-.05)],(0,y-.31,z+.21),(4,0,0),thick=.05,bow=.06);wrap(m,'spine','leather2',[(y-.36,.25,.21,z-.09),(y-.46,.245,.215,z-.12),(Hp:=m.at_('hips')[1]+.02,.265,.215,-.05)],step=(14,3),thick=.04)
    m.plate('chest','leather2',[(-.15,.14),(.15,.14),(.2,0),(.1,-.14),(-.1,-.14),(-.2,0)],(0,y-.06,z-.31),(12,180,0),thick=.05,bevel=.35);m.plate('chest','leather',[(-.13,.1),(.13,.1),(.16,-.06),(.08,-.12),(-.08,-.12),(-.16,-.06)],(0,y-.32,z-.3),(-8,180,0),thick=.05,bevel=.35);m.sheet('hips','leather',[[(-.14,Hp+.02,.15),(0,Hp+.0,.19),(.14,Hp+.02,.15)],[(-.08,Hp-.12,.15),(0,Hp-.14,.18),(.08,Hp-.12,.15)],[(-.02,Hp-.26,.07),(0,Hp-.26,.08),(.02,Hp-.26,.07)]],step=(4,3),thick=.04)
    # shoulders: drums of plank and iron, spiked, bordered in fur, a cold glow about them
    n=nrm(V(1,.55,0));c=S+V(-.03,.1,-.0);cuffs(m,'upperarm.*','wood',c-n*.1,c+n*.18,[(0,.19),(.1,.215),(.85,.2),(1,.17)],8);furred(m,'upperarm.*',c-n*.1,-n,.2,.09,k=9,out=.15);furred(m,'upperarm.*',S+V(.12,-.02,0),(1,-.25,0),.15,.1,k=8);m.lathe('upperarm.*','steel',[(.18,0),(.185,.05),(.12,.11),(.05,.13),(0,.13)],c+n*.16,base(n),8,crease=25);ring_(m,'upperarm.*','steel',c+n*.02,n,.21,.02,8)
    O=[c+n*.25+eul(base(n))@V(np.sin(a)*.13,-.03,np.cos(a)*.13) for a in np.arange(5)*2*PI/5];spikes(m,'upperarm.*',[(o,o+nrm(o-c-n*.05)*.17,.035) for o in O]+[(c+n*.29,c+n*.46,.04)],'steel',n=5);m.ball('upperarm.*','aura',c+n*.05,(.3,.3,.3),n=7)
    # arm wrappings, gauntlets flaring to the elbow, knuckle plates
    cuffs(m,'upperarm.*','leather2',S+V(.17,0,0),E1-V(.02,0,0),[(0,.1),(.2,.13),(.8,.115),(1,.09)],8);m.lathe('upperarm.*','thongs',[(.128,-.02),(.14,0),(.128,.02)],S+V(.24,0,0),(0,0,-90),8)
    cuffs(m,'lowerarm.*','leather',E1+V(.02,0,0),W+V(.03,0,0),[(0,.12),(.05,.19),(.2,.175),(.8,.125),(1,.135)],8,sq=(1,1.05));furred(m,'lowerarm.*',E1+V(.08,0,0),(1,0,0),.175,.09,k=9);furred(m,'lowerarm.*',W,(1,0,0),.12,.08,k=8);slab(m,'hand.*','leather2',W+V(.12,.055,0),(.09,.02,.085),(0,0,-6),(.8,.8));slab(m,'lowerarm.*','thongs',(E1+W)/2+V(.0,.145,0),(.02,.012,.09))
    # trousers plated at the thigh, greaves broad at the knee, fur at top and foot
    loft(m,'upperleg.*','leather2',[oct_(K+V(0,.06,.02),.12,.13),oct_((L+K)/2+V(.03,.03,.03),.15,.155),oct_(L+V(.05,-.02,.0),.15,.17)],40);furred(m,'upperleg.*',K+V(0,.1,.01),(0,-1,0),.115,.09,k=8)
    d=nrm(F-K);cuffs(m,'lowerleg.*','leather',K+V(0,.02,.02),F+V(0,.0,.0),[(0,.14),(.04,.19),(.18,.175),(.75,.115),(.95,.14)],8);furred(m,'lowerleg.*',K+d*.04+V(0,0,.02),d,.17,.08,k=9);furred(m,'lowerleg.*',F-d*.05,d,.115,.08,k=8);m.plate('lowerleg.*','leather2',[(-.13,.04),(0,.1),(.13,.04),(.09,-.08),(0,-.12),(-.09,-.08)],K+V(0,.0,.2),(12,0,0),thick=.045,bow=.05)
    m.coat('drakuru',skin=lambda c:mix(flesh('1c4a78','0c1c44','2c7a96',k=.4)(c),rgb('16245c')[None],sm(.45,.2,c.P[:,1])*.85),hide=skinned('1e1c20','0a090c'),leather=plated('2e2826','0f0c0c',None,3.4),leather2=plated('28262a','0d0b0e',None,4.5),steel=metal('46464c','141418'),wood=bars('3a2e24','100b08',9,0,.12),furry=pelt('6e6250','241d15'),thongs=metal('3a3028','120e0c'),pit=flat('140812'),eye=glowing('5ab8ff','d8f4ff'),tusk=bone('8a8a88','34343a'),nail=bone('2a3a5a','101830'),ear=lambda c:mix(rgb('2a5a84')[None],rgb('7a4668')[None],sm(.5,.15,abs(c.uv[:,0]-.5))*sm(0,.4,c.uv[:,1])),aura=flat('060c22'))
    m.over(lambda c,o:mix(mix(o,rgb('5a3a5c')[None],np.maximum(spot(c,T(0,-.25,1.0),(.03,.05,.05)),0)*c.m('skin')*.8),o*.4,np.maximum(spot(c,T(.27,.1,.62),(.06,.022,.05)),line(c,[T(.1,.1,.75),T(.42,.32,.6)],.012))*c.m('skin')*.8))
    m.kind(eye='glow',aura='halo');m.fine(head=2);return m
AL={'upperarm':'arm','lowerarm':'fore','wrist':'hand','upperleg':'leg','lowerleg':'shin','toes':'foot','spine':'chest'}
def aliased(m):
    """KayKit's names for the joints of a creature that goes on two legs"""
    f=m.b
    def b(n):
        a,_,s=n.lower().partition('.');a=AL.get(a,a)
        return f(a+('.'+s if s else ''))
    m.b=b;g=m._part
    return m
def key_(ground,ink,n=6,at=((0,1),),w=.13):
    """a key pattern: squared spirals in rows (u round, v down) between the `at` heights"""
    I=rgb(ink)
    def f(c):
        o=ground(c)
        for a,b in at:
            v=(c.uv[:,1]-a)/(b-a);u=(c.uv[:,0]*n)%1;on=(v>0)*(v<1);d=np.full(len(u),9.)
            for p,q in(((.08,.08),(.92,.08)),((.92,.08),(.92,.9)),((.92,.9),(.25,.9)),((.25,.9),(.25,.35)),((.25,.35),(.68,.35)),((.68,.35),(.68,.65))):p,q=np.array(p),np.array(q);ab=q-p;h=clip(((u-p[0])*ab[0]+(v-p[1])*ab[1])/(ab@ab),0,1);d=np.minimum(d,np.maximum(abs(u-p[0]-h*ab[0]),abs(v-p[1]-h*ab[1])))
            o=mix(o,I[None]*(.7+.6*fbm(c.P/c.S*30,2))[:,None],sm(w*.75,w*.5,d)*on)
        return o
    return f
@boss('mandokirr')
def mandokirr():
    m=aliased(Mould('mandokirr',like='tuskarr',tris=3000,tex=1024,res=120))
    m.shift({'hips':(0,.24,-.04),'chest':(0,-.13,.08),'arm.*':(-.1,-.22,.12),'fore.*':(-.2,.06,.02),'hand.*':(-.04,.13,-.0),'head':(0,-.32,.24),'leg.*':(-.08,-.0,0),'shin.*':(.03,-.08,.12),'foot.*':(-.0,-.12,-.1)})
    S,E1,W,H,K,F,L=(V(*m.at_(n)) for n in('upperarm.l','lowerarm.l','wrist.l','head','lowerleg.l','foot.l','upperleg.l'));y,z=S[1],S[2]
    trollbody(m,S,E1,W,dict(hips='red',waist='red',chest='suit',upperleg='red2'),t=.87);m.run('chest','skin',[(0,y-.02,z+.06),(0,y+.02,z+.18),H+V(0,.02,.02)],[.16,.12,.1]);m.ell('chest','skin',(0,y-.1,z+.13),(.12,.14,.1))
    m.skin(.012,.75,'head');T=trollhead(m,H+V(0,.1,.1),.2,tilt=5)
    # a band and cheek-guards of gold over red, feathers and teeth hanging; hair swept back in two dark spikes
    m.sheet('head','mask',[[T(np.sin(a)*.62,.62,np.cos(a)*.62-.05) for a in np.linspace(-2.2,2.2,9)],[T(np.sin(a)*.7,.34-.08*np.cos(a*3),np.cos(a)*.78-.02) for a in np.linspace(-2.2,2.2,9)]],step=(12,2),thick=.03);m.sheet('head','goldt',[[T(np.sin(a)*.71,.36-.08*np.cos(a*3),np.cos(a)*.79-.02) for a in np.linspace(-2.2,2.2,9)],[T(np.sin(a)*.73,.26-.08*np.cos(a*3),np.cos(a)*.8-.02) for a in np.linspace(-2.2,2.2,9)]],step=(12,1),thick=.035);gem(m,'head',T(0,.52,.66),(0,.3,1),.03,p='goldt',q='red')
    for s in(1,-1):
        m.sheet('head','mask',[[T(s*.62,.3,.45),T(s*.66,.3,.1)],[T(s*.6,-.2,.5),T(s*.64,-.25,.05)],[T(s*.5,-.55,.4),T(s*.55,-.5,.15)]],step=(2,4),thick=.03);m.tube('head','hair',[T(s*.25,.65,-.1),T(s*.5,1.0,-.45),T(s*.65,1.35,-.95),T(s*.85,1.75,-1.2)],[.05,.05,.035,.003],6,.7,smooth=2)
        for q,p in((.1,'plume'),(.35,'tusk')):m.tube('head',p,[T(s*.62,-.45,q),T(s*.68,-.8,q-.05),T(s*.62,-1.15,q)],[.012,.024,.003],4,.5,smooth=1)
    m.tube('head','horn',[T(0,.35,.78),T(0,.5,1.15),T(0,.95,1.3)],[.045,.035,.003],6,smooth=2)
    # shoulders: two broad red wings rimmed in tan wood, a lesser one below
    for s in(1,):
        n=nrm(V(.8,.6,.0));c=S+V(.03,.12,-.02)
        m.sheet('upperarm.*','redp',[[c+V(-.17,.06,.3),c+V(-.16,.3,.1),c+V(-.15,.3,-.16),c+V(-.16,.02,-.33)],[c+V(.05,-.02,.27),c+V(.08,.2,.09),c+V(.08,.2,-.14),c+V(.05,-.04,-.28)],[c+V(.2,-.16,.2),c+V(.27,-.02,.07),c+V(.27,-.02,-.11),c+V(.2,-.17,-.2)]],step=(6,4),thick=.05)
        m.tube('upperarm.*','rimw',[c+V(-.17,-.12,.24),c+V(-.18,.06,.31),c+V(-.17,.31,.1),c+V(-.16,.31,-.17),c+V(-.17,.02,-.34),c+V(-.16,-.14,-.26)],[.03]*6,4,smooth=1);m.tube('upperarm.*','rimw',[c+V(-.16,.31,.0),c+V(-.14,.42,-.04)],[.05,.003],4,smooth=1)
        m.sheet('upperarm.*','redp',[[c+V(.05,-.12,.23),c+V(.11,.04,.05),c+V(.11,.04,-.1),c+V(.05,-.12,-.24)],[c+V(.23,-.3,.17),c+V(.33,-.2,.04),c+V(.33,-.2,-.09),c+V(.23,-.3,-.18)]],step=(5,3),thick=.05);m.tube('upperarm.*','rimw',[c+V(.23,-.31,.18),c+V(.335,-.21,.04),c+V(.335,-.21,-.09),c+V(.23,-.31,-.19)],[.024]*4,4,smooth=1)
    d=nrm(E1-S)
    for t in(.45,.62,.78):
        q=S+(E1-S)*t;cuffs(m,'upperarm.*','cord',q-d*.015,q+d*.015,[(0,.095),(.5,.112),(1,.095)],8)
    for a in(-.9,0,.9):o=eul(base(d))@V(np.sin(a+.6),0,np.cos(a+.6));m.tube('upperarm.*','tusk',[S+(E1-S)*.4+o*.115,S+(E1-S)*.6+o*.13,S+(E1-S)*.85+o*.1],[.016,.014,.003],4,smooth=1)
    # great red gauntlets with cuffs of worked gold; belt of gold; greaves with gold at the knee, fur at the foot
    d=nrm(W-E1);cuffs(m,'lowerarm.*','redg',E1+d*.0,W+d*.02,[(0,.15),(.3,.135),(.75,.1),(.86,.115),(.93,.1),(1,.105)],9,crease=45);cuffs(m,'lowerarm.*','goldk',E1-d*.045,E1+d*.03,[(0,.15),(.1,.178),(.9,.172),(1,.14)],10);grip(m,W,d,(-.85,0,-.4),.1,'redg',None,.8,soft=False)
    hy=m.at_('hips')[1];wrap(m,'hips','goldk',[(hy+.16,.235,.19,-.05),(hy+.075,.25,.2,-.05)],step=(16,1),thick=.04);m.lathe('hips','goldt',[(.05,0),(.05,.02),(0,.03)],(0,hy+.115,.155),base((0,0,1)),8)
    m.plate('chest','badge',[(-.12,.04),(0,.09),(.12,.04),(.07,-.08),(0,-.12),(-.07,-.08)],(0,y-.36,z+.14),(14,0,0),thick=.03,bow=.03)
    d=nrm(F-K);cuffs(m,'lowerleg.*','redg',K+V(0,.02,.0),F+V(0,.03,0),[(0,.14),(.1,.165),(1,.12)],7,crease=25);cuffs(m,'lowerleg.*','goldt',K+V(0,.07,.0),K+d*.12,[(0,.13),(.2,.18),(.6,.185),(1,.15)],7,crease=22);furred(m,'lowerleg.*',F+V(0,.06,0),d,.125,.1,k=9)
    KG=lambda c:key_(cloth('6e1a10','2a0806',fold=.5),'a85a26',7,((.0,1.),),.1)(c)
    def suit(c):
        q=c.P;o=cloth('6a160e','260604',fold=.5)(c);C_=type(c)(**{**c.__dict__,'uv':np.c_[np.arctan2(q[:,0],q[:,2]-z+.05)/(2*PI)+.5,(y+.12-q[:,1])/.42]});return mix(o,key_(cloth('6a160e','260604',fold=.5),'a8602a',12,((.02,.48),(.52,.98)),.12)(C_),1.)
    m.coat('mandokirr',skin=flesh('2c5a5a','10282e','4a7a70',k=.4),suit=suit,red=cloth('5a120c','200504',fold=.8),red2=lambda c:mix(cloth('661610','240605',fold=.7)(c),rgb('a04a22')[None],sm(.012,.005,abs(((c.P[:,1]*5+1.2*np.abs(np.abs(c.P[:,0])-L[0]-.03)*4)%1)-.5)*.2)*.75),redp=curls(metal('7a100a','2a0403'),'a83018',[[(.1,.2),(.5,.3),(.9,.2)],[(.2,.6),(.6,.7),(.9,.55)]],.012,.5,False),redg=metal('74160e','280504'),redp2=metal('6a100a','200403'),rimw=wood('7a5a34','2c1c0e',9,2),goldt=gold('94701c','3a2204'),goldk=key_(gold('8a6418','2e1a04'),'2a1604',12,((.12,.88),),.13),mask=key_(metal('8a5414','3a1a04'),'6a140c',5,((.05,.95),),.12),badge=curls(metal('6a160e','240504'),'a8602a',[[(0,.8),(.5,.65),(.6,.4),(.2,.2)],[(0,.55),(.3,.5)]],.04,.9),
      cord=metal('6a7a80','242c30'),hair=strands('1c1210','060404',40),plume=quill('2a7a8a','b8482a','16323a'),horn=bone('2e2824','100c0a'),furry=pelt('8a7e64','342c1e'),tusk=bone('a89c7c','4a4030'),nail=bone('4a4a40','1c1c18'),ear=skinned('3c6a64','1c3434'),pit=flat('100606'),eye=glowing('d89020','ffe060'))
    m.over(lambda c,o:mix(o,o*.4,np.maximum(spot(c,T(.27,.1,.62),(.06,.022,.05)),line(c,[T(.1,.1,.75),T(.42,.32,.6)],.012))*c.m('skin')*.8))
    m.kind(eye='glow');m.fine(head=2);return m
def chevrons(a,d,edge,n=3,lit=None):
    """plate in overlapped chevrons, a bright edge to each: v along it, u round"""
    g=metal(a,d,None,.5);A=rgb(a);E_=rgb(edge);D=rgb(d)
    def f(c):
        o=g(c);x=abs(((c.uv[:,0]+.0)%1)-.5)*2;w=(c.uv[:,1]*n+.55*abs(x-.5)*2)%1;o=o*(.6+.65*w)[:,None];o=mix(o,D[None]*.6,sm(.12,.02,w)*.9);return mix(o,E_[None]*(.75+.5*fbm(c.P/c.S*30,2))[:,None],sm(.85,.9,w)*.9)
    return f
@boss('attumenn')
def attumenn():
    m=aliased(Mould('attumenn',like='tuskarr',tris=1900,tex=1024,res=110))
    m.shift({'hips':(0,.28,0),'chest':(0,-.12,0),'arm.*':(-.18,-.08,.04),'fore.*':(-.24,.12,.0),'hand.*':(-.07,.0,-.08),'head':(0,-.05,-.03),'leg.*':(-.09,.02,0),'shin.*':(-.02,-.1,-.02),'foot.*':(.0,-.2,0)})
    S,E1,W,H,K,F,L=(V(*m.at_(n)) for n in('upperarm.l','lowerarm.l','wrist.l','head','lowerleg.l','foot.l','upperleg.l'));y,z=S[1],S[2];hy=m.at_('hips')[1]
    m.skin(.04,1.2,'body');m.ell('hips','redc',(0,hy,0),(.24,.16,.18));m.run('upperarm.*','redc',[S,(S+E1)/2,E1],[.12,.11,.085]);m.run('upperleg.*','redc',[L,(L+K)/2,K],[.14,.12,.085]);m.cap('chest','redc',(0,y-.35,z),(0,y,z),.18,.17)
    # cuirass in worked plates, tassets on a studded belt
    loft(m,'chest','cuirass',[oct_((0,hy+.17,z-.02),.23,.18,.5),oct_((0,y-.3,z-.01),.26,.2,.5),oct_((0,y-.1,z),.32,.23,.5),oct_((0,y+.06,z-.02),.29,.2,.5),oct_((0,y+.14,z-.03),.14,.13,.5)],45)
    m.plate('chest','cuirass2',[(-.2,.14),(0,.18),(.2,.14),(.22,-.02),(.1,-.2),(0,-.26),(-.1,-.2),(-.22,-.02)],(0,y-.1,z+.21),(-2,0,0),thick=.05,bow=.07);loft(m,'hips','belt',[oct_((0,hy+.08,z-.03),.27,.22,.5),oct_((0,hy+.2,z-.03),.265,.215,.5)],45)
    for x in(-.17,0,.17):m.plate('hips','bronze',[(-.075,.06),(.075,.06),(.06,-.06),(0,-.12),(-.06,-.06)],(x,hy+.1,z+.2-abs(x)*.25),(0,x*140,0),thick=.04);bolt(m,'hips',(x,hy+.1,z+.22-abs(x)*.25),(x*2,0,1),.028,'iron')
    # legs: thigh plates in gilt chevrons, folded boots
    for s in(1,):
        loft(m,'upperleg.*','thigh',[oct_(K+V(0,.04,.03),.1,.12,.5),oct_((K+L)/2+V(.015,.0,.03),.14,.15,.5),oct_(L+V(.03,-.0,.02),.145,.165,.5)],50);m.plate('lowerleg.*','goldp',[(-.07,.05),(0,.12),(.07,.05),(.05,-.05),(0,-.1),(-.05,-.05)],K+V(0,.03,.14),(6,0,0),thick=.05,bow=.03)
        cuffs(m,'lowerleg.*','bootl',V(F[0],.12,F[2]),K-V(0,.05,0),[(0,.09),(.3,.105),(.8,.135),(.95,.16)],9,crease=45);cuffs(m,'lowerleg.*','cuffb',K-V(0,.17,0),K-V(0,.02,0),[(0,.15),(.3,.175),(1,.17),(1.01,.12)],9,crease=30)
        loft(m,'foot.*','bootl',[oct_((F[0]+.01,0,F[2]+.1),.1,.22,.5),oct_((F[0]+.01,.05,F[2]+.1),.1,.22,.5),oct_((F[0]+.0,.13,F[2]+.04),.085,.14,.5),oct_((F[0],.2,F[2]),.085,.09,.5)],50);m.sheet('foot.*','cuffb',[[(F[0]-.08,.1,F[2]+.18),(F[0]+.01,.13,F[2]+.2),(F[0]+.1,.1,F[2]+.18)],[(F[0]-.07,.2,F[2]+.08),(F[0]+.0,.24,F[2]+.1),(F[0]+.08,.2,F[2]+.08)]],step=(4,2),thick=.03)
    # gauntlets of brass, flared; iron fists
    d=nrm(W-E1);cuffs(m,'lowerarm.*','gaunt',E1-d*.06,W+d*.02,[(0,.17),(.1,.165),(.6,.115),(1,.095)],9,crease=45);cuffs(m,'lowerarm.*','cuffb',E1-d*.09,E1-d*.02,[(0,.15),(.2,.185),(1,.175)],9,crease=30);grip(m,W,d,(-.9,0,-.3),.085,'iron',None,.8,soft=False,fingers=4)
    # shoulders: on the left three great plates, on the right a lesser one
    for s,rs in((1,((-.02,.13,.17,-6),(.05,.05,.19,-28),(.1,-.06,.18,-50))),(-1,((.0,.06,.15,-20),(.07,-.01,.14,-46)))):
        b='upperarm.l' if s>0 else 'upperarm.r'
        for x,q,r,t in rs:m.lathe(b,'pauld',[(r*1.0,-.08),(r*1.08,-.05),(r*.95,.04),(r*.5,.1),(0,.11)],V(s*(S[0]+x),y+q,z),(0,0,s*t),8,crease=28,squash=(1,1.12));m.lathe(b,'ironb',[(r*1.05,-.09),(r*1.13,-.075),(r*1.07,-.045)],V(s*(S[0]+x),y+q,z),(0,0,s*t),8,crease=28,squash=(1,1.12))
        if s>0:m.plate(b,'pauld',[(-.14,-.06),(.14,-.06),(.13,.12),(0,.2),(-.13,.12)],V(S[0]-.1,y+.26,z-.02),(0,96,0),thick=.05)
    # a scarf over his face, the hood over it, green eyes; horns bound with bands, a skull for a crest and its dark plume
    C=H+V(0,.12,.05);k=.17;m.skin(.012,.6,'head');T=face(m,C,k,'m',p='skin',eyes='eye')
    m.sheet('head','scarf',[[T(np.sin(a)*.72,.0-.12*np.cos(a)*(abs(a)<1.5),np.cos(a)*.86) for a in np.linspace(-PI,PI,13)],[T(np.sin(a)*.78,-.5,np.cos(a)*.9) for a in np.linspace(-PI,PI,13)],[T(np.sin(a)*.95,-1.0,np.cos(a)*1.0) for a in np.linspace(-PI,PI,13)],[(np.sin(a)*(.24-.04*np.cos(a)),y+.1-.17*max(0,np.cos(a)),z+np.cos(a)*.25) for a in np.linspace(-PI,PI,13)]],step=(18,8),thick=.03)
    m.sheet('head','scarf',[[T(np.sin(a)*.3,.98,np.cos(a)*.3-.1) for a in np.linspace(-PI,PI,13)],[T(np.sin(a)*.8,.78,np.cos(a)*.86-.05) for a in np.linspace(-PI,PI,13)],[T(np.sin(a)*.8,.32-.35*sm(1,1.8,abs(a)),np.cos(a)*.9-.0) for a in np.linspace(-PI,PI,13)]],step=(16,4),thick=.04);m.ball('head','scarf',T(0,.88,-.1),(.35*k,.12*k,.35*k),n=7)
    for s in(1,-1):
        for i,(a,e,r0,r1,p) in enumerate((((.72,.35,0),(1.0,.36,.02),.3,.3,'hornb'),((1.0,.36,.02),(1.2,.4,.04),.27,.27,'scarf'),((1.2,.4,.04),(1.48,.48,.06),.27,.25,'hornb'))):m.tube('head',p,[T(s*a[0],a[1],a[2]),T(s*e[0],e[1],e[2])],[r0*k,r1*k],7,smooth=1)
        m.tube('head','hornb',[T(s*1.45,.47,.06),T(s*1.72,.72,.08),T(s*1.75,1.15,.08),T(s*1.6,1.65,.05)],[.24*k,.2*k,.13*k,.003],6,smooth=2)
    m.tube('head','bronze',[T(0,.9,.2),T(0,1.35,.22)],[.028,.022],6,smooth=1);visage(m,'head',T(0,1.6,.3),np.eye(3),.065,both=False,horns=False)
    m.tube('head','plume',[T(0,1.45,.1),T(0,2.05,-.2),T(0,2.0,-.9),T(0,1.2,-1.45),T(0,.0,-1.5),T(0,-.9,-1.3)],[.03,.075,.085,.08,.055,.004],6,.6,up=(1,0,0),smooth=2)
    # the red cape
    m.lathe('chest','iron',[(.2,.0),(.24,.02),(.2,.05)],(0,y+.12,z-.04),n=10,squash=(1.1,.95));ch=m.chain('capeb',[(0,y+.1,z-.2),(0,1.15,z-.3),(0,.65,z-.5)],'chest');m.sway('capeb0',(4,0,1),1);m.sway('capeb1',(6,0,3),1,1.)
    m.sheet('capeb+','cape',[[(x*.22,y+.13,z-.18+.05*x*x) for x in(-1,-.5,0,.5,1)],[(x*.3,1.45,z-.3+.04*x*x) for x in(-1,-.5,0,.5,1)],[(x*.37,.95,z-.42+.03*x*x) for x in(-1,-.5,0,.5,1)],[(x*.44,.38,z-.68+.03*x*x) for x in(-1,-.5,0,.5,1)]],step=(16,9),thick=.025,rim=lambda u:1-.13*abs(((u*7)%1)-.5)*2-.05*np.sin(u*23)**2)
    def capep(c):
        u,v=c.uv.T;s=np.sin((v*12+5*(u-.5)**2*(4-3*v)*-1+.35*fbm(c.P*3,2))*2*PI*.8);o=mix(rgb('6a1414')[None],rgb('300709')[None],sm(-.2,1,s)*.55);o=mix(o,rgb('8a2820')[None],sm(-.4,-1,s)*.35)*(.8+.4*fbm(np.stack([u*60,v*4,u*0],-1),2))[:,None];return mix(o,rgb('5a2a14')[None],sm(.75,1,v)*.6)
    m.coat('attumenn',redc=cloth('5a0a0a','1c0304',fold=.8),scarf=cloth('6a0c0c','260404',fold=.9),cape=capep,cuirass=curls(metal('4c3226','190f0a'),'8a6444',[[(0,.25),(.4,.3),(.8,.2)],[(0,.5),(.4,.56),(.8,.45)],[(0,.75),(.5,.8),(.9,.7)]],.014,.7),cuirass2=curls(metal('5a3c2c','1c110b'),'8a6444',[[(0,.12),(.3,.22),(.5,.5),(.8,.62)],[(0,.5),(.25,.6),(.5,.85)],[(.4,.3),(.8,.42)]],.022,.8),belt=metal('4a3428','18100a'),bronze=metal('6a4a34','20140c'),thigh=chevrons('5a3c28','1c100a','a88050',3),goldp=gold('8a6838','2e1c0c'),gaunt=chevrons('6a4a2a','20140a','9a7444',2),bootl=metal('5c4030','1e120c'),cuffb=metal('3e2a20','140c08'),pauld=curls(metal('58342c','1c0e0b'),'8a5a44',[[(0,.35),(1,.35)],[(0,.7),(1,.7)]],.02,.8,False),iron=metal('3c3c42','101014'),ironb=metal('2c2c32','0c0c10'),
      skin=skinned('4a3a34','1c1412'),eye=glowing('5ac020','d0ff70'),hornb=bone('8a6a4c','2e1c12'),bone=bonewhite('9a8468','3a2c1e'),pit=flat('0c0806'),tooth=flat('a89878'),plume=strands('3a2014','0e0605',36),bolt=metal('6a5a4a','201812'))
    m.kind(eye='glow');m.fine(head=2);return m
from boss_g7 import visage
@boss('shaffar')
def shaffar():
    m=Mould('shaffar',tris=2600,tex=1024,res=120);m.shift({'hips':(0,.2,0),'chest':(0,-.02,0),'upperarm.*':(.05,-.0,0),'head':(0,.03,0),'upperleg.*':(.03,.0,0),'lowerleg.*':(.05,.06,.02),'foot.*':(.03,-.26,0)})
    pose(m,{'hips':UP,'spine':UP,'chest':((0,1,.05),(0,0,1)),'head':((0,1,.05),(0,0,1)),'upperarm.*':(.62,-.78,.05),'lowerarm.*':((.35,-.9,.25),(-1,0,0)),'hand.*':((.05,-.95,.25),(-.9,0,.2)),'upperleg.*':(.16,-1,.04),'lowerleg.*':(.1,-1,-.02)})
    S,E1,W,H,K,F,L=(V(*m.at_(n)) for n in('upperarm.l','lowerarm.l','wrist.l','head','lowerleg.l','foot.l','upperleg.l'));y,z=S[1],S[2]
    # nothing but light within, and the wrappings that hold it
    m.skin(.02,1.6,'body');m.ell('chest','wrap',(0,y-.12,z),(.25,.17,.15));m.ell('spine','wrap',(0,y-.32,z-.02),(.16,.14,.115));m.ell('hips','wrap',(0,L[1]+.04,0),(.17,.11,.12));m.cap('chest','wrap',(-.24,y-.02,z),(.24,y-.02,z),.085,.085);m.run('upperarm.*','wrap',[S,(S*.45+E1*.55)],[.085,.062]);m.run('lowerarm.*','wrap',[E1+(W-E1)*.35,W],[.066,.05]);m.run('upperleg.*','wrap',[L,(L*.5+K*.5)+V(.01,0,.01),L*.12+K*.88],[.105,.105,.082]);m.run('lowerleg.*','wrap',[K+(F-K)*.3,F+V(0,-.02,0)],[.07,.055]);m.cap('foot.*','wrap',F+V(0,-.07,.0),F+V(.01,-.1,.16),.06,.05);grip(m,W,(1,0,0),(0,-1,0),.07,'hands',None,.55,soft=False,fingers=4,long=1.15)
    m.tube('upperarm.*','light',[S*.5+E1*.5,E1],[.05,.052],6,smooth=1);m.tube('lowerarm.*','light',[E1,E1*.6+W*.4],[.055,.05],6,smooth=1);m.tube('lowerleg.*','light',[K+V(0,.06,0),K*.65+F*.35],[.066,.055],6,smooth=1);m.ball('lowerarm.*','glare',E1+V(.03,0,0),(.12,.12,.12),n=7);m.ball('lowerleg.*','glare',K+V(0,-.02,0),(.14,.15,.14),n=7)
    m.skin(.012,.7,'head');C=H+V(0,.12,.04);m.ell('head','wrap',C,(.095,.125,.115));m.ell('head','wrap',C+V(0,-.09,.03),(.07,.06,.08));m.ball('head','light',C+V(0,-.015,.075),(.075,.05,.048),n=8);m.ball('head','glare',C+V(0,-.01,.11),(.13,.12,.08),n=7);m.cap('head','wrap',C+V(-.08,.03,.09),C+V(.08,.045,.09),.02,.02);m.cap('head','wrap',C+V(-.07,-.06,.1),C+V(.075,-.035,.1),.018,.018);m.tube('chest','light',[(0,y-.0,z),C-V(0,.1,0)],[.06,.05],7,smooth=1)
    # a mantle of green and silver scrolls, sweeping up to a point on the left
    A=np.linspace(-PI,PI,17)
    m.sheet('chest','mantle',[[(np.sin(a)*.12,y+.1+.03*np.cos(a)*-1,z+np.cos(a)*.11) for a in A],[(np.sin(a)*.27+.02,y+.08+.05*sm(0,1.2,a)*sm(3,1.5,a),z+np.cos(a)*.19) for a in A],[(np.sin(a)*(.40+.12*sm(.2,1.4,a)*sm(3,1.6,a)),y+.0-.07*np.cos(a)+.16*sm(.3,1.5,a)*sm(2.9,1.7,a)+.05*sm(-.3,-1.5,a)*sm(-2.9,-1.7,a),z+np.cos(a)*.25) for a in A]],step=(26,6),thick=.035)
    m.sheet('upperarm.l','mantle2',[[S+V(-.1,.03,.13),S+V(-.07,.11,0),S+V(-.1,.03,-.13)],[S+V(.08,.01,.14),S+V(.1,.1,0),S+V(.08,.01,-.14)],[S+V(.2,-.04,.05),S+V(.22,-.0,0),S+V(.2,-.04,-.05)]],step=(5,4),thick=.03);m.sheet('upperarm.r','mantle2',[[(S+V(-.08,.02,q[2]))*V(-1,1,1)+V(0,q[1],0) for q in((0,0,-.12),(0,.08,0),(0,0,.12))],[(S+V(.12,.0,q[2]))*V(-1,1,1)+V(0,q[1],0) for q in((0,0,-.1),(0,.07,0),(0,0,.1))]],step=(5,3),thick=.03)
    # forearm guards, tall pointed shin guards, the long loincloth, loose ends
    q=E1*.7+W*.3;m.sheet('lowerarm.*','mantle2',[[E1+V(-.05,.12,.0),E1+V(-.05,.125,.0),E1+V(-.05,.12,.0)],[E1+V(.06,.05,.1),E1+V(.05,.115,.0),E1+V(.06,.05,-.1)],[E1+V(.2,.03,.095),E1+V(.2,.09,.0),E1+V(.2,.03,-.095)],[W+V(-.0,.02,.05),W+V(.02,.055,.0),W+V(0,.02,-.05)]],step=(6,6),thick=.025)
    m.sheet('lowerleg.*','shin',[[K+V(.03,.17,.05),K+V(.035,.18,.055),K+V(.04,.17,.05)],[K+V(-.08,.02,.07),K+V(.02,.02,.14),K+V(.12,.02,.04)],[K+V(-.075,-.18,.05),K+V(.02,-.18,.12),K+V(.105,-.18,.02)],[F+V(-.03,.05,.05),F+V(.02,.04,.08),F+V(.07,.05,.03)]],step=(6,7),thick=.03)
    m.chain('loin',[(0,L[1]+.12,.12),(0,.7,.2),(0,.25,.22)],'hips');m.sway('loin0',(3,0,1),1);m.sway('loin1',(5,0,2),1,.9);m.sheet('loin+','loin',[[(x*.13,L[1]+.15,.14-.03*abs(x)) for x in(-1,0,1)],[(x*.11,.85,.19-.02*abs(x)) for x in(-1,0,1)],[(x*.085,.5,.22) for x in(-1,0,1)],[(x*.01,.2,.22) for x in(-1,0,1)]],step=(5,8),thick=.02);m.sheet('loin+','loin',[[(-x*.12,L[1]+.13,-.14+.03*abs(x)) for x in(-1,0,1)],[(-x*.1,.8,-.18) for x in(-1,0,1)],[(-x*.01+.04,.36,-.2) for x in(-1,0,1)]],step=(5,6),thick=.02);wrap(m,'hips','wrap2',[(L[1]+.18,.17,.13,0),(L[1]+.1,.19,.145,0)],step=(12,1),thick=.03)
    for b,P in(('head',[C+V(.04,.1,-.08),C+V(.16,.1,-.17),C+V(.27,.02,-.2),C+V(.33,-.05,-.18)]),('upperarm.l',[S+V(.17,-.03,-.05),S+V(.2,-.08,-.12),S+V(.3,-.1,-.2),S+V(.42,-.08,-.23)]),('upperarm.r',[(S+V(.17,-.03,-.05))*V(-1,1,1),(S+V(.2,-.08,-.12))*V(-1,1,1),(S+V(.32,-.1,-.2))*V(-1,1,1)])):m.tube(b,'wrap2',P,[.028,.03,.028,.016][:len(P)],4,.2,up=(0,1,.3),smooth=2)
    def bandage(a,d,lit,n=13,gap=.12):
        A_,D,L_=map(rgb,(a,d,lit));g=cloth(a,d,None,fold=.4)
        def f(c):
            q=c.P;w=q[:,1]*n*1.0+np.where(abs(q[:,0])>.33,abs(q[:,0])*n*1.1,q[:,0]*n*.35)+.8*fbm(q*V(4,1,4),2);x=w%1;i=np.floor(w);h=fbm(np.stack([i*.7,q[:,0]*2.2+i,q[:,2]*2.2],-1),2);o=g(c)*(.62+.6*sm(0,.8,x))[:,None];o=mix(o,D[None],sm(.88,.98,x)*.9);return mix(o,L_[None],sm(gap+.12*sm(.45,.7,h)*2,.0,x)*sm(.42,.52,h))
        return f
    SC=[[(.05,.2),(.2,.35),(.35,.2),(.28,.08),(.2,.16)],[(.35,.6),(.5,.42),(.68,.55),(.6,.72),(.5,.62)],[(.7,.25),(.85,.4),(.98,.2)],[(.05,.75),(.2,.6),(.3,.78)],[(.75,.85),(.86,.68),(.97,.82)]]
    def scroll(rep):
        base_=curls(metal('28503f','0a1c16'),'9aaaaa',SC,.05,.95,mirror=False,edge='8a9c9e')
        def f(c):C_=type(c)(**{**c.__dict__,'uv':np.c_[(c.uv[:,0]*rep)%1,c.uv[:,1]]});o=base_(C_);e=np.minimum(c.uv[:,1],1-c.uv[:,1]);return mix(o,rgb('8a9c9e')[None],sm(.08,.05,e))
        return f
    W_=bandage('728c98','26363f','e0f8fc',11,.2);m.coat('shaffar',wrap=W_,wrap2=cloth('5a7478','243438'),hands=bandage('4a6070','1a2832','50687a',22,.02),light=glowing('b0dce4','ffffff',9),glare=flat('2a4448'),mantle=scroll(5),mantle2=scroll(1),shin=scroll(1),loin=lambda c:mix(cloth('54787c','24383c',fold=.9)(c),rgb('14342a')[None],sm(.1,.95,c.uv[:,1])*.85))
    m.kind(light='glow',glare='halo');m.fine(head=2);return m
@boss('omen')
def omen():
    m=Mould('omen',tris=3600,tex=1024,res=130);m.shift({'BackShoulder.*':(.2,0,.42),'IKBackLeg.*':(.2,0,.42),'Tail1':(0,.1,.42),'FrontShoulder.*':(.24,0,-.05),'IKFrontLeg.*':(.24,0,-.05),'Neck2':(0,.0,-.32)})
    H=V(*m.at_('Head'));J=lambda n:V(*m.at_(n));Z=H[2]
    m.skin(.07,2.2,'body');m.ell('Back','fur',(0,1.42,-.1),(.5,.42,.5));m.ell('Torso','fur',(0,1.36,.3),(.46,.42,.5));m.ell('Torso2','fur',(0,1.42,.75),(.62,.5,.45));m.ell('Torso2','fur',(.4,1.5,.8),(.32,.36,.34),both=True);m.ell('Back','fur',(.36,1.3,-.2),(.28,.38,.38),both=True)
    m.run('Neck1','fur',[(.2,1.52,.9),(.38,1.52,1.2)],[.36,.35],both=True)
    a,k,p=J('FrontUpperLeg.L'),J('FrontLowerLeg.L'),J('IKFrontLeg.L');m.run('FrontUpperLeg.*','fur',[a+V(-.02,.25,-.05),k],[.27,.22]);m.run('FrontLowerLeg.*','fur',[k,p+V(0,.1,-.05)],[.2,.17])
    q=J('FF.L');g=V(p[0],0,p[2]);m.cap('FF.*','fur',g+V(0,.17,-.04),g+V(.02,.13,.16),.17,.16)
    for x in(-.13,.0,.13):m.ell('FF.*','fur',g+V(x*1.25,.1,.3),(.08,.1,.17));m.tube('FF.*','claw',[g+V(x*1.25,.15,.38),g+V(x*1.4,.15,.52),g+V(x*1.5,.01,.7)],[.075,.07,.004],5,smooth=2)
    h,u,l,p2=J('BackLeg.L'),J('BackUpperLeg.L'),J('BackLowerLeg.L'),J('IKBackLeg.L');m.run('BackLeg.*','fur',[h,u],[.33,.25]);m.run('BackUpperLeg.*','fur',[u,(u+l)/2,l],[.25,.2,.13]);m.run('BackLowerLeg.*','fur',[l,(l+p2)/2,p2],[.13,.12,.13]);g2=V(p2[0],0,p2[2]);m.cap('FFB.*','fur',g2+V(0,.13,-.02),g2+V(.01,.11,.14),.14,.13)
    for x in(-.1,.0,.1):m.ell('FFB.*','fur',g2+V(x*1.25,.08,.24),(.065,.08,.14));m.tube('FFB.*','claw',[g2+V(x*1.25,.12,.32),g2+V(x*1.4,.12,.43),g2+V(x*1.5,.01,.58)],[.06,.055,.004],5,smooth=2)
    T=[J(f'Tail{i}') for i in(1,3,5,7,8)];m.run('Tail2','fur',[T[0],T[1]],[.17,.17]);m.run('Tail4','fur',[T[1],T[2]],[.17,.14]);m.run('Tail6','fur',[T[2],T[3]],[.14,.08]);m.run('Tail8','fur',[T[3],T[4]+V(0,0,-.15)],[.08,.02])
    # two heads, jaws wide
    for s in(1,-1):
        m.skin(.022,1.3,'head');Ry=eul((3,s*7,0));C=V(s*.41,1.5,Z-.06);k_=.33;Q=lambda x,y_,z_:C+Ry@(V(x,y_,z_)*k_);e=lambda c,r,rot=(0,0,0),p='fur',cut=False:m.ell('Head',p,Q(*c),V(*r)*k_,(rot[0]+3,rot[1]+s*7,rot[2]),cut=cut)
        e((0,.1,-.3),(.98,.95,1.0));e((0,.28,.2),(.75,.5,.6));m.run('Head','fur',[Q(0,.12,.5),Q(0,.02,1.0),Q(0,-.03,1.38)],[.42*k_,.33*k_,.25*k_]);e((0,.08,1.55),(.17,.13,.12),p='nose')
        for t in(1,-1):e((t*.42,.42,.45),(.32,.13,.22),(0,0,-t*18));e((t*.62,-.15,.1),(.4,.5,.55));e((t*.38,.22,.68),(.17,.09,.13),(0,t*20,-t*14),'soot',True)
        m.run('Head','fur',[Q(0,-.6,.05),Q(0,-.95,.5),Q(0,-1.08,.85)],[.42*k_,.3*k_,.2*k_]);e((0,-.45,.75),(.4,.52,.85),(38,0,0),'gum',True)
        m.sheet('Head','tongue',[[Q(x*.2,-.5,.1) for x in(-1,0,1)],[Q(x*.24,-.68+.06*abs(x),.5) for x in(-1,0,1)],[Q(x*.12,-.72,.95) for x in(-1,0,1)]],step=(3,3),thick=.04)
        for t in(1,-1):
            m.ball('Head','eye',Q(t*.36,.23,.64),(.045*k_/.33,.028,.03),n=6);m.ball('Head','glare',Q(t*.37,.23,.7),(.09,.075,.06),n=6)
            for i in range(5):
                f=(1.45 if i==1 else .8+.1*(i%2));m.tube('Head','tooth',[Q(t*(.13+.065*i),-.2-.05*i,1.4-.22*i),Q(t*(.14+.07*i),-.2-.05*i-.26*f,1.42-.22*i)],[.026,.003],4,smooth=1);m.tube('Head','tooth',[Q(t*(.1+.07*i),-.92+.07*i,.98-.18*i),Q(t*(.12+.075*i),-.92+.07*i+.24*f,1.04-.18*i)],[.024,.003],4,smooth=1)
            m.sheet('Head','earp',[[Q(t*.42,.78,-.02),Q(t*.72,.72,-.2),Q(t*.95,.4,-.08)],[Q(t*.62,1.2,.0),Q(t*.95,1.1,-.2),Q(t*1.2,.72,-.02)],[Q(t*1.05,1.62,-.05),Q(t*1.14,1.55,-.12),Q(t*1.22,1.42,-.05)]],step=(4,4),thick=.05)
        # collar of dark iron, spiked along the top
        c=V(s*.4,1.5,Z-.36);n=nrm(V(s*.12,.02,1));m.lathe('Neck3','iron',[(.4,-.1),(.46,-.09),(.47,.08),(.4,.1)],c,base(n),10,crease=25,squash=(1.,1.05))
        for a_ in(-.95,-.45,.05,.5) if s>0 else (.95,.45,-.05,-.5):o=V(np.sin(a_),np.cos(a_),0);spikes(m,'Neck3',[(c+o*.45,c+o*.68+V(0,0,-.02),.05)],'steel',n=5)
    # shoulder plates with their horns of steel; engraved bracers; bands behind
    c=V(.72,1.7,.8);n=nrm(V(.75,.7,-.1));m.lathe('FrontShoulder.*','steel2',[(.38,-.14),(.36,-.02),(.24,.1),(0,.15)],c,base(n),7,crease=22,squash=(1.,1.15));m.lathe('FrontShoulder.*','iron',[(.38,-.17),(.43,-.13),(.38,-.09)],c,base(n),7,crease=22,squash=(1.,1.15))
    spikes(m,'FrontShoulder.*',[(c+V(.24,-.02,z_),c+V(.45,.16,z_*1.7),.07) for z_ in(-.2,.02,.24)]+[(c+n*.1,c+n*.42+V(0,.05,0),.08)],'steel',n=5,s=1)
    k=J('FrontLowerLeg.L');pt=g+V(0,.2,-.04);m.lathe('FrontLowerLeg.*','brace',[(.27,.0),(.32,.04),(.31,.4),(.33,.48),(.26,.52)],V(p[0]+.0,.3,(p[2]+k[2])/2-.03),(-10,0,0),7,crease=22,squash=(1.,1.1));cuffs(m,'BackLowerLeg.*','brace',l+V(0,-.02,.02),p2*.45+l*.55,[(0,.18),(.2,.21),(.8,.2),(1,.17)],8)
    # white fire down his back
    for z_,h_,w in((.55,.75,.6),(.2,.6,.5),(-.15,.5,.4),(-.5,.4,.32)):flame(m,'Torso' if z_>0 else 'Back',(0,1.7 if z_>-.3 else 1.58,z_),h_,w,'wfire',lean=(0,0,-.18))
    for i,(b,z_) in enumerate((('Tail3',T[1]),('Tail5',T[2]))):flame(m,b,z_+V(0,.08,0),.32-.06*i,.24,'wfire',n=1,lean=(0,0,-.12))
    m.ball('Torso','whalo',(0,1.95,.35),(.42,.4,.5),n=8)
    F_=fur('5a5f8e','272a52','4a4a7a',.8,30,at=-.5,way=(0,.25,1))
    def coat_(c):q=c.P;o=F_(c);w=fbm(q*V(7,3,2.2)+3,3);o=mix(o,rgb('8490b6')[None],sm(.42,.8,w)*.6);o=mix(o,rgb('343868')[None],sm(.5,.15,w)*.4);return mix(o,rgb('3a3478')[None],sm(.9,.2,q[:,1])*.45)
    m.coat('omen',fur=coat_,soot=skinned('1c1a30','0a0a14'),nose=skinned('1a1216','060406'),gum=skinned('5a0c10','1c0406'),tongue=skinned('6a1418','300608'),earp=lambda c:mix(coat_(c),rgb('16162a')[None],sm(.42,.2,abs(c.uv[:,0]-.5))*sm(.0,.3,c.uv[:,1])*(c.N[:,2]>.0)*.7),claw=bone('2a1626','0c060c'),tooth=bone('b89a5a','5a4020'),iron=curls(metal('2a2826','0c0b0a'),'4a463e',[[(0,.3),(1,.3)],[(0,.7),(1,.7)]],.03,.6),steel=metal('7a7682','26222c'),steel2=curls(metal('5a5660','1e1b22'),'2a262c',[[(0,.45),(1,.45)]],.03,.8),
      brace=lambda c:curls(metal('3e3b3a','121010'),'7a7670',[[(.05,.5),(.2,.32),(.38,.4),(.36,.6),(.24,.56)],[(.5,.5),(.66,.32),(.86,.4),(.84,.62),(.72,.58)],[(0,.12),(1,.12)],[(0,.85),(1,.85)]],.028,.85,False)(type(c)(**{**c.__dict__,'uv':np.c_[(c.uv[:,0]*3.5)%1,c.uv[:,1]]})),eye=flat('ff2010'),glare=flat('4a0606'),wfire=fade(fire('4a4a8a','a0a4d0','20204a'),tip=.55),whalo=flat('2a2a52'))
    m.kind(eye='glow',glare='halo',wfire='light',whalo='halo');m.fine(head=1.9);return m
