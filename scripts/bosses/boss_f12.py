from boss_f0 import *
# The ancients: Warp Splinter and Old Crystalbark, crystals through their leaves; Oakenscowl, a stump bound in red roots
def tier(m,b,c,r0,r1,y0,y1,jag,a0=0,a1=360,n=9,z=1.,paint='leaf',deep=.45):
    """a shingle of leaves: a skirt round `c` from r0 high to r1 low, its hem cut into points"""
    A=ring(V(*c)+(0,y0,0),(0,1,0),r0,r0*z,n+1,a0=a0,a1=a1);B=ring(V(*c)+(0,y1,0),(0,1,0),r1,r1*z,n+1,a0=a0,a1=a1);k=n;m.sheet(b,paint,[A,B],step=(k*2,1),thick=.001,rim=lambda u:1-deep*abs(((u*k+jag)%1)*2-1)+.12*np.sin(u*41+jag*20))
def bark(a,d,l,f=1.):
    a,d,l=rgb(a),rgb(d),rgb(l)
    def g(P,S=1.):
        w=fbm(P*V(2.2,1.1,2.2)*f+3,2)*9+fbm(P*7*f,2)*1.2;z=abs((w%1)-.5)*2;n=fbm(P*V(16,5,16)*f,3);o=mix(a[None]*(.6+.8*n)[:,None],d[None],sm(.32,.05,z));return mix(o,l[None],sm(.35,.5,z)*sm(.75,.55,z)*.55*sm(.35,.6,n))
    return g
