from boss_g4 import *
# ---- Mimiron, the clockwork gnome of the titans' make
def spiral(p,ink,turns=2.2,w=.09):
    """a curl drawn on a round face (a plate)"""
    I=rgb(ink)
    def f(c):x,y=((c.uv-.5)*2).T;r=np.hypot(x,y);t=np.arctan2(y,x)/(2*PI);z=abs((r*turns-t)%1-.5);o=p(c);o=mix(o,I[None],sm(w*2,w,z)*sm(1,.9,r));return mix(o,clip(p(c)*1.5,0,1),sm(w*3.6,w*2.4,z)*sm(w*1.6,w*2.3,z)*.6)
    return f
@boss('mimiron')
def mimiron():
    m=Mould('mimiron',like='tuskarr',tris=1300,tex=1024,res=90);m.shift({'arm.*':(-.08,-.36,0),'fore.*':(-.02,.16,0),'hand.*':(.0,.12,-.06),'head':(0,-.36,-.02)})
    for a in('Idle','Run','Hit'):m.hold('arm.*',(0,0,-24),(a,));m.hold('fore.*',(0,0,10),(a,))
    H=V(0,1.87,.04)
    # his great round head: brow band, cheeks, a pointed nose, whiskers cut from plate
    m.skin(.02,1,'head');m.ell('head','bronze',H,(.37,.38,.37));m.ell('head','face',H+(0,-.13,.2),(.25,.2,.2));m.ell('head','face',H+(.14,-.1,.27),(.1,.09,.09),both=True);m.cap('head','nose',H+(0,.05,.36),H+(0,-.06,.5),.055,.022);m.ell('head','face',H+(0,-.29,.24),(.17,.09,.13));m.ell('head','eyepit',H+(.145,.035,.385),(.08,.07,.07),(0,10,0),both=True,cut=True)
    m.ball('head','eye',H+(.145,.035,.33),(.062,.055,.04),both=True,n=8);m.ball('head','glare',H+(.145,.035,.36),(.12,.12,.09),both=True,n=7)
    for s in(1,-1):
        m.tube('head','brow',[H+(s*.015,.04,.4),H+(s*.08,.16,.42),H+(s*.16,.3,.4),H+(s*.2,.43,.38),H+(s*.32,.56,.4)],[.035,.075,.085,.06,.004],6,.45,up=(0,-.2,1));m.tube('head','brow',[H+(s*.17,.32,.4),H+(s*.19,.42,.42),H+(s*.16,.5,.42)],[.045,.03,.004],5,.5,smooth=1)
        m.tube('head','tache',[H+(s*.01,-.13,.43),H+(s*.12,-.14,.42),H+(s*.25,-.2,.35),H+(s*.33,-.32,.32),H+(s*.36,-.45,.33)],[.04,.065,.06,.04,.004],6,.5,up=(0,0,1))
        m.plate('head','ear',poly(8,.115),H+(s*.4,0,.02),(0,s*18,0),thick=.09,bevel=.25);m.tube('head','bronze',[H+(s*.32,0,0),H+(s*.4,0,.02)],[.06,.07],6,smooth=1)
        for y,z in((.2,.27),(.2,-.1),(-.05,-.3)):x=(.37**2-y*y-min(z*z,.1))**.5*.94;bolt(m,'head',H+(s*x*(.8 if z!=-.1 else .97),y,z),(s,y,z),.02)
    ring_(m,'head','band',H+(0,.14,0),(0,1,.1),.355,.03,12);jewel(m,'head',H+(0,.24,.32),(0,.45,1),.045,long=1.2,q='band')
    m.plate('head','beard',[(-.07,.03),(.07,.03),(.05,-.08),(.015,-.2),(-.015,-.2),(-.05,-.08)],H+(0,-.4,.35),(-8,0,0),thick=.05,bow=.02);slab(m,'head','dark',H+(0,-.255,.375),(.09,.014,.02));m.lathe('head','dark',[(.12,1.4),(.09,1.5),(.13,1.56)],(0,0,.0),n=8)
    # his breastplate, the core burning in it; the pack on his back with its arrow of light
    loft(m,'chest','bronze',[oct_((0,.93,.02),.29,.21),oct_((0,1.1,.03),.33,.25),oct_((0,1.3,.02),.34,.25),oct_((0,1.45,.0),.24,.18)],28);m.sheet('chest','plate',[[(-.2,1.42,.19),(0,1.44,.23),(.2,1.42,.19)],[(-.27,1.22,.25),(0,1.23,.33),(.27,1.22,.25)],[(-.16,1.02,.25),(0,1.0,.3),(.16,1.02,.25)]],step=(6,5),thick=.05,rim=lambda u:1-.35*(2*u-1)**2)
    m.lathe('chest','band',[(.115,-.02),(.115,.03),(.08,.04)],(0,1.25,.33),base((0,.05,1)),8,crease=25);m.ball('chest','eye',(0,1.25,.345),(.075,.075,.035),n=9);m.ball('chest','glare',(0,1.25,.37),(.15,.15,.08),n=7)
    loft(m,'hips','band',[oct_((0,.88,.02),.3,.22),oct_((0,.95,.02),.305,.23)],20)
    for x in(-.2,.2):bolt(m,'chest',(x,1.05,.25),(0,0,1),.022)
    loft(m,'chest','dark',[oct_((0,.98,-.27),.09,.06),oct_((0,1.2,-.3),.1,.1),oct_((0,1.42,-.22),.08,.07)],28);m.plate('chest','eye',[(-.012,-.12),(.012,-.12),(.012,.06),(.05,.05),(0,.14),(-.05,.05),(-.012,.06)],(0,1.24,-.41),(-8,180,0),thick=.02)
    for s in(1,-1):slab(m,'chest','band',(s*.2,1.2,-.24),(.035,.2,.03),(0,0,s*6))
    # hips like riveted breeches
    loft(m,'hips','breech',[oct_((0,.6,.03),.09,.13),oct_((0,.68,.02),.25,.19),oct_((0,.82,.02),.3,.22),oct_((0,.9,.02),.29,.21)],28)
    for x,y in((0,.8),(.13,.79),(-.13,.79)):bolt(m,'hips',(x,y,.235),(0,0,1),.022)
    # arms: a lit shoulder, a thin jointed arm, a gauntlet as wide as his head, plated fingers
    A,F,Hn=(V(*m.at_(n)) for n in('arm.L','fore.L','hand.L'))
    d=nrm(F-A);m.lathe('arm.*','bronze',[(.06,-.1),(.12,-.08),(.135,.03),(.1,.11)],A,base(d),8,crease=25);m.lathe('arm.*','strap',[(.125,-.045),(.142,-.03),(.142,.0),(.125,.012)],A,base(d),8);m.ball('arm.*','flare',A+V(.1,.1,0),(.13,.17,.13),n=7);m.ball('arm.*','eye',A+V(.05,.09,0),(.05,.04,.07),n=7)
    m.tube('arm.*','dark',[A+d*.08,F],[.05,.055],6,smooth=1);m.ball('arm.*','band',F,.075,n=7);e=nrm(Hn-F)
    m.lathe('fore.*','bronze',[(.07,.0),(.13,.03),(.155,.09),(.15,.2),(.1,.24)],F,base(e),8,crease=22);m.lathe('fore.*','band',[(.155,.085),(.168,.1),(.155,.12)],F,base(e),8,crease=22);m.lathe('fore.*','plate',[(.15,.15),(.18,.2),(.16,.26),(.1,.27),(0,.25)],F,base(e),8,crease=22)
    for k in range(4):a=k*PI/2+.4;o=eul(base(e))@V(np.sin(a),0,np.cos(a));bolt(m,'fore.*',F+e*.15+o*.15,o,.024)
    m.ball('hand.*','bronze',Hn+e*.05,(.075,.1,.11),base(e),n=8)
    for i in range(3):z=(i-1)*.075;a=Hn+e*.1+V(.03,0,z);m.tube('hand.*','finger',[a,a+e*.1+V(.03,0,z*.2),a+e*.2+V(.0,0,z*.2),a+e*.27+V(-.07,0,z*.1)],[.036,.042,.036,.016],5,smooth=1)
    a=Hn+e*.03+V(-.05,0,.08);m.tube('hand.*','finger',[a,a+e*.1+V(-.04,0,.06),a+e*.17+V(-.05,0,.04)],[.034,.036,.014],5,smooth=1)
    # legs: light runs down each thigh to the knee; boots that curl
    L,S,Ft=(V(*m.at_(n)) for n in('leg.L','shin.L','foot.L'))
    m.tube('leg.*','bronze',[L+V(-.06,.02,.02),(L+S)/2,S],[.13,.12,.1],7,smooth=1);m.tube('leg.*','strap',[L+V(-.02,0,.155),(L+S)/2+V(.03,.02,.128),S+V(.05,.06,.1)],[.02,.026,.022],4,smooth=1);m.tube('leg.*','strap',[L+V(-.02,0,-.12),(L+S)/2+V(.03,.02,-.125),S+V(.02,.05,-.12)],[.02,.024,.02],4,smooth=1)
    m.lathe('shin.*','strap',[(.125,.0),(.15,.02),(.14,.07),(.11,.08)],S+V(0,-.05,0),(12,0,0),8);m.ball('shin.*','flare',S+V(.02,0,-.05),(.17,.15,.17),n=7)
    loft(m,'shin.*','bronze',[oct_(S+V(.01,-.26,0),.12,.14),oct_(S+V(0,-.14,.01),.14,.16),oct_(S+V(0,-.03,.02),.165,.18),oct_(S+V(0,.0,.02),.13,.14)],28);slab(m,'shin.*','plate',S+V(0,-.05,.17),(.08,.07,.025),(-10,0,0),(.7,1))
    f=V(Ft[0],0,Ft[2]);loft(m,'foot.*','boot',[oct_(f+V(.01,.0,.1),.16,.29,.4),oct_(f+V(.01,.05,.1),.165,.29,.4),oct_(f+V(.0,.15,.06),.14,.19,.4),oct_(f+V(0,.24,.03),.13,.14,.4)],28);m.tube('foot.*','boot',[f+V(.02,.08,.3),f+V(.02,.07,.44),f+V(.02,.15,.52),f+V(.02,.22,.47)],[.1,.07,.04,.006],6,smooth=2)
    for s in(1,-1):bolt(m,'foot.*',f+V(s*.14,.12,.04),(s,.2,0),.03)
    slab(m,'foot.*','band',f+V(.01,.17,.2),(.045,.03,.08),(35,0,0))
    B=plated('4a3020','160c08','1c3018',2.6)
    m.coat('mimiron',bronze=B,face=plated('6a4228','23110a','14240f',4.5),nose=metal('8a5a30','3a1e0e'),eyepit=flat('100a06'),eye=glowing('30c468','a8ffb4',9),glare=flat('0a4a1c'),flare=flat('0a4048'),strap=glowing('2cc070','8cf4b0',7),gem=glowing('2fc884','c0ffe0',12),brow=curls(metal('284a26','0c180c',k=.4),'0c180c',[[(.5,0),(.5,1)]],.05,.5,False),tache=metal('5a3a24','1a0e08','24401e'),beard=curls(metal('3a3a22','14140a'),'10180c',[[(.2,.0),(.35,.6),(.5,.95)],[(.8,.0),(.65,.6),(.5,.95)]],.04,.7,False),band=metal('33251a','120a06','1e3a1e'),plate=curls(plated('5c3a24','1e0f08','1c3018',4),'2a4a20',[[(0,.12),(.5,.2),(.8,.5),(.45,.86),(0,.95)]],.03,.8),
      ear=spiral(plated('5a3a24','1c0e08',None,3),'140a06'),dark=metal('1e1512','080504'),breech=plated('3c2618','120a06','16240f',3),finger=bands('5a3420','20100a',4,.7,.15),boot=plated('35211a','100806','16240f',2.6),bolt=metal('6a4a30','20120a'))
    lit=('eye','glare','flare','strap','gem')
    def dusk(c,o):
        g=1-sum(c.m(n) for n in lit);z=cells(c.P/c.S*6+2);h=np.maximum(c.m('bronze'),c.m('face'))*(c.P[:,1]>1.5);o=mix(o,rgb('160b06')[None],sm(.05,.02,z)*h*.9);o=mix(o,rgb('b07850')[None],sm(.05,.065,z)*sm(.1,.075,z)*h*.45);return o*(1-.36*g)[:,None]
    m.over(dusk);m.kind(eye='glow',strap='glow',gem='glow',glare='halo',flare='halo');m.fine(head=1.7);return m
