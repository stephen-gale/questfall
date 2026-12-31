from boss_g4 import *
from boss_g3 import strands
# ---- a golem of sacks and planks; the Curator's kind, plates held together by a stone's light
def rope(a,d,n=14):
    A,D=rgb(a),rgb(d)
    def f(c):x=(c.uv[:,1]*n+c.uv[:,0]*1.)%1;o=mix(D[None],A[None],sm(0,.35,x)*sm(1,.65,x));return o*(.75+.5*fbm(c.P/c.S*40,2))[:,None]
    return f
def sewn(a,d,patches=(),k=.6,n=5):
    """old homespun: deep creases, worn pale on what stands out; `patches` (place, size, colour, stitch)"""
    A,D=rgb(a),rgb(d);b=cloth(a,d,None,fold=.5)
    def f(c):
        q=c.P/c.S;w=fbm(q*V(n,n*3.2,n)+4,3);o=b(c)*(.75+.5*fbm(q*50,2))[:,None];r=abs(w-.5);o=mix(o,D[None],sm(.05,.0,r)*k);o=mix(o,clip(A*1.45+.03,0,1)[None],sm(.05,.09,w-.5)*sm(.16,.1,w-.5)*.45);o=mix(o,D[None],sm(.1,-.8,c.N[:,1])*.45)
        for at,r_,h,st in patches:
            d_=c.P-V(*at);z=np.maximum(abs(d_[:,0]),abs(d_[:,1]))/r_+.25*(fbm(c.P*9,2)-.5);near=abs(d_[:,2])<r_*2.2;o=mix(o,rgb(h)[None]*(.7+.6*fbm(q*60,2))[:,None],sm(1.,.92,z)*near);an=np.arctan2(d_[:,1],d_[:,0]);s=(abs((an*12/PI)%1-.5)<.16)*sm(.78,.84,z)*sm(1.28,1.2,z)*near;o=mix(o,rgb(st)[None],s*.9)
        return o
    return f
