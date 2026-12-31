from boss_f0 import *
# The two-headed core hounds: Magmadar, all crust and fire, and Chromaggus, scaled and thorned: collars, chains, spiked shoulders, greaves
def corehound(name,lava):
    m=Mould(name,tris=3000 if name=='magmadarr' else 3300,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'BackShoulder.*':(.26,-.05,.42),'IKBackLeg.*':(.28,0,.42),'Tail1':(0,-.05,.42),'FrontShoulder.*':(.3,0,-.05),'IKFrontLeg.*':(.32,0,-.05)})
    m.hold('Tail1',(38,0,0))
    F=m.at_('FF.L');B=m.at_('FFB.L');s(.07,2.6,'body')
    m.ell('Torso2','skin',(0,1.62,.62),(.62,.58,.58));m.ell('Torso','skin',(0,1.6,.1),(.56,.52,.62));m.ell('Back','skin',(0,1.6,-.38),(.47,.46,.45));m.ell('Torso2','belly',(0,1.15,.62),(.42,.42,.5));m.ell('Torso','belly',(0,1.2,.05),(.4,.32,.5))
    m.ell('FrontShoulder.*','skin',(.56,1.62,.86),(.34,.42,.38))
    m.cap('FrontUpperLeg.*','skin',(.62,1.5,.86),(.66,1.08,.8),.33,.29);m.cap('FrontLowerLeg.*','skin',(.66,1.08,.8),(.68,.3,1.0),.3,.27);m.ell('FF.*','skin',(F[0],.2,1.02),(.3,.2,.32))
    m.ell('BackLeg.*','skin',(.44,1.45,-.3),(.36,.5,.42),(-8,0,0));m.cap('BackUpperLeg.*','skin',(.52,1.2,-.1),(.6,.86,-.68),.33,.25);m.cap('BackLowerLeg.*','skin',(.6,.86,-.72),(.62,.25,-.55),.25,.23);m.ell('FFB.*','skin',(B[0],.18,-.47),(.28,.18,.3))
    m.cap('Neck1','skin',(.26,1.68,1.0),(.42,1.62,1.35),.42,.38,both=True)
    T=[(0,1.85,-.6),(0,1.86,-.95),(0,1.92,-1.35),(0,2.06,-1.8)];m.cap('Tail2','skin',T[0],T[1],.36,.25);m.cap('Tail4','skin',T[1],T[2],.25,.13);m.cap('Tail6','skin',T[2],T[3],.13,.02)
    paw(m,'FF.*','skin','claw',(F[0],0,1.05),.46);paw(m,'FFB.*','skin','claw',(B[0],0,-.45),.42)
    # knees and knobs of the spine
    m.ell('BackLowerLeg.*','skin',(.6,.9,-.85),(.17,.18,.16))
    # heads
    for i,q in enumerate((1,-1)):
        n='hd'+'lr'[i];c=V(q*.46,1.52,1.5);m.bone(n,c,'Neck2');sway(m,n,(4,5,2),1,i*1.9);m.bone('jw'+'lr'[i],c+(0,-.12,.08),n);sway(m,'jw'+'lr'[i],(5,0,0),2,i*1.3);j='jw'+'lr'[i]
        s(.022,1.05,'head')
        if lava:
            m.ell(n,'skin',c+(0,.08,.1),(.38,.36,.38));m.ell(n,'skin',c+(0,.1,.45),(.3,.2,.3),(12,0,0));m.ell(n,'skin',c+(0,.15,.62),(.2,.12,.14));m.ell(j,'skin',c+(0,-.36,.36),(.27,.15,.36),(14,0,0));m.ell(j,'skin',c+(0,-.42,.56),(.17,.17,.15));m.ell(j,'skin',c+(0,-.2,.0),(.33,.26,.24))
            m.cap(n,'skin',c+(.08,.27,.5),c+(.28,.22,.28),.06,.08);m.cap(n,'skin',c+(-.08,.27,.5),c+(-.28,.22,.28),.06,.08);m.ell(n,'maw',c+(0,-.13,.52),(.225,.1,.36),(4,0,0),cut=True)
            for x in(1,-1):m.ell(n,'pit',c+(x*.205,.2,.5),(.06,.045,.07),cut=True);m.ball(n,'eye',c+(x*.195,.2,.47),(.055,.035,.05),look=(x*.55,.1,1),n=7);m.ell(j,'skin',c+(x*.12,-.5,.6),(.055,.05,.05))
            m.tube(n,'horn',[c+(0,.2,.6),c+(0,.32,.84),c+(0,.5,1.08)],[.11,.075,.004],n=6,smooth=2,cap=False)
            for x in(1,-1):
                m.tube(n,'horn',[c+(x*.3,-.02,.22),c+(x*.43,-.1,.42),c+(x*.4,-.27,.72)],[.11,.08,.004],n=6,smooth=2,cap=False)
                for z,l in((.66,.13),(.5,.17),(.34,.12)):spike(m,n,c+(x*(.3-.32*max(0,z-.4)),.0,z),(x*.02,-l,.02),.036,'tooth',n=4,smooth=1);spike(m,j,c+(x*(.25-.3*max(0,z-.4)),-.27,z+.03),(x*.02,l*.95,.02),.034,'tooth',n=4,smooth=1)
                spike(m,j,c+(x*.12,-.52,.64),(x*.02,-.11,.06),.035,'tooth',n=4,smooth=1)
            for x,l in((-.12,.12),(0,.1),(.12,.12)):spike(m,n,c+(x,-.0,.74),(0,-l,.03),.034,'tooth',n=4,smooth=1);spike(m,j,c+(x,-.27,.71),(0,l,.03),.03,'tooth',n=4,smooth=1)
            m.ball(n,'throat',c+(0,-.13,.3),(.19,.09,.2),n=8)
        else:
            m.ell(n,'skin',c+(0,.08,.08),(.33,.36,.38));m.cap(n,'skin',c+(0,.1,.3),c+(0,-.02,.78),.24,.12,flat=(0,1,.3,.75));m.ell(n,'skin',c+(.055,.05,.84),(.05,.045,.06));m.ell(n,'skin',c+(-.055,.05,.84),(.05,.045,.06));m.cap(j,'skin',c+(0,-.2,.12),c+(0,-.36,.7),.2,.085,flat=(0,1,.3,.6));m.ell(j,'skin',c+(0,-.2,.0),(.28,.24,.24))
            for x in(1,-1):m.cap(n,'skin',c+(x*.1,.25,.56),c+(x*.26,.27,.26),.045,.07);m.ell(n,'pit',c+(x*.2,.175,.46),(.06,.045,.06),cut=True);m.ball(n,'eye',c+(x*.18,.175,.43),(.05,.038,.05),look=(x*.8,.1,.8),n=7)
            m.ell(n,'maw',c+(0,-.16,.5),(.17,.07,.34),(16,0,0),cut=True);m.tube(j,'tongue',[c+(0,-.2,.2),c+(0,-.24,.5),c+(0,-.31,.72)],[.1,.075,.02],n=6,flat=.35,up=(0,1,0),smooth=2)
            for k,(y,z,l) in enumerate(((.12,.78,.3),(.27,.55,.24),(.39,.32,.22),(.43,.1,.2),(.42,-.1,.17))):spike(m,n,c+(0,y,z),(0,l,.09-.05*k),.062-.005*k,'horn',n=5,smooth=1)
            for x in(1,-1):
                for z in(.74,.62,.5,.38):y=.0-(z-.3)*.12;spike(m,n,c+(x*(.12+.13*(.8-z)),y,z),(0,-.09,.02),.022,'tooth',n=4,smooth=1);spike(m,j,c+(x*(.085+.2*(.75-z)),-.22-(z-.2)*.24,z-.02),(0,.085,.02),.02,'tooth',n=4,smooth=1)
        # the collar round this neck, thorned along its top; its chain
        a=V(q*.4,1.58,1.2);d=(q*.18,-.12,1);P=lambda r,dz:[p+nrm(V(*d))*dz for p in ring(a,d,r,r*1.1,15,up=(0,1,0))];m.sheet('Neck1','plate',[P(.5,-.13),P(.52,0),P(.5,.13)],step=(14,2),thick=.05)
        for dz in(-.13,.13):m.tube('Neck1','rim',P(.515,dz),.034,n=4,smooth=1)
        for ang in(-62,-22,22,62):
            r=np.radians(ang);o=nrm(V(np.sin(r),np.cos(r),0));spike(m,'Neck1',a+o*V(.5,.55,1),o*.27+(0,.02,.03),.07,'thorn',n=6,smooth=1)
        chainlinks(m,'Neck1',(q*.34,1.06,1.22),(q*.34,.28,1.32),5,.066,'chain')
    # shoulders: a bent plate with a ridge and three thorns; greaves
    for q in(1,-1):
        sd='FrontShoulder.'+('L' if q>0 else 'R');c=V(q*.7,1.88,.78)
        RR=[[(q*.42,2.12,.4),(q*.46,2.2,.62),(q*.46,2.2,.94),(q*.42,2.1,1.16)],[(q*.7,2.02,.32),(q*.78,2.12,.6),(q*.78,2.12,.96),(q*.7,2.0,1.22)],[(q*.95,1.7,.3),(q*1.04,1.76,.6),(q*1.04,1.76,.96),(q*.95,1.68,1.24)]]
        if q<0:RR=[r[::-1] for r in RR]
        m.sheet(sd,'plate',RR,step=(6,4),thick=.05);m.tube(sd,'rim',RR[2],.045,n=5,smooth=2);m.tube(sd,'rim',RR[0],.035,n=5,smooth=2);m.box(sd,'rim',(q*.58,2.17,.78),(.16,.06,.2),(0,0,-q*22),taper=(.7,.75),bevel=.3)
        for z,t in((.48,(.16,.26,-.1)),(.78,(.26,.3,0)),(1.08,(.16,.26,.1))):spike(m,sd,(q*.84,1.96,z),(q*t[0],t[1],t[2]),.085,'thorn',n=6,bend=(q*.04,-.02,0))
    d=V(.02,-1,.27);cuff(m,'FrontLowerLeg.*',(.66,1.16,.8),(.68,.5,.95),.35,.43,'greave',up=(0,0,1),n=12,rows=4,thick=.05,both=True)
    for y,r,z in((1.14,.36,.805),(.51,.44,.95)):m.tube('FrontLowerLeg.*','rim',ring((.67,y,z),(0,-1,.24),r,n=13),.042,n=5,smooth=1)
    def swirl(base,hi,lo,hot):
        def f(c):
            u,v=c.uv.T;n=fbm(np.stack([u*16,v*5,u*0],-1)+fbm(np.stack([u*7,v*3,u*0],-1))[:,None]*2,2);z=abs((n*4)%1-.5)*2;o=mix(rgb(base)[None],rgb(hi)[None],sm(.55,.95,z)*.6*(v>.14)*(v<.66));o=mix(o,rgb(lo)[None],sm(.3,.05,z)*.6*(v>.14)*(v<.66));o=mix(o,rgb(lo)[None],sm(.03,.015,abs(v-.14))+sm(.03,.015,abs(v-.68)));o=o*(.75+.5*fbm(c.P*V(9,2,9)))[:,None]
            return mix(o,rgb(hot)[None],sm(.7,1.05,v)*.8)
        return f
    M=dict(chain=metal('4a4c5c','14141c',rust='6a3a24'),tooth=bone('d8c49a','7a5530'),pit=flat('0a0404'))
    if lava:
        # fire along his spine and tail
        m.bone('fl1',(0,2.0,.3),'Torso');sway(m,'fl1',(3,4,3),3);m.bone('fl2',(0,1.95,-.6),'Back');sway(m,'fl2',(4,3,4),3,1.2)
        for i,(z,w,h) in enumerate(((.62,.66,.8),(.3,.75,1.0),(-.05,.7,.85),(-.4,.6,.75),(-.75,.5,.6))):flames(m,'fl1' if z>-.1 else 'fl2',(0,2.05-.05*i,z),w,h,3,seed=i)
        flames(m,'Tail5',(0,2.0,-1.25),.35,.55,3,seed=9);m.tube('Back','lavas',[(0,2.12,.75),(0,2.17,.3),(0,2.1,-.2),(0,1.98,-.7)],[.1,.2,.17,.04],n=6,flat=.4,up=(0,1,0),smooth=2)
        for x in(1,-1):
            for z in(-.62,-.42,-.2,.02,.24):m.ball('Back' if z<-.1 else 'Torso','crust',(x*(.24+.05*np.sin(z*9)),1.99+.05*z,z),(.11,.09,.12),(0,0,-x*25),n=6)
        m.coat(name,skin=flat('3a140a'),belly=flat('8a3a0c'),maw=fire('ff8a18','ffd050','c84008'),throat=fire('ffa020','ffe060','e05008'),eye=flat('ffb020','ffe890',.3),horn=horn('4a2018','2a120e','160a08'),thorn=bone('b8935a','5a3a1c'),claw=horn('24221f','0c0b0a'),crust=stone('1c1210','080504',n=30),lavas=fire('ff7a14','ffc040','ff5a08'),flame=fade(fire('ff6a10','ffd050','b02400'),side=.6,tip=.5,root=.02),plate=metal('363c58','10121e',lit=1.1),rim=metal('6a7080','2a2c38',lit=1.2),greave=swirl('4a5068','98a0ac','16182a','b85a48'),**M)
    else:
        for z,x,t,r in((.42,.3,(.5,1.15,.0),.15),(.02,.28,(.42,.78,-.22),.125),(-.36,.24,(.34,.5,-.28),.1)):spike(m,'Torso' if z>0 else 'Back',(x,2.02+.05*z,z),t,r,'bigspike',n=7,both=True)
        m.coat(name,skin=flat('2a2458'),belly=flat('6a3448'),maw=flat('5a141c','2a060a'),tongue=skinned('a83c40','6a1c24'),eye=eye('ffc020','1a0a04',white=None,slit=.4,size=.5,iris_at=.9),horn=horn('6a5a66','2a2034','a8989c'),bigspike=horn('75646c','2c2238','a8989a'),thorn=horn('8a7a80','3a2c3c','b0a4a4'),claw=horn('3a2c14','0c0a06'),plate=metal('2a3630','0c1210',lit=1.1),rim=metal('8a6238','3a2210',lit=1.35),greave=swirl('38443e','8a958c','10161a','8a5a2a'),**M)
    def f(c,col):
        P=c.P;k=c.m('skin');b=c.m('belly');n=fbm(P*3,3);X=abs(P[:,0])
        if lava:
            e=cells(P*7.5);i=cells(P*7.5,'id');hot=clip(sm(.75,.1,P[:,1])*.75+sm(.52,.72,n)*.7,0,1);base=mix(rgb('2a0e08')[None],rgb('8a2c08')[None],hot);w=.2+.4*(1-hot)*(.5+i);o=mix(base,rgb('120807')[None],sm(w*.8+.3,w+.42,e+.25*(i-.3))*.95);o=mix(o,rgb('d86a10')[None],sm(.05,.0,e)*hot*.6)
            up=sm(1.6,2.0,P[:,1]);o=mix(o,rgb('140a08')[None]*(.8+n)[:,None],up*.8);fl=fbm(P*V(5,14,5)+n[:,None]*3,3);bb=mix(rgb('b85010')[None],rgb('6a2206')[None],sm(.35,.65,fl));bb=mix(bb,rgb('e88a20')[None],sm(.4,.25,fl)*.6);col=mix(col,o,k);col=mix(col,bb,b)
        else:
            e=cells(P*V(14,14,14));i=cells(P*14,'id');z=sm(.35,.68,fbm(P*2.1+4,3));base=mix(rgb('181e48')[None],rgb('3c1c48')[None],z);base=mix(base,rgb('6a2a44')[None],sm(-.1,-.7,c.N[:,1])*.7+sm(.6,.15,P[:,1])*.45);base=mix(base,rgb('24407c')[None],sm(.4,.95,c.N[:,1])*.55);o=base*(.72+.55*i)[:,None]*(.75+.5*sm(.05,.5,e))[:,None];o=mix(o,rgb('0a0820')[None],sm(.14,.02,e)*.6);col=mix(col,o,k)
            fl=fbm(P*V(4,16,4),3);bb=mix(rgb('7a3a48')[None],rgb('4a2438')[None],sm(.4,.62,fl));bb=mix(bb,rgb('8a7a62')[None],sm(.25,.05,X)*sm(.4,.6,1-fl)*.7);bb=mix(bb,rgb('2a1424')[None],sm(.06,.02,abs(((P[:,1]*6+X*1.5)%1)-.5)*.5)*.6);col=mix(col,bb,b)
        for q in(1,-1):
            h=V(q*.46,1.52,1.5);d=rgb('080403' if lava else '0c0818')
            for x in(1,-1):col=mix(col,d[None],k*spot(c,h+V(x*.2,.19,.5) if lava else h+V(x*.19,.175,.46),(.1,.065,.1),False)*.85);col=mix(col,(rgb('e06a10') if lava else rgb('7a4a78'))[None],k*line(c,[h+(x*.08,.31,.56),h+(x*.3,.25,.3)],.022,False)*.6)
            if lava:col=mix(col,rgb('c84a0c')[None],k*spot(c,h+V(0,-.14,.45),(.34,.13,.42),False)*.75)
            else:col=mix(col,rgb('8a3a4a')[None],k*spot(c,h+V(0,-.36,.4),(.2,.1,.4),False)*.6)
        return col
    m.over(f);m.kind(**(dict(eye='glow',throat='glow',lavas='glow',flame='light') if lava else dict(eye='glow')));m.fine(head=1.45);return m
