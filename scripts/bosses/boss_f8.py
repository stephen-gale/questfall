from boss_f0 import *
# Bears and cats: Old Sooty, Ursoc in his rot, Bangalash the white tiger
@boss('sooty','ursoc')
def bears():
    m=Mould('sooty',like='bear',tris=3900,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'Neck1':(0,-.2,0),'Neck2':(0,-.16,.05),'Neck3':(0,-.12,.0),'Head':(0,-.1,.08),'FrontShoulder.*':(.2,-.02,.05),'IKFrontLeg.*':(.27,0,.22),'BackShoulder.*':(.1,.05,-.05),'IKBackLeg.*':(.17,0,-.02)})
    F=m.at_('FF.L');B=m.at_('FFB.L');H=m.at_('Head');s(.09,2.5,'body')
    m.ell('Back','skin',(0,1.62,-.62),(.62,.6,.6));m.ell('Torso','skin',(0,1.47,.05),(.64,.6,.75));m.ell('Torso2','skin',(0,1.42,.72),(.72,.66,.62));m.cap('Neck1','skin',(0,1.4,1.0),(0,1.2,1.55),.56,.42);m.cap('Neck3','skin',(0,1.2,1.55),H,.42,.33);m.ell('Tail1','skin',(0,1.75,-1.24),(.12,.12,.2),(35,0,0))
    m.ell('FrontShoulder.*','skin',(.5,1.32,.98),(.32,.5,.42),(10,0,0));m.cap('FrontUpperLeg.*','skin',(.58,1.15,1.0),(.62,.72,.9),.32,.27);m.cap('FrontLowerLeg.*','skin',(.62,.72,.9),(F[0],.22,1.2),.28,.22)
    m.ell('BackLeg.*','skin',(.44,1.3,-.62),(.33,.55,.5),(-10,0,0));m.cap('BackUpperLeg.*','skin',(.5,1.0,-.5),(.5,.72,-1.02),.32,.23);m.cap('BackLowerLeg.*','skin',(.5,.74,-1.06),(B[0],.2,-.95),.22,.2)
    paw(m,'FF.*','skin','claw',(F[0],0,1.38),.44,4);paw(m,'FFB.*','skin','claw',(B[0],0,-.8),.42,4)
    # the head: broad, a dished muzzle wrinkled in a snarl, all its teeth bare
    c=H+V(0,.02,.12);s(.03,1.9,'head');m.ell('Head','skin',c+(0,.05,-.04),(.34,.3,.34));m.ell('Head','skin',c+(.2,-.06,.02),(.17,.17,.2),both=True);m.cap('Head','skin',c+(0,.03,.2),c+(0,-.03,.6),.2,.135);m.ell('Head','skin',c+(.055,-.055,.58),(.085,.075,.09),both=True);m.cap('Head','skin',c+(0,-.2,.05),c+(0,-.25,.52),.17,.105,flat=(0,1,0,.7));m.cap('Head','skin',c+(.05,.19,.28),c+(.19,.21,.14),.05,.07,both=True);m.ell('Head','gum',c+(0,-.145,.42),(.17,.055,.28),(4,0,0),cut=True)
    m.ell('Ear1.*','skin',c+(.29,.26,-.08),(.12,.135,.06),(0,20,-20));m.ell('Ear1.*','earin',c+(.31,.27,-.025),(.075,.09,.05),(0,25,-20),cut=True)
    m.ball('Head','nose',c+(0,.06,.7),(.085,.06,.055),n=9);m.ball('Head','throat',c+(0,-.145,.25),(.14,.05,.14),n=7)
    for q in(1,-1):m.ball('Head','eye',c+(q*.135,.125,.27),(.036,.026,.03),look=(q*.55,.2,1),n=7)
    ar=lambda y,k,z,r:[c+(k*np.sin(a),y,z+r*np.cos(a)) for a in np.radians((-92,-62,-30,0,30,62,92))]
    teeth(m,'Head',ar(-.112,.135,.44,.22),(0,-1,.05),12,.058,.026,jag=.15);teeth(m,'Head',ar(-.19,.125,.42,.2),(0,1,.05),10,.052,.024,jag=.15,seed=1)
    for q in(1,-1):m.tube('Head','tooth',[c+(q*.09,-.1,.62),c+(q*.095,-.17,.645),c+(q*.09,-.235,.63)],[.034,.026,.003],n=5,smooth=1,cap=False);m.tube('Head','tooth',[c+(q*.085,-.215,.56),c+(q*.09,-.15,.585),c+(q*.09,-.09,.58)],[.032,.024,.003],n=5,smooth=1,cap=False)
    # ragged fur at the cheeks, elbows, belly and haunches
    for b,p,t,w in(('Head',(.3,-.12,-.05),(.12,-.16,-.22),.13),('Head',(.26,-.2,.02),(.05,-.2,-.16),.12),('Head',(.33,.0,-.1),(.12,-.05,-.26),.12)):feather(m,b,c+p,c+V(*p)+V(*t),w,'tuft',(1,.2,.4),True,step=(2,4))
    for b,p,t,w in(('FrontLowerLeg.*',(.68,.72,.72),(.03,-.2,-.26),.16),('FrontLowerLeg.*',(.7,.5,.86),(.02,-.2,-.2),.14),('BackLowerLeg.*',(.52,.72,-1.2),(.03,-.22,-.16),.16),('BackLowerLeg.*',(.52,.5,-1.12),(.03,-.22,-.12),.14)):feather(m,b,p,V(*p)+V(*t),w,'tuft',(1,0,.2),step=(2,4))
    def tone(a,d,l):
        def f(c_):return pelt(c_.P,(0,-.6,-1),a,d,l,f=14,g=2.5)
        return f
    com=dict(skin=flat('444'*2),nose=flat('101014','34343a'),tooth=bone('d8c08a','8a5a28'),throat=flat('3a0808'),gum=flat('7a1c1c','4a0c0c'))
    m.coat('sooty',**com,eye=eye('d08a2a','0a0604',size=.6),claw=horn('4a4034','14100c','d0c4a8'),tuft=tone('24242e','0e0e14','3e3e4c'),earin=flat('8a3424','c05a40'))
    m.coat('ursoc',**com,eye=flat('c89aa0'),claw=horn('141a24','06080c','4a5a70'),tuft=tone('5e3a34','2a1614','8a5c50'),earin=flat('2a1412','1a0a0a'))
    def body(P,a,d,l):
        X=abs(P[:,0:1]);leg=sm(1.1,.7,P[:,1:2]);hd=sm(1.6,1.9,P[:,2:3]);w=V(0,-.35,-1)[None]*(1-leg)+V(0,-1,-.1)[None]*leg;return pelt(P,w,a,d,l,f=15,g=2.6)
    def sooty(c_,col):
        P=c_.P;k=c_.m('skin');n=fbm(P*2.2,3);o=body(P,'23232c','0b0b10','42424f')*(.75+.5*n)[:,None];q=pelt(P,(0,.2,-1),'8a5c44','4a2a1c','b8866a',f=26,g=5)
        z=np.maximum.reduce([sm(.3,.42,P[:,2]-c[2])*sm(.22,.12,P[:,1]-c[1]),spot(c_,c+V(.15,.2,.2),(.12,.065,.14)),spot(c_,c+V(.24,.24,.04),(.09,.06,.1))*.8]);o=mix(o,q,z)
        o=mix(o,rgb('100c10')[None],spot(c_,c+V(.14,.12,.27),(.075,.05,.06))*.9);o=mix(o,rgb('8a2a24')[None],spot(c_,c+V(0,-.145,.44),(.2,.075,.32),False)*.8);o=mix(o,rgb('2a1814')[None],line(c_,[c+(.06,.12,.42),c+(.12,.02,.44)],.015)*.7+line(c_,[c+(.05,.13,.34),c+(.14,.03,.35)],.013)*.6);return mix(col,o,k)
    def ursoc(c_,col):
        P=c_.P;k=c_.m('skin');n=fbm(P*2.2,3);X=abs(P[:,0]);o=body(P,'583634','2a1618','86605a')*(.72+.55*n)[:,None];o=mix(o,pelt(P,(0,-1,-.1),'7a4c2c','3a2010','a8784c',f=15,g=2.6),sm(-.45,-.8,P[:,2])*.35+sm(.5,.2,P[:,1])*.4)
        def pits(o,q,r,m_):
            z=spot(c_,V(*q),r);o=mix(o,rgb('140c08')[None]*(.7+n)[:,None],z*m_);sp=cells(P*7+3,'edge');dt=sm(.42,.6,sp)*sm(.45,.55,fbm(P*3.2+8,2));return mix(o,rgb('c8b04a')[None],z*dt*.9)
        for q,r in(((.62,1.62,.95),(.3,.27,.32)),((.16,1.98,.5),(.24,.16,.34)),((.3,1.86,1.1),(.2,.2,.24)),((.0,1.98,.98),(.14,.14,.2)),((.62,1.4,.45),(.14,.16,.16))):o=pits(o,q,r,.88)
        # ribs bared, and claw marks over haunch and shank
        for i,z in enumerate((-.02,.14,.3)):
            L_=[(.66,1.85-.05*i,z-.05),(.72,1.55,z),(.7,1.2,z+.08)];o=mix(o,rgb('4a0c10')[None],line(c_,L_,.085,)*.9);o=mix(o,rgb('b88a52')[None],line(c_,L_,.034)*.95)
        for y0,z0,l in((1.62,-.7,.45),(1.5,-.68,.5),(1.38,-.66,.46),(.55,-.95,.2),(.45,-.93,.2),(.35,-.9,.2)):L_=[(.74 if y0>1 else .66,y0,z0+l*.5),(.8 if y0>1 else .72,y0+.05,z0),(.7 if y0>1 else .62,y0-.02,z0-l*.6)];o=mix(o,rgb('c08a70')[None],line(c_,L_,.05)*.6);o=mix(o,rgb('5a0a14')[None],line(c_,L_,.026)*.95)
        for q,r in(((.84,.8,1.05),(.12,.09,.12)),((.82,.55,1.2),(.09,.12,.1)),((.66,.2,1.55),(.08,.06,.08)),((.45,.2,1.5),(.06,.06,.06))):o=mix(o,rgb('7a1410')[None],spot(c_,V(*q),r)*sm(.35,.6,fbm(P*9))*.95)
        hd=sm(-.05,.18,P[:,2]-c[2]+.25*(n-.5))*(P[:,1]>c[1]-.16-.0*n);h=mix(rgb('10181a')[None],rgb('2a3a34')[None],sm(.45,.7,fbm(P*9)));dt=sm(.4,.55,cells(P*13+5));h=mix(h,rgb('b8a048')[None],dt*sm(.5,.6,fbm(P*5+2,2))*.9);o=mix(o,h,hd);o=mix(o,rgb('8a7a84')[None]*(.6+.6*n)[:,None],sm(.42,.55,P[:,2]-c[2])*sm(-.02,.08,P[:,1]-c[1])*.6);o=mix(o,rgb('7a2a24')[None],spot(c_,c+V(0,-.145,.44),(.2,.075,.32),False)*.8);o=mix(o,rgb('050607')[None],spot(c_,c+V(.14,.12,.27),(.07,.045,.06))*.9);return mix(col,o,k)
    m.over(sooty,only=['sooty']);m.over(ursoc,only=['ursoc']);m.fine(head=1.7,Head=1.4);return m
