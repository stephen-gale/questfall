from boss_f0 import *
# Great beasts of the plains and jungle: Margol the Rager, Arrachea, King Mosh and King Krush
def shard(m,b,at,to,w,paint='jade',flat=.28,both=False,up=(1,0,0)):
    """a leaf-shaped plate of crystal"""
    a=V(*at);d=V(*to);m.tube(b,paint,[a-d*.08,a+d*.32,a+d*.55,a+d],[w*.42,w,w*.82,w*.02],n=4,flat=flat,up=up,smooth=1,both=both,cap=False)
def pads(m,F,B,zf,zb,claw='claw'):
    """broad feet with three great nails each"""
    m.skin(.05,.7,'feet')
    for b,x0,z0 in(('FF.*',F[0],zf),('FFB.*',B[0],zb)):
        m.cap(b,'skin',(x0,.62,z0-.18),(x0,.3,z0),.5,.56,flat=(0,1,0,.75))
        for x,z in((-.42,.42),(0,.6),(.42,.42)):m.ell(b,'skin',(x0+x,.25,z0+z),(.25,.27,.32));m.ball(b,claw,(x0+x*1.1,.27,z0+z*1.0+.3),(.225,.29,.24),(-30,x*45,0),n=8)
@boss('margol')
def margol():
    m=Mould('margol',like='thunderlizard',tris=3900,tex=1024,res=120);m.strict=1;s=m.skin
    m.hold('Tail1',(10,0,0));m.shift({'FrontShoulder.*':(.55,0,-.1),'IKFrontLeg.*':(.6,0,.15),'BackShoulder.*':(.5,0,0),'IKBackLeg.*':(.58,0,.1),'Neck2':(0,-.25,-.1),'Neck3':(0,-.1,-.1),'Head':(0,-.05,-.1)})
    F=m.at_('FF.L');B=m.at_('FFB.L');H=m.at_('Head');s(.1,2.6,'body')
    m.ell('Torso3','skin',(0,2.65,1.2),(1.2,1.3,1.5));m.ell('Torso2','skin',(0,2.68,-.2),(1.28,1.3,1.6));m.ell('Back','skin',(0,2.65,-1.9),(1.1,1.25,1.25));m.cap('Neck1','skin',(0,2.6,1.9),(0,2.3,3.0),1.2,.95);m.cap('Neck3','skin',(0,2.3,2.9),H+(0,-.1,0),.95,.75)
    m.ell('Torso2','belly',(0,1.5,-.1),(.95,.85,2.1));m.ell('Torso3','belly',(0,1.55,1.8),(.85,.85,1.15))
    m.ell('FrontShoulder.*','skin',(1.1,2.55,1.8),(.72,1.05,.95));m.cap('FrontUpperLeg.*','skin',(1.18,2.2,1.85),(1.22,1.25,1.95),.72,.58);m.cap('FrontLowerLeg.*','skin',(1.22,1.25,1.95),(F[0],.42,2.05),.6,.56)
    m.ell('BackLeg.*','skin',(1.0,2.3,-1.85),(.75,1.15,1.05),(-8,0,0));m.cap('BackUpperLeg.*','skin',(1.1,1.9,-1.75),(1.14,1.25,-2.4),.7,.55);m.cap('BackLowerLeg.*','skin',(1.14,1.25,-2.45),(B[0],.42,-2.25),.56,.52)
    T=[m.at_(f'Tail{i}') for i in range(1,8)];T=[p+(0,-.45*(1-i/7),.1) for i,p in enumerate(T)]+[(0,1.2,-5.2)]
    for i in range(7):m.cap(f'Tail{i+1}','skin',T[i],T[i+1],1.0-.1*i,.92-.1*i)
    pads(m,F,B,2.15,-2.1)
    # the head
    c=H+V(0,-.12,.35);s(.05,2.,'head');m.ell('Head','skin',c+(0,.12,-.1),(.72,.68,.75));m.cap('Head','skin',c+(0,.05,.4),c+(0,-.05,1.1),.52,.4,flat=(0,1,0,.85));m.ell('Head','skin',c+(0,.12,1.3),(.34,.27,.28));m.ell('Head','skin',c+(.14,.0,1.52),(.12,.1,.1),both=True);m.cap('Head','skin',c+(0,-.5,.1),c+(0,-.6,1.12),.52,.4,flat=(0,1,0,.62));m.cap('Head','skin',c+(.2,.5,.75),c+(.55,.42,.2),.13,.16,both=True);m.ell('Head','maw',c+(0,-.36,.95),(.44,.11,.62),(3,0,0),cut=True);m.ell('Head','skin',c+(.45,-.25,.15),(.3,.38,.45),both=True)
    m.tube('Head','horn',[c+(0,.2,1.05),c+(0,.75,1.3),c+(0,1.35,1.62),c+(0,2.0,1.72)],[.4,.3,.19,.01],n=7,smooth=2,cap=False);m.tube('Head','horn',[c+(0,.45,.45),c+(0,.85,.52),c+(0,1.15,.42)],[.24,.16,.01],n=6,smooth=1,cap=False);m.tube('Head','plate',[c+(0,.24,1.22),c+(0,.52,.7),c+(0,.72,.1),c+(0,.7,-.5)],[.3,.34,.3,.1],n=6,flat=.35,up=(0,1,0),smooth=2)
    ar=lambda y,k,z,r:[c+(k*np.sin(a),y,z+r*np.cos(a)) for a in np.radians((-88,-55,-25,0,25,55,88))]
    teeth(m,'Head',ar(-.3,.38,.95,.5),(0,-1,.05),9,.16,.065);teeth(m,'Head',ar(-.46,.36,.92,.5),(0,1,.1),9,.17,.07,seed=4)
    for q in(1,-1):m.ball('Head','eye',c+(q*.42,.3,.62),(.1,.07,.08),look=(q*.6,.1,1),n=8);m.tube('Head','tooth',[c+(q*.32,-.5,1.3),c+(q*.38,-.32,1.42),c+(q*.36,-.1,1.42)],[.1,.075,.006],n=5,smooth=1,cap=False)
    # plates along the neck, crystal along the back in two rows, horns at the tail's end
    for b,y,z,k in(('Neck2',3.05,2.95,.5),('Neck1',3.5,2.35,.6)):
        for q in(1,-1):m.box(b,'plate',(q*.28,y,z),(.24,.16,.3),(-22,0,-q*28),taper=(.6,.6),bevel=.3)
    for b,q,z,h,w in(('Neck1',1,1.95,1.0,.34),('Neck1',-1,1.75,.85,.3),('Torso3',1,1.2,1.35,.42),('Torso3',-1,.85,1.6,.46),('Torso2',1,.25,2.15,.6),('Torso2',-1,-.1,1.7,.5),('Torso2',1,-.75,1.6,.48),('Torso',-1,-1.05,1.35,.42),('Back',1,-1.6,1.1,.36),('Back',-1,-1.95,1.35,.4),('Back',1,-2.45,1.25,.36),('Tail2',-1,-2.95,.75,.26)):
        y=3.93-.1*abs(z)*.6-(.3 if z<-2.2 else 0);shard(m,b,(q*.22,y-.15,z),(q*h*.36,h,-.06*h),w);m.ball(b,'plate',(q*.24,y-.02,z),(.26,.17,.34),n=6)
    e=V(0,1.2,-5.1)
    for q in(1,-1):
        for z,t in((.45,(1.0,.45,-.55)),(-.0,(.75,.3,-1.35))):m.tube('Tail7','horn',[e+(q*.1,.05,z),e+(q*t[0]*1.1,t[1]*.4,z+t[2]*.45),e+(q*t[0]*1.7,t[1]*2.2,z+t[2]*1.25)],[.26,.2,.01],n=6,smooth=2,cap=False)
    # knees and flanks set with the same jade
    for b,p,o,w in(('FrontLowerLeg.*',(1.72,1.45,1.8),(1,.2,-.2),.26),('BackLowerLeg.*',(1.4,1.35,-2.92),(.5,.2,-1),.28),('BackUpperLeg.*',(1.7,1.9,-1.95),(1,.1,0),.26)):m.ball(b,'jade2',p,(w,w*1.5,w*.6),look=o,n=6)
    def jade(cx):
        def f(c_):
            u,v=c_.uv.T;w=abs(((u*4)%1)-.5)*2;ve=np.maximum(sm(.16,.05,w),sm(.14,.03,abs(((v*5+abs(w)*1.1)%1)-.5))*sm(.1,.3,w)*.7);o=mix(rgb('226a54')[None],rgb('58b896')[None],sm(.1,.7,v)*.7+.4*(fbm(c_.P*3)-.4));o=mix(o,rgb('0c2a24')[None],ve*.8);return mix(o,rgb('cfe4dc')[None],np.maximum(sm(.8,.97,v),sm(.14,.02,v)*0))
        return f
    HO=lambda c_:mix(horn('6c7a78','20282a','c8d4d0')(c_),rgb('20282a')[None],sm(.5,.7,fbm(c_.P*V(9,2,9),2))*.5)
    m.coat('margol',skin=flat('2c3648'),belly=flat('5a8a78'),maw=flat('4a1a20','1c0608'),tooth=bone('ccc8b4','6a6450'),eye=flat('e8d8ff','ffffff'),horn=HO,claw=HO,plate=stone('3c4a4a','141a1c',n=16),jade=jade(0),jade2=flat('6ab098','c8e8dc',.25))
    def f(c_,col):
        P=c_.P;k=c_.m('skin');b=c_.m('belly');n=fbm(P*1.1,4);X=abs(P[:,0]);o=mix(rgb('1a2236')[None],rgb('2e3238')[None],sm(.3,.55,n));o=mix(o,rgb('66675e')[None],sm(.52,.72,fbm(P*V(1.5,.9,1.5)+5,3))*.75*sm(-.6,.2,c_.N[:,1]));e=cells(P*4.4);o=o*(.72+.35*sm(0,.25,e)+.3*(fbm(P*8)-.3))[:,None]
        co=sm(3.35,3.65,P[:,1]+.25*n-.0*X)*(P[:,2]<3.2)*sm(1.0,.6,X);ee=cells(P*2.6);cb=mix(rgb('0a0e12')[None],rgb('46525a')[None]*(.7+.6*n)[:,None],sm(.05,.3,ee));o=mix(o,cb,co)
        hd=c+V(0,0,0);o=mix(o,rgb('0a0c14')[None],spot(c_,hd+V(.42,.3,.62),(.2,.14,.2))*.85);o=mix(o,rgb('8a867a')[None],np.maximum(line(c_,[hd+(.2,.6,.8),hd+(.58,.5,.25)],.07),spot(c_,hd+V(0,-.0,1.4),(.32,.2,.3)))*.6);o=mix(o,rgb('2a1014')[None],spot(c_,hd+V(0,-.36,1.0),(.5,.14,.65),False)*.7);o=mix(o,rgb('050608')[None],spot(c_,hd+V(.14,.02,1.62),(.05,.045,.06))*.9)
        col=mix(col,o,k);z=(P[:,2]*1.5+.0)%1;g=mix(rgb('2e5e52')[None],rgb('7aaa98')[None],sm(.15,.8,z)*(.6+.6*n));g=mix(g,rgb('0c1c1a')[None],np.maximum(sm(.1,.02,z),sm(.95,1,z)));g=mix(g,rgb('c8d8d0')[None],sm(.7,.85,z)*sm(.95,.88,z)*.5);g=mix(g,rgb('12201e')[None],sm(.06,.015,abs(X-.12))*.6);return mix(col,g,b)
    m.over(f);m.kind(eye='glow');m.fine(head=1.7);return m
