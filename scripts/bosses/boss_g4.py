from boss_g1 import *
from boss_g2 import spikes
# ---- machines: shells of plate, bolts, pipes, stacks and what burns inside
def loft(m,b,p,rings,crease=35,both=False,caps=True):
    """a shell through rings of points, foot to top (each ring the same number of points, going round as seen from above: front, left, back, right)"""
    def make():
        R=[np.array(r,float) for r in rings];n=len(R[0]);v=[];uv=[];f=[];d=np.r_[0,np.cumsum([np.linalg.norm(a.mean(0)-e.mean(0))+.3*abs(np.ptp(a,0)-np.ptp(e,0)).max() for a,e in zip(R,R[1:])])];d/=d[-1]
        for i,r in enumerate(R):
            for j in range(n+1):v.append(r[j%n]);uv.append((j/n,d[i]))
        for i in range(len(R)-1):
            for j in range(n):x=i*(n+1)+j;y=x+n+1;f+=[(x,x+1,y+1),(x,y+1,y)]
        if caps:
            for i,sg in((0,1),(len(R)-1,-1)):
                o=len(v);v+=[*R[i],R[i].mean(0)];uv+=[(.5+.5*np.sin(j/n*2*PI),.5+.5*np.cos(j/n*2*PI)) for j in range(n)]+[(.5,.5)]
                for j in range(n):f.append((o+(j+1)%n,o+j,o+n)[::sg])
        v,f,uv=np.array(v),np.array(f),np.array(uv);v,f,uv=petkit._creased(v,f,uv,crease);return petkit._face(v,petkit._smoothn(v,f),f,uv,None,0.,None,False)
    m._hard(b,p,both,make)
def oct_(c,w,d,k=.45,M=None):
    """a block's ring with its corners cut: half `w` across, half `d` deep"""
    O=[(-(1-k)*w,d),((1-k)*w,d),(w,(1-k)*d),(w,-(1-k)*d),((1-k)*w,-d),(-(1-k)*w,-d),(-w,-(1-k)*d),(-w,(1-k)*d)];P=np.array([(x,0,z) for x,z in O]);P=P if M is None else P@np.asarray(M).T
    return P+V(*c)
def plated(a,d,ink=None,n_=2.6,k=.5,lit=None,veins=.0,edge=1.,grain=.6):
    """cast plate: seams between plates cut dark with a lit lip, scratches, soot low down; `lit` a colour burning in some of the seams"""
    b=metal(a,d,None,k);A=rgb(a);D=rgb(d);I=D*.5 if ink is None else rgb(ink);L=None if lit is None else rgb(lit)
    def f(c):
        q=c.P/c.S;n=n_*1.5;o=b(c)*(.82+.36*cells(q*n+3,'id'))[:,None];z=cells(q*n+3);w=cells(q*n+3+V(.02,.035,0));y=c.N[:,1]*.75+c.N[:,2]*.3+(fbm(q*9,2)-.5)*.9
        o=mix(o,D[None],sm(-.05,-.9,y)*.6);o=mix(o,clip(A*1.45+.05,0,1)[None],sm(.3,1.,y)*.5);o=mix(o,clip(A*1.5+.07,0,1)[None],sm(.022,.0,w)*.5*edge);s=sm(.014,.004,z)
        o=mix(o,I[None],s*.9);
        if L is not None:h=sm(.45,.6,fbm(q*2.3+7,2)+veins);o=mix(o,L[None]*(.5+.7*fbm(q*8,2))[:,None],s*h);o=mix(o,L[None]*.5,sm(.08,.0,z)*h*.4)
        e=np.minimum(c.uv[:,1],1-c.uv[:,1]);return mix(o,clip(A*1.6+.08,0,1)[None],sm(.05,.02,e)*.4*edge)
    return f
def bolt(m,b,at,n,r=.03,p='bolt',l=.6,k=6):m.lathe(b,p,[(r*1.25,0),(r*1.25,r*l*.6),(r*.9,r*l),(0,r*l*1.05)],at,base(n),k,crease=30)
def ring_(m,b,p,at,n,r,t,k=8,both=False,squash=(1,1)):m.lathe(b,p,[(r-t*.3,-t),(r+t*.6,-t*.6),(r+t*.6,t*.6),(r-t*.3,t)],at,base(n),k,both,30,squash)
def bars(a,d,n=5,way=0,w=.3,glow=None):
    """slats with dark (or light) between"""
    A,D=rgb(a),rgb(d)
    def f(c):x=abs((c.uv[:,way]*n)%1-.5)*2;g=fbm(c.P/c.S*30,2);o=mix(A[None]*(.7+.6*g)[:,None],D[None],sm(1-w,1-w+.12,x));return mix(o,clip(A*1.5+.1,0,1)[None]*(.8+.4*g)[:,None],sm(.12,.03,abs(x-(1-w)+.12))*.7)
    return f
def glowing(a,b,n=6):
    a,b=rgb(a),rgb(b)
    return lambda c:mix(a[None],b[None],sm(.35,.7,fbm(c.P/c.S*n,3)))
def smoke(m,b,at,way,r,p='smoke',n=3):
    for i in range(n):m.ball(b,p,V(*at)+nrm(V(*way))*r*(.6+1.35*i),V(1,1,1)*r*(.95+.45*i),n=7)