@boss('foereaper')
def foereaper():
    m=Mould('foereaper',like='harvestgolem',tris=2300,tex=1024,res=100);m.shift({'hips':(0,.22,0),'chest':(0,-.15,0),'upperarm.*':(.14,.05,0),'head':(0,.06,.03),'upperleg.*':(.03,-.06,0),'lowerleg.*':(.02,-.05,0),'foot.*':(0,-.15,0)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'spine':((0,1,.05),(0,0,1)),'chest':((0,1,.1),(0,0,1)),'head':((0,1,.05),(0,0,1)),'upperarm.*':(.55,-.68,.42),'lowerarm.*':((.35,-.42,.82),(.1,-.8,-.5)),'hand.*':((.12,-.72,.65),(-.1,-.6,-.75))})
    lx=m.at_('lowerleg.l')[0];y=m.at_('upperarm.l')[1]
    # overalls: a bellied bib, breeches that spread to a frayed cuff
    m.skin(.045,1,'body');m.ell('chest','blue',(0,1.06,.02),(.31,.24,.23));m.ell('spine','blue',(0,.88,.05),(.32,.2,.26));m.ell('hips','blue',(0,.74,.04),(.31,.13,.24));m.brick('chest','blue',(0,1.12,-.02),(.24,.1,.14),soft=.08);m.ell('chest','shirt',(.3,1.17,.0),(.13,.13,.15),both=True)
    m.skin(.03,.75,'legs');m.ell('hips','breech',(0,.62,.0),(.33,.13,.24));m.cap('upperleg.*','breech',(lx*.95,.62,0),(lx,.4,.02),.17,.15);m.cap('lowerleg.*','breech',(lx,.38,.02),(lx,.3,.02),.135,.125);m.lathe('lowerleg.*','breech',[(.05,.21),(.19,.195),(.18,.23),(.155,.3),(.135,.38),(.08,.42)],(lx+.005,0,.025),n=14,crease=80)
    # frayed gold straw at each cuff, sacking feet tied with rope
    for r_,yy,l,k in((.2,.22,.13,0),(.2,.235,.09,.5)):m.lathe('lowerleg.*','fray',[(r_,yy),(r_+.03,yy-l*.5),(r_+.06,yy-l)],(lx+.01,0,.03),(0,k*20,0),12)
    m.skin(.025,.4,'feet');m.ell('foot.*','sack',(lx+.01,.06,.1),(.14,.075,.2));m.ell('foot.*','sack',(lx+.01,.09,.0),(.13,.09,.13));m.tube('foot.*','rope',[(lx-.12,.02,.12),(lx-.07,.115,.13),(lx+.01,.145,.14),(lx+.09,.115,.13),(lx+.14,.02,.12)],[.017]*5,5,smooth=1);m.tube('foot.*','rope',[(lx-.1,.03,.2),(lx+.01,.12,.21),(lx+.12,.03,.2)],[.015]*3,5,smooth=2)
    # sleeves of wrapped sacking; a glove and four golden sickles for fingers
    m.skin(.02,1,'arms');S=V(*m.at_('upperarm.l'))
    for a,e,r1,r2,b in((.0,.13,.135,.12,'upperarm.*'),(.1,.22,.13,.1,'upperarm.*'),(.2,.3,.105,.12,'lowerarm.*'),(.29,.4,.13,.115,'lowerarm.*'),(.39,.49,.125,.1,'lowerarm.*')):m.cap(b,'shirt',S+V(a,0,0),S+V(e,0,0),r1,r2)
    m.ell('hand.*','glove',S+V(.58,0,.0),(.1,.075,.11));m.lathe('lowerarm.*','glove',[(.1,-.04),(.125,.03),(.1,.05)],S+V(.49,0,0),(0,0,-90),8)
    x=S[0]+.64
    for i in range(4):z=(i-1.5)*.062;m.tube('hand.*','claw',[(x-.05,y+.025,z),(x+.08,y+.045,z*1.25),(x+.22,y+.02,z*1.5),(x+.37,y-.1,z*1.6)],[.026,.028,.02,.002],5,.8,smooth=2)
    m.tube('hand.*','claw',[(x-.07,y-.04,.09),(x+.02,y-.1,.13),(x+.12,y-.18,.13)],[.026,.025,.003],5,smooth=2);slab(m,'hand.*','plank',S+V(.5,.0,-.12),(.13,.03,.02),(0,12,0))
    # shoulders of short planks, corded in gold
    for i,(q,r0) in enumerate(((-.02,.0),(.08,18.),(.17,36.))):
        for z,rx in((.11,-22),(-.02,0),(-.14,22)):slab(m,'upperarm.*','plank',S+V(.04+q*.9,.135-q*.42+(-.02 if z!=-.02 else 0),z),(.1,.016,.066),(rx,0,-14-r0))
        m.tube('upperarm.*','rope',[S+V(.1+q*.9,.09-q*.6+dy,z) for dy,z in((-.07,.19),(.03,.13),(.055,-.02),(.03,-.16),(-.07,-.22))],[.014]*5,4,smooth=1)
    # the sack that is his collar, its ties; the head in it, one red eye; his hat
    m.sheet('chest','sack',[[(np.sin(a)*.15,1.36,.03+np.cos(a)*.14) for a in np.linspace(-PI,PI,13)],[(np.sin(a)*.3,1.3-.02*np.cos(a),.0+np.cos(a)*.2) for a in np.linspace(-PI,PI,13)],[(np.sin(a)*(.43-.1*abs(np.cos(a))),1.24-.1*np.cos(a)*(np.cos(a)>0),.0+np.cos(a)*.27) for a in np.linspace(-PI,PI,13)],[(np.sin(a)*(.5-.32*np.cos(a)**2),1.2-.24*max(0,np.cos(a))**3-.1*max(0,-np.cos(a)),.0+np.cos(a)*(.29+.02*max(0,np.cos(a)))) for a in np.linspace(-PI,PI,13)]],step=(20,6),thick=.03)
    for s in(1,-1):m.tube('chest','rope',[(s*.02,1.27,.24),(s*.035,1.16,.32),(s*.02+.01,1.02+.03*s,.34)],[.017,.018,.02],5,smooth=2);m.lathe('chest','rope',[(.022,0),(.03,-.03),(.004,-.09)][::-1],(s*.02+.01,1.02+.03*s,.34),n=6)
    m.skin(.02,.5,'head');m.ell('head','hood',(0,1.4,.09),(.13,.14,.135));m.ell('head','hood',(0,1.36,.17),(.085,.07,.07));m.ell('head','dark',(0,1.425,.215),(.09,.035,.05),cut=True);m.ball('head','eye',(0,1.425,.195),(.032,.02,.02),n=7);m.ball('head','glare',(0,1.425,.215),(.075,.055,.04),n=6)
    m.sheet('head','hat',[[(np.sin(a)*.13,1.5-.0*np.cos(a),.07+np.cos(a)*.14) for a in np.linspace(-PI,PI,13)],[(np.sin(a)*.27,1.475-.03*np.cos(2*a)+.035*np.cos(a),.08+np.cos(a)*.25) for a in np.linspace(-PI,PI,13)]],step=(16,3),thick=.03);m.lathe('head','hat',[(.145,1.49),(.14,1.56),(.12,1.6)],(0,0,.07),n=10);m.lathe('head','rope',[(.13,1.585),(.142,1.6),(.142,1.625),(.125,1.64)],(0,0,.07),n=10);m.lathe('head','hat2',[(.125,0),(.09,.08),(.045,.19),(.0,.27)],(0,1.62,.06),(-9,0,6),8)
    # the fan of planks on his back, corded together
    tops=[]
    for x0,x1,h,w in((-.17,-.52,1.72,.055),(-.06,-.2,1.9,.065),(.05,.13,1.96,.07),(.16,.45,1.76,.055)):
        a=V(x0,.98,-.29);e=V(x1,h,-.36);d=nrm(e-a);l=np.linalg.norm(e-a);m.plate('chest','plank',[(-w,0),(w,0),(w*1.1,l*.93),(w*.3,l),(-w*.25,l*.94),(-w*1.1,l*.98)],a,base(d,(0,0,1)),thick=.035,bevel=.2);t=a+d*(l*.8);tops.append(t);X=nrm(np.cross(d,(0,0,1)))
        for q in(-.03,.0,.03):m.tube('chest','rope',[t+d*q+X*w*1.15,t+d*q+V(0,0,.035),t+d*q-X*w*1.15,t+d*q-V(0,0,.035),t+d*q+X*w*1.15],[.015]*5,4,smooth=1,cap=False)
        bolt(m,'chest',a+d*.05-V(0,0,.02),(0,0,-1),.022,'goldn')
    for a,e in zip([V(-.62,1.36,-.2)]+tops,tops+[V(.6,1.38,-.2)]):m.tube('chest','rope',[a,(a+e)/2-V(0,.05,0),e],[.013]*3,4,smooth=2)
    W=plated  # (nothing of plate on him but his claws)
    BL=[((.14,.93,.3),.055,'3a2c20','0c0a0a'),((-.22,.86,.24),.04,'241c18','0c0a0a'),((-.17,1.1,.24),.03,'3a2c20','0c0a0a')]
    m.coat('foereaper',blue=sewn('26344a','0a0f18',BL),breech=sewn('2f3444','0c0e16',[((lx+.12,.33,.1),.045,'4a3a34','0a0808'),((-lx-.05,.45,.14),.035,'20222c','0a0808')]),shirt=sewn('4a443a','14110d',n=9),sack=sewn('5e5a4e','1e1c18',n=6),hood=sewn('3e3a38','141212',n=8),glove=sewn('2c2620','0c0a08'),fray=lambda c:strands('8a5e16','2a1806',26)(c),rope=rope('8a5a1c','2a1606',12),claw=lambda c:mix(gold('7a5418','2c1806')(c),rgb('b8a070')[None],sm(.5,.95,c.uv[:,1])*.7),goldn=gold('8a6420','2c1806'),plank=wood('4e4c44','1a1916',9,1),hat=sewn('4a4028','161208'),hat2=sewn('4c4a42','161512'),dark=flat('050405'),eye=glowing('c82010','ff8a50',9),glare=flat('3c0804'),bolt=flat('8a6420'))
    m.kind(eye='glow',glare='halo');m.fine(head=1.7);return m