@boss('arrachea')
def arrachea():
    m=Mould('arrachea',like='kodo',tris=3900,tex=1024,res=120);m.strict=1;s=m.skin
    m.hold('Tail1',(6,0,0));m.shift({'FrontShoulder.*':(.55,.1,-.1),'IKFrontLeg.*':(.62,0,.1),'BackShoulder.*':(.45,0,0),'IKBackLeg.*':(.52,0,.1),'Neck2':(0,-.1,-.1),'Head':(0,-.12,.05)})
    F=m.at_('FF.L');B=m.at_('FFB.L');H=m.at_('Head');s(.12,2.6,'body')
    m.ell('Torso3','skin',(0,3.2,.95),(1.02,1.6,1.3));m.ell('Torso2','skin',(0,2.75,-.3),(1.12,1.25,1.6));m.ell('Back','skin',(0,2.6,-1.9),(1.0,1.15,1.2));m.cap('Neck1','skin',(0,3.1,1.5),(0,2.2,2.9),1.2,.95);m.cap('Neck3','skin',(0,2.2,2.8),H,.95,.7);m.ell('Neck1','skin',(0,1.8,2.2),(.8,.7,.9))
    m.ell('FrontShoulder.*','skin',(1.05,2.7,1.7),(.75,1.15,.9));m.cap('FrontUpperLeg.*','skin',(1.18,2.2,1.85),(1.2,1.25,2.05),.68,.55);m.cap('FrontLowerLeg.*','skin',(1.2,1.25,2.05),(F[0],.42,2.0),.58,.56)
    m.ell('BackLeg.*','skin',(.95,2.2,-1.85),(.72,1.1,1.0),(-8,0,0));m.cap('BackUpperLeg.*','skin',(1.05,1.8,-1.75),(1.08,1.25,-2.5),.68,.52);m.cap('BackLowerLeg.*','skin',(1.08,1.25,-2.52),(B[0],.42,-2.25),.54,.52)
    T=[m.at_(f'Tail{i}') for i in range(1,8)]+[V(0,.75,-4.1)]
    for i in range(7):m.cap(f'Tail{i+1}','skin',T[i],T[i+1],.8-.095*i,.72-.095*i)
    pads(m,F,B,2.1,-2.1)
    c=H+V(0,-.05,.35);s(.06,2.,'head');m.ell('Head','skin',c+(0,.1,-.1),(.68,.66,.75));m.cap('Head','skin',c+(0,-.0,.4),c+(0,-.12,1.2),.5,.42,flat=(0,1,0,.9));m.ell('Head','skin',c+(0,.02,1.42),(.38,.3,.28));m.ell('Head','skin',c+(.15,.02,1.64),(.13,.11,.09),both=True);m.cap('Head','skin',c+(0,-.5,.1),c+(0,-.62,1.2),.5,.4,flat=(0,1,0,.62));m.cap('Head','skin',c+(.2,.42,.7),c+(.5,.36,.25),.11,.14,both=True);m.ell('Head','skin',c+(.42,-.28,.2),(.3,.36,.45),both=True);m.ell('Head','maw',c+(0,-.4,1.1),(.43,.055,.6),(3,0,0),cut=True)
    ar=lambda y,k,z,r:[c+(k*np.sin(a),y,z+r*np.cos(a)) for a in np.radians((-88,-55,-25,0,25,55,88))]
    teeth(m,'Head',ar(-.45,.38,1.1,.48),(0,1,.05),8,.14,.06,seed=4)
    # a pair of forked horns on a collar of bone over the nose, stubs behind them
    m.tube('Head','horn',ring(c+(0,.32,1.28),(0,1,.35),.3,.2,11),.1,n=4,smooth=1)
    for q in(1,-1):
        m.ball('Head','eye',c+(q*.45,.22,.68),(.075,.06,.06),look=(q*.7,.15,.8),n=8);a=c+V(q*.15,.3,1.28);m.tube('Head','horn',[a,a+(q*.12,.5,.12),a+(q*.2,.85,.35),a+(q*.42,1.25,.48)],[.17,.15,.13,.03],n=6,smooth=2,cap=False);m.tube('Head','horn',[a+(q*.14,.6,.18),a+(q*.02,1.0,.02),a+(q*.05,1.2,-.05)],[.12,.09,.03],n=5,smooth=1,cap=False);spike(m,'Head',c+(q*.28,.5,.35),(q*.1,.3,-.05),.11,'horn',n=5,smooth=1)
        m.sheet('Head','earw',[[c+(q*.55,.3,-.1),c+(q*.6,.1,-.15)],[c+(q*.85,.42,-.35),c+(q*.9,.15,-.4)],[c+(q*1.0,.35,-.7),c+(q*1.0,.3,-.7)]],step=(3,3),thick=.05)
    # the mane: ragged sheets one behind another, spines among them, from the brow over the hump
    pts=[c+(0,.72,.1),c+(0,.8,-.45),(0,2.95,3.2),(0,3.75,2.45),(0,4.5,1.75),(0,4.78,1.05),(0,4.5,.3),(0,4.05,-.4),(0,3.8,-1.1),(0,3.7,-1.8)];U=[(.15,.1),(.4,.15),(.7,.25),(.95,.2),(1.0,-.05),(.95,-.35),(.75,-.6),(.5,-.6),(.35,-.5),(.12,-.3)]
    R_=np.random.RandomState(5);ns=['Head','Head','Neck3','Neck2','Neck1','Torso3','Torso3','Torso2','Torso2','Back']
    for x,sw,k in((0,0,1.),(.2,.32,.85),(-.2,-.32,.85)):
        for lo in range(0,9,3):
            q=slice(lo,lo+4);P=[V(*p)+(x,-.12,0) for p in pts[q]];u=[V(sw*k,a*k*1.05,b*k*1.3) for a,b in U[q]];m.sheet(ns[lo+1],'mane',[P,[p+w*.6 for p,w in zip(P,u)],[p+w*1.25 for p,w in zip(P,u)]],step=(15,3),thick=.001,rim=lambda t,x=x,lo=lo:.55+.4*(round(t*15)%2)+.05*np.sin(t*21+x*9+lo))
    for i in range(26):
        t=.4+i/26*8.3;j=int(t);w=t-j;p=V(*pts[j])*(1-w)+V(*pts[j+1])*w;a=(np.array(U[j])*(1-w)+np.array(U[j+1])*w)*(1.05+.45*R_.rand());x=(R_.rand()-.5)*.7;spike(m,ns[j if w<.5 else j+1],p+(x*.45,-.1,0),(x*.9,a[0],a[1]*1.2),.075,'mane',n=3,smooth=1)
    def mane(c_):v=c_.uv[:,1];w=fbm(c_.P*V(7,1.2,3),3);return mix(rgb('2a1c16')[None],rgb('5e4c3e')[None],sm(.3,.7,w)*.8)*(1.1-.75*v)[:,None]
    m.coat('arrachea',skin=flat('4a362c'),maw=flat('2a0e0e','0e0404'),tooth=bone('b0a080','5a4a34'),eye=eye('a86a30','0a0604',size=.6),horn=horn('4e4430','1c160e','6a5e44'),claw=horn('4a443a','14100c','a8a290'),mane=mane,earw=skinned('5a4236','2a1c16'))
    def f(c_,col):
        P=c_.P;k=c_.m('skin');n=fbm(P*1.1,3);X=abs(P[:,0]);fur=pelt(P,(0,-.8,-.6),'463429','1e1410','6e5646',f=6.5,g=1.1)*(.8+.4*n)[:,None];e=cells(P*2.6+n[:,None]*1.2);lea=mix(rgb('3c2c24')[None],rgb('5e463c')[None],sm(.4,.75,n));lea=mix(lea,rgb('1c120e')[None],sm(.12,.02,e)*.8)*(.75+.5*fbm(P*6))[:,None]
        low=np.maximum(sm(2.0,1.5,P[:,1]+.4*(n-.5)*2),sm(3.6,4.2,P[:,2])*sm(1.2,.7,P[:,1]-c[1]));o=mix(fur,lea,low);o=mix(o,rgb('765248')[None]*(.7+.5*n)[:,None],np.maximum(spot(c_,V(1.7,1.7,1.9),(.6,.55,.8)),spot(c_,V(1.5,1.5,-2.4),(.6,.5,.8)))*.4)
        for q,r in(((1.55,3.1,1.9),.22),((1.65,2.75,1.3),.17),((1.6,3.0,1.35),.13),((1.35,3.5,1.6),.15),((1.35,2.9,-1.4),.2),((1.45,2.6,-2.0),.17),((1.2,3.0,-2.2),.15),((1.3,3.25,.6),.12)):o=mix(o,rgb('241a10')[None],spot(c_,V(*q),(r*1.5,r,r*1.2))*.8);o=mix(o,rgb('5a4a30')[None],spot(c_,V(*q)+V(0,-.03,0),(r,r*.55,r*.7))*.6)
        o=mix(o,rgb('0c0806')[None],np.maximum(spot(c_,c+V(.43,.22,.7),(.14,.1,.14)),spot(c_,c+V(.15,.02,1.72),(.055,.05,.06)))*.85);o=mix(o,rgb('9a7060')[None],spot(c_,c+V(0,.05,1.5),(.4,.25,.3))*.45);return mix(col,o,k)
    m.over(f);m.lift.update(mane=.7);m.fine(head=1.7);return m
