from boss_f0 import *
# The murlocs, Murkdeep and Mutanus the Devourer: a head as big as the body, a grin of needles, long arms, a crest of leaf-tipped spines
@boss('murkdeep','mutanus')
def murkdeep():
    m=Mould('murkdeep',like='murloc',tris=3300,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'hips':(0,.36,-.05),'chest':(0,-.15,0),'lowerleg.*':(.08,-.07,.12),'foot.*':(.1,-.29,-.2),'lowerarm.*':(-.04,0,0),'wrist.*':(-.06,0,0)});m.hold('upperarm.*',(-32,0,-14));m.hold('head',(9,0,0))
    U,E,W=(m.at_(b) for b in('upperarm.l','lowerarm.l','wrist.l'));L,K,A=(m.at_(b) for b in('upperleg.l','lowerleg.l','foot.l'))
    s(.05,2.2,'body');m.ell('hips','skin',(0,1.14,-.16),(.28,.29,.27));m.ell('spine','skin',(0,1.31,.0),(.32,.32,.32));m.ell('chest','skin',(0,1.38,.2),(.35,.32,.31))
    m.ell('upperarm.*','skin',(U[0]+.02,U[1]-.0,U[2]-.08),(.15,.15,.16));m.run('upperarm.*','skin',[(U[0]+.03,U[1],U[2]-.05),(E[0]-.12,E[1],E[2]),E],[.125,.095,.085]);m.run('lowerarm.*','skin',[E,E+(.12,0,0),W],[.085,.1,.065])
    hand(m,'hand.*',W,(1,-.05,.0),(0,-.5,1),1.55,fingers=3,claw='tipc',long=.85,curl=1.1,fat=1.15)
    m.run('upperleg.*','skin',[(.2,1.12,-.12),(L[0]+.03,.92,.02),K],[.17,.15,.1]);m.run('lowerleg.*','skin',[K,(K+A)/2+(0,0,-.02),A],[.1,.095,.07]);s(.015,.35,'feet');m.ell('foot.*','skin',A+(0,-.07,.04),(.085,.055,.12))
    for i,(x,z) in enumerate(((-.17,.24),(.0,.34),(.2,.26))):p=A+(0,-.08,.06);m.cap('toes.*','skin',p,p+(x*.95,-.03,z*.9),.048,.036);m.tube('toes.*','tipc',[p+(x*.85,-.015,z*.8),p+(x*1.1,-.02,z*1.05),p+(x*1.3,-.05,z*1.3)],[.04,.03,.003],n=5,smooth=1,cap=False)
    m.sheet('toes.*','webf',[[A+(-.05,-.08,.08),A+(0,-.075,.1),A+(.06,-.08,.08)],[A+(-.15,-.1,.27),A+(.02,-.09,.35),A+(.18,-.1,.28)]],step=(6,2),thick=.004,rim=lambda u:.75+.25*abs(np.cos(u*2*PI)))
    # the head: brows, great eyes at the sides, a wide mouth
    c=V(0,1.35,.6);s(.03,2.0,'head');m.ell('head','skin',c+(0,.03,-.06),(.315,.27,.33));m.ell('head','skin',c+(0,.0,.17),(.235,.17,.2));m.ell('head','skin',c+(.055,.06,.33),(.035,.03,.03),both=True);m.ell('head','skin',c+(0,-.21,.05),(.265,.115,.29));m.ell('head','skin',c+(0,-.24,.24),(.17,.06,.1));m.ell('head','skin',c+(.23,.08,.13),(.11,.115,.12),both=True);m.ell('head','gum',c+(0,-.125,.22),(.25,.055,.24),cut=True)
    m.ball('head','throat',c+(0,-.13,.1),(.2,.06,.16),n=9)
    for q in(1,-1):m.ball('head','eye',c+(q*.265,.085,.165),(.082,.082,.075),look=(q*.86,.12,.5),n=12)
    m.cap('head','skin',c+(.17,.2,.2),c+(.32,.17,.05),.03,.035,both=True)
    ar=lambda y,k,z,r:[c+(k*np.sin(a),y,z+r*np.cos(a)) for a in np.radians((-88,-60,-30,0,30,60,88))]
    teeth(m,'head',ar(-.085,.205,.13,.19),(0,-1,.12),10,.1,.026,jag=.45);teeth(m,'head',ar(-.175,.2,.12,.2),(0,1,.05),9,.11,.027,jag=.45,seed=3)
    # the crest: stalks that swell to a leaf
    def quillt(b,at,way,l,both=False,side=0):
        at=V(*at);d=nrm(V(*way));k=V(0,-.0,-1);m.tube(b,'spine',[at-d*.05,at+d*l*.3-(0,0,l*.02),at+d*l*.55+k*l*.04,at+d*l*.78+k*l*.1,at+d*l+k*l*.2],[.042,.024,.028,.062,.003],n=5,flat=.55,up=(1,0,.0),smooth=2,both=both,cap=False)
    for b,y,z,t,l in(('head',1.59,.66,(0,1,.15),.3),('head',1.64,.5,(0,1,.0),.42),('chest',1.66,.24,(0,1,-.3),.5),('chest',1.63,.05,(0,1,-.6),.5),('spine',1.57,-.13,(0,.8,-.9),.48),('hips',1.39,-.35,(0,.45,-1),.4),('hips',1.19,-.42,(0,.1,-1),.28)):quillt(b,(0,y,z),t,l)
    for b,x,y,z,t,l in(('head',.13,1.59,.6,(.4,1,.1),.42),('head',.17,1.59,.4,(.45,1,-.1),.62),('chest',.17,1.62,.2,(.42,1,-.35),.85),('chest',.17,1.58,.02,(.45,1,-.75),.72),('spine',.16,1.50,-.15,(.45,.7,-1),.45)):quillt(b,(x,y,z),t,l,True)
    sp=lambda a,d,t:(lambda c:(lambda v,g:mix(mix(rgb(d)[None],rgb(a)[None],clip(sm(.05,.45,v)+.4*(g-.5),0,1)),rgb(t)[None],sm(.3,.1,abs(v-.72))*sm(.4,.7,g)*.7))(c.uv[:,1],fbm(c.P*V(60,12,60),2)))
    def paint(q):
        T,M_,R,B,Bd,AU,AL,H,PT,PE=[rgb(x) for x in q]
        def f(c,col):
            P=c.P;k=c.m('skin');X=abs(P[:,0]);n=fbm(P*6,3);e=cells(P*11+n[:,None]*2);arm=sm(U[0]+.02,U[0]+.16,X)*(P[:,1]>1.2);leg=(P[:,1]<.86)*1.;up=clip(P[:,1]-1.21+.25*c.N[:,1]+.12*(n-.5)*2,-1,1)
            o=mix(T[None],M_[None],sm(.3,-.15,P[:,2]+.2*(n-.5)));o=mix(o,R[None],sm(.12,-.12,P[:,2]+.12*(n-.5))*sm(.9,1.12,P[:,1]));o=o*(.72+.35*n+.3*sm(.02,.3,e))[:,None];o=mix(o,B[None]*(.8+.35*n)[:,None],sm(.05,-.12,up)*(1-arm)*sm(-.42,-.2,P[:,2]));o=mix(o,Bd[None],sm(.05,.0,abs(up-.0))*.35*(1-arm))
            a=mix(AU[None],AL[None],sm(E[0]-.25,E[0]+.2,X));a=mix(a,H[None],sm(W[0]-.22,W[0]+.06,X));a=a*(.75+.5*n)[:,None];a=mix(a,B[None],sm(.2,-.7,c.N[:,1])*.45);o=mix(o,a,arm);g=mix(AU[None],AL[None],sm(.8,.4,P[:,1]));g=mix(g,H[None],sm(.34,.16,P[:,1]));g=g*(.72+.55*n)[:,None];g=mix(g,B[None],sm(.0,-.8,c.N[:,0]*np.sign(P[:,0]))*.5);o=mix(o,g,sm(1.05,.92,P[:,1]))
            hd=sm(.3,.42,P[:,2])*(1-arm)*(P[:,1]>1.0);lip=np.maximum(sm(.05,.0,abs(P[:,1]-(c0[1]-.075)))*(P[:,2]>.6),sm(.045,.0,abs(P[:,1]-(c0[1]-.185)))*(P[:,2]>.6));o=mix(o,PE[None],hd*lip*.55)
            # dark patches in a row from the brow over the shoulder, ringed pale
            for p,r in(((.17,1.54,.72),(.07,.05,.07)),((.24,1.56,.5),(.06,.08,.1)),((.28,1.52,.33),(.09,.07,.075)),((.29,1.50,.18),(.09,.06,.06)),((.28,1.46,.05),(.08,.05,.05)),((.12,1.43,.88),(.05,.03,.05))):
                w=spot(c,V(*p),V(*r)*1.45);o=mix(o,PE[None],w*.6*(1-arm));o=mix(o,PT[None],spot(c,V(*p),r,soft=.2)*(1-arm*.5))
            o=mix(o,PT[None],spot(c,c0+V(.25,.08,.17),(.115,.115,.12))*.85);o=mix(o,rgb('ffffff')[None],sm(.72,.8,fbm(P*V(19,19,19)+7,2))*(1-hd)*.18);return mix(col,o,k)
        return f
    c0=c;com=dict(skin=flat('888'+'888'),gum=flat('5a1a24','2a060c'),throat=flat('2a0408'),tooth=bone('e8dcc4','8a5a3a'))
    m.coat('murkdeep',**com,eye=eye('c0700e','0a0402',size=.95,iris_at=.86,slit=.35,rim='1a1408'),spine=sp('c0a818','6a7418','e8d85a'),webf=flat('1c9a3a'),tipc=horn('2cb84a','128a34','5ae07a'));m.over(paint(('2c8aa8','2a62a0','6a1c98','a8b4b8','5a5a8a','2c5c98','1f86a4','22b044','14286a','8ad0dc')),only=['murkdeep'])
    m.coat('mutanus',**com,eye=eye('c0241c','0a0202',size=.95,iris_at=.86,slit=.35,rim='1c0c08'),spine=sp('b0241a','6a1410','e05a40'),webf=flat('d0a090'),tipc=horn('d8aa98','b08070','ecc8b8'));m.over(paint(('b8a888','a09474','545a34','c4b49c','8a7a60','b8a482','bea084','d6a898','121420','e0d4bc')),only=['mutanus'])
    m.fine(head=1.7);return m