@boss('warpsplinter','crystalbark')
def warpsplinter():
    m=Mould('warpsplinter',tris=3300,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'hips':(0,-.25,0),'upperarm.*':(-.05,.17,0),'lowerarm.*':(-.03,0,0),'wrist.*':(-.06,0,0),'head':(0,.05,.33),'upperleg.*':(-.03,0,0),'lowerleg.*':(.02,.2,.03),'foot.*':(0,.06,-.03)});m.hold('upperarm.*',(-6,0,-14))
    U,E,W=(m.at_(b) for b in('upperarm.l','lowerarm.l','wrist.l'));L,K,A=(m.at_(b) for b in('upperleg.l','lowerleg.l','foot.l'));c=m.at_('head')+V(0,.02,.06);X_=L[0]
    s(.045,2.4,'body');m.ell('hips','skin',(0,.98,-.02),(.38,.22,.3));m.ell('spine','skin',(0,1.18,0),(.36,.25,.29));m.ell('chest','skin',(0,1.5,.0),(.43,.36,.36));m.cap('chest','skin',(0,1.68,.1),c+(0,.02,-.1),.27,.19)
    m.ell('upperarm.*','skin',U+(-.02,0,-.02),(.18,.17,.18));m.run('upperarm.*','skin',[U,U+(.2,0,0),E],[.14,.1,.09]);m.run('lowerarm.*','skin',[E,E+(.18,0,0),W],[.1,.15,.17])
    m.run('upperleg.*','skin',[(X_-.02,.98,0),(X_+.02,.76,.03),K],[.23,.22,.18]);m.run('lowerleg.*','skin',[K,A],[.18,.17]);m.cap('foot.*','skin',A,(A[0],.06,.04),.18,.22)
    hand(m,'hand.*',W,(1,0,0),(0,-.4,1),1.75,claw='tip',curl=1.0,fat=1.9,long=1.0)
    for a,l,r in((0,.42,.1),(48,.36,.09),(-42,.36,.09),(105,.3,.08),(-110,.26,.08),(180,.34,.1)):
        d=V(np.sin(np.radians(a)),0,np.cos(np.radians(a)));q=V(A[0],0,.04);b='toes.*' if abs(a)<60 else 'foot.*';m.tube(b,'skin',[q+d*.1+(0,.12,0),q+d*(.1+l*.5)+(0,.075,0),q+d*(.12+l)+(0,.01,0)],[r*1.25,r*.8,.008],n=6,smooth=2,both=True,cap=False)
    # the head: a hound's black muzzle under a mane of leaves
    s(.02,1.5,'head');m.ell('head','face',c+(0,.03,-.03),(.17,.18,.18));m.cap('head','face',c+(0,-.02,.1),c+(0,-.05,.27),.1,.075);m.ell('head','face',c+(.045,-.075,.24),(.05,.045,.07),both=True);m.cap('head','face',c+(0,-.13,.05),c+(0,-.15,.2),.08,.055);m.cap('head','face',c+(.03,.08,.15),c+(.14,.11,.09),.028,.036,both=True);m.ell('head','face',c+(.11,-.02,.07),(.07,.08,.08),both=True)
    m.ball('head','nose',c+(0,-.01,.34),(.05,.036,.03),n=8)
    for q in(1,-1):m.sheet('head','eye',[[c+(q*.045,.035,.182),c+(q*.08,.06,.185),c+(q*.125,.072,.145)],[c+(q*.05,.025,.188),c+(q*.085,.037,.192),c+(q*.125,.066,.15)]],step=(3,1),thick=.012);m.sheet('head','face',[[c+(q*.09,.17,-.02),c+(q*.17,.15,-.01)],[c+(q*.15,.33,-.06),c+(q*.17,.32,-.06)]],step=(1,2),thick=.02)
    def crystal(b,p,q,r,paint='cry',tipk=.8,n=6):
        p,q=V(*p),V(*q);m.tube(b,paint,[p,p+(q-p)*tipk,q],[r*.85,r,.004],n=n,smooth=1,cap=False)
    for q in(1,-1):crystal('head',c+(q*.1,-.06,.16),c+(q*.42,-.33,.5),.075);crystal('chest',(q*.2,1.8,-.14),(q*.29,2.72 if q>0 else 2.8,-.2),.125,tipk=.85)
    for p,q,r in(((.02,1.75,-.3),(-.02,2.08,-.62),.13),((.24,1.72,-.24),(.36,1.98,-.5),.1),((.2,1.5,-.26),(.3,1.55,-.66),.09)):crystal('chest',p,q,r,'shard',.45,5)
    # the crown of leaves, down his back; the beard; the cuffs of leaves at his ankles
    s(.05,.7,'leaves');m.ell('chest','leaves',(0,1.78,-.1),(.4,.28,.33));m.ell('chest','leaves',(0,1.5,-.2),(.38,.34,.24));m.ell('head','leaves',c+(0,.13,-.12),(.27,.2,.22))
    for i,(y,r,z) in enumerate(((2.0,.1,-.1),(1.93,.26,-.1),(1.8,.36,-.1))):tier(m,'chest',(0,0,z),r,r+.17,y+.08,y-.12,.3*i,n=9)
    for i,(y,r) in enumerate(((.33,.06),(.25,.17),(.15,.24))):tier(m,'head',c+(0,0,-.1),r,r+.13,y+.05,y-.1,.4*i,n=8)
    for i,(y,r,w) in enumerate(((1.68,.4,.0),(1.54,.41,.4),(1.4,.4,.1),(1.27,.38,.6))):tier(m,'chest',(0,0,-.06),r,r+.09,y+.06,y-.13,w,a0=95,a1=265,n=7)
    m.chain('beard',[c+(0,-.15,.1),c+(0,-.42,.12),c+(0,-.68,.12),c+(0,-.9,.1)],'head')
    for i,(y,r) in enumerate(((-.13,.1),(-.27,.17),(-.42,.18),(-.57,.16),(-.72,.1))):tier(m,f'beard{min(2,(i+0)//2)}',c+(0,0,.07),r,r+.07,y+.03,y-.2,.37*i,n=8,z=.75,deep=.55)
    for i in range(3):sway(m,f'beard{i}',(3.5,0,2.5),1,.6*i)
    for y,r in((.36,.17),(.27,.21)):
        for q in(1,-1):tier(m,'lowerleg.l' if q>0 else 'lowerleg.r',(q*A[0],0,.01),r,r+.12,y+.04,y-.11,y*7,n=8)
    # the knees' bands, a face carved before and behind; fins of bark at the shoulders
    m.sheet('lowerleg.*','band',[ring((A[0]+(K[0]-A[0])*t,y,K[2]*t),(0,1,0),r,r*.95,17) for y,r,t in((.62,.2,1),(.57,.245,.9),(.46,.25,.6),(.4,.215,.4))],step=(12,3),both=True,thick=.02)
    for (p0,p1,t0,t1,z0) in(((.42,1.72),(.44,1.9),(.7,1.98),(.92,2.3),0),((.5,1.66),(.5,1.8),(.8,1.82),(1.02,1.98),.03)):
        m.sheet('upperarm.*','fin',[[(p0[0],p0[1],-.17),(p1[0]-.05,p1[1],-.02),(p0[0],p0[1],.17)],[(t0[0],t0[1]-.05,-.24),(t0[0]-.02,t0[1]+.05,-.03),(t0[0],t0[1]-.05,.2)],[(t1[0]-.06,t1[1]-.14,-.24),(t1[0],t1[1],-.08),(t1[0]-.05,t1[1]-.2,.17)]],step=(6,3),both=True,thick=.045,rim=lambda u:.86+.14*abs(np.cos(u*3*PI)))
    R=np.random.RandomState(8)
    for i in range(9):a=R.rand()*2*PI;r=.55+.25*R.rand();h=.022+.016*R.rand();m.box('chest','cube',(r*np.cos(a),1.35+1.1*R.rand(),-.1+r*.8*np.sin(a)),(h,h,h),(R.rand()*40,R.rand()*60,0),bevel=0)
    B=bark('4e4248','151014','94858a');lf=(('4a28a0','160830','7a4ae0'),)
    def leaf(c_):
        u,v=c_.uv.T;g=fbm(c_.P*19,3);o=mix(rgb('1c0c4a')[None],rgb('4c26b4')[None],sm(.3,.65,g));o=mix(o,rgb('7848e8')[None],sm(.6,.75,fbm(c_.P*31+4,2))*.6);o=mix(o,rgb('4a1080')[None],sm(.5,.65,fbm(c_.P*5+8,2))*.45);k=cells(c_.P*13+g[:,None]*.6,'edge');return mix(o,rgb('0a0420')[None],sm(.1,.02,k)*.8)
    def cry(c_):v=c_.uv[:,1];g=fbm(c_.P*V(16,5,16),3);o=mix(rgb('a030e0')[None],rgb('f8e8ff')[None],clip(sm(.0,.55,v)+.6*(g-.5),0,1));u=abs((c_.uv[:,0]*6)%1-.5)*2;return mix(o,rgb('ffffff')[None],sm(.85,1,u)*.6)
    def band(c_):
        u,v=c_.uv.T;g=fbm(c_.P*V(12,20,12),3);o=mix(rgb('2c3428')[None],rgb('0a0c0a')[None],sm(.3,.6,g));w=abs(((v*3+.35*np.sin(u*4*PI)+g)%1)-.5)*2;o=mix(o,rgb('5c6a50')[None],sm(.75,.95,w)*.6);x=np.minimum(np.minimum(u,1-u),abs(u-.5));e=np.hypot((x-.075)/.038,(v-.38-(x-.075)*2.2)/.1);o=mix(o,rgb('060608')[None],sm(1.7,1.2,e));o=mix(o,rgb('c88af0')[None],sm(1.,.7,e));t=abs(((x*36)%1)-.5)*2;return mix(o,rgb('b0a890')[None],(abs(v-.76)<.07*t+.01)*(x<.12)*.85)
    com=dict(skin=flat('444'*2),face=flat('333'*2),leaves=leaf,leaf=leaf,cry=cry,shard=lambda c_:mix(rgb('c8b0e0')[None],rgb('ffffff')[None],sm(.3,.6,fbm(c_.P*9,3))),eye=flat('f0a0ff','ffffff'),nose=flat('08080a','2c2a30'),tip=horn('1e181c','4e4248','0c0a0c'),band=band,cube=flat('0a0812','2a1c5a'),fin=lambda c_:(lambda u,v,g:mix(mix(rgb('5a4c52')[None]*(.5+.9*g)[:,None],rgb('120e14')[None],sm(.35,.1,abs((u*7+.5*g)%1-.5)*2)),rgb('b8aab0')[None],sm(.85,1,v)*.6))(c_.uv[:,0],c_.uv[:,1],fbm(c_.P*V(9,9,9),3)))
    m.kind(cry='glow',eye='glow',shard='glow');m.coat('warpsplinter',**com);m.coat('crystalbark')
    def f(c_,col):
        P=c_.P;k=c_.m('skin');o=B(P);o=mix(o,rgb('3a2a78')[None],spot(c_,V(.0,1.45,.05),(.7,.22,.42))*sm(.45,.7,fbm(P*3+2,2))*.55);o=mix(col,o,k)
        h=c_.m('face');z=bark('24202a','060508','5a5462',2.)(P);z=mix(z,rgb('050406')[None],np.maximum(spot(c_,c+V(.085,.05,.17),(.075,.035,.05)),line(c_,[c+(.0,-.105,.3),c+(.07,-.115,.24),c+(.1,-.09,.12)],.012))*.9);return mix(o,z,h)
    m.over(f);m.fine(head=1.7);return m