@boss('felreaver','voidreaver','doomwalker')
def felreaver():
    m=Mould('felreaver',tris=500,tex=1024,res=60);m.shift({'hips':(0,.22,0),'chest':(0,-.12,0),'lowerleg.*':(0,.04,0),'foot.*':(0,-.24,0),'upperarm.*':(.0,.0,0)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'spine':((0,1,.05),(0,0,1)),'chest':((0,1,.05),(0,0,1)),'upperarm.*':(.35,-.9,.0),'lowerarm.*':((.02,-.93,.36),(-.9,0,-.2)),'hand.*':((-.05,-.95,.35),(-.9,0,-.2))},clips=('Idle','Walk','Hit'))
    K=V(*m.at_('lowerleg.l'));F=V(*m.at_('foot.l'));S_=V(*m.at_('upperarm.l'));lx=K[0]
    # the pelvis and waist
    loft(m,'hips','dark',[oct_((0,.72,.02),.06,.05),oct_((0,.82,.02),.2,.15),oct_((0,.94,.0),.22,.17),oct_((0,1.0,-.02),.17,.15)]);loft(m,'hips','iron',[oct_((0,.66,.16),.03,.02),oct_((0,.78,.18),.1,.03),oct_((0,.95,.15),.15,.05)])
    # the body: a drum across, yellow-roped at each end, his hunched plates over it
    m.lathe('chest','iron',[(.2,-.36),(.27,-.35),(.3,-.2),(.31,0),(.3,.2),(.27,.35),(.2,.36)],(0,1.26,-.03),(0,0,90),12,crease=20)
    for x in(.3,):ring_(m,'chest','rope',(x,1.26,-.03),(1,0,0),.315,.035,12,True);ring_(m,'chest','iron',(x+.06,1.26,-.03),(1,0,0),.29,.03,12,True);m.lathe('chest','dark',[(.27,0),(.24,.04),(.1,.05),(0,.05)],(x+.07,1.26,-.03),base((1,0,0)),10,True)
    loft(m,'chest','iron',[oct_((0,1.1,.2),.17,.05),oct_((0,1.26,.27),.22,.05),oct_((0,1.42,.2),.17,.07),oct_((0,1.52,.02),.13,.1)])
    ring_(m,'chest','steel',(.15,1.42,.25),(.25,.2,1),.042,.018,8,True);m.ball('chest','dark',(.15,1.42,.25),(.03,.03,.03),both=True,n=6)
    # the furnace in his belly, barred; the horns under it
    m.ball('chest','furnace',(0,1.04,.2),(.12,.14,.13),n=10);m.ball('chest','furnglow',(0,1.0,.3),(.24,.26,.16),n=8)
    for a in(-60,-22,22,60):s,c=np.sin(np.radians(a)),np.cos(np.radians(a));m.tube('chest','steel',[(s*.1,1.18,.2+c*.08),(s*.14,1.05,.2+c*.15),(s*.09,.9,.2+c*.08)],[.018,.022,.012],4,smooth=1)
    m.lathe('chest','iron',[(.15,0),(.17,.03),(.13,.08)],(0,1.16,.2),(0,0,0),8);loft(m,'chest','iron',[oct_((0,.8,.27),.01,.01),oct_((0,.89,.24),.09,.05),oct_((0,.94,.2),.13,.08)])
    m.lathe('chest','iron',[(.1,-.05),(.105,.03),(.06,.2),(.0,.36)],(.2,.99,.2),base((.35,-.25,1)),6,True,squash=(1,.8))
    # his small sunken head, a dome with a snout
    m.lathe('head','iron',[(.13,-.08),(.14,.02),(.1,.1),(.0,.13)],(0,1.5,.12),(16,0,0),8);loft(m,'head','bronze',[oct_((0,1.38,.27),.03,.02),oct_((0,1.45,.27),.07,.03),oct_((0,1.55,.2),.06,.04)]);m.ball('head','furnace',(.05,1.5,.262),(.02,.013,.015),both=True,n=6)
    # shoulders: caps with a pale burning end
    c=S_+V(.02,.05,0);n=nrm(V(.75,.62,.1));m.lathe('upperarm.*','iron',[(.1,-.12),(.17,-.08),(.19,.0),(.165,.1),(.1,.17)],c,base(n),8,crease=25);ring_(m,'upperarm.*','bronze',c,n,.19,.02,8);m.lathe('upperarm.*','pale',[(.095,0),(.08,.03),(0,.035)],c+n*.165,base(n),8)
    for i in range(8):a=i*PI/4;B=eul(base(n));o=B@V(np.sin(a),0,np.cos(a));slab(m,'upperarm.*','steel',c+n*.08+o*.17,(.016,.07,.012),base(n+o*-.25,o))
    m.tube('upperarm.*','dark',[S_,S_+V(.18,0,0),(.92,S_[1],0)],[.07,.055,.065],6,smooth=1)
    # forearms: great drums of overlapped plate, green light at every seam, toothed ends
    y=S_[1];R=[.17,.215,.2,.23]
    for i in range(5):x=.80+i*.095;m.lathe('lowerarm.*','drum',[(.19,-.01),(.215-.0*i,.0),(.245,.1),(.2,.108)],(x,y,0),(0,0,-90),6,crease=20,squash=(1.05,1));m.lathe('lowerarm.*','seam',[(.247,.088),(.252,.1),(.244,.106)],(x,y,0),(0,0,-90),6,crease=20,squash=(1.05,1))
    m.lathe('lowerarm.*','cap',[(0,-.07),(.12,-.06),(.2,0)],(.80,y,0),(0,0,-90),6,crease=20);m.lathe('lowerarm.*','teeth',[(.23,0),(.2,.015),(.0,.02)],(1.27,y,0),(0,0,-90),6,crease=20)
    for i in range(4):z=(i-1.5)*.085;m.tube('hand.*','claw',[(1.26,y+.05,z),(1.4,y+.07,z*1.3),(1.52,y+.0,z*1.4),(1.6,y-.12,z*1.3)],[.045,.045,.036,.006],5,smooth=1)
    m.tube('hand.*','claw',[(1.26,y-.08,.08),(1.38,y-.16,.1),(1.48,y-.18,.06)],[.045,.04,.006],5,smooth=1)
    # stacks: two great ones raked back, a pair at each shoulder, two slim ones on his breast
    def stack(b,a,e,r,both=True,s='iron',tip='steel',light=True):
        a,e=V(*a),V(*e);d=nrm(e-a);l=np.linalg.norm(e-a);m.lathe(b,s,[(r*.95,0),(r,l*.55),(r*1.02,l*.8)],a,base(d),8,both);m.lathe(b,'band',[(r*1.1,l*.62),(r*1.13,l*.65),(r*1.13,l*.72),(r*1.1,l*.75)],a,base(d),8,both);m.lathe(b,s,[(r*1.02,l*.8),(r*1.38,l*.88),(r*1.38,l*.97),(r*1.0,l*1.0),(r*.8,l*.97)],a,base(d),8,both);m.lathe(b,tip,[(r*.8,l*.98),(r*.62,l*1.0+r*1.),(0,l+r*2.6)],a,base(d),5,both,20)
        if light:
            for sg in((1,-1) if both else (1,)):p=e*V(sg,1,1);dd=d*V(sg,1,1);m.lathe(b,'furnace',[(r*1.0,l*.985),(r*.7,l*1.0+r*.5)],a*V(sg,1,1),base(dd),8);smoke(m,b,p+dd*r*2,(0,1,-.15),r*1.6,n=2 if r<.08 else 3)
    stack('chest',(.13,1.32,-.12),(.29,1.86,-.55),.1);stack('chest',(.42,1.36,-.1),(.55,1.68,-.5),.055);stack('chest',(.38,1.4,-.16),(.46,1.78,-.55),.05,light=False);stack('chest',(.17,1.16,.27),(.16,1.6,.2),.042,s='bronze',light=False)
    m.lathe('chest','bronze',[(.02,-.05),(.06,0),(.05,.06)],(.17,1.17,.27),(0,0,0),6,True)
    # legs: thin at the thigh, knees crowned, boots like towers
    loft(m,'upperleg.*','dark',[oct_((lx,K[1]-.02,.0),.075,.08),oct_((lx*.9,.8,0),.1,.1),oct_((lx*.7,.92,0),.1,.1)])
    m.tube('upperleg.*','bronze',[(lx+.09,K[1],.04),(lx*.95+.1,.88,.03)],[.03,.03],5,smooth=1)
    loft(m,'lowerleg.*','boot',[oct_((lx,.24,-.02),.15,.2),oct_((lx,.42,-.01),.135,.17),oct_((lx,.56,.01),.12,.13),oct_((lx,.62,.01),.09,.09)])
    loft(m,'lowerleg.*','iron',[oct_((lx,.2,.16),.045,.05),oct_((lx,.4,.17),.075,.03),oct_((lx,.57,.14),.06,.04)]);loft(m,'lowerleg.*','boot',[oct_((lx,.2,-.16),.12,.09),oct_((lx,.44,-.14),.11,.07),oct_((lx,.56,-.1),.03,.03)])
    loft(m,'foot.*','boot',[oct_((lx,.0,.02),.19,.36,.35),oct_((lx,.03,.02),.19,.35,.35),oct_((lx,.14,.0),.165,.25,.4),oct_((lx,.27,-.02),.14,.19,.4)])
    loft(m,'foot.*','iron',[oct_((lx,.0,.32),.13,.1),oct_((lx,.1,.27),.09,.06),oct_((lx,.28,.17),.02,.03)])
    for s in(1,-1):loft(m,'foot.*','iron',[oct_((lx+s*.17,.0,-.02),.06,.16),oct_((lx+s*.15,.14,-.02),.03,.12),oct_((lx+s*.135,.3,-.04),.012,.02)])
    k=V(lx,K[1]+.02,.14);m.lathe('lowerleg.*','knee',[(.11,-.1),(.13,.0),(.1,.05),(.0,.17)],k-V(0,0,.03),(8,0,0),6,crease=20,squash=(1,.8))
    for s in(1,-1):
        n=nrm(V(s*.85,.35,-.1));m.lathe('lowerleg.*','knee',[(.05,0),(.07,.06),(.05,.1)],k+V(s*.05,-.02,-.1),base(n),6,crease=20);ring_(m,'lowerleg.*','teal',k+V(s*.05,-.02,-.1)+n*.11,n,.06,.018,6);spikes(m,'lowerleg.*',[(k+V(s*.05,-.02,-.1)+n*.11+o,k+V(s*.05,-.02,-.1)+n*.24+o*1.9,.022) for o in(V(0,.045,.02),V(0,-.03,.05),V(0,-.02,-.05))],'teal')
    m.tube('lowerleg.*','teal',[(lx+.13,.34,.0),(lx+.23,.34,0)],[.018,.018],5,smooth=1);slab(m,'lowerleg.*','teal',(lx+.24,.34,0),(.022,.05,.025))
    m.coat('felreaver',iron=plated('33221a','0e0806','0c0806',2.2),dark=plated('1f1418','100a0c','060405',3),boot=plated('2a1b14','0a0605','365c14',1.6,lit='4c7c1a',veins=-.08),bronze=plated('55341f','26140c',None,4),rope=bands('6e6612','2c2608',22,.5,.2,way=(1,3,3)),steel=metal('3a444e','161c24'),band=metal('24282e','0c0e12'),pale=glowing('8a8c3a','c4cc78'),
      drum=plated('281b12','0a0604','223008',2.4),seam=glowing('4a8a12','a6e032'),cap=plated('30201a','160e0a',None,3),teeth=curls(metal('1e150f','080504'),'7fbe26',[[(0,.5),(.12,.62),(.25,.48),(.4,.62),(.55,.48),(.7,.6),(.85,.5),(1,.6)],[(0,.8),(1,.8)]],.03),claw=plated('35271c','150e0a','6fae28',5),knee=plated('3a2b14','0e0a05','6aa020',5,lit='6aa020',veins=.25),teal=metal('1c3a3e','0a1a1e'),
      furnace=glowing('7edc1c','eaffa0',9),furnglow=flat('365c0a'),smoke=glowing('0a2004','204808',5))
    m.coat('voidreaver');m.coat('doomwalker')
    def worn(c,o):
        b=c.m('boot');y=c.P[:,1]+.16*abs(abs(c.P[:,0])-lx)
        for h in(.12,.33,.47):o=mix(o,rgb('14383a')[None],sm(.022,.014,abs(y-h))*b);o=mix(o,rgb('5a8a3a')[None],sm(.006,.002,abs(y-h-.021))*b*.8)
        k=1-.28*(c.m('iron')+b+c.m('dark')+c.m('drum'))-.15*c.m('seam')-.3*c.m('pale');return o*k[:,None]
    m.over(worn)
    m.kind(furnace='glow',seam='glow',pale='glow',furnglow='halo',smoke='halo');m.fine(head=1.7);return m