@boss('magmadarr')
def magmadarr():return corehound('magmadarr',True)
@boss('chromaggos')
def chromaggos():return corehound('chromaggos',False)
# Rokad the Ravager: a red hound with a mane of fire, black shaggy feet and a man's grin
@boss('rokadd')
def rokadd():
    m=Mould('rokadd',like='firehound',tris=3000,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'BackShoulder.*':(0,.0,.22),'IKBackLeg.*':(.03,0,.22),'Tail1':(0,.08,.22),'Neck2':(0,.2,-.14),'Neck3':(0,.24,-.1),'Head':(0,.22,-.1)});H=m.at_('Head');F=m.at_('FF.L');B=m.at_('FFB.L');s(.05,2.4,'body')
    m.ell('Torso2','skin',(0,1.28,.72),(.33,.45,.42));m.ell('Torso','skin',(0,1.32,.2),(.3,.34,.5));m.ell('Back','skin',(0,1.33,-.32),(.29,.29,.42));m.cap('Torso2','skin',(0,1.05,.85),(0,1.1,.3),.25,.2)
    N1,N2,N3=(m.at_(q) for q in('Neck1','Neck2','Neck3'));m.cap('Neck1','skin',(0,1.42,.85),N2+(0,.0,.0),.35,.25);m.cap('Neck2','skin',N2,N3+(0,.05,.0),.25,.2);m.cap('Neck3','skin',N3,H+(0,.02,.02),.2,.17)
    m.ell('FrontShoulder.*','skin',(.26,1.2,.86),(.17,.34,.25),(12,0,0));m.cap('FrontUpperLeg.*','skin',(.32,1.05,.92),(.33,.78,.86),.16,.115);m.cap('FrontLowerLeg.*','fur',(.33,.74,.85),(.33,.2,1.05),.13,.15)
    m.ell('BackLeg.*','skin',(.25,1.2,-.36),(.19,.38,.28),(-14,0,0));m.cap('BackUpperLeg.*','skin',(.32,.98,-.18),(.33,.66,-.9),.17,.115);m.cap('BackLowerLeg.*','fur',(.33,.66,-.95),(.34,.2,-.72),.12,.15)
    paw(m,'FF.*','fur','claw',(F[0],0,1.12),.27,4);paw(m,'FFB.*','fur','claw',(B[0],0,-.7),.27,4)
    T=[(0,1.42,-.55),(.0,1.36,-.95),(0,1.12,-1.35),(0,.72,-1.65),(0,.4,-1.75)];m.cap('Tail1','skin',(0,1.38,-.5),(0,1.3,-.85),.13,.08);m.cap('Tail2','skin',(0,1.3,-.85),(0,1.0,-1.2),.08,.055);m.cap('Tail3','skin',(0,1.0,-1.2),(0,.45,-1.45),.055,.012)
    s(.013,1.3,'head');h=H+V(0,.06,.1);m.ell('Head','skin',h+(0,.06,-.04),(.185,.17,.2));m.cap('Head','skin',h+(0,.02,.08),h+(0,-.0,.33),.13,.095);m.ell('Head','skin',h+(0,.045,.4),(.07,.05,.05));m.cap('Head','skin',h+(0,-.12,.02),h+(0,-.15,.31),.115,.08,flat=(0,1,0,.7));m.ell('Head','maw',h+(0,-.075,.26),(.12,.03,.17),cut=True)
    m.cap('Head','skin',h+(.03,.13,.18),h+(.13,.15,.08),.035,.045,both=True);m.ell('Head','skin',h+(.11,-.02,.1),(.05,.05,.09),both=True)
    arc=lambda y,k,z,r:[h+(k*np.sin(a),y,z+r*np.cos(a)) for a in np.radians((-95,-55,-25,0,25,55,95))]
    teeth(m,'Head',arc(-.038,.098,.23,.165),(0,-1,.08),13,.075,.019);teeth(m,'Head',arc(-.108,.09,.21,.155),(0,1,.05),12,.07,.018,seed=2)
    for q in(1,-1):m.ball('Head','eye',h+(q*.098,.085,.155),(.033,.02,.025),look=(q*.6,.1,1),n=7);m.tube('Head','horn',[h+(q*.09,.18,.0),h+(q*.1,.26,-.02),h+(q*.1,.33,-.08)],[.045,.03,.002],n=5,smooth=1,cap=False);m.tube('Head','horn',[h+(q*.14,-.1,-.02),h+(q*.2,-.17,.0),h+(q*.19,-.25,.1)],[.055,.04,.003],n=5,smooth=1,cap=False)
    m.sheet('Ear1.*','ear',[[h+(.12,.13,.02),h+(.19,.04,.0),h+(.16,.0,-.1)],[h+(.17,.3,-.08),h+(.29,.17,-.12),h+(.2,.1,-.2)],[h+(.2,.5,-.28),h+(.24,.46,-.28),h+(.2,.42,-.3)]],both=True,thick=.02,step=(4,5),bulge=-.03)
    # the mane, in ragged leaves
    pts=[h+(0,.14,-.12),N3+(0,.22,-.08),N2+(0,.27,-.08),(0,1.76,.86),(0,1.72,.62),(0,1.68,.38)]
    for x,sw,k in((0,0,1.),(.09,.12,.8),(-.09,-.12,.8)):
        P=[V(*p)+(x,-.05,0) for p in pts];U=[V(sw,.3,-.22),V(sw,.34,-.3),V(sw,.36,-.36),V(sw,.32,-.4),V(sw,.24,-.4),V(sw,.08,-.3)]
        m.sheet('Neck2','mane',[P,[p+u*.55*k for p,u in zip(P,U)],[p+u*k for p,u in zip(P,U)]],step=(16,3),thick=.001,rim=lambda u:.55+.3*abs(np.sin(u*31))**.7+.15*abs(np.sin(u*83)))
    for x in(.17,):m.sheet('Neck1','manedark',[[V(*p)+(.06,.0,0) for p in pts[1:]],[V(*p)+(.27,-.13,-.06) for p in pts[1:]],[V(*p)+(.39,-.36,-.12) for p in pts[1:]]],step=(14,3),thick=.001,both=True,rim=lambda u:.6+.4*abs(np.sin(u*41))**.7)
    def mn(c):
        u,v=c.uv.T;n=fbm(np.stack([u*70,v*3,u*0],-1),3);o=mix(rgb('9a3e08')[None],rgb('c0a050')[None],sm(.05,.6,v));return o*(.45+1.*n)[:,None]
    def md(c):
        u,v=c.uv.T;n=fbm(np.stack([u*60,v*3,u*0],-1),3);return mix(rgb('a85a10')[None],rgb('140806')[None],sm(.25,.65,v+.5*(n-.5)))*(.6+.8*n)[:,None]
    m.coat('rokadd',skin=skinned('6e1c10','3a0806',pores=50,k=.35),fur=fur('3a2422','120a0a',fine=26,k=.9,way=(0,1,.15)),maw=flat('2a0806'),tooth=bone('d8caa0','8a6a40'),eye=flat('e8e4ff','ffffff'),horn=horn('2a3434','121818','0a0c0c'),claw=horn('3c5250','141e1e','20302e'),ear=lambda c:mix(rgb('8e2612')[None],rgb('c8a878')[None],spot(C(P=np.c_[c.uv,c.uv[:,0]*0]),V(.5,.45,0),(.3,.5,1),False)*.8*(.6+.6*fbm(c.P*20))),mane=mn,manedark=md)
    def f(c,col):
        P=c.P;k=c.m('skin');n=fbm(P*4.5,3);X=abs(P[:,0]);col=mix(col,rgb('8a3018')[None],k*sm(.5,.72,n)*.55*sm(-.4,.4,c.N[:,1]));col=mix(col,rgb('3a0806')[None],k*np.maximum(sm(-.35,-.9,c.N[:,1])*.6,sm(.95,.75,P[:,1])*.5))
        # muscle: dark between, light upon
        for a,b_ in(((.3,1.42,.7),(.33,.98,.72)),((.33,1.4,1.02),(.36,1.05,1.05)),((.27,1.45,-.12),(.35,1.05,-.05)),((.33,1.3,-.3),(.36,.9,-.55)),((.28,1.12,.55),(.28,1.05,.1))):col=mix(col,rgb('3a0a06')[None],k*line(c,[V(*a),(V(*a)+V(*b_))/2+V(0,0,.05),V(*b_)],.05)*.4);col=mix(col,rgb('b85a30')[None],k*line(c,[V(*a)+(0,0,.06),(V(*a)+V(*b_))/2+V(0,0,.11),V(*b_)+(0,0,.06)],.045)*.3)
        col=mix(col,rgb('2a0604')[None],k*np.maximum.reduce([spot(c,h+V(.1,.09,.15),(.055,.035,.05)),line(c,[h+(.02,.1,.3),h+(.07,.06,.24)],.01),line(c,[h+(.03,-.02,.42),h+(.11,-.03,.3),h+(.13,-.05,.15)],.012),spot(c,h+V(0,.05,.45),(.055,.03,.05))*.9])*.85);col=mix(col,rgb('c86a44')[None],k*np.maximum(line(c,[h+(.03,.155,.2),h+(.13,.175,.08)],.014),line(c,[h+(.0,.08,.36),h+(0,.1,.2)],.02))*.6);return col
    m.over(f);m.kind(eye='glow');m.lift.update(mane=1.,manedark=.6);m.fine(head=1.8);return m