def etched(a,d,ink,n=3.,w=.02,lo=None):
    """pale worked stone with long curling lines that shine: `lo` another colour low on it"""
    A,D,I=rgb(a),rgb(d),rgb(ink);b=metal(a,d,None,.4)
    def f(c):
        q=c.P/c.S*V(1,.8,1);o=b(c);y=c.N[:,1]*.8+c.N[:,2]*.25;o=mix(o,D[None],sm(.0,-.9,y)*.6);o=mix(o,clip(A*1.35+.06,0,1)[None],sm(.3,1,y)*.5);p=q.copy();p[:,0]=abs(p[:,0])
        z=fbm(p*n*3+6+.6*fbm(p*n*7,2)[:,None],2);r=np.minimum(abs(z-.5),abs(z-.63)*1.3);k=w*1.0;o=mix(o,D[None]*.7,sm(k*2.6,k*1.2,r)*.8);return mix(o,I[None]*(.75+.5*fbm(q*9,2))[:,None],sm(k*1.05,k*.45,r))
    return f
def boot_paint(a,d,ink,lit):
    """a tall boot's scrollwork in panels"""
    A,D,I,L=map(rgb,(a,d,ink,lit));b=stone(a,d,5)
    def f(c):
        o=b(c);u=abs((c.uv[:,0]*4)%1-.5)*2;v=c.uv[:,1];r=np.full(len(u),9.)
        for l in([(0,.72),(.3,.58),(.0,.4)],[(0,.63),(.12,.57),(0,.49)],[(1,.8),(.72,.76),(.68,.6),(.95,.46),(.8,.34),(.4,.3),(0,.33)],[(0,.24),(1,.24)],[(0,.17),(1,.17)]):
            P=curve(np.array(l,float),4)
            for p,e in zip(P[:-1],P[1:]):ab=e-p;h=clip(((u-p[0])*ab[0]+(v-p[1])*ab[1])/(ab@ab+1e-12),0,1);r=np.minimum(r,np.hypot((u-p[0]-h*ab[0])*.6,v-p[1]-h*ab[1]))
        o=mix(o,D[None]*.6,sm(.07,.04,r)*.8);return mix(o,mix(L[None],I[None],sm(.2,.5,v)),sm(.036,.02,r))
    return f