@boss('oakenscowl')
def oakenscowl():
    m=Mould('oakenscowl',like='treant',tris=3000,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'hips':(0,.16,-.04),'chest':(0,-.13,.0),'upperarm.*':(.07,.02,-.06),'lowerarm.*':(-.0,0,0),'wrist.*':(-.03,0,0),'head':(0,-.12,.2),'upperleg.*':(.04,-.03,0),'lowerleg.*':(.05,-.02,.08),'foot.*':(.02,-.08,-.08)});m.hold('upperarm.*',(-26,0,-6))
    U,E,W=(m.at_(b) for b in('upperarm.l','lowerarm.l','wrist.l'));L,K,A=(m.at_(b) for b in('upperleg.l','lowerleg.l','foot.l'));c=m.at_('head')+V(0,-.02,.1)
    s(.035,2.4,'body');m.ell('hips','skin',(0,.64,-.08),(.27,.17,.21));m.ell('spine','skin',(0,.84,-.06),(.29,.22,.24));m.ell('chest','skin',(0,1.08,.0),(.37,.26,.3));m.ell('chest','skin',(.18,1.22,-.05),(.2,.15,.2),both=True);m.cap('chest','skin',(0,1.12,.12),c+(0,0,-.08),.22,.15)
    m.ell('upperarm.*','skin',U+(-.02,.0,0),(.14,.14,.14));m.run('upperarm.*','skin',[U,U+(.17,0,0),E],[.12,.1,.095]);m.run('lowerarm.*','skin',[E,E+(.14,0,0),W],[.1,.135,.1])
    m.run('upperleg.*','skin',[(L[0],.66,-.04),(L[0]+.03,.5,.03),K],[.15,.15,.115]);m.run('lowerleg.*','skin',[K,A],[.115,.125]);m.cap('foot.*','skin',(A[0],.14,A[2]+.02),(A[0]+.02,.0,A[2]+.05),.14,.24);m.cap('toes.*','skin',(A[0]+.02,.06,.1),(A[0]+.05,.02,.24),.1,.08)
    hand(m,'hand.*',W,(1,0,0),(0,-.4,1),1.25,claw='tip',curl=1.1,fat=1.5,long=1.05)
    s(.012,.9,'head');m.ell('head','face',c+(0,.0,-.02),(.1,.13,.11));m.cap('head','face',c+(.015,.05,.085),c+(.085,.075,.05),.02,.024,both=True);m.cap('head','face',c+(0,.04,.09),c+(0,-.035,.115),.018,.028);m.ell('head','face',c+(.06,-.03,.05),(.035,.045,.05),both=True);m.ell('head','face',c+(0,-.09,.05),(.055,.04,.05))
    for q in(1,-1):m.ball('head','eye',c+(q*.042,.025,.085),(.022,.015,.015),look=(q*.3,0,1),n=7)
    # moss: a cowl over head and shoulders, hanging in long locks
    s(.04,.8,'moss');m.ell('chest','moss',(0,1.27,.0),(.33,.17,.3));m.ell('head','moss',c+(0,.1,-.1),(.21,.16,.19));m.ell('chest','moss',(0,1.12,-.2),(.27,.2,.13))
    R=np.random.RandomState(3)
    for b,o_,rx,rz,y,l,n,w,a0,a1 in(('head',c+(0,.03,-.08),.17,.2,.03,.3,8,.075,25,335),('chest',V(0,1.24,.0),.34,.29,0,.36,15,.1,0,360),('chest',V(0,1.32,.02),.27,.26,0,.3,11,.1,0,360),('chest',V(0,1.12,-.13),.29,.2,0,.4,7,.1,100,260)):
        for i in range(n):
            a=np.radians(a0+(a1-a0)*(i+.5*(a1-a0<360))/(n-(a1-a0<360)*0));d=V(np.sin(a),0,np.cos(a));p=o_+(d[0]*rx,y,d[2]*rz);k=l*(.75+.5*R.rand());feather(m,b,p+(0,.06,0)-d*.05,p+d*.05+(0,-k,0),w*(.9+.3*R.rand()),'moss',d,step=(2,4),bend=d*.05)
    for x,y,z,l,w in((0,-.1,.09,.34,.05),(.045,-.09,.08,.28,.045),(-.045,-.09,.08,.28,.045),(.085,-.04,.05,.26,.045),(-.085,-.04,.05,.26,.045)):feather(m,'head',c+(x,y,z),c+(x*1.3,y-l,z+.01),w,'moss',(x*3,.1,1),step=(2,4))
    # red roots wound about him
    def wind(b,p,q,r0,r1,turns,ph,t,both=True,sq=1.):
        p,q=V(*p),V(*q);d,n,u=frame(q-p,(0,.1,1));N=int(5*abs(turns))+2;m.tube(b,'root',[p+(q-p)*i/(N-1)+(n*np.cos(ph+turns*2*PI*i/(N-1))*sq+u*np.sin(ph+turns*2*PI*i/(N-1)))*(r0+(r1-r0)*i/(N-1)) for i in range(N)],[t*.5]+[t]*(N-2)+[t*.4],n=5,smooth=2,both=both,cap=False)
    for b,p,q,r0,r1,tn,ph,t in(('upperarm.*',U+(-.05,0,0),E,.15,.115,1.2,0,.034),('upperarm.*',U,E,.13,.11,-1.1,2,.026),('lowerarm.*',E,W,.115,.115,1.1,1,.03),('lowerarm.*',E+(.05,0,0),W+(.03,0,0),.14,.1,-1.,4,.022),('upperleg.*',(L[0]+.0,.68,-.03),K,.17,.135,1.2,1,.036),('upperleg.*',(L[0]+.0,.6,-.0),K,.17,.13,-1.,3,.026),('lowerleg.*',K,(A[0],.1,A[2]+.03),.135,.18,1.1,2,.032)):wind(b,p,q,r0,r1,tn,ph,t)
    for b,P_,t in(('spine',[(.3,1.2,-.2),(.22,.98,-.3),(.05,.8,-.31),(-.15,.66,-.27),(-.27,.6,-.05)],.038),('spine',[(-.3,1.2,-.2),(-.2,1.0,-.3),(.0,.86,-.32),(.18,.68,-.27),(.29,.62,-.02)],.034),('spine',[(.36,1.0,.08),(.28,.86,.17),(.08,.72,.2),(-.12,.64,.18),(-.26,.6,.02)],.036),('spine',[(-.36,1.0,.08),(-.26,.84,.18),(-.02,.7,.21),(.14,.6,.15)],.03),('chest',[(.44,1.2,.05),(.34,1.05,.26),(.12,.92,.3)],.034),('chest',[(-.44,1.2,.05),(-.34,1.05,.26),(-.12,.92,.3)],.034),('chest',[(.42,1.26,-.1),(.28,1.3,-.26),(0,1.2,-.35),(-.28,1.3,-.26),(-.42,1.26,-.1)],.034)):m.tube(b,'root',P_,[t*.6]+[t]*(len(P_)-2)+[t*.6],n=5,smooth=2,cap=False)
    # yellow flowers, each on its green leaves
    def flower(b,p,d,k=1.,both=False):
        p=V(*p);d=nrm(V(*d));x=nrm(np.cross(d,(.3,.2,1)));y=np.cross(d,x)
        for i in range(4):a=i*PI/2+.4;w=x*np.cos(a)+y*np.sin(a);feather(m,b,p-d*.01,p+w*.1*k+d*.012*k,.028*k,'green',d,step=(1,3),both=both)
        for i in range(4):a=i*PI/2;w=x*np.cos(a)+y*np.sin(a);feather(m,b,p,p+w*.032*k+d*.055*k,.022*k,'petal',w,step=(1,2),both=both)
    for p,d in(((.1,1.45,.14),(.2,1,.4)),((-.13,1.44,.05),(-.3,1,.2)),((.0,1.46,-.1),(0,1,-.3)),((.3,1.36,.04),(.8,.8,.1)),((-.3,1.35,.1),(-.8,.8,.4)),((.24,1.28,.25),(.5,.4,1)),((-.2,1.33,.24),(-.4,.7,.9)),((.17,1.41,-.17),(.4,1,-.6))):flower('chest',p,d)
    flower('head',c+(.03,.25,.0),(0,1,.5));flower('lowerarm.*',W+(-.05,.115,-.0),(0,1,.1),.9);flower('foot.*',(A[0]+.09,.13,A[2]+.13),(.6,.7,.7),.9)
    st=lambda c_:pelt(c_.P,(0,-1,0),'145c50','052620','2c8f7a',f=46,g=6)
    m.coat('oakenscowl',skin=flat('444'*2),face=flat('444'*2),moss=st,eye=flat('ffb040','c05010'),tip=horn('7a2420','4a1a10','a84038'),root=lambda c_:(lambda g,s_:mix(mix(rgb('8a2c2e')[None]*(.55+.9*g)[:,None],rgb('d88078')[None],sm(.55,.75,s_)*.7),rgb('30090c')[None],sm(.4,.25,s_)*.7))(fbm(c_.P*V(9,9,9),2),fbm(np.stack([c_.uv[:,0]*7,c_.uv[:,1]*5,c_.uv[:,0]*0],-1),2)),green=flat('1e7a3c','0a3a20'),petal=flat('d8b020','8a5a08'))
    B=bark('6c4218','2c1606','a87038',1.6)
    def f(c_,col):
        P=c_.P;k=c_.m('skin');X=abs(P[:,0]);o=B(P);o=mix(o,rgb('6a1c14')[None]*(.6+.8*fbm(P*8,3))[:,None],np.maximum(sm(W[0]+.02,W[0]+.25,X)*(P[:,1]>.9),spot(c_,V(0,.75,-.1),(.35,.22,.35))*.5)*.7);o=mix(o,rgb('c89048')[None],sm(.62,.7,fbm(P*17+3,2))*.35);o=mix(col,o,k)
        z=bark('3a2c1c','0c0a06','6a5a3a',3.)(P);z=mix(z,rgb('050302')[None],spot(c_,c+V(.042,.025,.08),(.04,.026,.04))*.85+line(c_,[c+(0,-.075,.1),c+(.05,-.08,.085)],.007));return mix(o,z,c_.m('face'))
    m.over(f);m.fine(head=1.9);return m