@boss('bangalash')
def bangalash():
    m=Mould('bangalash',like='tiger',tris=3800,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'FrontShoulder.*':(.06,0,.05),'IKFrontLeg.*':(-.06,0,.3),'BackShoulder.*':(.05,0,0),'Head':(0,.12,-.05),'Tail3':(0,.3,-.12),'Tail4':(.12,.32,.0),'Tail5':(.12,.22,-.1),'Tail6':(.12,.12,-.05),'Tail7':(.1,.1,0),'Tail8':(.1,.08,0)})
    F=m.at_('FF.L');B=m.at_('FFB.L');H=m.at_('Head');s(.06,2.5,'body')
    m.ell('Back','skin',(0,1.28,-.58),(.4,.4,.46));m.ell('Torso','skin',(0,1.18,.08),(.4,.41,.72));m.ell('Torso2','skin',(0,1.16,.82),(.46,.46,.5));m.cap('Neck1','skin',(0,1.18,1.05),(0,1.12,1.55),.4,.31);m.cap('Neck2','skin',(0,1.12,1.5),H+(0,.02,-.05),.32,.27)
    m.ell('FrontShoulder.*','skin',(.36,1.1,.98),(.21,.42,.32),(14,0,0));m.cap('FrontUpperLeg.*','skin',(.4,.95,1.02),(.42,.55,.9),.22,.17);m.cap('FrontLowerLeg.*','skin',(.42,.55,.9),(F[0],.18,1.35),.18,.15)
    m.ell('BackLeg.*','skin',(.32,1.1,-.52),(.23,.48,.44),(-14,0,0));m.cap('BackUpperLeg.*','skin',(.38,.9,-.42),(.46,.58,-1.12),.24,.14);m.cap('BackLowerLeg.*','skin',(.46,.58,-1.15),(B[0],.18,-.98),.14,.13)
    paw(m,'FF.*','skin','claw',(F[0],0,1.52),.34,4,h=.75);paw(m,'FFB.*','skin','claw',(B[0],0,-.82),.32,4,h=.7)
    T=[m.at_(f'Tail{i}') for i in(1,2,3,4,5,6,7,8)];T=[p*V(1,1,1) for p in T]+[T[-1]*2-T[-2]]
    for i in range(8):m.cap(f'Tail{i+1}','skin',T[i],T[i+1],.105-.004*i,.1-.004*i)
    c=H+V(0,.04,.12);s(.028,2.1,'head');m.ell('Head','skin',c+(0,.03,-.02),(.32,.29,.3));m.ell('Head','skin',c+(.19,-.07,.02),(.17,.18,.18),both=True);m.cap('Head','skin',c+(0,.08,.15),c+(0,.01,.4),.15,.1);m.ell('Head','skin',c+(.085,-.09,.33),(.12,.095,.13),both=True);m.ell('Head','skin',c+(0,-.21,.22),(.14,.09,.19));m.cap('Head','skin',c+(.06,.17,.2),c+(.2,.17,.1),.045,.055,both=True);m.ell('Head','gum',c+(0,-.165,.32),(.14,.035,.2),cut=True)
    m.ball('Head','nose',c+(0,.045,.48),(.075,.05,.045),n=9);m.sheet('Ear1.*','ear',[[c+(.12,.22,-.08),c+(.22,.2,.02),c+(.31,.1,-.08)],[c+(.18,.36,-.12),c+(.29,.33,-.04),c+(.36,.2,-.12)],[c+(.34,.47,-.16),c+(.36,.46,-.15),c+(.37,.44,-.16)]],both=True,thick=.03,step=(4,3),bulge=-.02)
    for q in(1,-1):
        m.ball('Head','eye',c+(q*.135,.09,.245),(.042,.036,.034),look=(q*.45,.1,1),n=9);m.tube('Head','tooth',[c+(q*.095,-.12,.42),c+(q*.1,-.3,.45),c+(q*.095,-.46,.4)],[.042,.032,.003],n=6,smooth=2,cap=False)
        for i,(p,t,w) in enumerate((((.31,.0,-.02),(.1,.02,-.2),.1),((.31,-.12,-.0),(.09,-.08,-.18),.11),((.24,-.22,.04),(.05,-.13,-.12),.1))):p=V(p[0]*q,p[1],p[2]);feather(m,'Head',c+p,c+p+V(t[0]*q,t[1],t[2]),w,'tuft',(0,.2,1),step=(2,2))
    teeth(m,'Head',[c+(.06*k,-.14,.47-abs(k)*.02) for k in(-1,-.5,0,.5,1)],(0,-1,0),5,.035,.014);teeth(m,'Head',[c+(.1*np.sin(a),-.19,.25+.16*np.cos(a)) for a in np.radians((-90,-45,0,45,90))],(0,1,0),7,.05,.016)
    WH=('9aaeb8','5a6e7c','ccdae0')
    def st(o,z,w):return mix(o,rgb('0c1014')[None],z*w)
    def f(c_,col):
        P=c_.P;k=c_.m('skin');X=abs(P[:,0]);n=fbm(P*2.4,3);leg=sm(.9,.55,P[:,1:2]);w=V(0,-.25,-1)[None]*(1-leg)+V(0,-1,0)[None]*leg;o=pelt(P,w,*WH,f=16,g=2.4,k=.5);o=mix(o,rgb('c4ccd0')[None]*(.8+.3*n)[:,None],np.maximum(sm(-.2,-.8,c_.N[:,1]),sm(.4,.15,P[:,1]))*.6)
        wb=fbm(P*V(1.6,2.2,1.6)+2,3);z=P[:,2]*4.2+wb*3.4+.9*np.abs(1.3-P[:,1]);s1=sm(.29,.38,abs((z%1)-.5));brk=sm(.36,.5,fbm(P*V(2.5,3.6,2.5)+11,2));tr=s1*np.clip(brk+.35,0,1);z2=P[:,1]*7.5+wb*5;leg_=sm(.24,.36,abs((z2%1)-.5))*sm(.42,.55,fbm(P*4+5,2));Lg=sm(.72,.5,P[:,1])*sm(.22,.32,P[:,1]);tail=(P[:,2]<-1.02)*(P[:,1]>.62)*(X<.3 if False else 1.)*(P[:,2]<-.98)
        tz=np.linalg.norm(P-V(0,1.3,-.9),axis=1)*7+n;ts=sm(.27,.36,abs((tz%1)-.5));tl=(P[:,2]<-1.12)*(P[:,0]>-.12)*(P[:,1]>.7)*((X<.33)|(P[:,2]<-1.35));body=np.where(tl>0,ts,np.where(P[:,1]<.72,leg_*Lg,tr*sm(.55,.75,P[:,1])*np.clip(1.2-sm(-.2,-.9,c_.N[:,1]),0,1)));hd=sm(-.2,-.05,P[:,2]-c[2]);o=st(o,body*(1-hd),.92)
        L=lambda *a:line(c_,[c+V(*q) for q in a[:-1]],a[-1]);mk=np.maximum.reduce([L((.03,.29,.1),(.05,.32,-.05),.022),L((.1,.24,.16),(.14,.28,.0),.02),L((.02,.2,.2),(.09,.22,.17),.014),L((.07,.17,.24),(.2,.19,.12),.018),L((.1,.06,.27),(.2,.1,.2),.02),L((.24,.08,.18),(.31,.02,.02),.02),L((.23,-.0,.2),(.33,-.08,.04),.022),L((.2,-.08,.24),(.31,-.18,.06),.02),L((.27,.14,.1),(.3,.12,-.06),.018),L((.14,-.2,.24),(.24,-.26,.08),.016)]);o=st(o,mk*hd,.95)
        o=mix(o,rgb('d8e0e4')[None],np.maximum(spot(c_,c+V(.09,-.1,.36),(.13,.08,.13)),spot(c_,c+V(.15,.155,.2),(.07,.025,.06)))*.6*hd);o=mix(o,rgb('101014')[None],spot(c_,c+V(.135,.09,.26),(.06,.05,.05))*.85);o=mix(o,rgb('14100e')[None],line(c_,[c+(0,-.15,.47),c+(.1,-.17,.42),c+(.19,-.13,.26)],.016)*.9);o=st(o,sm(.65,.75,fbm(P*24))*spot(c_,c+V(.12,-.08,.43),(.07,.045,.06)),.7);return mix(col,o,k)
    m.coat('bangalash',skin=flat('9aaeb8'),nose=flat('b85a4a','e8907a'),ear=lambda c_:mix(pelt(c_.P,(0,1,0),*WH,f=20),rgb('0c1014')[None],sm(.6,.75,c_.uv[:,1])),eye=eye('4aa858','08100a',size=.45,slit=.7),tooth=bone('e0d0a0','a07840'),claw=horn('3a3c40','0e1012','b0b4ba'),tuft=lambda c_:mix(pelt(c_.P,(1,0,-1),*WH,f=24),rgb('10141a')[None],sm(.18,.1,abs(((c_.uv[:,1]*2.2)%1)-.5))*.8),gum=flat('4a1418','2a080a'))
    m.over(f);m.fine(head=1.8,Head=1.4);return m
