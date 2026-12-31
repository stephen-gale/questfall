from boss_c0 import *
from boss_c7 import turn,fem,limbs,hand,locks
# The Reliquary of Souls, Harbinger Skyriss, the Shade of Akama
def knot(line='8a9498',dark='0a0c0e',n=5.,wv=.1):
    """a silver border: knots in a black band"""
    a,d=rgb(line),rgb(dark)
    def f(c):
        u,v=c.uv.T;x=(u*n)%1-.5;y=(v-.5)*1.3;q=np.hypot(x,y);w=np.maximum(sm(.07,.03,abs(q-.27)),sm(.07,.03,abs(y-.3*np.sin(u*n*2*PI)))*.8);w=np.maximum(w,sm(wv*1.1,wv*.8,np.minimum(v,1-v)));return mix(d[None],a[None]*(.6+.7*fbm(c.P/c.S*40,2))[:,None],w)
    return f
@boss('reliquary')
def reliquary():
    m=Mould('reliquary',tris=300,res=80);b='hips';C=V(0,1.95,0);R=.98
    D=lambda a,t:V(np.cos(a)*np.sin(t),np.sin(a)*np.sin(t),np.cos(t))
    # ribs of bronze from the plate before him round to his spine
    for i,(a,t0,t1,r_,w_) in enumerate(((66,24,118,.9,.085),(43,22,140,.97,.1),(20,22,150,1.02,.105),(0,22,152,1.04,.105),(-19,24,150,1.0,.1),(-42,28,140,.96,.085),(-66,32,120,.92,.075))):
        a=np.radians(a);T=np.radians(np.linspace(t0,t1,8));P=[C+D(a,t)*V(1.0,1.02,.95)*(r_*R*(.86+.18*np.sin((k)/7*PI))) for k,t in enumerate(T)];m.tube(b,'rib',P,[w_*q for q in(.55,.95,1.05,1.12,1.12,1.05,.9,.5)],n=5,flat=.62,smooth=1,both=True)
        for k in(2,5):d=nrm(P[k]-C);side=nrm(np.cross(d,P[k+1]-P[k]));m.tube(b,'edge',[P[k]-side*w_*1.05+d*.01,P[k]+d*w_*.95,P[k]+side*w_*1.05+d*.01],[.012,.022,.012],n=3,smooth=1,both=True)
    # his spine: overlapping plates from a hooked crest above down to a tail
    for i,(t,L_,w_) in enumerate(((112,.5,.26),(97,.5,.3),(80,.5,.32),(62,.5,.34),(43,.5,.32),(22,.55,.28),(0,.6,.22),(-22,.5,.15))):
        q=lambda dt,r_:C+V(0,np.sin(np.radians(t+dt)),-np.cos(np.radians(t+dt)))*R*r_
        m.sheet(b,'spine',[[q(14,1.0)+V(-w_*.45,0,0),q(14,1.12),q(14,1.0)+V(w_*.45,0,0)],[q(0,1.05)+V(-w_,0,0),q(0,1.26),q(0,1.05)+V(w_,0,0)],[q(-24,1.12)+V(-w_*.5,0,0),q(-26,1.32),q(-24,1.12)+V(w_*.5,0,0)]],thick=.06,step=(6,4),rim=lambda u:.72+.28*(1-abs(u-.5)*2))
    m.sheet(b,'spine',[[(-.16,2.96,.02),(0,3.1,.0),(.16,2.96,.02)],[(-.24,2.98,.42),(0,3.14,.42),(.24,2.98,.42)],[(-.16,2.72,.78),(0,2.86,.86),(.16,2.72,.78)],[(-.02,2.3,.92),(0,2.32,.97),(.02,2.3,.92)]],thick=.07,step=(6,8));spike(m,b,'spine',(0,3.1,.3),(0,3.42,.12),.08,n=4)
    m.sheet(b,'spine',[[(-.14,.98,-.3),(0,.9,-.4),(.14,.98,-.3)],[(-.17,.86,.02),(0,.74,.0),(.17,.86,.02)],[(-.02,.78,.42),(0,.74,.46),(.02,.78,.42)]],thick=.06,step=(6,6))
    # the plate before him: dark carved blocks, studded
    for i in range(3):yy=2.17-i*.2;m.box(b,'dark',(0,yy,.9),(.25,.09,.09),rot=((1-i)*-10,0,0),bevel=.25);[m.plate(b,'teal',[(-.07,0),(0,.07),(.07,0),(0,-.07)],(x_,yy,.99),((1-i)*-10,0,0),thick=.05,bevel=.8) for x_ in(-.14,0,.14)]
    for y_,k in((2.38,1),(1.62,-1)):spike(m,b,'dark',(0,y_-.08*k,.9),(0,y_+.12*k,.96),.12,n=4)
    # the souls in him, and their light
    m.ball(b,'souls',C,(.66,.68,.64),n=16);m.ball(b,'aura',C,(.93,.95,.9),n=12);m.ball(b,'aura2',C+V(0,-.05,0),(1.25,1.3,1.2),n=12)
    for i in range(5):a=i*1.3+.3;P=C+V(np.sin(a)*.35,-.6,np.cos(a)*.35);m.sheet(b,'wisp',[[P+V(-.16,0,0),P,P+V(.16,0,0)],[P+V(-.12,-.45,.05),P+V(.02,-.45,.05),P+V(.14,-.45,.05)],[P+V(-.02,-1.0,0),P+V(0,-1.0,0),P+V(.02,-1.0,0)]],thick=.001,step=(3,4))
    # two chains up and out, each to a great square link
    for q in(1,-1):
        P=curve(np.array([(.62*q,2.62,-.15),(1.05*q,2.62,-.25),(1.55*q,2.85,-.35),(2.05*q,3.2,-.45)],float),None,11)
        for i in range(10):d=P[min(i+1,10)]-P[i];e=nrm(d);s_=nrm(np.cross(e,(0,0,1) if i%2 else(0,1,0)));c=P[i]+d*.5;L_=np.linalg.norm(d)*.72;m.tube('ring','chain',[c-e*L_,c+s_*.1,c+e*L_,c-s_*.1,c-e*L_],[.05]*5,n=4,smooth=1,cap=False)
        spike(m,'ring','chain',P[6],P[6]+V(0,.26,0),.05,n=4);c=P[-1]+V(.12*q,.15,-.03);m.tube('ring','chain',[c+V(-.17*q,-.2,0),c+V(-.12*q,.2,0),c+V(.21*q,.21,0),c+V(.13*q,-.15,0),c+V(-.17*q,-.2,0)],[.085]*5,n=4,smooth=1,cap=False)
    m.kind(souls='glow',aura='halo',aura2='halo',wisp='light')
    M=metal('5a4034','1c1210',k=.7)
    def lit(c):
        o=M(c);d=nrm(c.P-C);i=sm(.15,-.45,np.sum(c.N*d,1));o=mix(o,rgb('8a5c38')[None],sm(.35,.75,fbm(c.P*V(6,20,6)))*.35);e=sm(.45,.1,abs(np.sum(c.N*d,1)-.2))*.0;o=mix(o,rgb('4a9ccc')[None]*(.8+.5*fbm(c.P*5))[:,None],i);return mix(o,rgb('9a6a40')[None],e)
    def souls(c):
        q=c.P-C;n=fbm(q*3.2,3);w=abs(np.sin(6*n+q[:,1]*4));o=mix(rgb('0a3a6a')[None],rgb('48c0f0')[None],sm(.2,.9,w)*.9);return mix(o,rgb('061424')[None],sm(.56,.64,fbm(q*2.1+7,2))*.8)
    m.coat('reliquary',rib=lit,spine=lit,edge=metal('9a6c3c','3a2010'),dark=metal('2c3238','080a0c',k=.9),teal=metal('1c5058','081a1e',k=.8),chain=metal('262c2e','07090a',k=.8),souls=souls,aura='124c78',aura2='0a2a50',wisp=fade('0e3858',side=.8,tip=.7))
    m.fine(head=1.2);return m