# ---- Mekgineer Thermaplugg in his crusher
@boss('thermaplugg')
def thermaplugg():
    m=Mould('thermaplugg',tris=500,tex=1024,res=60);m.shift({'upperarm.*':(.1,.32,0),'head':(0,.42,0),'chest':(0,.05,0),'upperleg.*':(.2,.0,0),'lowerleg.*':(0,.12,0),'foot.*':(0,-.12,0)})
    U={'hips':((0,1,0),(0,0,1)),'spine':((0,1,0),(0,0,1)),'chest':((0,1,0),(0,0,1)),'head':((0,1,0),(0,0,1)),'upperarm.l':(.72,-.66,.2),'lowerarm.l':((.1,.05,1),(-1,0,0)),'hand.l':((0,1,.1),(0,.1,-1)),'upperarm.r':(-.75,-.62,.1),'lowerarm.r':((.1,-.62,.75),(0,-1,-.5)),'hand.r':((.15,-.3,.95),(0,-1,-.3))}
    pose(m,U,more=('Unarmed_Idle',))
    # the great round body: orange above, grey belly, red below; the lamp in it
    m.lathe('chest','red',[(.2,1.12),(.42,1.18),(.5,1.3)],n=10,crease=22);m.lathe('chest','grey',[(.5,1.3),(.6,1.5),(.62,1.75)],n=10,crease=22);m.lathe('chest','orange',[(.62,1.74),(.66,1.78),(.62,1.86),(.55,2.05),(.4,2.2),(.24,2.28)],n=10,crease=22);m.lathe('chest','orange',[(.63,1.44),(.66,1.48),(.62,1.52)],n=10,crease=22)
    m.sheet('chest','red',[[(.3,2.05,.44),(.42,1.96,.4),(.52,1.88,.28)],[(.2,1.88,.56),(.38,1.86,.5),(.54,1.8,.34)]],both=True,step=(4,2),thick=.05);slab(m,'chest','slot',(0,2.03,.46),(.24,.1,.04),(-28,0,0))
    n=nrm(V(0,-.08,1));m.lathe('chest','orange',[(.26,-.08),(.27,.03),(.2,.07),(.17,.03)],(0,1.52,.56),base(n),8,crease=25);m.lathe('chest','steel',[(.18,.03),(.13,.01),(.1,.05)],(0,1.52,.56),base(n),8);m.ball('chest','lamp',(0,1.52,.59),(.1,.1,.07),n=9);m.ball('chest','glare',(0,1.52,.64),(.24,.24,.14),n=8);loft(m,'chest','orange',[oct_((0,1.14,.4),.14,.05),oct_((0,1.26,.5),.24,.05),oct_((0,1.33,.56),.2,.04)],28)
    m.ball('chest','grey',(0,1.68,-.5),(.3,.28,.2),n=10);loft(m,'chest','red',[oct_((0,1.2,-.42),.16,.08),oct_((0,1.38,-.5),.26,.1),oct_((0,1.48,-.5),.2,.1)],28)
    # the gnome himself under his dome: goggles
    m.lathe('head','orange',[(.24,2.16),(.25,2.3),(.225,2.31)],(0,0,.02),n=8,crease=25);m.lathe('head','cap',[(.225,2.42),(.23,2.46),(.18,2.56),(.09,2.63),(0,2.65)],(0,0,.0),n=8,crease=25);m.ball('head','skin',(0,2.36,.03),(.17,.13,.16),n=9);m.ball('head','skin',(0,2.33,.2),(.03,.03,.04),n=6)
    for s in(1,-1):m.lathe('head','steel',[(.055,-.03),(.06,.03),(.045,.04)],(s*.065,2.375,.17),base((s*.15,0,1)),8);m.ball('head','goggle',(s*.065,2.375,.2),(.045,.045,.025),n=8);slab(m,'head','orange',(s*.215,2.38,.02),(.03,.09,.06))
    for a in(-.9,.9,PI):slab(m,'head','orange',(np.sin(a)*.2,2.37,np.cos(a)*.18),(.03,.07,.02),(0,np.degrees(a),0))
    # shoulder lamps, fins, perforated pipes
    for s in(1,-1):
        m.lathe('chest','steel',[(.13,-.16),(.17,-.1),(.18,.07),(.13,.1),(.11,.06)],(s*.4,2.36,.12),base((s*.1,0,1)),8,crease=25);m.ball('chest','lamp',(s*.408,2.36,.2),(.1,.1,.05),n=8);m.ball('chest','glare',(s*.41,2.36,.25),(.2,.2,.1),n=7);m.tube('chest','steel',[(s*.3,2.1,.1),(s*.4,2.3,.08)],[.07,.06],5,smooth=1)
        m.plate('chest','fin',[(0,0),(.2,.08),(.5,.72),(.62,1.12),(.3,.82),(.02,.4)] if s>0 else [(0,0),(-.2,.08),(-.5,.72),(-.62,1.12),(-.3,.82),(-.02,.4)],(s*.3,1.88,-.32),(-6,0,0),thick=.09)
        for a,e,r in(((s*.22,1.95,-.42),(s*.4,2.75,-.62),.07),((s*.36,1.85,-.4),(s*.72,2.15,-.8),.055),((s*.12,1.98,-.45),(s*.16,2.5,-.72),.055)):m.tube('chest','pipe',[a,e],[r,r*1.05],6,smooth=1);d=nrm(V(*e)-V(*a));m.lathe('chest','slot',[(r*.8,.003),(0,.0)],e,base(d),6)
    # shoulders: round caps, a lamp on each, a grey belly to them and a red keel
    S=V(*m.at_('upperarm.l'));y=S[1];c=S+V(.08,.06,0)
    m.ball('upperarm.*','orange',c,(.3,.37,.36),n=12);m.ball('upperarm.*','grey',c+V(.03,-.0,.0),(.28,.3,.375),n=10);loft(m,'upperarm.*','red',[oct_(c+V(.31,0,0),.03,.07,.4,eul((0,0,-90))),oct_(c+V(.27,-.0,.0),.12,.12,.4,eul((0,0,-90)))],28);m.lathe('upperarm.*','slot',[(.31,-.05),(.325,0),(.31,.05)],c,(0,0,0),12,squash=(1,1.18))
    n=nrm(V(-.15,1,.0));m.lathe('upperarm.*','steel',[(.13,-.05),(.14,.02),(.1,.04)],c+V(-.05,.36,0),base(n),8,crease=25);m.ball('upperarm.*','lamp',c+V(-.05,.38,0),(.095,.04,.095),n=8)
    m.tube('upperarm.*','iron',[S+V(.2,0,0),(1.24,y,0)],[.1,.09],7,smooth=1)
    # his right arm: a slotted elbow, cylinders, the grinder with its crescent guard
    E_=V(-1.21,y,0);loft(m,'lowerarm.r','orange',[oct_(E_+V(.12,0,0),.13,.15,.35,eul((0,0,90))),oct_(E_+V(-.12,0,0),.16,.17,.35,eul((0,0,90))),oct_(E_+V(-.17,0,0),.1,.12,.35,eul((0,0,90)))],28);slab(m,'lowerarm.r','slot',E_+V(0,.02,.165),(.09,.09,.02));m.tube('lowerarm.r','iron',[E_+V(-.1,0,0),E_+V(-.42,0,0)],[.09,.08],7,smooth=1)
    for q in(.13,-.13):m.lathe('lowerarm.r','steel',[(.07,0),(.075,.2),(.05,.24)],E_+V(-.12,q,-.04),(0,0,90),6,crease=30)
    c=V(-1.84,y,0);R=base((-1,0,.0));m.lathe('hand.r','steel',[(.18,-.28),(.3,-.24),(.32,-.1)],c,R,10,crease=22);m.lathe('hand.r','redtin',[(.33,-.1),(.35,-.06),(.35,.16),(.33,.19)],c,R,10,crease=22);m.lathe('hand.r','iron',[(.33,.18),(.42,.24),(.43,.42),(.38,.47)],c,R,10,crease=22);m.lathe('hand.r','grind',[(.38,.47),(.3,.5),(0,.51)],c,R,10,crease=22)
    for i in range(4):a=i*PI/2;m.lathe('hand.r','grate',[(.09,-.1),(.09,.1)],c+V(-.05,np.cos(a)*.33,np.sin(a)*.33),(0,0,90),6)
    P=[]
    for r_,t_ in((.47,.0),(.56,.12)):P.append([(-1.98-t_*.4,y+np.cos(a)*r_,np.sin(a)*r_) for a in np.linspace(PI-1.35,PI+1.35,9)])
    m.sheet('hand.r','orange',P,step=(10,2),thick=.07);m.tube('hand.r','orange',[(-1.7,y-.2,0),(-1.8,y-.5,0),(-2.0,y-.52,0)],[.07,.07,.05],5,smooth=1)
    # his left: a ribbed cylinder across the wrist, three fingers of piston and orange claw, a thumb
    E_=V(1.21,y,0);m.lathe('lowerarm.l','steel',[(.1,-.16),(.15,-.12),(.15,.12),(.1,.16)],E_,(90,0,0),6,crease=22);[m.lathe('lowerarm.l','redtin',[(.09,0),(.09,.04),(.05,.06)],E_+V(0,0,s*.15),base((0,0,s)),5) for s in(1,-1)];m.tube('lowerarm.l','iron',[E_,E_+V(.42,0,0)],[.09,.1],7,smooth=1);m.lathe('lowerarm.l','orange',[(.12,.1),(.17,.16),(.16,.3),(.1,.33)],E_,(0,0,-90),8,crease=25)
    c=V(1.72,y,0);m.lathe('hand.l','ribbed',[(.14,-.34),(.15,-.3),(.15,.3),(.14,.34)],c,(90,0,0),8,crease=22)
    for s in(1,-1):m.lathe('hand.l','steel',[(.15,0),(.19,.03),(.17,.08),(.1,.1)],c+V(0,0,s*.33),base((0,0,s)),5,crease=22);m.lathe('hand.l','redtin',[(.08,.09),(.08,.14),(.05,.16)],c+V(0,0,s*.33),base((0,0,s)),5)
    for z in(-.23,0,.23):
        a=c+V(.1,.05,z);loft(m,'hand.l','orange',[oct_(a+V(q,0,0),r_,r_*.8,.35,eul((0,0,-90))) for q,r_ in((.0,.06),(.06,.1),(.14,.1),(.2,.05))],28);m.lathe('hand.l','ribbed',[(.07,.18),(.075,.2),(.075,.46),(.06,.48)],a,(0,0,-90),7,crease=30);b=a+V(.52,0,0);m.ball('hand.l','iron',b,.085,n=6);loft(m,'hand.l','orange',[oct_(b+V(.02,0,0),.06,.07,.35,eul((0,0,-90))),oct_(b+V(.1,-.03,0),.1,.09,.35,eul((0,0,-90))),oct_(b+V(.24,-.14,0),.07,.06,.35,eul((0,0,-110))),oct_(b+V(.33,-.28,0),.01,.01,.35,eul((0,0,-130)))],28)
    m.tube('hand.l','iron',[c+V(0,-.1,.0),c+V(.02,-.3,0)],[.06,.06],6,smooth=1);loft(m,'hand.l','orange',[oct_(c+V(.04,-.5,0),.01,.01),oct_(c+V(.04,-.38,0),.07,.06),oct_(c+V(.03,-.28,0),.05,.05)],28)
    # hips: slotted orange boxes, legs of piston, boots capped in orange and red over drums
    m.lathe('hips','iron',[(.1,.78),(.13,.82),(.13,.95),(.2,1.0)],n=8,crease=25);loft(m,'hips','orange',[oct_((0,.92,.02),.2,.16),oct_((0,1.0,.02),.32,.26),oct_((0,1.12,.02),.28,.24)],28);slab(m,'hips','slot',(0,1.03,.27),(.13,.03,.02))
    lx=m.at_('upperleg.l')[0]
    for s in(1,-1):loft(m,'hips','orange',[oct_((s*lx,.9,.03),.12,.16,.35,eul((0,0,s*20))),oct_((s*lx,1.12,.03),.17,.2,.35,eul((0,0,s*20))),oct_((s*(lx-.06),1.18,.03),.12,.14,.35,eul((0,0,s*20)))],28);slab(m,'hips','slot',(s*lx,1.03,.22),(.08,.05,.02),(0,0,s*20));m.tube('hips','iron',[(s*.2,1.04,0),(s*lx,1.02,0)],[.08,.08],6,smooth=1)
    m.tube('upperleg.*','iron',[(lx,.98,0),(lx,.6,0)],[.1,.1],7,smooth=1);m.lathe('lowerleg.*','ribbed',[(.12,-.17),(.13,-.14),(.13,.14),(.12,.17)],(lx,.68,0),(0,0,90),8,crease=25);m.lathe('lowerleg.*','redtin',[(.07,0),(.07,.06),(.04,.08)],(lx+.17,.68,0),(0,0,-90),5)
    m.lathe('lowerleg.*','orange',[(.31,.42),(.3,.45),(.2,.56),(.13,.6)],(lx,0,.02),n=8,crease=22,squash=(1.,1.1))
    m.lathe('foot.*','red',[(.42,.28),(.4,.31),(.28,.44),(.2,.47)],(lx,0,.03),(0,22.5,0),n=4,crease=22,squash=(1.05,1.1));m.lathe('foot.*','drum',[(.0,.0),(.4,.01),(.42,.05),(.36,.27),(.3,.3)],(lx,0,.03),n=12,crease=22,squash=(1.,1.05))
    for s in(1,-1):bolt(m,'foot.*',(lx+s*.29,.38,.03),(s,.35,0),.05,'steel');m.sheet('lowerleg.*','orange',[[(lx+s*.02,.56,.2),(lx+s*.16,.52,.16)],[(lx+s*.05,.42,.4),(lx+s*.3,.36,.3)]],step=(2,2),thick=.05)
    O=plated('6e380e','2a1006','1e0a04',2.2);R_=plated('591a12','240806',None,2.4);G=plated('6a6664','2a2628',None,2)
    holes=lambda p,n,r:(lambda c:mix(p(c),rgb('0a0a0c')[None],sm(r*1.2,r*.8,np.hypot((c.uv[:,0]*n)%1-.5,(c.uv[:,1]*n*.55+.5*np.floor(c.uv[:,0]*n))%1-.5))))
    def drum(c):p=plated('34363a','0e0f12',None,3)(c);x=abs((c.uv[:,0]*10)%1-.5)/10*6.3;z=np.hypot(x,(c.uv[:,1]-.62)*1.);p=mix(p,rgb('8a8c90')[None],sm(.105,.09,z));return mix(p,rgb('050506')[None],sm(.075,.06,z))
    m.coat('thermaplugg',orange=O,cap=O,red=R_,grey=G,redtin=plated('5e2a26','200c0c',None,4),steel=plated('565a5e','1a1c20',None,3),iron=metal('34322e','0e0d0c'),ribbed=bars('6e6e62','16160f',9,0,.35),slot=bars('7a3c10','080504',5,1,.6),pipe=holes(metal('5e6a6c','20282a'),4,.22),fin=curls(plated('56504a','241c1a',None,2),'8a4a10',[[(.0,.0),(.02,.36),(.48,.74),(1,1)],[(0,.0),(.32,.07),(.8,.64),(1,1)]],.09,.95,False),lamp=glowing('d8c860','fffbc8',9),glare=flat('4a4214'),goggle=glowing('38b820','c0ff70',12),skin=skinned('8a5a48','5a3228'),grind=lambda c:mix(stone('4c524e','262a28',9)(c),rgb('7a807a')[None],.35*sm(.4,.7,fbm(c.P*14,2))),grate=bars('8a2a20','0a0808',6,0,.4),drum=drum,bolt=metal('7a7a78','1c1c1e'))
    m.kind(lamp='glow',goggle='glow',glare='halo');m.fine(head=1.7);return m