@boss('xt')
def xt():
    m=Mould('xt',tris=500,tex=1024,res=60);m.shift({'chest':(0,.12,0),'upperarm.*':(-.05,.2,0),'head':(0,.16,0),'upperleg.*':(.06,-.08,0),'lowerleg.*':(0,.35,0),'foot.*':(0,-.27,0)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'spine':((0,1,0),(0,0,1)),'chest':((0,1,0),(0,0,1)),'head':((0,1,0),(0,0,1)),'upperarm.*':(.82,-.55,-.05),'lowerarm.*':((.12,-.98,.2),(-.5,0,-.85)),'hand.*':((.0,-.96,.28),(-.5,0,-.85))})
    S_=V(*m.at_('upperarm.l'));y=S_[1];K=V(*m.at_('lowerleg.l'));lx=K[0]
    # the body: an egg of layered plate, its lamps, his hoses
    loft(m,'chest','gold',[oct_((0,1.95,.02),.24,.2),oct_((0,2.05,.04),.33,.29),oct_((0,2.25,.04),.4,.36),oct_((0,2.45,.0),.37,.33),oct_((0,2.6,-.03),.24,.24),oct_((0,2.66,-.04),.12,.12)],28)
    loft(m,'chest','brown',[oct_((0,2.02,.27),.16,.08),oct_((0,2.12,.32),.24,.09),oct_((0,2.3,.34),.27,.08),oct_((0,2.5,.25),.17,.08)],28);loft(m,'chest','gold',[oct_((0,2.1,.38),.07,.04),oct_((0,2.2,.41),.17,.05),oct_((0,2.38,.4),.17,.05),oct_((0,2.5,.31),.1,.05)],28);loft(m,'chest','brown',[oct_((0,2.06,.38),.05,.03),oct_((0,2.12,.43),.06,.03),oct_((0,2.24,.45),.05,.03)],28)
    def lamp(b,at,n,r,both=False,k=8):m.lathe(b,'brown',[(r*1.5,-r*.4),(r*1.5,r*.1),(r*1.15,r*.35),(r*.95,r*.1)],at,base(n),k,both,25);m.lathe(b,'lamp',[(r*1.05,r*.12),(r*.7,r*.35),(0,r*.42)],at,base(n),k,both,40)
    lamp('chest',(0,2.33,.445),(0,.08,1),.065);lamp('chest',(.25,2.5,.26),(.45,.55,.7),.065,True);m.sheet('chest','green',[[(.12,2.6,.2),(.25,2.58,.16),(.34,2.52,.06)],[(.16,2.46,.33),(.29,2.42,.29),(.39,2.4,.12)]],both=True,step=(4,2),thick=.04)
    m.lathe('chest','slats',[(.18,-.42),(.2,-.1),(.17,.15),(.0,.22)],(0,2.42,-.26),(-14,0,0),8,squash=(1,.75));loft(m,'chest','brown',[oct_((0,1.98,-.2),.32,.12),oct_((0,2.12,-.26),.36,.12),oct_((0,2.2,-.24),.33,.1)],28)
    for s in(1,-1):
        for i in range(4):bolt(m,'chest',(s*.3,2.2+.11*i,-.3+.035*i),(s*.5,.1,-1),.022)
        m.tube('chest','hose',[(s*.33,2.46,.26),(s*.4,2.36,.34),(s*.42,2.1,.36),(s*.42,1.8,.34),(s*.38,1.58,.22),(s*.3,1.58,.02),(s*.2,1.75,-.22),(s*.09,1.98,-.36)],[.045,.045,.05,.05,.05,.045,.045,.045],6,smooth=2);m.lathe('chest','brown',[(.06,-.06),(.07,0),(.06,.09)],(s*.35,2.46,.27),base((s*.2,.6,.4)),6)
    # head: a cluster of eyes under a small dome, a spearhead of light over it
    m.lathe('head','brown',[(.18,-.02),(.19,.05),(.15,.15),(.07,.2),(0,.2)],(0,2.62,.14),(12,0,0),8,crease=25);m.lathe('head','gold',[(.17,.03),(.185,.05),(.17,.075)],(0,2.63,.12),(12,0,0),8)
    for x,yy,r in((0,2.75,.036),(.055,2.68,.03),(-.055,2.68,.03),(0,2.66,.022)):m.ball('head','lamp',(x,yy,.325-abs(x)*.4-(yy-2.66)*.5),(r*1.35,r*1.35,r),n=7)
    m.lathe('head','brown',[(.03,0),(.035,.04),(.015,.07)],(0,2.79,.1),n=6);at=V(0,2.9,.1);m.plate('head','spear',[(-.012,-.08),(.012,-.08),(.012,.02),(.05,.01),(.028,.09),(.035,.12),(0,.26),(-.035,.12),(-.028,.09),(-.05,.01),(-.012,.02)],at,thick=.012);m.plate('head','spear',[(-.012,-.08),(.012,-.08),(.012,.02),(.04,.02),(0,.24),(-.04,.02),(-.012,.02)],at,(0,90,0),thick=.012);m.ball('head','aura',at+V(0,.06,0),(.13,.24,.13),n=7)
    # the waist, its buckle; hips
    loft(m,'hips','brown',[oct_((0,1.42,.05),.06,.05),oct_((0,1.55,.04),.14,.13),oct_((0,1.68,.0),.27,.2),oct_((0,1.76,0),.3,.23),oct_((0,1.88,0),.3,.23),oct_((0,1.95,0),.24,.19)],28)
    loft(m,'hips','gold',[oct_((0,1.62,.24),.07,.03),oct_((0,1.7,.25),.13,.03),oct_((0,1.86,.25),.14,.03),oct_((0,1.92,.22),.08,.03)],28);lamp('hips',(0,1.77,.285),(0,0,1),.055)
    for s in(1,-1):spikes(m,'hips',[((s*.1,1.86,.27),(s*.19,1.95,.27),.025),((s*.08,1.68,.27),(s*.15,1.6,.27),.022)],'gold');m.lathe('hips','green',[(.05,-.02),(.055,.05),(.035,.07)],(s*.3,1.82,0),base((s,0,0)),6);slab(m,'hips','gold',(s*.22,1.66,.15),(.05,.09,.1),(0,s*20,-s*20))
    # shoulders: great dished wheels standing either side of him
    c=S_+V(-.05,.02,.0);n=nrm(V(1,.0,-.05));B=base(n)
    m.lathe('chest','wheel',[(.0,-.04),(.22,-.05),(.3,-.1),(.4,-.14)],c,B,10,True,22);m.lathe('chest','goldw',[(.4,-.14),(.46,-.12),(.48,-.03),(.43,.04),(.34,.05)],c,B,10,True,22);m.lathe('chest','goldw',[(.34,.04),(.37,.06),(.35,.17),(.28,.2),(.12,.21),(0,.21)],c,B,10,True,22);m.ball('chest','teal',c+V(-.06,0,0),(.03,.1,.1),both=True,n=7)
    for i in range(3):a=i*2.1+.4;bolt(m,'upperarm.*',c+V(.2,np.sin(a)*.22,np.cos(a)*.22),n,.05,'green')
    m.tube('upperarm.*','green',[c+V(.1,0,0),c+V(.2,.0,0),c+V(.28,.0,0)],[.14,.12,.08],7,smooth=1);m.tube('upperarm.*','goldb',[(.86,y,0),(1.0,y,0)],[.085,.075],6,smooth=1);m.tube('upperarm.*','green',[(.96,y,0),(1.12,y,0)],[.055,.055],6,smooth=1);loft(m,'upperarm.*','brown',[oct_((x,y,0),w,w,.4,eul((0,0,-90))) for x,w in((1.03,.06),(1.05,.085),(1.13,.085),(1.16,.06))])
    # forearms: an open lamp of storm-light, a banded wheel, the hand's plate with its rune
    x0=1.24;m.lathe('lowerarm.*','goldb',[(.1,-.12),(.2,-.1),(.23,0),(.23,.1),(.17,.12)],(x0,y,0),(0,0,-90),8,crease=25,squash=(1,.95))
    d=nrm(V(.3,1,.25));m.lathe('lowerarm.*','brown',[(.13,-.05),(.2,-.02),(.215,.04),(.18,.05)],V(x0,y,0)+d*.21,base(d),8,crease=25);m.lathe('lowerarm.*','bowl',[(.18,.045),(.13,.03),(0,.02)],V(x0,y,0)+d*.21,base(d),8);m.ball('lowerarm.*','bluehalo',V(x0+.02,y,0)+d*.32,(.2,.2,.2),n=7)
    m.tube('lowerarm.*','goldb',[(x0-.05,y-.12,0),(x0+.17,y-.19,0),(x0+.36,y-.13,0)],[.06,.07,.06],4,1.6,smooth=1)
    for s in(1,-1):bolt(m,'lowerarm.*',(x0,y,s*.21),(0,0,s),.05,'green',1.6)
    x1=1.53;m.lathe('lowerarm.*','goldb',[(.13,-.09),(.21,-.08),(.235,-.03),(.235,.05),(.2,.09)],(x1,y,0),(0,0,-90),8,crease=25);m.lathe('lowerarm.*','bowl',[(.0,-.1),(.13,-.095)],(x1,y,0),(0,0,-90),8)
    for q in(.05,):[bolt(m,'lowerarm.*',(x1,y+a*.1,b*.215),(0,a*.3,b),.045,'green',1.8) for a in(1,) for b in(1,-1)]
    h=V(1.72,y+.13,0);n=nrm(V(.35,1,0));m.lathe('hand.*','brown',[(.16,-.06),(.23,-.03),(.23,.04),(.2,.06)],h,base(n),8,crease=25,squash=(1.,1.2));m.plate('hand.*','rune',[(np.sin(a)*.2,np.cos(a)*.22) for a in np.linspace(0,2*PI,9)[:8]],h+n*.062,E(np.stack([nrm(np.cross((-1,0,.0),n)),nrm(np.cross(n,np.cross((-1,0,0),n))),n],1)),thick=.02,bevel=.2);m.ball('hand.*','teal',(1.74,y,0),(.13,.09,.15),n=8)
    for i in range(3):z=(i-1)*.12;m.tube('hand.*','goldb',[(1.8,y+.08,z),(1.93,y+.08,z*1.15)],[.05,.05],5,smooth=1);m.tube('hand.*','brown',[(1.92,y+.09,z*1.15),(2.05,y+.05,z*1.2)],[.052,.045],5,smooth=1);m.tube('hand.*','goldb',[(2.04,y+.05,z*1.2),(2.17,y-.06,z*1.1)],[.045,.012],5,smooth=1)
    m.tube('hand.*','goldb',[(1.76,y-.06,.12),(1.88,y-.15,.16),(1.98,y-.17,.1)],[.05,.045,.012],5,smooth=1)
    # legs
    m.tube('upperleg.*','green',[(lx*.7,1.66,0),(lx,1.4,0),(lx,K[1]-.02,0)],[.12,.1,.09],7,smooth=1);slab(m,'upperleg.*','gold',(lx*.85,1.5,.09),(.07,.13,.05),(0,10,14),(.7,1))
    m.lathe('lowerleg.*','gold',[(.27,-.55),(.29,-.4),(.29,-.15),(.24,.02),(.17,.08)],(lx,.88,-.02),n=10,squash=(.95,1.05));loft(m,'lowerleg.*','gold',[oct_((lx,.2,.0),.31,.31,.3),oct_((lx,.36,.0),.27,.29,.4),oct_((lx,.5,0),.27,.29,.5)],28)
    m.ball('lowerleg.*','greenlit',(lx,.72,-.22),(.18,.27,.14),n=9);slab(m,'lowerleg.*','teal',(lx,.62,.262),(.05,.16,.03),(4,0,0));slab(m,'lowerleg.*','brown',(lx,.62,.25),(.075,.19,.03),(4,0,0))
    for s in(1,-1):slab(m,'lowerleg.*','slats2',(lx+s*.27,.75,.02),(.03,.2,.12),(0,0,s*2),(1,.8));bolt(m,'lowerleg.*',(lx+s*.28,.36,.02),(s,0,0),.07,'green',1.5)
    P=[]  # (the barred shield over each knee)
    for v_,w in((0,.2),(.18,.24),(.6,.235),(1,.17)):P.append([(lx+np.sin(a)*w,1.3-.55*v_,.02+np.cos(a)*(w+.12)) for a in np.linspace(-1.25,1.25,7)])
    m.sheet('lowerleg.*','grille',P[::-1],step=(8,4),thick=.05,rim=None);m.tube('lowerleg.*','brown',[(x,y_+.01,z) for x,y_,z in P[0]],[.03]*7,5,smooth=1);m.tube('lowerleg.*','brown',[(x,y_-.0-.05*np.cos((x-lx)*9),z) for x,y_,z in P[-1]],[.035]*7,5,smooth=1)
    loft(m,'foot.*','brown',[oct_((lx,.12,.05),.26,.3),oct_((lx,.2,.02),.29,.3),oct_((lx,.27,0),.24,.26)],28)
    loft(m,'foot.*','stone',[oct_((lx,0,.12),.27,.38,.35),oct_((lx,.06,.1),.28,.36,.35),oct_((lx,.17,.0),.2,.24,.4)],28)
    for i in(-1,0,1):loft(m,'foot.*','stone',[oct_((lx+i*.17,0,.42),.085,.15),oct_((lx+i*.17,.07,.4),.08,.12),oct_((lx+i*.13,.15,.26),.05,.05)],28)
    RUNE=[[(0,.72),(.35,.68),(.62,.5),(.35,.32),(0,.28)],[(0,.72),(0,.28)],[(0,.5),(.33,.35)],[(0,.6),(.2,.5)]]
    def rune(c):
        x,yy=(c.uv.T-.5)*2.05;r=np.hypot(x,yy);o=plated('30221e','150e0c',None,5)(c);d=np.minimum(abs(r-.78),9)
        for (ax,ay),(bx,by) in(((0,-.62),(0,.62)),((-.45,.25),(.45,.25)),((0,.25),(.42,-.35)),((0,.25),(-.42,-.35)),((-.42,-.35),(.42,-.35))):h=clip(((x-ax)*(bx-ax)+(yy-ay)*(by-ay))/((bx-ax)**2+(by-ay)**2),0,1);d=np.minimum(d,np.hypot(x-ax-h*(bx-ax),yy-ay-h*(by-ay)))
        return mix(o,rgb('2fd8d8')[None],sm(.075,.045,d))
    m.coat('xt',gold=plated('6e4a16','2a1806','241204',2.4),goldw=plated('67420f','2c1608','2a1406',2.0),goldb=plated('4f2c12','260f08','1a0a05',3),brown=plated('38261f','120b08',None,3),green=plated('2b372d','0e1510',None,3),hose=bands('2c3c30','141d16',16,.6,.3),slats=bars('4f2e12','1c0c06',7,1),slats2=bars('42240f','1a0a06',4,1),wheel=curls(plated('4a4a3a','1a1a14',None,3),'33180c',[[(x,0),(x,1)] for x in np.linspace(0,1,6)]+[[(0,.5),(1,.5)]],.03,.8),
      lamp=glowing('24a4ac','8eeef2',12),bowl=glowing('4fb4cc','e0fcff',7),bluehalo=flat('1c3352'),aura=flat('0c3a40'),spear=flat('1a9486'),teal=glowing('07463a','0f6e5c',8),greenlit=glowing('213628','47684e',5),grille=bars('45332b','060a08',6,0,.45),stone=stone('3a473a','1c241e',5),bolt=metal('4a3a30','14100c'),rune=rune)
    m.kind(lamp='glow',bowl='glow',spear='glow',teal='glow',aura='halo',bluehalo='halo');m.fine(head=1.7);return m
