from boss_f0 import *
# The sea giant: Morogrim Tidewalker, purple hide and a crimson beard, brass plates set with jade, a ship's wheel at his belt
def sub_uv(c):return C(**{**c.__dict__,'uv':c.uv*0+.5})
@boss('morogrim')
def morogrim():
    m=Mould('morogrim',like='seagiant',tris=3700,tex=1024,res=125);m.strict=1;s=m.skin
    m.shift({'hips':(0,.5,0),'upperleg.*':(.08,-.08,0),'lowerleg.*':(.05,-.13,.02),'foot.*':(.02,-.26,-.02),'upperarm.*':(.07,.02,-.06),'lowerarm.*':(.04,0,0),'head':(0,.02,.04)})
    m.hold('upperarm.*',(0,0,-14));m.hold('upperleg.*',(0,8,4))
    U=m.at_('upperarm.l');E=m.at_('lowerarm.l');W=m.at_('wrist.l');K=m.at_('lowerleg.l');A=m.at_('foot.l');H=m.at_('head');y=U[1]
    s(.05,2.2,'body');m.ell('spine','skin',(0,1.2,.07),(.35,.32,.31));m.ell('chest','skin',(0,1.46,.0),(.38,.26,.28));m.ell('hips','skin',(0,1.0,.0),(.33,.2,.27))
    m.ell('upperarm.*','skin',(U[0]-.03,y,U[2]),(.18,.17,.18));m.cap('upperarm.*','skin',U,E,.135,.115);m.cap('lowerarm.*','skin',E,W,.125,.12);m.cap('upperleg.*','skin',(.24,.95,0),K+(0,.02,.01),.2,.155);m.cap('lowerleg.*','skin',K,A,.15,.135)
    m.ell('foot.*','skin',(A[0]+.02,.1,.03),(.15,.11,.17));s(.015,.45,'feet');m.ell('toes.*','skin',(A[0]+.03,.08,.16),(.17,.075,.15))
    for i,x in enumerate((-.12,-.04,.05,.135)):m.ell('toes.*','skin',(A[0]+.03+x*1.1,.06,.35-abs(x)*.25),(.042,.06,.07));m.ball('toes.*','nail',(A[0]+.03+x*1.12,.085,.415-abs(x)*.25),(.036,.036,.045),n=6)
    # the head: bald, a heavy brow, a long nose, a great mouth full of brass-yellow teeth
    h=V(0,1.79,.19);s(.012,1.25,'head');m.ell('head','skin',h+(0,.06,-.0),(.13,.13,.15));m.ell('head','skin',h+(0,-.06,.05),(.115,.1,.1));m.cap('head','skin',h+(.02,.045,.135),h+(.1,.075,.09),.026,.03,both=True);m.cap('head','skin',h+(0,.03,.13),h+(0,-.045,.185),.02,.032);m.ell('head','skin',h+(.028,-.05,.165),(.022,.018,.024),both=True);m.ell('head','skin',h+(.075,-.02,.1),(.04,.032,.035),both=True)
    m.ell('head','skin',h+(0,-.085,.14),(.08,.022,.035),(0,0,0));m.ell('head','skin',h+(0,-.135,.125),(.075,.026,.045));m.ell('head','maw',h+(0,-.11,.165),(.07,.017,.05),cut=True)
    for q in(1,-1):
        m.ball('head','eye',h+(q*.05,.018,.133),(.02,.012,.014),look=(q*.3,0,1),n=7);m.tube('head','brow',[h+(q*.015,.05,.163),h+(q*.065,.078,.15),h+(q*.125,.115,.1)],[.017,.021,.003],n=5,smooth=2,cap=False,flat=.7)
        for i,x in enumerate((.013,.036,.057)):m.tube('head','tooth',[h+(q*x,-.09,.172-x*x*3),h+(q*x,-.112,.176-x*x*3)],[.011,.009],n=4,smooth=1);m.tube('head','tooth',[h+(q*x,-.134,.17-x*x*3),h+(q*x,-.114,.174-x*x*3)],[.01,.008],n=4,smooth=1)
        m.tube('head','horn',[h+(q*.12,.02,-.02),h+(q*.2,.06,-.05),h+(q*.225,.14,-.06),h+(q*.25,.21,-.05)],[.03,.026,.016,.002],n=5,smooth=2,cap=False);m.sheet('head','fin',[[h+(q*.12,.05,-.03),h+(q*.13,-.07,-.03)],[h+(q*.19,.07,-.05),h+(q*.2,-.05,-.06)],[h+(q*.23,.12,-.06),h+(q*.3,-.05,-.08)]],step=(3,2),thick=.001);spike(m,'head',h+(q*.13,-.06,-.03),(q*.2,.02,-.06),.013,'horn',n=4,smooth=1)
    # beard, moustache and mane, in locks
    s(.03,1.15,'hair');m.cap('head','hair',h+(0,-.245,.1),h+(0,-.4,.17),.115,.1,flat=(0,.2,1,.75));m.cap('chest','hair',h+(0,-.38,.21),h+(0,-.6,.2),.105,.035,flat=(0,.2,1,.7));m.cap('head','hair',h+(.115,-.06,.03),h+(.12,-.28,.08),.055,.08,both=True);m.cap('head','hair',h+(.035,-.062,.165),h+(.135,-.13,.1),.012,.03,both=True)
    m.ell('head','hair',h+(0,.0,-.11),(.14,.17,.1));m.cap('chest','hair',h+(0,-.05,-.2),h+(0,-.44,-.5),.155,.13,flat=(0,.2,1,.6));m.cap('chest','hair',h+(.1,-.1,-.16),h+(.17,-.33,-.36),.07,.07,both=True)
    for x,z,l in((0,.23,.17),(.055,.22,.13),(.1,.19,.09)):
        for q in((1,-1) if x else(1,)):m.tube('chest','hairh',[h+(q*x,-.46,z),h+(q*x*.9,-.55,z+.0),h+(q*x*.7,-.58-l*.6,z-.02)],[.035,.03,.002],n=5,smooth=1,cap=False)
    for x,l in((0,.16),(.07,.13),(.14,.1)):
        for q in((1,-1) if x else(1,)):m.tube('chest','hairh',[h+(q*x,-.38,-.56),h+(q*x,-.52,-.57),h+(q*x*.85,-.52-l,-.52)],[.045,.036,.002],n=5,smooth=1,cap=False)
    # hands
    hand(m,'hand.*',(W[0]+.05,y-.01,W[2]),(1,-.05,0),(0,-1,0),1.62,claw='nail',fingers=4,fat=1.35,long=.62,curl=.7)
    # brass: a girdle with its ship's wheel, cuisses with long panes of jade, greaves, bracers, breastplates on a band
    s(.012,1.7,'brass');m.ell('hips','brass',(0,.99,-.01),(.385,.125,.33));m.ell('hips','brass',(0,.88,.17),(.2,.17,.13));m.ell('hips','brass',(0,.93,-.18),(.31,.2,.15))
    m.cap('upperleg.*','brass',(.3,.93,.0),(.33,.66,.035),.205,.185,flat=(1,0,0,.95));m.cap('lowerleg.*','brass',(K[0],.5,.03),(K[0]+.01,.25,.01),.165,.18,flat=(0,1,0,1));m.ell('lowerleg.*','brass',(K[0]+.01,K[1]+.03,.13),(.12,.1,.075))
    m.cap('lowerarm.*','brass',(E[0]+.05,y,E[2]),(W[0]-.03,y,W[2]),.155,.145);m.ell('chest','brass',(0,1.385,.0),(.385,.055,.315))
    m.kinds.update()
    for q in(1,-1):
        O=[(-.1,-.12),(.1,-.12),(.13,.03),(.06,.13),(-.05,.13),(-.13,.05)];m.plate('chest','brassh',[(a*q,b) for a,b in O],(q*.235,1.5,.255),(-10,q*28,0),thick=.05,bevel=.4);m.ball('chest','jade',(q*.248,1.505,.285),(.036,.045,.022),look=(q*.5,.15,1),n=8);m.tube('chest','rim',[V(q*.235,1.5,.27)+eul((-10,q*28,0))@V(a*q*.95,b*.95,.02) for a,b in O+O[:1]],.013,n=4,smooth=1,cap=False)
        # shoulders: a great swept horn of brass over two lapped scales
        sd='upperarm.'+('l' if q>0 else 'r');F=lambda x,yy,z:(q*x,yy,z)
        for (a0,a1,x0,x1,lift,t) in((-.24,.2,.3,.62,.13,0),(-.22,.2,.42,.76,.03,1)):
            R=[[F(x0,y+.17+lift*.6,a0*.8),F(x0,y+.22+lift*.6,-.02),F(x0,y+.17+lift*.6,a1*.9)],[F((x0+x1)/2,y+.17+lift,a0),F((x0+x1)/2,y+.25+lift,-.02),F((x0+x1)/2,y+.17+lift,a1)],[F(x1,y+.09+lift*1.2,a0*.62),F(x1+.05,y+.14+lift*1.3,-.02),F(x1,y+.09+lift*1.2,a1*.62)]]
            if q<0:R=[r[::-1] for r in R]
            m.sheet(sd,'brassh',R,step=(4,4),thick=.035);m.tube(sd,'rim',R[2],.016,n=4,smooth=2,cap=False)
        for z,ds in((.19,1),(-.24,-1)):R=[[F(.36,y+.12,z*.9),F(.62,y+.1,z*.9)],[F(.38,y+.0,z*1.05),F(.68,y+.02,z*1.08)],[F(.45,y-.13,z*.95),F(.64,y-.14,z*.95)]];m.sheet(sd,'brassh',R if q*ds>0 else[r[::-1] for r in R],step=(3,3),thick=.03);m.ball(sd,'jade',F(.52,y+.0,z*1.06+ds*.02),(.045,.036,.02),look=(0,0,ds),n=8)
        m.plate(sd,'brassh',[(-.1,-.03),(.12,-.05),(.2,.0),(.3,.16),(.1,.1),(-.06,.1)] if q>0 else[(.1,-.03),(-.12,-.05),(-.2,.0),(-.3,.16),(-.1,.12),(.06,.1)],F(.4,y+.3,-.02),(-14,0,0),thick=.09,bevel=.45)
        m.ball(sd,'jade',F(.45,y+.355,.035),(.045,.028,.02),look=(0,.3,1),n=7)
    # vambrace: three lapped rims; jade; the red tufts under it and behind the calves
    for x,r in((E[0]+.05,.165),(E[0]+.15,.168),(W[0]-.03,.158)):m.tube('lowerarm.*','rim',ring((x,y,E[2]),(1,0,0),r,n=11,up=(0,1,0)),.017,n=4,smooth=1,cap=False)
    m.ball('lowerarm.*','jade',(E[0]+.11,y+.09,E[2]+.13),(.04,.03,.02),look=(0,.55,.8),both=False,n=7)
    for x,l in((.1,.2),(.16,.26),(.22,.17)):m.sheet('lowerarm.*','hairs',[[(E[0]+x-.05,y-.1,E[2]-.1),(E[0]+x+.05,y-.1,E[2]-.1)],[(E[0]+x-.05,y-.13-l*.5,E[2]-.16),(E[0]+x+.05,y-.13-l*.5,E[2]-.16)],[(E[0]+x-.0,y-.13-l,E[2]-.17),(E[0]+x+.02,y-.13-l,E[2]-.17)]],step=(2,3),thick=.001)
    for x,l in((-.07,.3),(.0,.34),(-.12,.24)):m.sheet('lowerleg.*','hairs',[[(K[0]+x-.05,.52,-.13),(K[0]+x+.05,.52,-.13)],[(K[0]+x-.05,.52-l*.5,-.21),(K[0]+x+.05,.52-l*.5,-.21)],[(K[0]+x-.01,.52-l,-.2),(K[0]+x+.02,.52-l,-.2)]],step=(2,3),thick=.001)
    for yy,r,z in((.23,.185,.01),(.47,.16,.03)):m.tube('lowerleg.*','rim',ring((K[0]+.01,yy,z),(0,1,0),r,n=11),.016,n=4,smooth=1,cap=False)
    # panes of jade on his thighs, in brass frames
    a=np.radians(38);o=V(np.sin(a),0,np.cos(a));c=V(.3,.77,.02)+o*.185;m.ball('upperleg.*','jade',c-o*.01+(0,.0,0),(.05,.13,.03),look=tuple(o+V(0,-.08,0)),n=9);t=V(np.cos(a),0,-np.sin(a));m.tube('upperleg.*','rim',[c+t*.066*np.cos(u)+(0,.155*np.sin(u),0)+o*(-.012-.02*abs(np.cos(u))) for u in np.linspace(0,2*PI,13)],.02,n=4,smooth=1,cap=False)
    for a0,yy in((62,1.0),(118,.98),(158,.98)):a=np.radians(a0);o=V(np.sin(a),0,np.cos(a));m.ball('hips','jade',V(0,yy,-.01)+o*V(.365,1,.305),(.04,.03,.018),look=tuple(o),both=True,n=7)
    # the wheel
    c=V(0,1.03,.36);m.tube('hips','wheel',[c+(np.sin(u)*.105,np.cos(u)*.105,0) for u in np.linspace(0,2*PI,9)],.017,n=4,smooth=1,cap=False);m.tube('hips','wheel',[c+(np.sin(u)*r,np.cos(u)*r,.01) for u,r in zip(np.linspace(0,4.5*PI/1.4,12),np.linspace(.05,.008,12))],.011,n=4,smooth=1,cap=False)
    for k in range(8):u=k*PI/4;d=V(np.sin(u),np.cos(u),0);m.tube('hips','wheel',[c+d*.045,c+d*.12,c+d*(.19 if k%2==0 else .155)],[.009,.013,.009],n=4,smooth=1)
    m.plate('hips','brassh',[(-.24,.05),(-.1,-.03),(0,-.24),(.1,-.03),(.24,.05),(.1,.1),(-.1,.1)],(0,.93,.3),(12,0,0),thick=.05,bevel=.4,bow=.04)
    BR=chased('62481e','20140a','b08a44',k=5)
    def hairp(a,b,d):
        def f(c):
            P=c.P;w=fbm(P*V(60,5,60)+fbm(P*V(8,4,8))[:,None]*2,2);g=abs((w*7)%1-.5)*2;o=mix(rgb(a)[None],rgb(b)[None],sm(.3,.7,w));return mix(o,rgb(d)[None],sm(.35,.05,g)*.7)
        return f
    HA=hairp('5a0a24','8a1432','22040f')
    m.coat('morogrim',skin=flat('4a2a78'),nail=flat('6a0c2c','36061a'),eye=flat('58d8b0'),brow=hairp('c8241c','e8502c','6a0c0c'),tooth=bone('d8a83c','7a4a10'),horn=horn('4a2268','241038','7a4ab0'),fin=web('6a3a90','30184e',n=3),hair=HA,hairh=HA,hairs=HA,maw=flat('24060e'),brass=(lambda c:BR(sub_uv(c))),brassh=BR,rim=metal('80602a','2a1a0a',lit=1.15),jade=lambda c:mix(rgb('1a6a58')[None],rgb('8adcb8')[None],np.maximum(sm(.5,.75,fbm(c.P*V(16,5,16),2)),spot(c,V(0,-9,0),1))*.8),wheel=metal('b8a878','4a3a1a',lit=1.3))
    def f(c,col):
        P=c.P;k=c.m('skin');n=fbm(P*6,3);X=abs(P[:,0]);arm=(X>U[0]-.06)*(P[:,1]>1.35);o=mix(rgb('3c2658')[None],rgb('1e1232')[None],sm(.35,.7,n));up=np.where(arm,sm(.62,.4,X-.0)*0+sm(U[0]+.05,U[0]+.16,X)*sm(E[0]+.1,E[0]-.02,X),0)
        lit=np.maximum(sm(.42,.12,np.sqrt((P[:,0]/1.05)**2+((P[:,1]-1.2)/1.0)**2))*sm(.0,.2,P[:,2]),up*.8);o=mix(o,rgb('7c629a')[None],lit*.9);d=cells(P*9,'edge');o=mix(o,rgb('4a2a7a')[None],sm(.62,.7,fbm(P*13+4,2))*.8)
        # scales under the arms' plates and down the thighs
        sc=lattice(P[:,1]*1.,np.where(arm,P[:,2],P[:,0]+P[:,2]*.7),15,'1c1230','44306a','0c0616',P);w=np.maximum((P[:,1]<1.0)*(P[:,1]>.42)*1.,arm*sm(U[0]+.13,U[0]+.02,X)*.9);o=mix(o,sc,w);o=mix(o,rgb('7a1040')[None],np.maximum(sm(.1,.0,P[:,1])*sm(.2,.36,P[:,2]),arm*sm(1.24,1.42,X))*.7)
        hd=(P[:,1]>h[1]-.17)*(X<.17)*(P[:,2]>-.02)*1.;q=mix(rgb('6c5488')[None],rgb('9c86b4')[None],sm(.4,.7,n));q=mix(q,rgb('4a2a78')[None],sm(.5,.75,fbm(P*17+9,2))*.6);q=mix(q,rgb('180828')[None],spot(c,h+V(.05,.02,.14),(.042,.026,.05)));q=mix(q,rgb('3a1c5a')[None],line(c,[h+(.03,-.03,.17),h+(.08,-.07,.13),h+(.09,-.13,.1)],.01)*.8);q=mix(q,rgb('5a1838')[None],spot(c,h+V(0,-.112,.16),(.085,.035,.06),both=False)*.8);q=mix(q,rgb('d0b8e0')[None],line(c,[h+(0,.04,.15),h+(0,-.03,.2)],.012)*.6);o=np.where(hd[:,None]>.5,q,o);col=mix(col,o,k)
        b=c.m('brass');dk=(sm(.05,.02,abs(((P[:,1]*8)%1)-.5))*((P[:,1]<.9)*(P[:,1]>.6))+sm(.09,.04,abs(((X*11)%1)-.5))*(P[:,1]>1.45)*(X>.6))*.75;hem=spot(c,V(A[0]+.09,.33,.15),(.03,.03,.05))*0;col=mix(col,rgb('1c1006')[None],b*dk);return col
    m.over(f);m.kind(eye='glow');m.lift.update(hair=.5);m.fine(head=1.9);return m