@boss('curattor')
def curattor():
    m=Mould('curattor',like='arcaneguard',tris=1500,tex=1024,res=90);m.shift({'hips':(0,.18,0),'chest':(0,-.02,0),'upperarm.*':(.02,-.1,0),'upperleg.*':(-.03,.0,0),'lowerleg.*':(.1,.13,0),'foot.*':(.02,-.31,0),'head':(0,-.1,.0)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'spine':((0,1,0),(0,0,1)),'chest':((0,1,.06),(0,0,1)),'head':((0,1,0),(0,0,1)),'upperarm.*':(.9,-.42,.1),'lowerarm.*':((.3,-.45,.85),(-.75,-.5,.0)),'hand.*':((.1,-.62,.78),(-.8,-.45,-.2))})
    S=V(*m.at_('upperarm.l'));y=S[1];K=V(*m.at_('lowerleg.l'));L_=V(*m.at_('upperleg.l'));top=V(*m.at_('chest'))[1]
    # his body: a great wedge, plated over the shoulders, coming to a point over nothing
    loft(m,'chest','teal',[oct_((0,top-.18,.04),.03,.03),oct_((0,top-.08,.04),.2,.16),oct_((0,top+.1,.03),.4,.3),oct_((0,top+.22,.0),.48,.33),oct_((0,top+.34,-.03),.44,.3)],30)
    loft(m,'chest','ivory',[oct_((0,top+.18,-.01),.5,.35),oct_((0,top+.3,-.02),.53,.36),oct_((0,top+.42,-.05),.4,.3),oct_((0,top+.52,-.07),.2,.2)],30)
    m.sheet('chest','bib',[[(-.4,top+.42,.22),(0,top+.4,.3),(.4,top+.42,.22)],[(-.34,top+.22,.36),(0,top+.16,.44),(.34,top+.22,.36)],[(-.1,top+.05,.34),(0,top-.05,.34),(.1,top+.05,.34)]],step=(8,5),thick=.05)
    m.sheet('chest','bib',[[(-.36,top+.42,-.3),(0,top+.46,-.34),(.36,top+.42,-.3)],[(-.26,top+.26,-.38),(0,top+.24,-.42),(.26,top+.26,-.38)],[(-.03,top+.1,-.36),(0,top+.08,-.37),(.03,top+.1,-.36)]],step=(6,4),thick=.05)
    for s in(1,-1):
        g=V(s*.2,top+.07,.3);gem(m,'chest',g,(s*.4,-.3,1),.07,up=(s*.5,1,0),p='ivory',q='rim');gem(m,'chest',(s*.24,top+.14,-.33),(s*.4,-.3,-1),.08,up=(s*.7,1,0),p='ivory',q='rim')
    # the stone that holds him together, its rays; the bowl of the hips
    X=V(0,1.68,.05);m.lathe('spine','crystal',[(0,-.17),(.085,-.02),(.085,.03),(0,.17)],X,(0,15,8),5,crease=15);m.ball('spine','violet',X,(.2,.24,.2),n=8)
    for k,(a,b) in enumerate(((1,.25),(-1,.3),(.9,-.15),(-.95,-.2),(.3,.1),(-.35,-.1))):d=nrm(V(a,b,-.5 if k<4 else -1));m.tube('spine','ray',[X+d*.08,X+d*.55],[.012,.001],3,smooth=1)
    loft(m,'hips','teal',[oct_((0,1.12,.05),.02,.02),oct_((0,1.24,.04),.13,.11),oct_((0,1.42,.02),.26,.2),oct_((0,1.53,.0),.3,.22),oct_((0,1.55,.0),.24,.17)],30);loft(m,'hips','ivory',[oct_((0,1.14,.13),.02,.02),oct_((0,1.32,.19),.1,.04),oct_((0,1.46,.2),.16,.05),oct_((0,1.52,.18),.08,.04)],30);loft(m,'hips','dark',[oct_((0,1.545,0),.22,.15),oct_((0,1.552,0),.2,.13)],30)
    for s in(1,-1):m.ball('hips','eyelit',(s*.07,1.42,.235),(.028,.012,.02),n=6)
    # helm-shaped head with a visor of light, set in a tall collar
    hy=m.at_('head')[1];h=V(0,hy+.2,.12);loft(m,'head','ivory',[oct_(h+V(0,-.14,.02),.11,.1),oct_(h+V(0,-.02,.03),.16,.15),oct_(h+V(0,.06,.02),.165,.155),oct_(h+V(0,.16,-.02),.1,.1),oct_(h+V(0,.19,-.03),.03,.03)],30)
    m.sheet('head','visor',[[(np.sin(a)*.17,h[1]+.045,h[2]+.02+np.cos(a)*.16) for a in np.linspace(-1.1,1.1,7)],[(np.sin(a)*.168,h[1]-.02-.02*np.cos(a*2),h[2]+.03+np.cos(a)*.158) for a in np.linspace(-1.1,1.1,7)]],step=(6,1),thick=.02);m.sheet('head','rim',[[(np.sin(a)*.175,h[1]+.1,h[2]+.01+np.cos(a)*.155) for a in np.linspace(-1.3,1.3,7)],[(np.sin(a)*.19,h[1]+.045+.0*a,h[2]+.02+np.cos(a)*.175) for a in np.linspace(-1.3,1.3,7)]],step=(8,1),thick=.03);gem(m,'head',h+V(0,.12,.11),(0,.6,1),.035,p='crystal2',q='rim')
    m.sheet('chest','ivory',[[(np.sin(a)*.2,hy-.0,.04+np.cos(a)*.2) for a in np.linspace(-2.2,2.2,9)],[(np.sin(a)*.27,hy+.12-.1*np.cos(a),.04+np.cos(a)*.26) for a in np.linspace(-2.2,2.2,9)]],step=(12,2),thick=.04)
    # shoulders: long shells swept out over the arms, on pale knuckles
    m.ball('chest','knob',(S[0]-.06,y+.03,-.02),(.1,.1,.1),both=True,n=8);m.ball('chest','knob',(S[0]-.1,y+.14,-.0),(.07,.12,.07),both=True,n=7)
    def shell(b,c,l,w,rz,p='ivory',u='under',up=.1,both=False,ry=0):
        M=eul((0,ry,rz));pts=[]
        for t,k,h_ in((-.42,.35,0),(-.15,.95,.7),(.2,.85,.85),(.6,.45,.45),(1.,.02,-.1)):pts.append([V(*c)+M@V(t*l,h_*up*(1-.75*abs(s_)**1.6)-.02,s_*w*k) for s_ in(-1,-.55,0,.55,1)])
        m.sheet(b,p,pts,step=(6,8),thick=.035,both=both);m.sheet(b,u,[[q+M@V(0,-.028,0)*(1) for q in r[::-1]] for r in pts],step=(4,6),thick=.012,both=both)
    shell('chest',S+V(.12,.27,0),.58,.34,-4,up=.2,both=True)
    # forearms adrift: teal stone cast with bands, a tan plate over, a crystal at the elbow, hands of rock
    F=V(*m.at_('lowerarm.l'));m.lathe('lowerarm.*','crystal',[(0,-.2),(.09,-.06),(.08,.02),(0,.15)],(F[0]-.12,y-.02,.0),(0,0,-72),5,crease=15);m.ball('lowerarm.*','violet',(F[0]-.12,y-.02,0),(.17,.17,.17),n=7)
    m.lathe('lowerarm.*','teal',[(.0,.0),(.12,.02),(.17,.14),(.19,.3),(.16,.42),(.12,.46)],(F[0]+.05,y,0),(0,0,-90),9,crease=30);shell('lowerarm.*',V(F[0]+.3,y+.2,.02),.36,.24,2,p='tan',u='under',up=.1)
    m.skin(.02,.8,'hands');x=F[0]+.5;m.ell('hand.*','rock',(x+.04,y,0),(.15,.12,.16));m.ell('hand.*','rock',(x+.15,y+.02,0),(.1,.09,.16))
    for i in range(3):z=(i-1)*.105;m.cap('hand.*','rock',(x+.2,y+.02,z),(x+.34,y-.01,z*1.2),.06,.055);m.cap('hand.*','rock',(x+.34,y-.01,z*1.2),(x+.46,y-.1,z*1.15),.055,.035)
    m.cap('hand.*','rock',(x+.05,y-.05,.13),(x+.14,y-.13,.2),.06,.055);m.cap('hand.*','rock',(x+.14,y-.13,.2),(x+.25,y-.18,.17),.05,.03)
    # legs: narrow above, wide below; a horn at each knee; boots worked with scrolls
    loft(m,'upperleg.*','teal',[oct_(K+V(0,-.05,.0),.13,.14),oct_((K+L_)/2+V(0,.05,.0),.11,.12),oct_(L_+V(.02,.08,0),.075,.08)],30)
    lx=m.at_('foot.l')[0];m.lathe('lowerleg.*','bootp',[(.21,.06),(.215,.25),(.2,.5),(.205,.66)],(lx,.12,-.01),(0,45,0),10,crease=40,squash=(1.,1.05));m.lathe('lowerleg.*','rock',[(.19,.64),(.245,.66),(.25,.72),(.2,.76),(.12,.75)],(lx,.12,-.01),n=10,crease=30,squash=(1.,1.05))
    k=V(lx+.02,.86,.22);m.lathe('lowerleg.*','horn',[(.1,0),(.085,.08),(.045,.22),(0,.4)],k,(10,0,-4),5,crease=20);gem(m,'lowerleg.*',k+V(0,.05,.085),(0,.1,1),.055,p='tan',q='rim',deep=.4);m.tube('lowerleg.*','horn',[k+V(0,-.02,.05),k+V(0,-.1,.03)],[.05,.005],5,smooth=1)
    m.skin(.03,.5,'feet');m.brick('foot.*','rock',(lx,.09,.02),(.2,.09,.24),soft=.05);m.brick('foot.*','rock',(lx+.01,.06,.3),(.17,.06,.17),(6,0,0),soft=.05);m.ell('foot.*','rock',(lx,.15,.12),(.15,.08,.14))
    def bib(c):
        o=etched('746e5e','2e2a2c','2f7284',2.4,.014)(c);x=abs(c.P[:,0]);h=c.P[:,1]-top-.55*x+.03*np.sin(x*22);t=(h/.105)%1
        o=mix(o,rgb('2a262a')[None],sm(.13,.05,abs(t-.5))*.85);o=mix(o,rgb('a8a294')[None],sm(.07,.02,abs(t-.36))*.8);return mix(o,rgb('4ad4e0')[None],sm(.035,.012,abs(t-.5))*(h<.2))
    m.coat('curattor',bib=bib,teal=etched('4c6a6c','18292e','4ad4e0',2.2,.017),ivory=etched('6c6656','2e2a2c','2f7284',3.0,.016),tan=curls(etched('8a8258','2c2614','5a4a14',3,.01),'6a5a10',[[(0,.1),(.6,.3),(.5,.7),(0,1)]],.05,.7),under=curls(flat('35828e'),'8ce8f0',[[(0,.2),(.7,.3),(.9,.0)],[(0,.5),(.6,.6),(.8,.4)],[(0,.8),(.4,.9)]],.03,.9),rim=metal('4c5470','181c2c'),knob=bone('8a8264','3a3426'),dark=flat('0a0c10'),crystal=cut_stone('4a52b8','c0a0ff'),crystal2=cut_stone('2a90a8','a0f0ff'),violet=flat('2c1a4c'),ray=flat('1c1430'),visor=glowing('28b8c4','a8fbff',9),eyelit=flat('5ae8f0'),rock=stone('33393a','101416',4),bootp=boot_paint('45443f','161618','6a7690','2a3a7a'),horn=lambda c:mix(rgb('3c4c54')[None],rgb('2cc0d8')[None],sm(.3,.95,c.uv[:,1])))
    m.kind(visor='glow',eyelit='glow',violet='halo',ray='light');m.fine(head=1.6);return m