def poly(n,r,a0=0):return[(np.sin(a+a0)*r,np.cos(a+a0)*r) for a in np.linspace(0,2*PI,n+1)[:-1]]
def dial(a,d,lit,rings=((.62,.02),),spokes=6,studs=12,hub=None):
    """a wheel's face: dark plate, rings and dashes that burn, studs round it"""
    g=plated(a,d,None,4,.6);L=rgb(lit);A=rgb(a)
    def f(c):
        o=g(c);x,y=((c.uv-.5)*2).T;r=np.hypot(x,y);t=np.arctan2(x,y)/(2*PI)
        for q,w in rings:o=mix(o,rgb(d)[None]*.6,sm(w*3.5,w*1.8,abs(r-q)));o=mix(o,L[None],sm(w*1.3,w*.5,abs(r-q)))
        if spokes:z=abs((t*spokes)%1-.5)/spokes*2*PI*r;o=mix(o,L[None],sm(.022,.01,z)*sm(.6,.62,r)*sm(.82,.8,r))
        if studs:
            z=np.hypot((((t*studs)%1)-.5)/studs*2*PI*r,r-.42);o=mix(o,rgb(d)[None]*.6,sm(.06,.045,z));o=mix(o,clip(A*1.9+.08,0,1)[None],sm(.042,.03,z))
        return o
    return f