@boss('mosh','krush')
def mosh():
    m=Mould('mosh',like='trex',tris=4000,tex=1024,res=125);m.strict=1;s=m.skin;m.hold('Tail1',(24,0,0))
    m.shift({'BackLowLeg.*':(.03,-.02,-.06),'BackFoot.*':(.03,0,-.02),'Tail2':(0,.12,0),'Tail3':(0,.05,-.02),'Tail4':(0,.0,-.05),'Tail5':(0,.05,-.1)})
    H=m.at_('Head');A=m.at_('BackLowLeg.L');Q=m.at_('BackFoot.L');s(.04,2.3,'body')
    m.ell('Torso','skin',(0,1.1,.36),(.28,.35,.4),(-18,0,0));m.ell('Shoulders','skin',(0,1.2,.62),(.22,.25,.25));m.ell('Hips','skin',(0,1.02,.08),(.25,.31,.33));m.cap('Neck','skin',(0,1.24,.66),H+(0,-.02,-.04),.19,.155)
    T=[(0,1.02,-.05),(0,1.02,-.35),(0,.98,-.7),(0,.95,-1.12),(0,.95,-1.52),(0,.98,-1.98)];r=[.27,.21,.155,.1,.055,.008]
    for i in range(5):m.cap(f'Tail{i+1}','skin',T[i],T[i+1],r[i],r[i+1],flat=(1,0,0,.88))
    m.ell('BackUpLeg.*','skin',(.25,.92,.16),(.15,.29,.25),(-12,0,0));m.cap('BackUpLeg.*','skin',(.29,.82,.22),(.31,.58,.3),.155,.115);m.cap('BackUpLeg.*','skin',(.31,.58,.3),A,.115,.068);m.ell('BackUpLeg.*','skin',(.31,.52,.12),(.075,.12,.12),(35,0,0));m.cap('BackLowLeg.*','skin',A,Q+(0,.06,.02),.07,.065)
    for x,z in((-.12,.2),(.0,.27),(.13,.19)):p=Q+(0,.03,.02);m.cap('BackFoot.*','skin',p,p+(x,-.0,z),.06,.045);m.tube('BackFoot.*','claw',[p+(x*.9,.02,z*.9),p+(x*1.2,.02,z*1.22),p+(x*1.42,-.025,z*1.45)],[.042,.033,.003],n=5,smooth=1,cap=False)
    m.tube('BackFoot.*','claw',[Q+(0,.06,-.04),Q+(0,.04,-.12)],[.03,.003],n=4,smooth=1,cap=False)
    # small arms
    a,b,d=(m.at_(k) for k in('FrontUpLeg.L','FrontLowLeg.L','FrontFoot.L'));m.cap('FrontUpLeg.*','skin',a+(-.02,.02,-.02),b,.062,.045);m.cap('FrontLowLeg.*','skin',b,d,.042,.03);m.ell('FrontFoot.*','skin',d+(0,-.01,.02),(.035,.03,.04))
    for x in(-.022,.022):m.tube('FrontFoot.*','claw',[d+(x,-.01,.04),d+(x*1.3,-.025,.085),d+(x*1.3,-.065,.105)],[.017,.013,.002],n=4,smooth=1,cap=False)
    # the head: a high ridged crown, a blunt box of a muzzle, brow horns
    h=H+V(0,.05,.03);s(.016,1.9,'head');m.ell('Head','skin',h+(0,.02,-.02),(.15,.155,.19));m.ell('Head','skin',h+(0,.1,-.09),(.115,.12,.14));m.cap('Head','skin',h+(0,.01,.12),h+(0,-.005,.4),.125,.1,flat=(0,1,0,.95));m.brick('Head','skin',h+(0,-.0,.34),(.075,.065,.12),soft=.04);m.ell('Head','skin',h+(.05,.055,.43),(.03,.025,.035),both=True);m.cap('Head','skin',h+(.05,.115,.2),h+(.12,.115,.06),.03,.045,both=True)
    m.cap('Jaw','skin',h+(0,-.13,-.02),h+(0,-.155,.36),.12,.075,flat=(0,1,0,.6));m.ell('Jaw','skin',h+(0,-.12,-.03),(.14,.12,.13));m.ell('Head','maw',h+(0,-.1,.28),(.105,.028,.2),cut=True);m.tube('Jaw','tongue',[h+(0,-.115,.05),h+(0,-.12,.2),h+(0,-.115,.34)],[.06,.055,.012],n=5,flat=.35,up=(0,1,0),smooth=1)
    ar=lambda y,k,z,r_:[h+(k*np.sin(t),y,z+r_*np.cos(t)) for t in np.radians((-90,-60,-28,0,28,60,90))]
    teeth(m,'Head',ar(-.072,.102,.2,.225),(0,-1,.05),15,.052,.013,jag=.4);teeth(m,'Jaw',ar(-.128,.09,.2,.19),(0,1,.03),13,.045,.012,jag=.35,seed=2)
    for q in(1,-1):
        m.ball('Head','eye',h+(q*.122,.06,.125),(.026,.026,.022),look=(q*.9,.1,.6),n=8);m.tube('Head','horn',[h+(q*.105,.12,.1),h+(q*.13,.19,.1),h+(q*.135,.255,.06)],[.035,.024,.002],n=5,smooth=1,cap=False)
        for i,(y,z,l) in enumerate(((-.05,.06,.09),(-.02,.0,.1),(.03,-.05,.09))):spike(m,'Head',h+(q*.135,y,z),(q*.055,-l*.35,-l*.2),.017,'tooth',n=4,smooth=1)
    for b_,y,z,l,k in(('Shoulders',1.4,.45,.36,.055),('Torso',1.41,.2,.52,.07),('Hips',1.29,-.1,.26,.035)):m.tube(b_,'spine',[(0,y-.06,z),(0,y+l*.38,z-l*.2),(0,y+l*.72,z-l*.55),(0,y+l,z-l*1.0)],[k,k*.72,k*.62,.003],n=6,flat=.75,up=(1,0,0),smooth=2,cap=False)
    def tone(who,bk,mid,lit,strp,bel,beld,face,fst):
        BK,MI,LI,ST,BE,BD,FA,FS=(rgb(x) for x in(bk,mid,lit,strp,bel,beld,face,fst))
        def sk(P,n,N):
            e=cells(P*26);i=cells(P*26,'id');o=mix(BK[None],MI[None],sm(.3,.62,n));o=mix(o,LI[None],sm(.6,.85,i)*sm(.4,.65,fbm(P*5+3,2)));return o*(.62+.5*sm(.02,.3,e))[:,None]
        def f(c_,col):
            P=c_.P;k=c_.m('skin');N=c_.N;X=abs(P[:,0]);n=fbm(P*4.5,3);o=sk(P,n,N);leg=(X>.17)*(P[:,1]<1.12)*(abs(P[:,2]-.12)<.45);hd=(P[:,2]>.8)*(P[:,1]>1.25)
            by=np.where(P[:,2]<-.02,T_y(P)-.03,np.where(P[:,2]>.72,1.1+(P[:,2]-.72)*.95,.95+.1*(P[:,2]-.3)));bl=sm(.04,-.04,P[:,1]-by+.07*(n-.5)*2+.0*X)*(1-leg)*(1-hd*(P[:,2]>.93));fr=sm(.17,.12,X)*sm(.25,.6,N[:,2])*(P[:,1]>.7)*(P[:,1]<1.42)*(P[:,2]>.3)*(1-hd*0.);bl=np.maximum(bl,fr*(P[:,2]<.95));st_=fbm(P*V(20,5,14),2);B=mix(BE[None],BD[None],sm(.45,.75,st_)*.6+sm(.05,.0,abs(((P[:,1]*9+P[:,2]*4)%1)-.5))*.25);inn=leg*sm(-.1,-.6,N[:,0]*np.sign(P[:,0]));o=mix(o,B,np.maximum(bl,inn*.85))
            # stripes: over the back and tail, slanting on the thigh
            z=P[:,2]*7+.8*n+P[:,1]*1.2;s1=sm(.3,.42,abs((z%1)-.5))*sm(1.12,1.25,P[:,1]+.12*np.clip(-P[:,2],0,2)+.0)*(P[:,2]<.6);z2=P[:,1]*9.5+(X-.25)*5+abs(P[:,2]-.12)*3.5+.4*n;s2=sm(.26,.38,abs((z2%1)-.5))*leg*sm(.62,.75,P[:,1])*sm(1.1,1.02,P[:,1])*sm(.0,.4,N[:,0]*np.sign(P[:,0]));o=mix(o,ST[None],np.maximum(s1*.8,s2*.9))
            hb=hd*(P[:,1]>h[1]-.09);z3=P[:,2]*17+P[:,1]*6;s3=sm(.27,.4,abs((z3%1)-.5))*sm(h[1]+.07,h[1]+.14,P[:,1])*(P[:,2]<h[2]+.12);o=mix(o,ST[None],hb*s3*.75);o=mix(o,FA[None]*(.7+.5*n)[:,None],spot(c_,h+V(.11,-.0,.19),(.07,.1,.13))*.85);o=mix(o,FS[None],np.maximum(line(c_,[h+(.1,.02,.26),h+(.115,-.05,.2)],.012),line(c_,[h+(.09,.05,.3),h+(.11,-.03,.27)],.01))*.8);o=mix(o,rgb('140a06')[None],np.maximum(spot(c_,h+V(.12,.06,.125),(.04,.042,.045)),spot(c_,h+V(.05,.055,.46),(.016,.014,.02)))*.85);o=mix(o,rgb('3a100c')[None],line(c_,[h+(.0,-.08,.42),h+(.09,-.085,.32),h+(.11,-.075,.1)],.012)*.8)
            jaw=hd*(P[:,1]<=h[1]-.1);o=mix(o,B,jaw*.85);return mix(col,o,k)
        def T_y(P):return np.interp(-P[:,2],[.02,.35,.7,1.12,1.52,1.98],[.9,.94,.94,.93,.94,.98])
        def spn(c_):
            v=c_.uv[:,1];o=sk(c_.P,fbm(c_.P*5,2),c_.N);return mix(o,ST[None],sm(.25,.4,abs(((v*5)%1)-.5))*.85)
        m.coat(who,skin=flat(mid),spine=spn,maw=flat('3a0c0e','1a0406'),tongue=skinned('9a4a48','5a2024'),tooth=bone('dcd0b0','8a6a3c'),claw=horn('3a3028','120c08','8a8478'),horn=horn(mid,strp,lit),eye=flat('38c890','c0ffe0',.2) if who=='mosh' else flat('ffb040','fff0b0',.2));m.over(f,only=[who])
    tone('mosh','44200c','7a3410','c0581c','160c06','b08058','7a4c30','2c4418','0c1606');tone('krush','1c3c0a','3a7014','84b024','8a7a14','b09c50','706428','1a5a34','b87a1c')
    m.kind(eye='glow');m.fine(head=1.9);return m