@boss('skyriss')
def skyriss():
    m=Mould('skyriss',tris=700,res=110);m.strict=1;m.hold('upperarm.*',(0,0,-10));r=rig(m);hy,S,E,W,H=r.hy,r.S,r.E,r.W,r.H;y=S[1]
    m.skin(.02,3.,'body');m.ell('chest','robe0',(0,1.95,.0),(.27,.3,.2));m.ell('spine','robe0',(0,1.6,.0),(.26,.35,.2))
    # a long blue robe, open before on green, silver-knotted borders
    A=np.linspace(-PI,PI,17);m.sheet('hips','robe',[[(np.sin(t)*a,yy,np.cos(t)*b) for t in A] for yy,a,b in((2.05,.2,.16),(1.75,.29,.24),(1.4,.3,.26),(.9,.36,.32),(.2,.46,.42))],step=(20,6),thick=.02,rim=lambda t:.95+.05*np.sin(t*PI*18))
    m.sheet('hips','green',[[(x_,yy,z) for x_ in(-w_,-w_*.4,w_*.4,w_)] for yy,z,w_ in((1.5,.285,.12),(.9,.355,.13),(.22,.455,.15))],step=(4,4),thick=.02,rim=lambda t:.95+.05*np.sin(t*PI*9))
    for q in(1,-1):m.sheet('hips','knotv',[[(q*(w_+.0),yy,z+.012) for w_ in(a-.045,a+.045)] for yy,z,a in((1.72,.25,.15),(1.3,.3,.16),(.9,.345,.17),(.24,.43,.2))],step=(2,5),thick=.02)
    ring(m,'spine','silver',(0,1.45,0),.3,.262,.02,seg=16)
    # his ribbed breast of silver and green
    m.sheet('chest','breast',[[(x_*w_,yy-.03*abs(x_),z-.05*x_*x_) for x_ in(-1,-.5,0,.5,1)] for yy,z,w_ in((2.08,.2,.17),(1.9,.29,.2),(1.6,.335,.17),(1.25,.36,.09))],thick=.05,step=(8,8));m.ball('chest','gem',(0,1.93,.32),(.04,.04,.025),n=8)
    # shells: a cape of them from the neck, each with a cream eye; four down each sleeve, three down his back
    for q in(1,-1):
        P=lambda a,b,c:(q*a,b,c)
        m.sheet('chest','shell',[[P(.03,2.24,.27),P(.05,2.4,.08),P(.04,2.38,-.16),P(.01,2.2,-.28)],[P(.22,2.1,.33),P(.3,2.36,.1),P(.29,2.33,-.2),P(.18,2.1,-.35)],[P(.36,2.0,.27),P(.5,2.18,.1),P(.48,2.15,-.18),P(.32,1.98,-.31)],[P(.42,1.92,.22),P(.62,2.02,.08),P(.6,1.99,-.15),P(.38,1.9,-.26)]],thick=.045,step=(8,6),rim=lambda t:.82+.18*abs(np.cos(t*PI*1.0+.0)*0+np.sin(t*PI)))
        for x_,yy,z in((.2,2.13,.335),(.2,2.12,-.345)):m.ball('chest','spot',P(x_,yy,z),(.075,.062,.035),look=P(.1,.3,z*3),n=6)
    L=1.02-S[0]
    for i in range(4):
        a=S[0]-.02+i*.17;m.sheet('upperarm.*' if i<2 else 'lowerarm.*','shell',[[(a,y+.0,.2),(a+.02,y+.16,.12),(a+.02,y+.18,-.03),(a,y+.1,-.2)],[(a+.17,y+.05,.27),(a+.2,y+.25,.13),(a+.2,y+.27,-.04),(a+.17,y+.12,-.25)],[(a+.3,y+.02,.2),(a+.36,y+.3-.03*i,.1),(a+.36,y+.3-.03*i,-.05),(a+.3,y+.1,-.2)]],thick=.04,step=(8,4),rim=lambda t:.72+.28*np.sin(t*PI))
        for z,yy in((.262,.06),(-.25,.13)):m.ball('upperarm.*' if i<2 else 'lowerarm.*','spot',(a+.15,y+yy,z),(.06,.06,.035),look=(0,.3,z*4),n=6)
    for i,(y0,w_) in enumerate(((2.12,.2),(1.86,.24),(1.6,.24))):
        m.sheet('chest' if i<2 else 'spine','shell',[[(-w_*.7,y0,-.2),(0,y0+.04,-.26),(w_*.7,y0,-.2)],[(-w_,y0-.22,-.3),(0,y0-.2,-.38),(w_,y0-.22,-.3)],[(-w_*.5,y0-.42,-.36),(0,y0-.55-(.1 if i==2 else 0),-.42),(w_*.5,y0-.42,-.36)]],thick=.045,step=(8,5),rim=lambda t:.7+.3*(1-abs(t-.5)*2));[m.ball('chest' if i<2 else 'spine','spot',(q*w_*.62,y0-.2,-.35),(.065,.08,.035),look=(q*.3,0,-1),n=6) for q in(1,-1)]
    # sleeves with knotted hems
    m.sheet('upperarm.*','robe1',[[(S[0]+x_,y+np.cos(t)*q-.02,.0+np.sin(t)*q) for t in np.linspace(0,2*PI,9)] for x_,q in((-.05,.14),(.25,.17),(.3,.17))],step=(12,2),thick=.02);m.sheet('lowerarm.*','robe1',[[(x_,y+np.cos(t)*q-.02,.0+np.sin(t)*q) for t in np.linspace(0,2*PI,9)] for x_,q in((E[0]-.02,.165),(.8,.2),(.94,.215))],step=(12,2),thick=.02);m.sheet('lowerarm.*','knot',[[(x_,y+np.cos(t)*q-.02,.0+np.sin(t)*q) for t in np.linspace(0,2*PI,9)] for x_,q in((.9,.218),(1.03,.226))],step=(12,1),thick=.025)
    # a small face sunk under a pointed green helm
    C=H+(0,.05,.12);m.skin(.01,1.,'head');m.ell('head','face',C,(.1,.12,.1));m.cap('head','face',C+(0,-.02,.08),C+(0,.03,.1),.02,.018)
    m.sheet('head','helm',[[C+V(-.13,-.02,.03),C+V(-.07,.045,.125),C+V(0,.02,.15),C+V(.07,.045,.125),C+V(.13,-.02,.03)],[C+V(-.12,.11,.03),C+V(-.06,.13,.1),C+V(0,.14,.13),C+V(.06,.13,.1),C+V(.12,.11,.03)],[C+V(-.05,.2,-.07),C+V(-.02,.23,-.05),C+V(0,.25,-.04),C+V(.02,.23,-.05),C+V(.05,.2,-.07)]],thick=.03,step=(8,4));m.ball('head','eye',C+V(.04,.0,.093),(.022,.01,.012),both=True,n=6)
    # great folded feelers, brown and thin
    m.tube('chest','stalk',[(.07,2.3,-.08),(.12,2.62,-.1),(.19,3.0,-.1),(.5,2.55,-.14),(.62,2.32,-.15),(.86,1.55,-.12),(1.12,.75,-.05)],[.045,.036,.04,.036,.036,.022,.003],n=4,smooth=1,both=True)
    # fingers of bone hung on his breast, a pincer under them
    for x_,yy,z in((.2,1.95,.28),(.14,1.8,.36)):
        m.tube('chest','bone',[(x_,yy,z),(x_+.025,yy-.18,z+.04),(x_+.0,yy-.24,z+.05),(x_+.05,yy-.44,z+.05),(x_+.02,yy-.52,z+.05),(x_-.03,yy-.74,z+.03)],[.022,.03,.018,.028,.02,.003],n=5,smooth=1,both=True)
    m.tube('spine','bone',[(0,1.3,.36),(0,1.17,.4)],[.03,.045],n=5,smooth=1);m.tube('spine','bone',[(.02,1.18,.4),(.1,1.05,.42),(.1,.88,.43),(.025,.72,.42)],[.035,.04,.03,.003],n=5,smooth=1,both=True)
    # eight legs like crabs' claws
    for a in(24,68,112,156):
        t=np.radians(a);d=V(np.sin(t),0,np.cos(t));B='lowerleg.*';U=V(0,1,0);s_=np.cross(U,d);m.tube(B,'stalk',[d*.2+U*.5,d*.42+U*.72,d*.62+U*.7],[.075,.08,.085],n=6,smooth=1,both=True)
        P=[d*.58+U*1.0,d*.64+U*.86,d*.66+U*.66,d*.8+U*.42,d*.82+U*.2,d*.74+U*.09];m.tube(B,'claw',P,[.004,.075,.1,.135,.08,.045],n=7,smooth=1,both=True);m.tube(B,'tip',[P[4]*.35+P[5]*.65,d*.69+U*.01],[.056,.006],n=6,smooth=1,both=True);m.tube(B,'knot',[d*.655+U*.71,d*.68+U*.59],[.108,.122],n=7,smooth=1,both=True)
    m.kind(eye='glow')
    def shell_(c):
        u,v=c.uv.T;q=fbm(c.P*V(7,7,7)+2,3);o=mix(rgb('0c5a40')[None],rgb('38a47c')[None],sm(.3,.7,q));o=mix(o,rgb('0a3012')[None],sm(.4,.0,v)*.7);k=sm(.53,.58,fbm(np.stack([u*11,v*3.2,u*0+c.P[:,1]*2],-1),2));o=mix(o,rgb('020806')[None],k*sm(.25,.45,v)*.95);e=np.minimum(np.minimum(u,1-u)*1.6,1-v);return mix(o,rgb('040c0a')[None],sm(.07,.03,e))
    def cloth_(c):q=fbm(c.P*V(14,2.2,14),3);o=mix(rgb('0c1238')[None],rgb('28348a')[None],sm(.25,.75,q));o=mix(o,rgb('123c5c')[None],sm(.4,.8,fbm(c.P*3+5,2))*.6);return mix(o,rgb('1c0408')[None],sm(.5,.15,c.P[:,1])*sm(.45,.6,fbm(c.P*V(12,2,12)+8,2)))
    def breast(c):
        u,v=c.uv.T;x=abs(u-.5)*2;w=((v*4.6+x*.55)%1);o=rgb('16402c')[None]*(.5+1.1*fbm(c.P*20))[:,None];l=np.maximum(sm(.16,.1,abs(w-.5)),sm(.12,.08,x)*(v<.9));o=mix(o,rgb('06120c')[None],sm(.3,.16,abs(w-.45))*.7);return mix(o,rgb('8a9a9a')[None]*(.6+.6*sm(.62,.4,w))[:,None],np.maximum(l,sm(.84,.9,x)))
    bn=lambda c:mix(rgb('1c0c08')[None],rgb('5a3020')[None],sm(.35,.7,fbm(c.P*V(30,6,30),2)))
    m.coat('skyriss',robe0=flat('141c4c'),robe=cloth_,robe1=cloth_,green=cloth('123420','05120a',fold=.8),knot=knot(n=9),knotv=lambda c:knot(n=9)(NS(**{**c.__dict__,'uv':c.uv[:,::-1]})),silver=metal('7c888a','1c2224'),breast=breast,gem='1c8a70',shell=shell_,spot=lambda c:mix(rgb('d8b88c')[None],rgb('1a0c06')[None],sm(.6,.85,np.hypot(c.L[:,0],c.L[:,1]))),face=skinned('c8b89c','4a3a28',k=.4),helm=plated('17402c','8a9696','04100a',wu=.06,wv=.14),eye='d8b020',stalk=bn,bone=bone('b8a478','4c3418'),claw=lambda c:mix(mix(rgb('083020')[None],rgb('1c7a34')[None],sm(.3,.75,fbm(c.P*9,3))),rgb('0c4a48')[None],sm(.7,1.,c.P[:,1])*.8),tip=bone('a88a78','4a2c20'))
    m.over(lambda c,col:mix(col,rgb('200c06')[None],c.m('face')*np.maximum(ln(abs(c.P[:,0]),c.P[:,1]-C[1],[(.015,-.005),(.07,.01)],.012),ln(abs(c.P[:,0]),c.P[:,1]-C[1],[(0,-.05),(.04,-.055)],.007))*(c.P[:,2]>C[2])))
    m.fine(head=2.2);return m