def studded(p,n=12,at=.88,r=.04,a='8a8272'):
    """a rim with screws set round it (a lathe's band: u round, v across)"""
    def f(c):o=p(c);z=np.hypot((((c.uv[:,0]*n)%1)-.5)/n*6.3,(c.uv[:,1]-at)*1.);o=mix(o,rgb('140c06')[None],sm(r*1.5,r*1.2,z));return mix(o,rgb(a)[None],sm(r*1.1,r*.8,z))
    return f
@boss('leviathan')
def leviathan():
    m=Mould('leviathan',tris=500,tex=1024,res=60);m.shift({'wheelb.*':(.0,.0,-.55),'wheela.*':(-.05,0,0)})
    # four wheels: broad treads between two gilt rims, a dark face with a ring of fire
    for b,r in(('wheela.*',.98),('wheelb.*',.86)):
        c=V(*m.at_(b.replace('*','l')));B=base((1,0,0));m.lathe(b,'tread',[(r*.86,-.3),(r*.9,-.29),(r*.9,.29),(r*.86,.3)],c,B,12,crease=20)
        for s in(1,-1):
            m.lathe(b,'rim',[(r*.7,.13*s+.16*s),(r*.97,.13*s+.13*s),(r,.24*s+.05*s),(r*.985,.36*s+.02*s),(r*.72,.4*s),(r*.68,.33*s)][::s],c,B,12,crease=20)
        m.plate(b,'dial',poly(12,r*.73),c+V(.36,0,0),(0,90,0),thick=.03,bevel=.2);m.lathe(b,'gold',[(.17,0),(.17,.05),(.12,.08),(.07,.08),(.06,.12),(0,.13)],c+V(.37,0,0),B,10,crease=30)
    # the hull
    loft(m,'hips','iron',[oct_((0,.3,-.4),.72,1.9,.12),oct_((0,1.1,-.4),.74,1.95,.12),oct_((0,1.75,-.5),.66,1.7,.2),oct_((0,1.95,-.7),.5,1.2,.3)],28)
    for s in(1,-1):loft(m,'hips','gold',[oct_((s*.95,1.45,-.35),.2,.85),oct_((s*.95,1.78,-.35),.16,.75)],28);slab(m,'hips','gold',(s*1.0,.75,-.45),(.12,.45,.16));slab(m,'hips','ember',(s*1.12,.85,-.45),(.03,.1,.09))
    # the prow: a plough with a keel, grey above, gilt and riveted below; a small one before each wheel
    m.sheet('hips','prow',[[(x,y,z) for x,y,z in((-.82,1.2,1.3),(-.42,1.42,1.5),(0,1.86,1.6),(.42,1.42,1.5),(.82,1.2,1.3))],[(-.84,.95,1.45),(-.45,.98,1.72),(0,1.02,1.95),(.45,.98,1.72),(.84,.95,1.45)]],step=(8,2),thick=.12)
    m.sheet('hips','plough',[[(-.72,.5,1.62),(-.38,.76,1.86),(0,1.06,2.05),(.38,.76,1.86),(.72,.5,1.62)],[(-.86,.04,1.78),(-.45,.02,2.02),(0,.0,2.28),(.45,.02,2.02),(.86,.04,1.78)]],step=(8,2),thick=.1)
    slab(m,'hips','gold',(0,1.86,1.42),(.16,.07,.2),(20,45,0));m.tube('hips','gold',[(0,1.88,1.56),(0,1.04,2.06),(0,.03,2.3)],[.04,.05,.05],5,smooth=1)
    m.sheet('hips','prow',[[(.86,.95,1.6),(1.1,1.02,1.74),(1.4,.62,1.62)],[(.84,.45,1.72),(1.1,.5,1.9),(1.46,.3,1.7)]],both=True,step=(4,1),thick=.1);m.sheet('hips','plough',[[(.84,.5,1.72),(1.08,.5,1.9),(1.42,.32,1.72)],[(.84,.03,1.8),(1.12,.0,2.02),(1.52,.03,1.76)]],both=True,step=(4,1),thick=.1)
    for x,y,z in((.42,.95,1.8),(1.12,.72,1.9)):m.lathe('hips','iron',[(.17,-.05),(.15,.08),(.09,.1),(.05,.02)],(x,y,z),base((.25,.45,1)),5,True,20)
    # its brow: vents that burn, headlights
    loft(m,'hips','gold',[oct_((0,1.64,1.05),.8,.25),oct_((0,1.72,1.02),.82,.26),oct_((0,1.86,.95),.8,.22)],28)
    for x in(-.52,0,.52):slab(m,'hips','vent',(x,1.8,1.17+.04*(x==0)),(.2,.045,.05),(-12,x*18,0))
    for x,y,r in((.42,1.52,.085),(.6,1.44,.06),(.34,1.38,.05)):m.ball('hips','lamp',(x,y,1.42-x*.35),(r,r,r*.8),both=True,n=7)
    # the bar over it, joint to joint, its two grilles; the rods that drive the wheels
    slab(m,'gun','iron',(0,2.08,.72),(1.3,.1,.13));loft(m,'gun','iron',[oct_((0,1.95,.45),.42,.5),oct_((0,2.2,.45),.4,.46),oct_((0,2.4,.38),.26,.3)],28);slab(m,'gun','gold',(0,2.08,.86),(.3,.07,.02))
    for s in(1,-1):
        slab(m,'gun','goldp',(s*.74,2.1,.83),(.3,.085,.05),(0,0,s*4));loft(m,'gun','iron',[oct_((s*1.18,2.0,.9),.1,.22,.2),oct_((s*1.18,2.15,.9),.13,.24,.2),oct_((s*1.18,2.46,.82),.09,.16,.2)],28);slab(m,'gun','vent4',(s*1.18,2.22,1.12),(.085,.19,.03),(-14,0,0))
        m.tube('gun','goldp',[(s*.55,2.05,.8),(s*.85,2.2,.2),(s*.6,2.12,-.4)],[.07,.08,.05],4,.6,smooth=1)
    j=V(1.6,2.12,.98);m.lathe('hips','gold',[(.3,-.18),(.36,-.14),(.36,.12),(.3,.18)],j,base((1,0,0)),6,True,20);m.plate('hips','joint',poly(6,.3),j+V(.18,0,0),(0,90,0),thick=.03,both=True);m.lathe('hips','iron',[(.14,0),(.14,.06),(.1,.09),(0,.09)],j+V(.18,0,0),base((1,0,0)),8,True,25)
    e=V(1.62,.76,.94);k_=V(1.62,1.74,.3)
    m.tube('hips','rod',[j+V(.02,-.3,.12),j+V(.02,-.85,.2),e+V(0,.1,.02)],[.1,.1,.085],4,.7,up=(1,0,0),smooth=1,both=True);m.tube('hips','rod2',[e,k_],[.075,.07],4,.8,up=(1,0,0),smooth=1,both=True)
    m.lathe('hips','iron',[(.2,-.1),(.24,-.05),(.24,.08),(.2,.12)],e,base((1,0,0)),6,True,20);m.plate('hips','joint',poly(6,.2),e+V(.125,0,0),(0,90,0),thick=.03,both=True);m.lathe('hips','iron',[(.2,-.12),(.24,-.06),(.24,.08),(.18,.13),(0,.1)],k_,base((1,0,0)),6,True,20);m.tube('hips','iron',[k_,k_+V(-.5,0,-.1)],[.1,.12],6,both=True,smooth=1)
    # the two great drums, a face cast in fire on each
    c=V(1.5,1.62,-.92);B=base(nrm(V(1,.04,.0)))
    m.lathe('hips','drum',[(.6,-.42),(.72,-.4),(.72,.02)],c,B,8,True,20);m.lathe('hips','rim',[(.74,-.04),(.84,.02),(.84,.2),(.74,.27),(.58,.28),(.56,.2)],c,B,8,True,20);m.plate('hips','seal',poly(8,.62),c+V(.22,0,0),(0,90,0),thick=.03,both=True);m.ball('hips','glare',c+V(.25,0,0),(.2,.7,.7),both=True,n=8)
    for a in(-.9,0,.9):slab(m,'hips','ember',c+V(-.2,np.cos(a)*.7,np.sin(a)*.7),(.1,.03,.13),(np.degrees(a),0,0),both=True)
    # behind: the hatch, its coils, the pipes
    loft(m,'hips','iron',[oct_((0,1.7,-1.9),.62,.35),oct_((0,2.1,-1.95),.58,.33),oct_((0,2.42,-1.75),.4,.25)],28);m.plate('hips','iron',[(-.6,-.8),(.6,-.8),(.62,.55),(.42,.75),(-.42,.75),(-.62,.55)],(0,1.12,-2.36),(0,180,0),thick=.1);m.plate('hips','hatch',[(-.36,-.62),(.36,-.62),(.48,.2),(.36,.52),(-.36,.52),(-.48,.2)],(0,1.05,-2.45),(0,180,0),thick=.1);slab(m,'hips','grate',(0,1.36,-2.51),(.24,.13,.03));m.tube('hips','iron',[(-.12,1.12,-2.52),(-.1,1.1,-2.58),(.1,1.1,-2.58),(.12,1.12,-2.52)],[.03]*4,5,smooth=1)
    for s in(1,-1):
        m.tube('hips','coil',[(s*.2,1.98,-2.3),(s*.24,1.9,-2.38),(s*.42,1.88,-2.36)],[.045]*3,5,smooth=1);slab(m,'hips','ember',(s*.21,2.02,-2.3),(.05,.06,.03))
        for (x,z),(X,Y,Z),r in(((.72,-1.75),(1.12,2.5,-2.5),.15),((.55,-1.95),(.72,2.42,-2.62),.11)):m.tube('hips','iron',[(s*x*.8,1.5,z+.3),(s*x,1.55,z),(s*x*1.1,1.75,z-.2)],[r*.8,r*1.1,r*.95],6,smooth=1);m.tube('hips','pipe',[(s*x*1.1,1.75,z-.2),(s*X,Y,Z)],[r*.85,r],7,smooth=1);m.lathe('hips','iron',[(r*1.1,-.06),(r*1.2,0),(r*.7,.02),(r*.6,-.2)],(s*X,Y,Z),base((s*(X-x*1.1),Y-1.75,Z-z+.2)),7,crease=30)
        for z in(.1,-.1):bolt(m,'gun',(s*.2,2.4,z+.3),(0,1,0),.05,'iron',2)
    def seal(c):
        x,y=((c.uv-.5)*2).T;x=abs(x);r=np.hypot(x,y);o=mix(rgb('ffc030')[None],rgb('d03806')[None],sm(.05,.95,np.hypot(x,y-.12)));P=V(0,0,0)
        for l in([(0,.6),(.22,.62),(.42,.5),(.34,.34),(.2,.4)],[(.25,.2),(.5,.28),(.7,.1),(.62,-.15),(.48,-.08)],[(.0,-.1),(.16,-.18),(.2,-.36),(.05,-.44)],[(.12,.12),(.24,.2),(.36,.1)],[(.1,-.55),(.3,-.5),(.4,-.7)],[(0,.2),(.07,0),(.0,-.1)]):
            Q=curve(np.array(l,float),4);d=np.full(len(x),9.)
            for a,b in zip(Q[:-1],Q[1:]):ab=b-a;h=clip(((x-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab+1e-12),0,1);d=np.minimum(d,np.hypot(x-a[0]-h*ab[0],y-a[1]-h*ab[1]))
            o=mix(o,rgb('a02a06')[None],sm(.045,.02,d)*.8);o=mix(o,rgb('ffd860')[None],sm(.02,.0,abs(d-.05))*.35)
        return o
    G=plated('6f4c14','2a1806','1e1004',2.4);S=plated('3c3b36','121210','0a0a08',2.2)
    m.coat('leviathan',gold=G,rim=studded(plated('6f4c14','2a1806',None,1.2,.4),12,.5,.05),iron=S,goldp=curls(G,'2a1806',[[(0,.08),(1,.08)],[(0,.92),(1,.92)]],.05,.8,False),prow=curls(S,'161614',[[(.2,.35),(.35,.2),(.55,.3),(.5,.5),(.38,.45)],[(.0,.97),(1,.97)],[(.9,.0),(.9,1)]],.02,.8),plough=studded(plated('6a4712','241404',None,1.6),14,.13,.035),tread=bars('2e2d2a','0c0b0a',12,0,.25),dial=dial('2a2926','0c0b0a','ff7a1e'),joint=dial('5a2208','1c0a04','ff6a1a',((.75,.05),),0,6),rod=curls(S,'6a6a62',[[(.3,.1),(.6,.2),(.3,.32),(.6,.45),(.3,.6),(.6,.75)]],.05,.7),rod2=bars('6a6860','141412',9,1,.4),drum=bars('3a3830','120e0a',16,0,.3),
      seal=seal,hatch=curls(G,'2a1606',[[(.0,.42),(.2,.3),(.45,.2),(.6,.34),(.45,.46),(.36,.36)],[(0,.3),(.25,.08)],[(.0,.6),(.7,.6)],[(.85,.05),(.95,.7),(.8,.95),(0,.96)]],.035,.9),grate=bars('504e46','080706',7,0,.5),coil=metal('7a5a1e','2a1a08'),pipe=lambda c:mix(S(c),rgb('050504')[None],sm(.3,.2,np.hypot((c.uv[:,0]*6)%1-.5,((c.uv[:,1]*6+.5*np.floor(c.uv[:,0]*6))%1-.5)))),
      ember=glowing('d84a0a','ffa040',8),vent=bars('ff8a28','7a2408',3,0,.12),vent4=bars('ff8a28','2a1208',5,1,.35),lamp=glowing('d8a8a0','fff0ea',8),glare=flat('4a1a04'))
    m.kind(ember='glow',vent='glow',vent4='glow',lamp='glow',seal='glow',glare='halo');return m
