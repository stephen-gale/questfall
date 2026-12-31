from boss_e5 import *
# Spiders and the great scorpid: Maexna, Hyakkis, Besseleth, Deathclasp
def limb(m,b1,b2,b3,hip,k1,k2,foot,f):
    """a spider's leg: up from the hip to a first knee, out to a second, down to its foot; f(which, from, to, side) sculpts each length"""
    hip,k1,k2,foot=(V(*q) for q in(hip,k1,k2,foot))
    for b,w in((b1,hip),(b2,k1),(b3,k2)):
        if (b,w) in((b1,hip),(b3,k2)) or b2 not in(b1,b3):m.shift({b:w-m.at_(b[:-1]+'L')},alone=True)
    o=nrm((foot-hip)*(1,0,1));sd=nrm(np.cross((0,1,0),o));f(0,b1,hip,k1,o,sd);f(1,b2,k1,k2,o,sd);f(2,b3,k2,foot,o,sd)
@boss('maexna')
def maexna():
    m=Mould('maexna',tris=1500,res=110);m.grain=2.8;s=m.skin;s(.05,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    # a low chest and small red head; the great hourglass belly, red before, its sides yellow windows between black ribs
    m.ell('hips','chitin',(0,1.02,.32),(.36,.26,.46));m.cap('hips','chitin',(0,1.0,.1),(0,1.15,-.35),.22,.26)
    m.ell('tail','belly',(0,1.42,-1.2),(.92,.84,1.12),(12,0,0));m.ell('tail','belly',(0,1.62,-.62),(.58,.58,.5),(0,0,0));m.ell('tail','belly',(0,1.05,-1.35),(.72,.55,.85))
    # its iron-dark ribs: one down the front, one along each side above and below the windows, and the saddle over its back, thorned
    for P_,r_ in(([(0,2.3,-.62),(0,2.0,-.2),(0,1.6,-.1),(0,1.2,-.16)],[.02,.09,.08,.02]),):T('tail','chitin',P_,r_,sm_=2)
    T('tail','chitin',[(0,1.86,-.14),(0,2.08,-.18),(0,2.36,-.34)],[.08,.06,.004],n=5);m.sheet('tail','chitin',[[(.05,1.98,-.13),(.26,1.9,-.18)],[(.05,1.9,-.1),(.22,1.84,-.15)]],step=(3,2),thick=.05,both=True)
    for y0,z0 in((1.62,0),(1.02,0)):T('tail','chitin',[(.4,y0+.12,-.3),(.79,y0+.05,-.72),(.92,y0-.02,-1.3),(.75,y0-.1,-1.95),(.3,y0-.14,-2.3)],[.03,.12,.13,.12,.03],sm_=2,both=True)
    for z,x in((-.62,.79),(-1.02,.955),(-1.45,.965),(-1.85,.85)):T('tail','chitin',[(x-.1,1.64,z),(x-.02,1.32,z),(x-.1,1.02,z)],[.09,.055,.09],n=5,both=True)
    m.sheet('tail','saddle',[[(0,2.36,-.7),(.32,2.24,-.72),(.62,1.96,-.74)],[(0,2.42,-1.2),(.42,2.28,-1.22),(.86,1.84,-1.24)],[(0,2.26,-1.8),(.42,2.12,-1.78),(.84,1.72,-1.72)],[(0,1.86,-2.34),(.36,1.76,-2.28),(.66,1.52,-2.1)]],step=(4,6),thick=.05,both=True)
    for x,y,z,d in((.3,2.3,-.85,(.1,.42,-.12)),(.52,2.22,-1.2,(.16,.4,-.2)),(.4,2.22,-1.65,(.08,.34,-.34)),(.86,1.78,-.95,(.3,.22,-.12)),(.94,1.72,-1.4,(.34,.18,-.24)),(.8,1.62,-1.9,(.26,.14,-.36)),(0,2.36,-1.45,(0,.36,-.3)),(0,2.16,-1.95,(0,.26,-.42)),(.8,1.0,-1.8,(.26,-.02,-.3))):
        p=V(x,y,z);d=V(*d);T('tail','thorn',[p-d*.15,p+d*.45+V(0,.03,0),p+d],[.1,.065,.003],n=5,both=x>0)
    H=V(0,.86,.86);s(.02,.75,'head');m.ell('head','red',H,(.21,.17,.22));m.ell('head','red',H+(.09,.03,.12),(.1,.1,.1),both=True);m.cap('head','chitin',H+(0,.02,-.1),(0,1.0,.5),.13,.16)
    T('head','redh',[H+(.1,-.02,.14),H+(.15,-.2,.26),H+(.12,-.38,.26)],[.11,.12,.05],sm_=2,both=True);T('head','fang',[H+(.12,-.32,.27),H+(.1,-.5,.3),H+(.04,-.64,.24)],[.06,.045,.003],n=5,sm_=2,both=True)
    T('head','redh',[H+(.08,.12,.06),H+(.14,.27,.02),H+(.12,.4,-.08)],[.06,.05,.003],n=5,both=True)
    for x,y,z,r_ in((.05,.1,.18,.034),(.13,.09,.15,.028),(.045,.02,.225,.026),(.17,.02,.11,.024)):m.ball('head','eye',H+(x,y,z),r_,look=(x*3,.5,1),both=True,n=7)
    T('hips','chitin',[(.16,1.0,.7),(.3,1.12,1.0),(.32,.8,1.24)],[.06,.05,.045],both=True);T('hips','redh',[(.32,.86,1.22),(.34,.6,1.28),(.3,.36,1.24)],[.05,.075,.003],n=5,both=True)
    def f(i,b,p,q,o,sd):
        d=q-p;up=nrm(V(0,1,0)-nrm(d)*nrm(d)[1])
        if i==0:T(b,'chitin',[p,p+d*.35,p+d*.9],[.12,.075,.06]);T(b,'chitin',[q-d*.18,q-d*.08,q],[.06,.115,.08],n=6);T(b,'redh',[q-d*.1,q+nrm(d)*.22-o*.03,q+nrm(d)*.62+o*.1],[.085,.11,.003],n=5,flat=.55,up=sd,sm_=2)
        elif i==1:T(b,'chitin',[p,p+d*.5,q],[.085,.05,.07]);T(b,'chitin',[p+d*.42,p+d*.5+up*.02,p+d*.58],[.05,.08,.05],n=5);T(b,'redh',[q-d*.18,q+nrm(d)*.14+up*.07,q+nrm(d)*.42+up*.16],[.08,.11,.003],n=5,flat=.55,up=sd,sm_=2)
        else:
            T(b,'chitin',[p,p+d*.07,p+d*.14],[.07,.095,.05]);T(b,'yellow',[p+d*.1,p+d*.32+o*.02,p+d*.45+o*.03],[.045,.052,.045]);T(b,'chitin',[p+d*.42+o*.03,p+d*.5+o*.08,p+d*.57+o*.03],[.05,.095,.05]);T(b,'yellow',[p+d*.54+o*.03,p+d*.72+o*.02],[.045,.04]);T(b,'chitin',[p+d*.68+o*.02,p+d*.74+o*.1,p+d*.8],[.045,.08,.06],n=5)
            T(b,'redh',[p+d*.72+o*.06,p+d*.8+o*.05,q],[.05,.12,.003],n=5,flat=.5,up=sd,sm_=2);T(b,'redh',[p+d*.78,p+d*.72+o*.13,p+d*.64+o*.17],[.07,.05,.003],n=4)
    for q,h,k1,k2,ft in(('a',(.24,1.1,.55),(.72,2.05,.95),(1.15,2.2,1.55),(1.75,.02,2.6)),('b',(.3,1.08,.36),(1.0,2.3,.5),(1.75,2.25,.75),(2.7,.02,1.25)),('c',(.3,1.08,.12),(1.05,2.4,-.1),(1.8,2.3,-.45),(2.75,.02,-.95)),('d',(.24,1.1,-.05),(.92,2.55,-.75),(1.3,2.35,-1.4),(2.1,.02,-2.6))):limb(m,f'leg{q}.*',f'leg{q}.*',f'toe{q}.*',h,k1,k2,ft,f)
    iron=lambda c:mix(rgb('2c2826')[None]*(.5+1.*fbm(c.P*5))[:,None],rgb('6c6460')[None],sm(.45,.95,c.N[:,1]+.5*(fbm(c.P*9)-.5))*.7)
    def bel(c):
        P=c.P;x=abs(P[:,0]);n=fbm(P*3,3);fr=sm(-.62,-.42,P[:,2]+.35*(P[:,1]-1.5)*0-x*.55+.3);o=mix(rgb('241410')[None],rgb('4c3420')[None],n*sm(1.9,.9,P[:,1]));v=sm(.05,.015,cells(P*V(2.2,5,2.2)+3));o=mix(o,rgb('b0884c')[None],v*np.maximum(sm(1.2,1.0,P[:,1]),sm(-1.7,-1.95,P[:,2])*sm(1.75,1.6,P[:,1]))*.8)
        ye=mix(rgb('8c6800')[None],rgb('d8b414')[None],sm(.2,.8,fbm(P*V(3,6,3))+.4*(P[:,1]-1.3)));ye=mix(ye,rgb('5c3c04')[None],sm(.06,.02,cells(P*5+1))*.35);o=mix(o,ye,sm(1.0,1.08,P[:,1])*sm(1.72,1.62,P[:,1])*sm(.5,.6,x));rd=mix(rgb('48100a')[None],rgb('a03010')[None],sm(.3,.9,n+.4*c.N[:,1]*.6+.2));o=mix(o,rd,np.maximum(sm(-.5,-.35,P[:,2]-x*.2)*sm(.85,1.05,P[:,1])*sm(.62,.5,x),sm(1.72,1.8,P[:,1])));return o
    m.coat('maexna',chitin=iron,thorn=bone('7c6c60','1c1614'),saddle=lambda c:mix(iron(c),mix(rgb('501008')[None],rgb('a03414')[None],fbm(c.P*4)),sm(.42,.3,abs(c.uv[:,1]-.38))*sm(.62,.5,c.uv[:,0])*sm(.0,.1,c.uv[:,0])),belly=bel,red=skinned('8c1408','2c0604'),redh=blade('1c0c0a','6c0c08','c8301c','9c1410'),fang=bone('5c4c44','140c0a'),eye=ember('ff7030'),yellow=lambda c:mix(rgb('946c00')[None],rgb('f0cc20')[None],sm(.2,.9,fbm(c.P*V(9,9,9))+.4*c.N[:,1]*.8)))
    m.kind(eye='glow');m.fine(head=1.9);return m
SPL=dict(F=((.42,.72,.42),'FrontLeg'),M=((.46,.72,.16),'MidFrontLeg'),K=((.44,.72,-.16),'MidBackLeg'),B=((.36,.72,-.4),'BackLeg'))
@boss('hyakkis')
def hyakkis():
    # a marsh spider: a great blistered bag of a belly and long bare stilts
    m=Mould('hyakkis',like='spider',tris=1500,res=110);m.grain=2.;s=m.skin;s(.05,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    m.ell('Abdomen','bag',(0,1.22,-1.4),(.86,.84,.92));m.ell('Abdomen','bag',(0,1.0,-1.55),(.72,.7,.72));m.ell('Thorax','hide',(0,.72,-.05),(.4,.24,.5));m.cap('Thorax','hide',(0,.74,-.3),(0,.9,-.75),.2,.22);m.ell('Head','hide',(0,.72,.5),(.28,.2,.26))
    H=V(0,.72,.5);s(.015,.7,'head')
    for x,y,z,r_ in((.06,.13,.2,.05),(.17,.12,.14,.04),(.05,.03,.25,.034),(.15,.02,.21,.03)):m.ball('Head','eye',H+(x,y,z),r_,look=(x*3,.5,1),both=True,n=8)
    m.cap('Head','hide',H+(.09,-.03,.16),H+(.12,-.13,.36),.1,.08,both=True);T('Head','fang',[H+(.12,-.12,.36),H+(.11,-.28,.48),H+(.05,-.42,.42)],[.06,.045,.003],n=5,sm_=2,both=True)
    T('Head','legp',[H+(.2,-.02,.14),H+(.34,.3,.42),H+(.3,.52,.72)],[.05,.035,.03],n=5,both=True);T('Head','legp',[H+(.3,.52,.72),H+(.36,.3,1.1),H+(.34,.0,1.4)],[.035,.025,.003],n=4,both=True)
    for i in range(7):a=i/6;T('Abdomen','hair',[(.25*np.sin(i*2.4),1.98-.1*a,-.95-.9*a),(.32*np.sin(i*2.4),2.22-.12*a,-1.1-1.1*a)],[.02,.002],n=3)
    def f(i,b,p,q,o,sd):
        d=q-p;n_=nrm(d)
        if i==0:T(b,'legp',[p,p+d*.3,p+d*.85,q+n_*.05],[.13,.12,.1,.075],n=7,sm_=2);T(b,'hair',[q-d*.05-o*.02,q+n_*.18-o*.06,q+n_*.34-o*.04],[.06,.035,.003],n=4)
        elif i==1:T(b,'legp',[p-n_*.05,p+d*.4,q+n_*.05],[.085,.085,.075],n=7,sm_=2);T(b,'hair',[q-d*.06+V(0,.03,0),q+n_*.12+V(0,.1,0),q+n_*.22+V(0,.2,0)],[.05,.03,.003],n=4);T(b,'hair',[p+d*.4-V(0,.06,0),p+d*.45-V(0,.22,0)],[.03,.002],n=3)
        else:T(b,'legp',[p-n_*.05,p+d*.3+o*.12,p+d*.65+o*.1,q],[.075,.065,.045,.004],n=6,sm_=2);T(b,'hair',[p+d*.5+o*.12,p+d*.56+o*.28],[.025,.002],n=3);T(b,'hair',[p+d*.35-o*.02,p+d*.42-o*.14],[.025,.002],n=3)
    for (h,b),k1,k2,ft in((SPL['F'],(.72,1.75,.55),(1.15,1.6,1.4),(1.69,.02,2.64)),(SPL['M'],(.9,1.85,.3),(1.62,1.7,.85),(2.62,.02,1.77)),(SPL['K'],(.95,1.9,-.35),(1.72,1.75,-.65),(2.84,.02,-1.2)),(SPL['B'],(.92,2.05,-.75),(1.35,1.9,-1.45),(2.04,.02,-2.5))):limb(m,b+'.*',b+'2.*',b+'3.*',h,k1,k2,ft,f)
    def bag(c):
        P=c.P;n=fbm(P*3,3);y=P[:,1];b1=sm(.5,.15,cells(P*3.3+.4,'near'))*sm(.2,.55,abs(P[:,0]))*sm(.35,.9,y)*sm(2.05,1.6,y)*(.55+.9*(n-.3));o=mix(rgb('140c0a')[None],rgb('5c2c22')[None],sm(.4,1.3,y+.4*(n-.5)));o=mix(o,rgb('4c4c26')[None],sm(1.45,1.95,y+.6*(n-.5)-.25*P[:,2]-.3));o=mix(o,rgb('985444')[None],sm(0,.35,b1)*.7);o=mix(o,rgb('d49c84')[None],sm(.4,.9,b1)*.8);return o*(.85+.3*fbm(P*9,2))[:,None]
    m.coat('hyakkis',bag=bag,hide=skinned('4c3c24','1c100c','6c5834'),legp=lambda c:mix(mix(rgb('44201a')[None],rgb('6c6040')[None],sm(.3,.75,fbm(np.stack([c.uv[:,0]*5,c.uv[:,1]*3,c.P[:,0]],-1),2)+.12*c.N[:,1])),rgb('180a08')[None],np.maximum(sm(.93,1,c.uv[:,1]),sm(.05,.0,c.uv[:,1]))*.7+.3*sm(.0,-.8,c.N[:,1])),fang=bone('48382c','140c08'),hair=flat('20140e'),eye=ember('d8b050','fff0b0'))
    m.kind(eye='glow');m.fine(head=1.9);return m
@boss('besseleth')
def besseleth():
    # squat and orange, its legs sheathed in ragged plates that end in black claws, green venom at its jaws
    m=Mould('besseleth',like='spiderlurker',tris=1600,res=110);m.grain=2.;s=m.skin;s(.05,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    m.ell('Abdomen','belly',(0,.98,-1.25),(.86,.56,1.0));m.ell('Abdomen','belly',(0,1.12,-1.5),(.72,.52,.62));m.ell('Thorax','hide',(0,.78,-.02),(.6,.4,.68));m.ell('Head','hide',(0,.76,.58),(.42,.28,.34));m.cap('Thorax','hide',(0,.5,-.1),(0,.44,.5),.24,.16)
    # the hood over its jaws, with a beak's point, and bands over the back
    m.sheet('Head','hood',[[(-.5,.92,.3),(-.25,1.08,.34),(0,1.12,.36),(.25,1.08,.34),(.5,.92,.3)],[(-.54,.82,.75),(-.26,.98,.85),(0,1.0,.9),(.26,.98,.85),(.54,.82,.75)],[(-.4,.74,1.1),(-.2,.82,1.24),(0,.74,1.46),(.2,.82,1.24),(.4,.74,1.1)]],step=(8,4),thick=.06)
    for z,y,w in((.12,1.22,.42),(-.18,1.3,.5),(-.5,1.36,.56),(-.85,1.56,.6)):m.sheet('Thorax' if z>-.6 else 'Abdomen','band',[[(w*np.sin(a),y-.42*(1-np.cos(a)),z) for a in np.radians(np.linspace(-75,75,7))],[(w*1.08*np.sin(a),y+.08-.42*(1-np.cos(a)),z-.34) for a in np.radians(np.linspace(-75,75,7))]],step=(8,2),thick=.05,rim=lambda u:.86+.14*abs(np.cos(u*PI*6)))
    for i in range(17):a=np.radians(-64+i*8);y=1.52+.12*np.cos(a);p=V(.6*np.sin(a),1.2+.5*np.cos(a),-1.5-.12*(i%3));T('Abdomen','hair',[p-V(0,.05,0),p+V(.18*np.sin(a),.16+.05*(i%2),-.04),p+V(.36*np.sin(a),.32+.08*(i%3),.02)],[.022,.016,.002],n=3)
    H=V(0,.74,.7);s(.015,.7,'head')
    for x,y,z,r_ in((.12,.12,.3,.045),(.26,.1,.22,.04),(.09,.02,.36,.035)):m.ball('Head','eye',H+(x,y-.02,z+.04),r_,look=(x,.2,1),both=True,n=8)
    T('Head','claw',[H+(.24,-.02,.2),H+(.3,-.16,.46),H+(.14,-.24,.72)],[.1,.075,.003],sm_=2,both=True);T('Head','claw',[H+(.1,-.06,.26),H+(.12,-.26,.4),H+(.06,-.44,.36)],[.075,.055,.003],n=5,sm_=2,both=True)
    for x,z,l in((.05,.64,.22),(.15,.5,.42),(.27,.42,.2),(.34,.28,.36),(.41,.1,.18)):T('Head','venom',[H+(x,.02,z),H+(x+.01,-l*.5,z+.02),H+(x,-l*.9,z+.02),H+(x,-l*1.05,z+.02)],[.04,.012,.024,.004],n=5,both=True)
    def sheath(b,p,q,w0,w1,sd,o,k=1.,pr='plate'):
        d=q-p;n_=nrm(d);up=nrm(np.cross(sd,n_));up=up*np.sign(up@(V(0,1,0)*.6+o)+1e-9);R=[]
        for t,w in((0,w0),(.45,(w0+w1)*.55),(1,w1)):c=p+d*t;R.append([c-sd*w*.75-up*w*.45,c-sd*w*.72+up*w*.25,c+up*w*.85,c+sd*w*.72+up*w*.25,c+sd*w*.75-up*w*.45])
        m.sheet(b,pr,R,step=(7,4),thick=.04,rim=lambda u:.78+.22*abs(np.cos(u*PI*4.5)));T(b,'dark',[p,p+d*.95],[w0*.5,w1*.5],n=5)
        for g in(-.3,.3):T(b,pr,[q-n_*w1*.5+up*w1*.5+sd*g*w1,q+up*w1*(.95)+n_*w1*.35+sd*g*w1*1.4],[.05,.003],n=3)
    def f(i,b,p,q,o,sd):
        d=q-p;n_=nrm(d)
        if i==0:sheath(b,p,q+n_*.12,.13,.24,sd,-o,pr='thigh')
        elif i==1:sheath(b,p,q+n_*.16,.15,.27,sd,V(0,1,0))
        else:sheath(b,p-n_*.06,p+d*.56,.16,.26,sd,o);T(b,'claw',[p+d*.4,p+d*.52+o*.13,p+d*.74+o*.12,q],[.11,.17,.12,.003],n=6,flat=.6,up=sd,sm_=2)
    for (h,b),k1,k2,ft in((SPL['F'],(.8,1.5,.72),(1.12,1.2,1.42),(1.55,.02,2.0)),(SPL['M'],(1.0,1.62,.3),(1.62,1.3,.85),(2.2,.02,1.3)),(SPL['K'],(1.05,1.66,-.35),(1.75,1.35,-.7),(2.4,.02,-1.1)),(SPL['B'],(.92,1.72,-.75),(1.35,1.4,-1.5),(1.8,.02,-2.2))):limb(m,b+'.*',b+'2.*',b+'3.*',h,k1,k2,ft,f)
    rag=lambda a,b_,l:lambda c:mix(mix(rgb(a)[None],rgb(b_)[None],sm(.2,.75,c.uv[:,1]+.5*(fbm(np.stack([c.uv[:,0]*16,c.uv[:,1]*2,c.uv[:,0]*0],-1),2)-.5)+.2*np.sin(c.uv[:,0]*22+c.uv[:,1]*9))),rgb(l)[None],sm(.62,.8,fbm(np.stack([c.uv[:,0]*22,c.uv[:,1]*2,c.uv[:,0]*0+4],-1),2))*.6)
    m.coat('besseleth',belly=lambda c:mix(mix(rgb('8c3c0c')[None],rgb('d09068')[None],sm(.55,1.4,c.P[:,1]+.4*(fbm(c.P*4)-.5))),rgb('74300c')[None],sm(.12,.03,abs(((abs(c.P[:,0])*1.4+c.P[:,1]*2+.15*fbm(c.P*6))%.5)-.25))*.5),hide=skinned('a85c10','502008','d08828'),band=rag('30180c','94501c','c88438'),hood=rag('3c2014','6c4430','a88870'),thigh=rag('5c2c08','b0660c','e0a040'),plate=rag('2c0e04','8c3408','d0641c'),dark=skinned('341808','100604'),claw=bone('b4bcc8','0c0a0c') if 0 else blade('0c0a0c','141216','8c94a0','b0b8c0'),hair=flat('180e08'),venom=flat('6cb810'),eye=ember('a0f020','f0ffb0'))
    m.kind(eye='glow',venom='glow');m.fine(head=1.9);return m
@boss('deathclasp')
def deathclasp():
    m=Mould('deathclasp',like='scorpid',tris=1500,res=110);m.grain=2.4;s=m.skin;s(.04,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    m.ell('Thorax','under',(0,.62,-.05),(.52,.3,.62));m.ell('Abdomen','under',(0,.62,-.85),(.55,.32,.7));m.ell('Head','under',(0,.62,.5),(.42,.28,.3))
    # plates lapping back along it, thorned at their edges
    for b,z,y,w,l,k in(('Head',.72,.9,.5,.62,.62),('Thorax',.28,1.06,.62,.62,.7),('Thorax',-.14,1.12,.68,.58,.72),('Abdomen',-.55,1.1,.68,.52,.72),('Abdomen',-.92,1.04,.6,.5,.7),('Abdomen',-1.26,.94,.48,.46,.62)):
        m.sheet(b,'plate',[[(w*np.sin(a),y+(.06 if t else 0)-.44*(1-np.cos(a)),z-l*t+.0) for a in np.radians(np.linspace(-80,80,9))] for t in(0,.5,1)],step=(10,3),thick=.06,rim=lambda u:.76+.24*abs(np.cos(u*PI*4.5)));T(b,'plate',[(0,y+.02,z-l*.35),(0,y+.2,z-l*.62),(0,y+.34*k,z-l*.98)],[.14,.09,.004],n=5)
    T('Head','horn',[(.3,.9,.72),(.4,1.18,.8),(.4,1.55,.74),(.38,1.8,.64)],[.1,.085,.05,.003],sm_=2,both=True)
    H=V(0,.6,.78);s(.015,.7,'head');m.ell('Head','jaw',H+(0,-.02,-.02),(.24,.17,.12))
    for x in(.05,.14):T('Head','teeth',[H+(x,.06,.1),H+(x,.0,.2),H+(x*.85,-.12,.16)],[.05,.045,.004],n=5,both=True)
    T('Head','plate',[H+(.2,.04,.04),H+(.25,-.05,.2),H+(.12,-.12,.32)],[.08,.065,.003],n=5,sm_=2,both=True)
    for x,y in((.09,.2),(.2,.17)):m.ball('Head','eye',H+(x,y,.0),(.04,.03,.03),look=(x,.5,1),both=True,n=8)
    # tail: barrel joints, serrated down their outside, a bulb and its sting
    P=[(0,.72,-1.35),(0,.86,-1.72),(0,1.2,-2.02),(0,1.68,-2.16),(0,2.14,-2.1),(0,2.5,-1.86)];Bn=['Tail1','Tail2','Tail3','Tail4','Tail5']
    for i,b in enumerate(Bn):
        a,c=V(*P[i]),V(*P[i+1]);d=c-a;r_=.34-.045*i;out=nrm(np.cross(d,(1,0,0)));out=out*np.sign(out@V(0,.0,-1)+out[1]*.4+1e-6);T(b,'plate',[a-d*.12,a+d*.3,a+d*.72,c+d*.05],[r_*.75,r_,r_*.98,r_*.68],n=8,sm_=1)
        for k in(.2,.62):
            for sx in(-1,1):p=a+d*k+out*r_*.55+V(sx*r_*.7,0,0);T(b,'thorn',[p-out*.04,p+out*.1+V(sx*.13,0,0)+nrm(d)*.08],[.06,.003],n=4)
    q=V(0,2.62,-1.62);m.ball('Sting','pale',q,(.27,.25,.34),rot=(20,0,0),n=11);T('Sting','stingp',[q+(0,.06,.2),q+(0,.06,.48),q+(0,-.05,.78),q+(0,-.24,1.02)],[.17,.12,.07,.003],n=7,sm_=2)
    # claws: a spotted arm, a great swollen hand, two long pincers
    T('FrontLeg.*','under',[(.42,.6,.42),(.7,.86,.66),(.97,.98,.98)],[.15,.17,.13],n=6,sm_=2);T('FrontLeg2.*','claw',[(.95,.98,.94),(1.12,.9,1.2),(1.26,.78,1.5)],[.14,.24,.18],n=7,sm_=2)
    T('FrontLeg3.*','claw',[(1.26,.76,1.42),(1.42,.82,1.74),(1.5,.86,2.2),(1.36,.82,2.75),(1.02,.74,3.25)],[.15,.4,.44,.27,.004],n=8,flat=.62,up=(.25,1,0),sm_=2);T('FrontLeg3.*','claw',[(1.2,.66,1.8),(1.06,.56,2.2),(.98,.54,2.65),(.84,.6,3.15)],[.2,.22,.15,.004],n=7,flat=.62,up=(.25,1,0),sm_=2)
    for z,x in((1.75,1.72),(2.05,1.8),(2.35,1.72)):T('FrontLeg3.*','thorn',[(x-.12,.9,z),(x,1.0,z+.04),(x+.1,1.1,z+.12)],[.08,.05,.003],n=4)
    def f(i,b,p,q_,o,sd):
        d=q_-p;n_=nrm(d);up=nrm(V(0,1,0)-n_*n_[1])
        if i==0:T(b,'claw',[p,p+d*.5,q_+n_*.05],[.12,.15,.12],n=6,flat=.7,up=sd)
        elif i==1:
            T(b,'claw',[p-n_*.05,p+d*.4,q_+n_*.04],[.13,.13,.08],n=6,flat=.7,up=sd)
            for k in(.25,.6):T(b,'thorn',[p+d*k-up*.08,p+d*k-up*.24+o*.05],[.045,.003],n=3)
        else:T(b,'horn',[p-n_*.04,p+d*.4+o*.09,q_],[.08,.06,.003],n=5,sm_=2)
    for b,h,k1,k2,ft in(('MidFrontLeg',(.42,.5,.2),(.92,.78,.38),(1.34,.6,.72),(1.6,.02,1.0)),('MidBackLeg',(.42,.5,-.2),(1.0,.82,-.34),(1.46,.6,-.55),(1.8,.02,-.7)),('BackLeg',(.42,.5,-.6),(.86,.8,-.85),(1.2,.6,-1.2),(1.45,.02,-1.5))):limb(m,b+'.*',b+'2.*',b+'3.*',h,k1,k2,ft,f)
    def spots(hi,mid,lo,k=1.):
        def g(c):
            u,v=c.uv.T;n=fbm(c.P*4,3);o=mix(rgb(lo)[None],rgb(mid)[None],sm(.1,.55,n+.35*c.N[:,1]));o=mix(o,rgb(hi)[None],sm(.45,.95,n*.8+.5*c.N[:,1]*k));A=np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1);o=mix(o,rgb('180a10')[None],np.maximum(sm(.2,.13,cells(A*V(7,7,4.5),'near')+.5*(fbm(A*9)-.5)),sm(.66,.74,fbm(A*V(5,3,3)+7,2)))*sm(-.4,.2,c.N[:,1])*.9);return mix(o,rgb('1c0610')[None],np.maximum(sm(.93,1,v),sm(.05,.0,v))*.6)
        return g
    m.coat('deathclasp',plate=spots('b08c84','6c3440','2c0a18'),under=lambda c:mix(rgb('240a34')[None],rgb('6c3c8c')[None],sm(.35,.8,fbm(np.stack([abs(c.P[:,0])*7+c.P[:,1]*3,c.P[:,1]*2,c.P[:,2]*2],-1),2))),claw=spots('a06c6c','6c1824','200610',.8),pale=spots('d0b8a4','8c5850','3c1420'),stingp=blade('8c5c50','3c1c20','c0a8a0','140c10'),horn=blade('5c1c2c','3c1420','c0a8a4','140a0e'),thorn=bone('8c5c5c','2c0a14'),jaw=flat('d8902c'),teeth=bone('e0c8a0','8c5434'),eye=ember('ff9030'))
    m.kind(eye='glow',jaw='glow');m.fine(head=1.9);return m