@boss('shadeakama')
def shadeakama():
    m=Mould('shadeakama',like='akama',tris=2000,res=130);m.strict=1;m.hold('upperarm.*',(0,0,-10));m.hold('spine',(8,0,0));m.hold('head',(-6,0,0));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;y=S[1];L=W[0]-E[0]
    m.skin(.03,3.,'body');torso(m,waist=.8,w=1.15,deep=1.12,seat='dark',belly=.1);m.ell('chest','skin',(0,y-.02,-.08),(.34,.22,.24));arm(m,k=1.22);x=r.T[0];K=r.K[1];m.run('upperleg.*','dark',[(x,.72,.02),(x+.02,.5,.08),(x+.02,K,.1)],[.17,.17,.14]);m.run('lowerleg.*','leg',[(x+.02,K,.1),(x+.03,.24,-.04),(x+.03,.14,-.02)],[.14,.145,.14])
    for d in(-.09,.0,.09):m.run('foot.*','leg',[(x+.03+d*.5,.11,-.02),(x+.03+d,.07,.12),(x+.03+d*1.25,.05,.2)],[.1,.075,.055]);m.tube('foot.*','nail',[(x+.03+d*1.25,.07,.2),(x+.03+d*1.4,.06,.27),(x+.03+d*1.45,.01,.31)],[.045,.035,.004],n=5,smooth=1)
    fingers(m,'hand','nail',k=1.5,n=2,long=1.25,cl=.85)
    # his boots' bronze guards, bracers with teeth
    shell(m,'lowerleg.*','bronze',(x+.03,.12,.03),(x+.02,K+.1,.09),.19,.18,span=(-95,95),step=(10,3),thick=.035,rim=lambda t:.75+.25*(1-abs(t-.5)*2));shell(m,'lowerarm.*','bronze',W+(.02,0,0),E+(.02,0,0),.19,.215,mid=.195,up=(0,1,0),step=(14,3),thick=.04,rim=lambda t:.82+.18*abs(np.cos(t*PI*2))**.5)
    for a,z in((.25,.1),(.5,-.06),(.8,.1)):spike(m,'lowerarm.*','bronze',E+(L*a,.18,z),E+(L*a-.02,.34,z*1.6),.05)
    # his head: a black hood with a gold band, a long face of teeth and feelers
    s=.42;C=H+(0,.13,.13);p=face(m,C,s,ear=None,jaw=1.15,brow=1.3,nose=.8,gaunt=1.2,eye_r=1.35);m.ell('head','skin',p(0,-.28,.26),V(.2,.2,.18)*s);m.ell('head','maw',p(0,-.26,.43),V(.13,.085,.07)*s,cut=True)
    for x_ in(-.1,-.05,.0,.05,.1):
        for q in(1,-1):m.tube('head','tooth',[p(x_,-.26+q*.09,.42-abs(x_)*.4),p(x_,-.26-q*.02,.45-abs(x_)*.4)],[.024*s,.003],n=4,smooth=1)
    A=np.radians(np.linspace(38,322,9));m.sheet('head','hood',[[p(np.sin(t)*.36,.08,np.cos(t)*.4-.02) for t in A],[p(np.sin(t)*.44,-.35,np.cos(t)*.42-.06) for t in A],[p(np.sin(t)*.66,-.8,np.cos(t)*.6-.12) for t in A]],thick=.03,step=(14,4))
    m.sheet('head','hood',[[p(np.sin(t)*.38*k_,y_,np.cos(t)*.45*k_-.02) for t in np.linspace(-PI,PI,13)] for y_,k_ in((.08,1.),(.3,.98),(.5,.7),(.56,.05))],thick=.03,step=(16,5));shell(m,'head','band',p(0,.1,-.02),p(0,.25,-.02),.4*s,.395*s,span=(-75,75),flat=.88,step=(10,1),thick=.02);m.plate('head','gold',[(0,-.05),(.035,0),(.05,.05),(.018,.03),(0,.06),(-.018,.03),(-.05,.05),(-.035,0)],p(0,.18,.46),thick=.02)
    m.tube('head','skin',[p(.34,.1,.0),p(.52,.24,-.02),p(.66,.42,-.06)],[.09*s,.07*s,.004],n=4,smooth=1,both=True)
    for a_ in(-.09,0,.09):m.tube('head','feel',[p(a_,-.42,.34),p(a_*1.2,-.6,.44),p(a_*1.1,-.85+abs(a_),.42)],[.045*s,.04*s,.004],n=5,smooth=1)
    m.tube('head','feel',[p(.24,-.28,.26),p(.42,-.6,.42),p(.5,-1.0,.5),p(.36,-1.45,.6)],[.065*s,.055*s,.05*s,.003],n=5,smooth=2,both=True)
    # a ragged black collar and bands on his arms
    m.sheet('chest','hood',[[(np.sin(t)*.2,y+.17,np.cos(t)*.2) for t in np.linspace(-PI,PI,13)],[(np.sin(t)*.3,y+.04,.04+np.cos(t)*.32) for t in np.linspace(-PI,PI,13)],[(np.sin(t)*.36,y-.14,.05+np.cos(t)*.4) for t in np.linspace(-PI,PI,13)]],thick=.03,step=(20,4),rim=lambda t:.8+.2*abs(np.sin(t*PI*5)));shell(m,'upperarm.*','hood',S+(.3*(E[0]-S[0]),0,0),E+(-.05,0,0),.155,.14,step=(12,2),thick=.025)
    # the stone disc of his belt, skulls over it, carved belt, a black kilt with a leather hem and a long plated apron
    m.lathe('spine','disc',[(.28,-.02),(.285,.02),(.25,.04),(.17,.045),(.1,.052),(.0,.05)],(0,.82,.45),(84,0,0),n=20)
    for a in range(10):t=a*PI/5;m.box('spine','bronze',(np.sin(t)*.265,.82+np.cos(t)*.265,.47),(.035,.028,.03),(-6,0,-np.degrees(t)),bevel=.2)
    skull(m,'spine',(0,1.03,.51),(0,.1,1),1.35,n=8);[skull(m,'spine',(q*.14,1.07,.44),(q*.25,.1,1),.7,mat='bone2') for q in(1,-1)]
    shell(m,'spine','carved',(0,.68,.03),(0,.86,.05),.37,.37,step=(18,2),thick=.04)
    m.sheet('hips','kilt',[[(np.sin(t)*a,yy-dd*max(0,np.cos(t))**6,.02+np.cos(t)*b) for t in np.linspace(-PI,PI,17)] for yy,a,b,dd in((.74,.34,.34,0),(.55,.41,.41,.0),(.3,.47,.45,.06))],thick=.03,step=(22,5));m.plate('hips','apron',[(-.1,.0),(.1,.0),(.13,-.2),(.06,-.38),(0,-.5),(-.06,-.38),(-.13,-.2)],(0,.62,.5),(-8,0,0),thick=.04,bow=.05)
    for q in(1,-1):m.plate('hips','tass',[(-.06,.0),(.05,.03),(.08,-.1),(.03,-.2),(-.05,-.14)],(q*.3,.66,.33),(0,q*42,q*14),thick=.03)
    # one great pauldron of bronze on his left: a tall board by the neck, a dish, a skull and two horns
    P=lambda a,b,c:(a,y+b,c)
    m.sheet('chest','bronze',[[P(.2,.26,.34),P(.24,.36,.1),P(.22,.26,-.18)],[P(.34,.1,.42),P(.38,.2,.1),P(.36,.1,-.26)],[P(.6,.0,.38),P(.72,.08,.1),P(.62,.0,-.22)]],thick=.06,step=(6,5));m.sheet('chest','bronze2',[[P(.2,.12,.4),P(.21,.4,.24),P(.21,.46,.08),P(.2,.3,-.16)],[P(.28,.08,.42),P(.3,.36,.25),P(.3,.42,.08),P(.28,.26,-.18)]],thick=.05,step=(6,2))
    skull(m,'chest',P(.47,.24,.1),(.8,.5,.2),1.5,mat='bronze2');spike(m,'chest','bronze2',P(.46,.13,.28),P(.72,.42,.42),.09,n=6,bend=(.05,-.04,0));spike(m,'chest','bronze2',P(.48,.13,-.08),P(.76,.4,-.24),.09,n=6,bend=(.05,-.04,0))
    # on his back a basket of skulls, a staff with one hung, three long feelers
    m.lathe('chest','wicker',[(.02,-.2),(.14,-.18),(.18,-.02),(.19,.12),(.12,.16),(0,.15)],(0,y+.1,-.36),(-10,0,0),n=10,squash=(1,.75))
    for a,b,c in((-.07,.13,-.5),(.07,.12,-.5),(.0,.03,-.52),(.08,-.02,-.5),(-.09,.0,-.49),(0,.26,-.36)):skull(m,'chest',(a,y+b,c),(a*3,.1,-1),.62,n=6)
    for a,b,c,a2,b2,c2 in((-.2,.0,-.4,.2,.2,-.48),(.2,.02,-.4,-.2,.24,-.46),(-.17,.2,-.3,-.24,.42,-.38),(.16,.2,-.3,.2,.42,-.4),(0,.2,-.42,.02,.45,-.46)):m.tube('chest','wood',[(a,y+b,c),((a+a2)/2,y+(b+b2)/2,(c+c2)/2-.05),(a2,y+b2,c2)],[.018,.022,.008],n=4,smooth=1)
    m.tube('chest','wood',[(-.27,y-.12,-.34),(-.29,y+.2,-.34),(-.31,y+.5,-.34)],[.025,.025,.02],n=5,smooth=1);m.plate('chest','wood',[(-.035,0),(.035,0),(.03,.13),(0,.2),(-.03,.13)],(-.31,y+.46,-.34),thick=.03);skull(m,'chest',(-.39,y+.2,-.33),(-.8,0,-.4),.8);m.tube('chest','hood',[(-.31,y+.46,-.34),(-.39,y+.26,-.33)],[.01,.01],n=3,smooth=1);skull(m,'chest',(.27,y+.02,-.36),(.5,0,-1),.7)
    for q in(-1,0,1):m.tube('chest','feel',[(q*.12,y-.1,-.34),(q*.2,y-.32,-.44),(q*.24,y-.62,-.46),(q*.3,y-1.02,-.62)],[.045,.045,.038,.004],n=6,smooth=2)
    m.kind(glow='glow')
    br=plated('5c3218','8a5226','1c0c04',wu=.06,wv=.12,scroll='7a4420',cells=(3,2),k=.6)
    def disc(c):
        q=c.P-V(0,.82,.45);R_=np.hypot(q[:,0],q[:,1]);X,Y=abs(q[:,0]),abs(q[:,1]);o=mix(rgb('5a3c20')[None],rgb('2a1a0c')[None],sm(.3,.7,fbm(c.P*22,3)));o=mix(o,rgb('4a7a78')[None],np.maximum(sm(.012,.006,abs(R_-.17)),sm(.01,.005,abs(R_-.195))));cr=np.maximum((X<.04)*(Y<.13),(Y<.04)*(X<.13))*1.;o=mix(o,rgb('8a5c30')[None]*(.7+.5*fbm(c.P*30))[:,None],cr);o=mix(o,rgb('140c06')[None],np.maximum(sm(.012,.006,abs(R_-.045)),sm(.01,.005,abs(R_-.235))));return mix(o,rgb('b08040')[None],sm(.03,.02,R_))
    def kilt(c):v=c.uv[:,1];o=rgb('121214')[None]*(.6+1.1*fbm(c.P*V(14,3,14)))[:,None];h=rgb('3a221a')[None]*(.6+.8*fbm(c.P*9))[:,None];h=mix(h,rgb('140a08')[None],sm(.03,.01,abs(((c.uv[:,0]*17)%1)-.5)));o=mix(o,h,sm(.63,.65,v));return mix(o,rgb('1c0a10')[None],sm(.02,.01,abs(v-.64)))
    def apron(c):v=c.uv[:,1];x_=abs(c.uv[:,0]-.5);k=(v*4+x_*2.)%1;o=mix(rgb('4c2e24')[None],rgb('5e3c30')[None],sm(.0,.8,k)*(.5+.6*fbm(c.P*14)));return mix(o,rgb('140a08')[None],sm(.08,.02,np.minimum(k,1-k)))
    feel=lambda c:mix(mix(rgb('2a2c30')[None],rgb('6a6a70')[None],sm(.2,.8,fbm(c.P*V(30,5,30),2))),rgb('3a9a8a')[None],np.maximum(sm(.03,.02,abs(c.uv[:,1]-.22)),sm(.03,.02,abs(c.uv[:,1]-.58))))
    sk,dk,lt='625c62','1c181e','a49ca4'
    m.coat('shadeakama',skin=skinned(sk,dk,pores=30,k=.35),hand=skinned('4c4854','14121a',k=.6),dark=flat('121214'),leg=skinned('2c2a2c','0c0a0c',k=.8),nail=bone('a8742a','3a2030'),bronze=br,bronze2=metal('7a4020','241006',rust='a05c2c',k=.8),band=plated('16140f','8a6426','080604',wu=.03,wv=.2,scroll='a87c30',cells=(5,1)),gold=metal('a8802e','3a240a'),hood=leather('18181a','050506'),maw=flat('200a10'),tooth=bone('b8b09c','5a4a38'),feel=feel,disc=disc,bone=bone('a89c88','4a3a2c'),bone2=bone('8a6a40','2c1a0c'),pit=flat('0c0806'),carved=plated('4a2c18','6a4220','160a04',wu=0,wv=.15,scroll='7c5430',cells=(12,1)),kilt=kilt,apron=apron,tass=plated('4a2a1a','8a5426','160a04',wu=.12,wv=.12),wicker=lambda c:mix(rgb('2a1c0a')[None],rgb('6a4c1e')[None],sm(.3,.7,.5+.5*np.sin(c.P[:,1]*110+4*np.sin(c.P[:,0]*60)))),wood=wood('5a3c18','1c1006'),glow='28b8a8')
    m.over(flesh(m,('skin',),dk,lt));m.over(faced(m,p,s,('skin',),dk,lt,socket='0c1a1c',k=.95))
    def wraps(c,col):
        P=c.P;ax=abs(P[:,0]);g=c.m('skin','hand')*sm(E[0]+.02,E[0]+.08,ax)*(P[:,1]>.95);z=mix(rgb('1c1a18')[None],rgb('3c3630')[None],sm(.35,.65,.5+.5*np.sin(ax*90+3*np.sin(P[:,1]*20))));col=mix(col,z,g*sm(r.A[0]+.2,r.A[0]+.12,ax));return col
    m.over(wraps);m.fine(head=1.9);return m
