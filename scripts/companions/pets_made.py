"""Made things: robots, clockwork animals, a walking bomb, and what's enchanted (a broom, a skull, a fetish, a spirit, a snowman)"""
from petkit import *
from petkit import _face,_flatn
# ---- a workshop's helpers
def iron(a,d=None,k=.5,lit=.5,rust=None):
    """painted metal: worn plate with a hand-laid light on it, bright above and dark below, and a soft gleam here and there"""
    b=metal(a,d,rust,k);A=rgb(a);h=clip(A*1.55+.1,0,1);D=A*.3 if d is None else rgb(d)
    def f(c):
        o=b(c);n=fbm(c.P/c.S*6+2.7,2);y=c.N[:,1]*.75+c.N[:,2]*.25+(n-.5)*1.1;o=mix(o,D[None],sm(.05,-.95,y)*.6);g=sm(.52,.74,fbm((c.P/c.S)@np.array([[7,2,0],[-6,2,0],[0,2,7]])+4,2));return mix(o,h[None],clip(g*lit*sm(-.5,.4,y)+lit*.4*sm(.55,1.1,y),0,.8))
    return f
def aim(a,b):d=nrm(V(*b)-V(*a));return(np.degrees(np.arctan2(d[2],d[1])),0,np.degrees(np.arcsin(-d[0])))
def turned(p,part,m,a,b,prof,n=10,both=False,squash=(1,1),crease=30):
    """a lathe from a up to b (a the lower): `prof` [(radius, share of the way)...]"""
    l=np.linalg.norm(V(*b)-V(*a));p.lathe(part,m,[(r,y*l) for r,y in prof],a,aim(a,b),n,both,crease,squash)
def rod(p,part,m,a,b,r,n=8,both=False):turned(p,part,m,a,b,[(0,0),(r,0),(r,1),(0,1)],n,both)
def wheel(p,part,m,c,r,half,n=10,both=False,axis=(0,0,90),dish=.75):
    """a disc on its side, its axle along X (or as `axis` turns Y)"""
    p.lathe(part,m,[(0,-half),(r*dish,-half),(r,-half*.55),(r,half*.55),(r*dish,half),(0,half)],c,axis,n,both,30)
def ring(p,part,m,c,R,r,u=(1,0,0),w=(0,1,0),n=12,k=6,both=False,flat=1.):
    u,w=V(*u),V(*w);p.tube(part,m,[V(*c)+R*(np.cos(a)*u+np.sin(a)*w) for a in np.linspace(0,2*PI,n+1)],r,k,flat,up=tuple(np.cross(u,w)),both=both,smooth=1,cap=False)
def facets(p,part,verts,faces,mid,both=True):
    """a body of flat plates: corners by name, plates (their corners, their paint), each turned away from `mid`; `both`: its other half too"""
    by={}
    for q,m in faces:by.setdefault(m,[]).append(q.split() if isinstance(q,str) else q)
    for m,l in by.items():
        def make(l=l):
            v=[];uv=[];f=[]
            for q in l:
                P=np.array([verts[k] if isinstance(k,str) else k for k in q],float);nn=np.cross(P[1]-P[0],P[2]-P[0])
                if nn@(P.mean(0)-V(*mid))<0:P=P[::-1];nn=-nn
                x=nrm(np.cross((0,1,0),nn) if abs(nrm(nn)[1])<.95 else V(1,0,0));y=np.cross(nrm(nn),x);w=np.stack([P@x,P@y],1);w=(w-w.min(0))/(np.ptp(w,0)+1e-9);o=len(v);v+=list(P);uv+=list(w);f+=[(o,o+i,o+i+1) for i in range(1,len(P)-1)]
            v,f=np.array(v),np.array(f);return _face(v,_flatn(v,f),f,np.array(uv),None,1.,None)
        p._hard(part,m,both,make)
def beads(p,part,segs,r,m='seam'):
    """the same trims raised: a flattened bead along each edge"""
    for s in segs:p.tube(part,m,s,r,5,.7,up=(.3,.9,.3),both=any(abs(V(*x)[0])>1e-6 for x in s),smooth=1,cap=False)
def seams(p,segs,w,col,mats,dark='17120e',only=None,k=.95):
    """trims along the plates' edges: a bright strip with a dark line each side"""
    a=rgb(col)
    def f(c,o):
        m=c.m(*mats)
        if not m.any():return o
        d=np.zeros(len(o));e=d.copy();h=d.copy()
        for s in segs:d=np.maximum(d,line(c,s,w));e=np.maximum(np.maximum(e,line(c,s,w*1.45)),line(c,s,w*3.2)*.4);h=np.maximum(h,line(c,[V(*x)+V(0,w*.25,0) for x in s],w*.35))
        g=(.72+.5*fbm(c.P*V(38,38,38),2))[:,None];o=mix(o,rgb(dark)[None],e*m*.8);o=mix(o,a[None]*g,d*m*k);return mix(o,clip(a*1.35+.1,0,1)[None],h*m*.4)
    p.over(f,only)
def bolts(p,pts,r,mats,col='c8ccd0',both=True,only=None):
    a=rgb(col)
    def f(c,o):
        m=c.m(*mats)
        for q in pts:o=mix(o,a[None]*.18,spot(c,q,r*1.5,both,.25)*m);o=mix(o,a[None]*.75,spot(c,q,r,both,.25)*m);o=mix(o,clip(a*1.25,0,1)[None],spot(c,V(*q)+V(0,r*.35,0),r*.5,both,.5)*m)
        return o
    p.over(f,only)
def cut(base,ink,at,half,vs,w,rim=None):
    """slots across something turned: round `at` (0 front, .25 outside), `half` that wide each way, at the shares `vs` of its length, each `w` deep"""
    b=base if callable(base) else flat(base);i=rgb(ink);r=rgb(rim) if rim is not None else None
    def f(c):
        o=b(c);u=abs((c.uv[:,0]-at+.5)%1-.5)
        for v in vs:
            y=abs(c.uv[:,1]-v+w*1.2*(u/half)**2);
            if r is not None:o=mix(o,r[None],sm(half*1.25,half*1.1,u)*sm(w*1.9,w*1.5,y)*.8)
            o=mix(o,i[None],sm(half*1.05,half*.92,u)*sm(w*1.05,w*.85,y))
        return o
    return f
def panel(a,line='2a1c10',lit=None,edge=.09,k=.4):
    """a plate with a sunk line inside its edge and worn bright corners"""
    b=iron(a,None if line=='2a1c10' else line,k);l=rgb(line);h=clip(rgb(a)*1.45+.05,0,1) if lit is None else rgb(lit)
    def f(c):
        o=b(c);e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(c.uv[:,1],1-c.uv[:,1]));o=mix(o,h[None],sm(edge*.8,edge*.2,e)*.65);return mix(o,l[None],sm(edge*.35,edge*.1,abs(e-edge*1.2))*.75)
    return f
def bolt(p,part,m,at,way,r,both=False):
    d=nrm(V(*way));p.lathe(part,m,[(r,0),(r*.7,r*.7),(0,r*.8)],V(*at)-d*r*.1,aim((0,0,0),d) if abs(d[1])<.99 or d[1]>0 else (180,0,0),5,both,20)
# ---- Lil' Smoky's kin: the rocket bots
def _bot(name,tanks=False):
    p=Pet(name,1250 if not tanks else 700,res=72)
    p.bone('hips',(0,.4,0));p.bone('chest',(0,.46,0),'hips');p.bone('head',(0,.72,.01),'chest');p.bone('arm*',(.31,.63,0),'chest');p.bone('fore*',(.325,.49,.0),'arm*');p.bone('leg*',(.125,.4,0),'hips');p.bone('foot*',(.125,.16,0),'leg*');p.bone('key',(0,.6,-.14),'chest')
    # head: a drum on its side, an eye let into it, a bent aerial
    p.lathe('head','gold',[(.074,-.105),(.082,-.1),(.082,.1),(.074,.105)],(0,.79,.02),(0,0,90),12);wheel(p,'head','steel',(.125,.79,.02),.098,.026,8,True,dish=.86);wheel(p,'head','amber',(.158,.79,.02),.052,.026,8,True)
    p.box('head','steel',(0,.873,.0),(.05,.018,.05),taper=(.7,.7));ring(p,'head','steel',(0,.822,.106),.062,.017,(1,0,0),(0,.94,.34),8,6);p.lathe('head','steel',[(.066,-.05),(.064,0),(.052,.012)],(0,.82,.1),(70,0,0),8);p.ball('head','eye',(0,.823,.112),(.052,.052,.022),look=(0,.34,1),n=12)
    p.tube('head','steel',[(-.02,.88,-.01),(-.055,.925,-.015),(-.075,.935,-.015),(-.15,.985,-.02)],[.013,.011,.009,.006],6,smooth=1);p.ball('head','lamp',(-.157,.99,-.02),(.022,.022,.022),n=8)
    rod(p,'chest','rod',(0,.68,.01),(0,.78,.01),.017);wheel(p,'chest','steel',(0,.7,.01),.04,.012,8,axis=(0,0,0))
    # chest: a tub of plates, gold before and red about
    b=[('T0',(0,.705,.115)),('T1',(.1,.705,.115)),('T2',(.165,.69,.05)),('T3',(.165,.69,-.07)),('T4',(.09,.7,-.125)),('T5',(0,.7,-.13)),('M0',(0,.655,.165)),('M1',(.105,.65,.16)),('M2',(.21,.63,.06)),('M3',(.21,.63,-.08)),('M4',(.11,.62,-.16)),('M5',(0,.62,-.165)),('L0',(0,.555,.17)),('L1',(.085,.555,.165)),('L2',(.195,.55,.06)),('L3',(.195,.55,-.07)),('L4',(.1,.54,-.15)),('L5',(0,.54,-.155)),('B0',(0,.455,.09)),('B1',(.06,.455,.09)),('B2',(.115,.465,.035)),('B3',(.115,.465,-.05)),('B4',(.06,.46,-.09)),('B5',(0,.46,-.095)),('C',(0,.705,0)),('D',(0,.455,0))]
    v=dict(b);A=[('T0 T1 M1 M0','front'),('T1 T2 M2 M1','side'),('T2 T3 M3 M2','side'),('T3 T4 M4 M3','side'),('T4 T5 M5 M4','back'),('M0 M1 L1 L0','front'),('M1 M2 L2 L1','side'),('M2 M3 L3 L2','side'),('M3 M4 L4 L3','side'),('M4 M5 L5 L4','back'),('L0 L1 B1 B0','side'),('L1 L2 B2 B1','side'),('L2 L3 B3 B2','side'),('L3 L4 B4 B3','side'),('L4 L5 B5 B4','side'),('C T0 T1 T2 T3 T4 T5','deck'),('D B0 B1 B2 B3 B4 B5','deck')];facets(p,'chest',v,A,(0,.58,0))
    p.over(lambda c,o:shadeby(o,clip(sum(line(c,[(0,y,-.2),(.1,y+.05,-.2),(.2,y+.06,-.1)],.007) for y in(.52,.575,.63))*(c.P[:,2]<-.1),0,1)*c.m('back','side'),.7))
    # the plate before: a breast ridge, two vents, a chin
    p.plate('chest','front',[(-.085,.05),(.085,.05),(.095,-.005),(.05,-.065),(-.05,-.065),(-.095,-.005)],(0,.612,.163),(-2,0,0),.022);p.plate('chest','boss',[(-.035,.02),(.035,.02),(.022,-.03),(-.022,-.03)],(0,.6,.176),(-2,0,0),.02)
    for x in(.045,.066):p.box('chest','slot',(x,.677,.144),(.007,.012,.006),(-38,0,0),both=True)
    p.box('chest','side',(.148,.6,.122),(.034,.04,.012),(3,50,0),both=True);p.box('chest','side',(.0,.505,.128),(.05,.03,.012),(38,0,0),taper=(1.5,1))
    # hips: an axle with two hubs; legs: pistons into boots
    rod(p,'hips','steel',(0,.4,.0),(0,.47,0),.02);p.lathe('hips','steel',[(.0,-.15),(.024,-.15),(.024,.15),(0,.15)],(0,.4,0),(0,0,90),8);p.box('hips','steel',(0,.4,0),(.05,.026,.036));wheel(p,'leg*','steel',(.13,.4,0),.048,.036,8,dish=.86);wheel(p,'leg*','amber',(.168,.4,0),.034,.014,8)
    rod(p,'leg*','rod',(.118,.17,.012),(.118,.39,.0),.0145);rod(p,'leg*','rod',(.142,.17,-.03),(.142,.37,-.0),.0095);wheel(p,'leg*','steel',(.12,.225,.008),.026,.012,8,axis=(0,0,0))
    p.box('foot*','sole',(.128,.047,.055),(.097,.045,.185),taper=(.74,.6),lean=(0,-.05));p.box('foot*','under',(.128,.012,.055),(.101,.011,.192));p.plate('foot*','trim',[(-.07,-.03),(0,-.012),(.07,-.03),(.062,.02),(0,.042),(-.062,.02)],(.128,.085,.165),(-52,0,0),.014)
    p.box('foot*','gold',(.128,.128,-.005),(.078,.052,.085),taper=(.72,.7));p.plate('foot*','gold',[(-.088,-.06),(-.045,-.028),(0,-.012),(.045,-.028),(.088,-.06),(.08,.02),(0,.075),(-.08,.02)],(.128,.158,.098),(-20,0,0),.026);p.plate('foot*','side',[(-.06,-.045),(0,-.012),(.06,-.045),(.052,-.004),(0,.03),(-.052,-.004)],(.128,.132,.13),(-28,0,0),.018)
    p.plate('foot*','trim',[(-.05,-.03),(.05,-.03),(.07,.02),(0,.06),(-.07,.02)],(.128,.125,-.1),(20,180,0),.022);p.plate('foot*','trim',[(-.075,-.03),(.09,-.045),(.05,.03),(-.05,.03)],(.214,.105,.0),(0,90,0),.016)
    # arms: a bolted box, a ball, a great sleeve with slots, a cuff plate, a red fist
    rod(p,'chest','rod',(.27,.625,0),(.17,.62,0),.015,both=True);p.box('arm*','box',(.31,.618,0),(.076,.082,.083));p.box('arm*','steel',(.31,.71,0),(.07,.017,.074),taper=(.6,.66));p.box('arm*','steel',(.31,.535,0),(.05,.014,.05),taper=(1.25,1.25));p.plate('arm*','boss',[(-.045,-.035),(.045,-.035),(.045,.035),(-.045,.035)],(.31,.62,.084),(0,0,0),.014)
    p.box('arm*','boss',(.31,.655,.0),(.082,.011,.05));p.ball('arm*','lamp',(.386,.622,.0),(.017,.022,.022),n=8)
    for y in(-.05,.05):
        for z in(-.05,.05):bolt(p,'arm*','bolt',(.386,.618+y,z),(1,0,0),.013)
        for x in(-.045,.045):bolt(p,'arm*','bolt',(.31+x,.618+y,-.083),(0,0,-1),.013)
    wheel(p,'fore*','rod',(.322,.49,.005),.029,.034,8);wheel(p,'fore*','steel',(.322,.49,.005),.02,.045,8)
    lo,hi=(.372,.115,.09),(.327,.47,.012);turned(p,'fore*','sleeve',lo,hi,[(.098,.0),(.107,.07),(.105,.28),(.096,.48),(.076,.7),(.055,.88),(.036,.97),(0,1.)],10,squash=(.92,1.05))
    R=eul(aim(lo,hi));at=lambda u,y,r:V(*lo)+R@V(np.sin(u*2*PI)*r*.92,y,np.cos(u*2*PI)*r*1.05)
    p.plate('fore*','cuff',[(-.058,-.058),(.058,-.058),(.072,-.024),(.072,.04),(.052,.064),(-.052,.064),(-.072,.04),(-.072,-.024)],at(.12,.085,.106),(-8,43,0),.024,bow=.014);p.plate('fore*','cuffin',[(-.028,-.026),(.028,-.026),(.036,0),(.028,.03),(-.028,.03),(-.036,0)],at(.12,.088,.118),(-8,43,0),.014)
    for x,y in((-.043,-.036),(.043,-.036),(-.045,.036),(.045,.036)):bolt(p,'fore*','bolt',at(.12,.085,.118)+eul((-8,43,0))@V(x*1.15,y*1.15,-.004),eul((-8,43,0))@V(0,0,1),.012)
    p.skin(.006,1);f=V(*lo)+R@V(0,-.045,0)
    p.ell('fore*','fist',f+(0,.02,0),(.1,.075,.102));p.ell('fore*','fist',f+(0,-.005,.03),(.09,.06,.08))
    for i in range(4):
        z=-.066+i*.047;p.brick('fore*','fist',f+(.066,-.04,z+.014),(.036,.04,.019),(0,0,14),.008);p.brick('fore*','fist',f+(.012,-.082,z+.014),(.048,.024,.019),(0,0,-6),.008);p.brick('fore*','fist',f+(-.052,-.05,z+.014),(.02,.03,.017),(0,0,-10),.008)
    p.brick('fore*','fist',f+(-.05,-.012,.105),(.03,.045,.026),(10,0,20),.012)
    return p
def _botmoves(p,tanks):
    def idle(t):
        o=dict(chest=(1.5*S(t),0,0,0,.006*S(t),0),head=(0,16*S(t)+6*S(3*t),3*S(2*t)));o['arm*']=lambda s:(-3-4*S(t+s*.6),0,s*(2+2*S(t)));o['fore*']=lambda s:(-7+5*S(t+s),0,0);o['key']=(0,0,0) if tanks else (0,0,t*180/PI);return o
    p.clip('Idle',3.6,idle)
    def run(t):
        o=walk2(t,'leg*','arm*',30,26);o['foot*']=lambda s:(-30*S(t+(0 if s>0 else PI))+16*max(0,S(t+(0 if s>0 else PI)+PI/2)),0,0);o['fore*']=lambda s:(-22-8*S(t+(PI if s>0 else 0)),0,0)
        o['hips']=(0,5*S(t),3*S(t),0,.03*abs(S(t+PI/2))-.018,0);o['chest']=(4,-8*S(t),-3*S(t));o['head']=(-3,4*S(t),4*S(t));o['key']=(0,0,0) if tanks else(0,0,t*360/PI);return o
    p.clip('Run',.72,run)
def _lens(a,core,ink):
    """a lit lens with a grid across it"""
    a,k,i=rgb(a),rgb(core),rgb(ink)
    def f(c):x,y,z=c.L.T;o=mix(k[None],a[None],sm(.0,.75,np.hypot(x,y)));g=np.maximum(sm(.07,.035,abs(abs(x)-.24))*(abs(y)<.62),sm(.05,.03,abs(y-.05))*(abs(x)<.6));o=mix(o,i[None],g*.55);return mix(o,V(1,1,1)[None],spot_(x-.05,y-.45,.13)*.8)
    return f
def _botcoat(g,d,side,sd,steel,lens,lamp,am,key,fist,slot,cuff='7e8890'):
    G=iron(g,d,.6)
    return dict(gold=G,box=panel(g,d),front=iron(clip(rgb(g)*1.15,0,1),d,.45,.7),boss=panel(clip(rgb(g)*1.18,0,1),d,edge=.12),trim=panel(clip(rgb(g)*.94,0,1),side,edge=.1),side=panel(side,sd,edge=.05),back=iron(g,d,.6),deck=iron(steel),steel=iron(steel,k=.5),rod=metal('8c94b4',k=.4),amber=metal(am,k=.6),slot=flat(d),sole=panel(steel,'16141c',edge=.06),under=metal('1e1c26'),sleeve=cut(G,slot,.12,.13,(.36,.48,.6,.72),.028,clip(rgb(g)*1.4,0,1)),cuff=panel(cuff,'3a4048',edge=.09),cuffin=panel(clip(rgb(cuff)*1.15,0,1),'4a5058'),bolt=metal('c4c8cc'),fist=iron(fist,k=.7,lit=.35),key=iron(key,k=.7,lit=.35),eye=lens,lamp=flat(lamp,clip(rgb(lamp)*1.3+.2,0,1)))
def spot_(x,y,r):return sm(r*1.3,r*.6,np.hypot(x,y))
@pet
def comp_rocketbot():
    p=_bot('comp_rocketbot')
    # its great wind-up key
    rod(p,'key','rod',(0,.6,-.13),(0,.6001,-.27),.013)
    for y in(.084,-.084):ring(p,'key','key',(0,.6+y,-.285),.058,.024,(1,0,0),(0,1,0),10,6)
    p.box('key','key',(0,.6,-.28),(.022,.028,.02))
    p.coat('rocketbot',**_botcoat('a8621a','3c1c08','7e1614','340808','3e3e56',_lens('08a040','20f070','045020'),'ff2018','a04a10','b03028','86141a','40100c'))
    p.coat('bluerocketbot',**_botcoat('155a98','081c38','0c6a68','06302e','4a4450',_lens('d030d0','ff90ff','701070'),'f030e0','b06010','b03830','8c1a18','06302c','8c8c92'))
    p.kind(eye='glow',lamp='glow');_botmoves(p,False);return p
@pet
def comp_warbot():
    p=_bot('comp_warbot',True)
    # two great jars of fuel on its back, banded in iron
    p.bone('jar*',(.165,.4,-.17),'chest')
    rod(p,'jar*','steel',(.13,.6,-.3),(.12,.6001,-.1),.022);p.box('chest','steel',(0,.6,-.17),(.1,.05,.03))
    c=(.172,0,-.33);n=10
    p.lathe('jar*','glass',[(.14,.2),(.138,.45),(.138,.52),(.158,.76)],c,n=n);p.lathe('jar*','fuel',[(.118,.17),(.126,.265),(.09,.285),(.04,.268),(0,.29)],c,n=n)
    p.lathe('jar*','stub',[(0,.1),(.09,.105),(.14,.15)],c,n=n);p.lathe('jar*','band',[(.12,.135),(.166,.15),(.172,.2),(.158,.225),(.132,.228)],c,n=n);p.lathe('jar*','band',[(.132,.445),(.168,.45),(.172,.49),(.15,.512),(.132,.512)],c,n=n);p.lathe('jar*','band',[(.15,.735),(.186,.745),(.184,.79),(.15,.835),(.06,.845)],c,n=n);p.lathe('jar*','stub',[(.072,.835),(.07,.9),(.06,.912),(0,.912)],c,n=8)
    q=_botcoat('3e3a48','121016','584e4c','161110','262829',_lens('c8c8c4','ffffff','70706c'),'c8b8b0','5c5c5a','4c4e50','544a48','0a090c','4c5050')
    q.update(band=iron('3c4040','101212',.5,.55),stub=iron('8c908c','2a2c2c',.4,.7),glass=lambda c:mix(rgb('8ca0a8')[None],rgb('e4ecf0')[None],clip(sm(.05,.02,abs(c.uv[:,0]%.25-.1))*.8+sm(.03,.0,abs(c.uv[:,0]%.25-.16))*.5,0,1)),fuel=lambda c:mix(rgb('9c94b8')[None],rgb('e8e4f4')[None],clip(sm(.35,.7,fbm(c.P*22))+sm(.225,.24,c.P[:,1])*.6,0,1)),front=iron('5c5666','18161e',.45,.9));p.coat('warbot',**q);p.kind(eye='glow',glass='clear')
    _botmoves(p,True);return p
# ---- the clockwork hen, and the same with two rockets strapped to her
def _hen(name,rocket=False):
    p=Pet(name,600,res=60)
    v=dict(A=(0,.875,.11),Ab=(.03,.865,.10),B=(0,.815,.27),Bs=(.05,.80,.235),K=(0,.785,.30),Ks=(.058,.755,.258),T=(0,.665,.365),J=(.082,.72,.17),Jk=(.098,.70,.115),Ju=(.03,.69,.235),Ju0=(0,.69,.24),
        N=(0,.665,.235),Nf=(.05,.665,.225),Ns=(.105,.66,.14),Nb=(.055,.68,.075),Nm=(0,.70,.055),C=(0,.395,.315),W=(.29,.39,.12),D=(0,.52,.02),Ds=(.07,.51,.01),Rs=(.12,.43,-.27),R=(0,.45,-.32),K0=(0,.27,-.19),Kb=(.15,.28,-.19),Q=(0,.2,.13),Pf=(.165,.115,.07),Pb=(.165,.115,-.13),Pi=(.045,.115,-.11),Pj=(.045,.115,.08),Qb=(0,.2,-.13),X=(.18,.235,.1),Xb=(.185,.235,-.14))
    hd=[('A Ab Bs B','helm'),('Ab Jk Bs','helm'),('B Bs Ks K','beak'),('Bs Jk J Ks','cheek'),('K Ks T','beak'),('Ks Ju T','beak'),('Ks J Ju','cheek'),('Ju Ju0 T','beak'),('Ju Ju0 N Nf','under'),('J Ju Nf Ns','under'),('A Ab Nb Nm','ribs'),('Ab Jk Nb','ribs'),('Jk J Ns','ribs'),('Jk Ns Nb','ribs')]
    bd=[('N Nf C','plate'),('Nf W C','plate'),('Nf Ns W','plate'),('Ns Nb Ds','plate'),('Ns Ds W','plate'),('Nb Nm D Ds','plate'),('Ds D R Rs','plate'),('Ds Rs W','plate'),('C W X','lower'),('C X Q','lower'),('Q X Pf Pj','cuff'),('W X Xb','lower'),('W Xb Kb','ribs'),('X Xb Pb Pf','cuff'),('W Rs Kb','ribs'),('Rs R K0 Kb','plate'),('K0 Kb Xb Qb','plate'),('Qb Xb Pb Pi','cuff'),('Q Pj Pi Qb','under'),('Pj Pf Pb Pi','under')]
    p.bone('hips',(0,.25,0));p.bone('chest',(0,.4,0),'hips');p.bone('head',(0,.68,.12),'chest');p.bone('leg*',(.075,.15,-.02),'hips');p.bone('foot*',(.075,.04,-.02),'leg*');p.bone('tail',(0,.43,-.26),'hips');p.bone('wing*',(.14,.5,.03),'chest');p.bone('drop*',(.09,.7,.14),'head')
    facets(p,'head',v,hd,(0,.74,.17));facets(p,'chest',v,bd,(0,.36,.0));V_=lambda s_:[v[k] for k in s_.split()]
    gold=[V_(x) for x in('A B K','Ab Bs Jk','B Bs Ks J','K Ks J','N Nf Ns Nb Nm','N C W Ns','Nb Ds','D Ds W','R Rs W','Rs Kb','C X','W X','W Xb','W Kb','C W','X Xb','Q X','Kb Xb','R Rs','K0 Kb','Qb Xb')]
    p.over(_henink);beads(p,'head',[V_('Bs Ks J')],.006);beads(p,'chest',gold[4:],.0095);seams(p,gold[:4],.0065,'b06a20',('helm','brow','cheek','ribs'));seams(p,gold[4:],.0115,'b06a20',('helm','brow','cheek','plate','lower','cuff','ribs','beak'))
    bolts(p,[(.05,.48,.27),(.17,.45,.18),(.09,.6,.18),(.11,.31,.2),(.17,.33,.05),(.1,.135,.08),(.165,.15,0),(.165,.16,-.08),(.04,.5,-.12),(.09,.46,-.2),(.09,.35,-.25)],.0085,('plate','lower','cuff'),'b8b4a8')
    p.ball('head','eye',(.072,.795,.19),(.03,.023,.016),look=(.86,.32,.42),both=True,n=10);p.box('head','brow',(.066,.829,.2),(.008,.007,.045),(18,24,-20),both=True)
    cb=[(-.10,.0),(-.105,.05),(-.115,.115),(-.07,.092),(-.045,.095),(-.052,.125),(-.022,.155),(.015,.15),(.022,.12),(.05,.108),(.06,.125),(.092,.1),(.085,.06),(.1,.02),(.09,-.055),(.0,-.02)]
    cb=[(x*.66,y*.66) for x,y in cb]
    for s_ in(1,-1):p.plate('head','comb',cb,(s_*.016,.883,.17),(-22*s_,-90,-14),.02)
    # a pair of little drivers hung at the cheeks, coil legs, wedge feet
    p.tube('drop*','wire',[(.098,.705,.16),(.108,.66,.175),(.112,.62,.18)],[.004,.004,.004],5,smooth=2);p.lathe('drop*','brass',[(0,.525),(.013,.53),(.018,.56),(.016,.6),(.008,.615),(0,.62)],(.112,0,.18),n=7)
    for i in range(5):p.lathe('leg*','coil',[(.016,.025+i*.022),(.024,.032+i*.022),(.024,.04+i*.022),(.016,.047+i*.022)],(.075,0,-.01),n=7)
    facets(p,'foot*',dict(a=(.03,.004,-.13),b=(.125,.004,-.12),t=(.255,.004,.2),i=(.035,.004,.07),h=(.075,.062,-.02),k=(.13,.035,.08)),[('a b h','foot'),('b t k','foot'),('b k h','foot'),('t i k','foot'),('i h k','foot'),('i a h','foot'),('a b t i','under')],(.08,.015,0))
    # wings of oxblood leather bound in brass, the tail a fan of plates
    if rocket:wg=[[(.12,.50,.09),(.15,.51,.0),(.15,.50,-.08)],[(.27,.44,.1),(.29,.46,.0),(.27,.45,-.09)],[(.44,.345,.07),(.475,.35,.0),(.44,.35,-.06)]]
    else:wg=[[(.135,.44,.06),(.115,.5,.05),(.08,.525,.03)],[(.215,.44,-.09),(.175,.505,-.1),(.11,.53,-.11)],[(.245,.455,-.235),(.215,.5,-.27),(.15,.525,-.25)]]
    p.sheet('wing*','wing',wg,thick=.03,step=(8,10),rim=lambda u:.86+.14*np.sin(u*PI)**.5)
    tl=dict(a=(0,.455,-.23),b=(.075,.425,-.23),c=(.25,.645,-.45),d=(0,.735,-.52),e=(0,.42,-.26),f=(.08,.395,-.255),g=(.255,.62,-.475),h=(0,.71,-.55))
    facets(p,'tail',tl,[('a b c d','fan')],(0,-1,-1));facets(p,'tail',tl,[('e f g h','fan')],(0,2,.5));facets(p,'tail',tl,[('b c g f','rim'),('c d h g','rim')],(0,.57,-.38))
    p.over(_fanink);p.lift.update(fan=1.2,foot=.8,lower=.9,ribs=.7,cuff=.6)
    return p
def _henink(c,o):
    """ribs of black rubber: nested chevrons under the breast, a fan from the wing's root"""
    q=c.P;x=abs(q[:,0]);g=rgb('b0b0aa');k=rgb('0e0d0e');low=c.m('lower')*(q[:,2]>.13)*(q[:,1]<.39);s=q[:,1]-.62*x*x/.29-.12*x;inn=low*sm(.225,.235,q[:,1]-.55*x);r=mix(k[None],g[None],sm(-.1,.6,np.sin(s*175))*.95);o=mix(o,r,inn)
    a=np.arctan2(q[:,1]-.39,q[:,2]-.12);rb=c.m('ribs');side=rb*(q[:,1]<.5);r=mix(k[None],g[None],sm(.1,.75,np.sin(a*30))*.8);o=mix(o,r,side);r=mix(k[None],g[None],sm(.3,.85,np.sin((q[:,1]-q[:,2]*.6)*330))*.75);return mix(o,r,rb*(q[:,1]>.5))
def _fanink(c,o):
    q=c.P;m=c.m('fan');x=abs(q[:,0]);r=np.hypot(x,(q[:,1]-.40)*1.15);
    if not m.any():return o
    a=rgb('a8701e');d=rgb('1a1610');n=(.75+.5*fbm(q*V(30,30,30),2))[:,None];o=mix(o,d[None],m*sm(.012,.006,abs(r-.215))*.85);e=x-(q[:,1]-.42)*.68-.055;gold=np.maximum(np.maximum(sm(.35,.36,r+.05*x),sm(-.03,-.024,e)),sm(.017,.012,x));o=mix(o,d[None],m*np.maximum(sm(.335,.35,r+.05*x),np.maximum(sm(-.04,-.03,e),sm(.024,.018,x)))*.8);return mix(o,a[None]*n,m*gold)
def _hencoat():
    gr=iron('565c50','141512',.75,.6);ox=lambda c:_wing(c)
    return dict(helm=iron('40443c','14140f',.6),brow=iron('b87a2a',k=.5),cheek=iron('6c1c18','20060a',.5,.3),beak=iron('d4d4d0','70706c',.35,.8),under=metal('2c2824'),ribs=flat('141212'),plate=gr,lower=iron('4c5248','1a1c18',.6),cuff=iron('c8801e','5a2c08',.6,.6),comb=lambda c:mix(rgb('b01c08')[None],rgb('f07020')[None],sm(.2,.9,c.uv[:,1]+.5*(fbm(c.P*30)-.5))),eye=_lens('0a9838','28e060','0a9838'),seam=iron('b8742a','3c1c08',.6,.6),wire=metal('1c1a1c'),brass=iron('c08838',k=.5),coil=lambda c:mix(rgb('8c8c88')[None],rgb('141214')[None],sm(.0,.4,np.sin(c.P[:,1]*2*PI/.022*.5))),foot=iron('5a1812','1c0806',.6,.4),wing=ox,fan=iron('767c70','20221e',.55,.45),rim=iron('9c661c',k=.5))
def _wing(c):
    u,v=c.uv.T;o=cloth('6c1614','2a0606',fold=.5)(c);g=iron('c89038','4a2808',.5)(c);d=rgb('1c0c08');k=np.maximum.reduce([sm(.8,.82,v),sm(.03,.02,abs(v-.42)),sm(.035,.025,abs(u-.5)),sm(.09,.07,u),sm(.09,.07,1-u),sm(.05,.04,v)]);e=np.maximum.reduce([sm(.77,.8,v),sm(.05,.035,abs(v-.42)),sm(.065,.045,abs(u-.5)),sm(.13,.09,u),sm(.13,.09,1-u)]);return mix(mix(o,d[None],e*.8),g,k)
def _henmoves(p,r=False):
    def idle(t):
        pk=max(0,S(t))**3;o=dict(head=(2*S(2*t)+30*pk,18*S(t*2)*(1-pk),0),chest=(10*pk,0,2*S(t)),tail=(5*S(2*t),0,0));o['wing*']=lambda s:(0,0,s*(4+(5 if r else 3)*S(4*t)*(S(t)<0)));o['drop*']=lambda s:(9*S(2*t+s),0,s*5*S(3*t));return o
    p.clip('Idle',3.4,idle)
    def run(t):
        o=walk2(t,'leg*',None,36);o['foot*']=lambda s:(-20*S(t+(0 if s>0 else PI)),0,0);o['hips']=(0,0,6*S(t),0,.03*abs(S(t+PI/2))-.012,0);o['head']=(8*S(2*t),0,-5*S(t),0,0,.02*S(2*t));o['wing*']=lambda s:(0,0,s*((10 if r else 12)+(14 if r else 12)*S(2*t)));o['tail']=(8*S(2*t),0,0);o['drop*']=lambda s:(-16+20*S(2*t),0,0);return o
    p.clip('Run',.56,run)
@pet
def comp_mechchicken():
    p=_hen('comp_mechchicken');p.coat('mechchicken',**_hencoat());p.kind(eye='glow');_henmoves(p);return p
@pet
def comp_rocketchicken():
    p=_hen('comp_rocketchicken',True)
    p.bone('rocket*',(.2,.5,-.08),'chest')
    # a wooden rocket each side, roped on, its nose painted with a grin
    a,b=V(.36,.47,-.5),V(.55,1.2,.48);l=np.linalg.norm(b-a);n=8
    turned(p,'rocket*','bore',a+.012*(b-a),b,[(0,.10),(.06,.10),(.105,.07),(.15,.035),(.195,.0)],n,squash=(1,1.05))
    turned(p,'rocket*','log',a,b,[(.19,.012),(.225,.0),(.235,.05),(.235,.115),(.205,.125),(.198,.155),(.215,.2),(.225,.33),(.215,.46),(.2,.505),(.198,.56),(.2,.6)],n,squash=(1,1.05))
    turned(p,'rocket*','nose',a,b,[(.17,.60),(.25,.575),(.275,.615),(.262,.65),(.13,.83),(.0,1.0)],n,squash=(1,1.05))
    R=eul(aim(a,b))
    for y,r in((.14,.212),(.175,.216),(.505,.212),(.54,.212)):ring(p,'rocket*','rope',a+R@V(0,y*l,0),r,.021,R@V(1,0,0),R@V(0,0,1.05),16,6)
    p.box('rocket*','cuff',(.2,.55,-.06),(.09,.028,.075),(0,0,35));p.box('rocket*','cuff',(.19,.5,-.18),(.09,.02,.03),(0,0,35))
    def nose(c):
        u,v=c.uv.T;o=_plank('8a2e18','42100c')(c);w=rgb('e4bc94');x=(abs((u-.2+.5)%1-.5))*2*PI*(1.25-v*1.05);y=v;ink=np.zeros(len(u));g=lambda d,k:sm(k*1.25,k*.75,d)
        e=lambda cx,cy,r:g(abs(np.hypot((x-cx)*1.0,(y-cy)*1.9)-r),.022);ink=np.maximum(ink,g(np.hypot(x-.24,(y-.6)*2),.075));br=y-(.66+.2*x);ink=np.maximum(ink,g(abs(br),.018)*(x<.46)*(x>.05));m=.33+.32*x*x;top=g(abs(y-m-.065),.02)*(x<.6);bot=g(abs(y-m+.06),.02)*(x<.52);teeth=g(abs(x%.2-.1),.018)*(abs(y-m)<.065)*(x<.56);ink=np.maximum.reduce([ink,top,bot,teeth]);o=mix(o,w[None],ink*(.75+.3*fbm(c.P*40)));o=mix(o,rgb('40100c')[None],sm(.16,.1,v)*.7);return mix(o,rgb('e8dcc0')[None],sm(.9,.94,v+.03*fbm(c.P*50)))
    q=_hencoat();q.update(log=_log,nose=nose,bore=lambda c:mix(rgb('160a0a')[None],rgb('6c3a30')[None],sm(.2,.8,np.sin(c.uv[:,1]*70))*sm(.0,.5,c.uv[:,1])),rope=lambda c:mix(rgb('7c6470')[None],rgb('281a24')[None],sm(.1,.8,np.sin(c.uv[:,1]*2*PI*26+c.uv[:,0]*2*PI))));p.coat('rocketchicken',**q);p.kind(eye='glow');_henmoves(p,True);return p
def _plank(a,d):
    w=wood(a,d,n=9,way=2);D=rgb(d)*.4
    def f(c):o=w(c);k=abs((c.uv[:,0]*8+.5)%1-.5);o=mix(o,rgb('d06a30')[None],sm(.045,.02,k)*.55);return o*(.8+.4*fbm(c.P*7))[:,None]
    return f
def _log(c):
    o=_plank('74301a','300e0c')(c);v=c.uv[:,1];d=cells(np.stack([c.uv[:,0]*7,v*3,v*0],-1),'near');o=mix(o,rgb('2c0a10')[None],sm(.2,.1,d)*.7+sm(.03,.015,abs(d-.27))*.6);return mix(o,rgb('d87830')[None],sm(.02,.008,abs(v-.055))*.6)
# ---- the clockwork squirrel
@pet
def comp_mechsquirrel():
    p=Pet('comp_mechsquirrel',600,res=60)
    p.bone('hips',(0,.15,-.08));p.bone('chest',(0,.4,-.02),'hips');p.bone('head',(0,.76,.12),'chest');p.bone('arm*',(.1,.6,.14),'chest');p.bone('foot*',(.18,.05,-.05));T=[(0,.1,-.22),(0,.28,-.47),(0,.56,-.57),(0,.82,-.61),(0,.98,-.79)];p.chain('tail',T,'hips')
    # rings of a tun of a body, hunched: how high and far its front and back are, its half width
    G=[((.735,.24),(.885,.07),.07),((.6,.185),(.79,-.05),.125),((.44,.21),(.6,-.2),.19),((.25,.2),(.35,-.3),.255),((.045,.09),(.04,-.24),.19)];v={}
    for i,((fy,fz),(by,bz),w) in enumerate(G):
        for k,(x,t) in enumerate(((0,0),(.62,.1),(1,.5),(.66,.92),(0,1))):v[f'{i}{k}']=(x*w,fy+(by-fy)*t,fz+(bz-fz)*t)
    m=[['red','red','dark','red'],['steel','steel','dark','sage'],['steel','steel','sage','sage'],['steel','steel','gold','gold']]
    m=[['sage','red','dark','red'],['steel','dark','sage','sage'],['steel','steel','steel','steel'],['steel','steel','gold','gold']]
    facets(p,'chest',v,[(f'{i}{k} {i}{k+1} {i+1}{k+1} {i+1}{k}',m[i][k]) for i in range(4) for k in range(4)]+[('40 41 42 43 44','steel'),('00 01 02 03 04','red')],(0,.36,.0));L=lambda s_:[v[k] for k in s_.split()]
    all_=('steel','sage','dark','red','gold')
    def chev(c,o):
        q=c.P;x=abs(q[:,0]);y=q[:,1];m_=c.m('steel','dark','sage')*(q[:,2]>.0);s=(y-.47-.62*x)/.075;b=m_*sm(-1.1,-1.05,s)*sm(1.1,1.05,s);r=mix(rgb('7c1410')[None],rgb('2c0606')[None],sm(.1,.7,np.sin(s*2.4*PI)));o=mix(o,r,b);g=m_*np.maximum(sm(.24,.18,abs(s-1.22)),sm(.24,.18,abs(s+1.22)));o=mix(o,rgb('140c08')[None],m_*np.maximum(sm(.36,.3,abs(s-1.22)),sm(.36,.3,abs(s+1.22)))*.8);o=mix(o,rgb('b8843c')[None]*(.75+.5*fbm(q*40))[:,None],g)
        w=y-(.335+.022*np.sin(x*34)+.05*x);k=c.m('steel')*(q[:,2]>-.05);o=mix(o,rgb('100e0c')[None],k*sm(.008,.004,abs(w))*.9);o=mix(o,rgb('a4aca4')[None],k*sm(.007,.003,abs(w+.008))*.6)
        a=c.m('red')*(y>.7);return mix(o,rgb('2c0606')[None],a*sm(.2,.8,np.sin((y-q[:,2]*.5)*190))*.7)
    p.over(chev);seams(p,[L(x) for x in('10 11 12','12 13 14','12 22 32','22 23 24','30 31 32 33 34','32 42','00 01 02 03 04','22 33','40 41 42 43 44','13 23')],.0105,'b07c38',all_)
    beads(p,'chest',[L(x) for x in('12 13 14','12 22 32','22 23 24','30 31 32 33 34','32 42','22 33','40 41 42 43 44','00 01 02 03 04')],.0095)
    bolts(p,[(.05,.385,.21),(.13,.375,.17),(.21,.36,.05),(.07,.28,.2),(.17,.31,.12),(.1,.12,.13),(.13,.62,-.09),(.14,.5,-.17),(.18,.5,-.1),(.2,.2,-.15),(.12,.7,-.03)],.0095,all_,'c4c8c0')
    # the head: a cut stone, gold across the brow, its muzzle a point
    h=dict(A=(0,.965,.24),B=(0,.94,.10),b=(.08,.90,.09),a=(.075,.93,.25),n=(0,.795,.425),N=(.034,.795,.40),c=(.135,.84,.23),d=(.07,.74,.20),D=(0,.735,.26),t=(0,.735,.40),e=(.034,.875,.35),E=(0,.89,.365),g=(.08,.81,.10))
    facets(p,'head',h,[('A B b a','sage'),('A a e E','helm'),('a c N e','helm'),('E e N n','helm'),('a b c','sage'),('b g c','red'),('c d t N','steel'),('N t n','steel'),('d D t','steel'),('c g d','dark'),('B b g d D','dark')],(0,.85,.25));H=lambda s_:[h[k] for k in s_.split()]
    seams(p,[H('n N c'),H('c b'),H('c d'),H('A a c'),H('A E n'),[h['a'],h['b']]],.0095,'c0903c',('helm','sage','steel','red'));beads(p,'head',[H('n N c'),H('c b'),H('c d'),H('A a c'),H('A E n'),H('a b')],.0085);p.box('head','gem',(0,.83,.41),(.02,.02,.008),(-18,0,45));p.ball('head','eye',(.088,.875,.295),(.032,.026,.016),look=(.68,.42,.6),both=True,n=10)
    p.box('head','ear',(.078,.955,.17),(.032,.05,.012),(12,20,-16),taper=(.62,1),both=True)
    for y in(.775,):bolt(p,'head','steel',(.062,y,.4),(.75,-.2,.6),.011,True)
    # hands held at its chest, long plated feet
    turned(p,'arm*','steel',(.1,.6,.13),(.085,.645,.27),[(0,0),(.032,.02),(.028,.7),(.02,1),(0,1)],6);facets(p,'arm*',dict(a=(.055,.655,.25),b=(.115,.655,.25),c=(.085,.675,.26),d=(.072,.632,.352),e=(.085,.625,.25)),[('a b c','red'),('a c d','paw'),('b c d','paw'),('a d e','paw'),('b d e','paw')],(.085,.64,.28));facets(p,'arm*',dict(a=(.045,.66,.27),b=(.07,.66,.27),c=(.055,.675,.27),d=(.042,.642,.335)),[('a b d','paw'),('a c d','paw'),('b c d','paw')],(.052,.655,.29))
    ft=dict(a=(.13,.004,-.14),b=(.25,.004,-.13),c=(.27,.004,.08),t=(.215,.004,.27),i=(.125,.004,.09),h=(.19,.1,-.06),k=(.2,.085,.07));facets(p,'foot*',ft,[('a b h','red'),('b c k h','claw'),('c t k','claw'),('t i k','claw'),('i a h k','red'),('a b c t i','dark')],(.19,.03,.0));seams(p,[[ft['h'],ft['k'],ft['t']],[ft['a'],ft['h'],ft['b']],[ft['i'],ft['k'],ft['c']]],.007,'b8883c',('red','claw'))
    # the great tail: a boxed plume in four lengths, bending as it goes
    R=[(.07,.06),(.165,.115),(.2,.15),(.195,.14),(.12,.09)];tw={}
    for i,(c,(w,d)) in enumerate(zip(T,R)):
        t=nrm(V(*T[min(i+1,4)])-V(*T[max(i-1,0)]));n_=V(0,t[2],-t[1]);n_=n_ if n_[2]<0 else -n_
        for k,(x,z,l) in enumerate(((0,1,-.05),(1,.45,.02),(1,-.75,.02),(0,-1,-.03))):tw[f'{i}{k}']=V(x*w,0,0)+V(*c)+n_*z*d+t*l
    for i in range(4):facets(p,f'tail{i}',tw,[(f'{i}{k} {i}{k+1} {i+1}{k+1} {i+1}{k}',('plume' if k==0 else 'side' if k==1 else 'plume') if i<3 else 'tip') for k in range(3)]+([('40 41 42 43','tip')] if i==3 else[])+([('00 01 02 03','dark')] if not i else[]),(V(*T[i])+V(*T[i+1]))/2)
    W=lambda s_:[tw[k] for k in s_.split()]
    seams(p,[W(f'{i}0 {i}1 {i}2 {i}3') for i in(1,2,3)],.034,'70120e',('plume','side','tip'));seams(p,[[V(*q)+V(0,o_,0) for q in W(f'{i}0 {i}1 {i}2 {i}3')] for i in(1,2,3) for o_ in(-.036,.036)],.009,'b88a40',('plume','side','tip'));seams(p,[W(f'{i}{k} {i+1}{k}') for i in range(4) for k in(1,2)]+[W('30 40'),W('40 41 42 43 40')],.009,'b88a40',('plume','side','tip'))
    for i in range(4):
        beads(p,f'tail{i}',[W(f'{i}{k} {i+1}{k}') for k in(1,2)]+([W(f'{i}0 {i}1 {i}2 {i}3')] if i else[]),.011)
        if i<3:
            m_=np.mean(W(f'{i}1 {i}2 {i+1}1 {i+1}2'),0);p.lathe(f'tail{i}','seam',[(.03,0),(.05,.0),(.052,.012),(.036,.016),(.028,.004),(0,.004)],m_-V(.004,0,0),(0,0,-90),10,True)
    p.over(lambda c,o:mix(o,rgb('a88850')[None],c.m('side')*sm(.02,.012,abs(np.hypot((c.uv[:,0]-.5)*.2,(c.uv[:,1]-.5)*.2)-.055))*.9))
    p.coat('mechsquirrel',steel=iron('505c56','161a18',.65,.6),seam=iron('b07a34','3a200a',.6,.6),sage=iron('4c5c4e','161c16',.6,.5),dark=iron('38383a','0c0c0e',.5,.4),red=iron('74140e','240404',.5,.4),tip=metal('a87c30','4a2c0c',k=.8),gold=iron('a87a30','3c220a',.7,.6),helm=iron('6c746c','1a1e1c',.6,.6),paw=iron('6c6a60','2a241c',.5,.4),claw=iron('74726a','3a3228',.5,.6),plume=iron('98a0a0','2c3234',.7,.8),side=iron('68726c','1c201e',.6,.6),eye=_lens('08a038','28f068','08a038'),gem=iron('e4e8e4',k=.2),ear=iron('17171a','050506',.4,.25));p.kind(eye='glow');p.lift.update(plume=.9,side=.6,tip=1.)
    def idle(t):
        k=S(8*t)*(S(t)>.2);o=dict(chest=(2*S(t),0,0),head=(4*S(t)-3*(S(t)>.2)*S(8*t),26*S(t+2)**3,0));o['arm*']=lambda s:(14*k*.6+6*S(t),0,0);return both(o,wave(t,'tail',4,3.5,.6,0),wave(t,'tail',4,3,.8,2,at=1))
    p.clip('Idle',3.2,idle)
    def run(t):
        up=max(0,S(t));o=dict(hips=(14+10*S(t+.6),0,0,0,.11*up,0),chest=(8*S(t+.3),0,0),head=(-16-10*S(t+.6),0,0));o['foot*']=(26*S(t+.9),0,0,0,.09*up,.05*S(t+.4));o['arm*']=lambda s:(24*S(t),0,0);return both(o,wave(t,'tail',4,7,.7,0))
    p.clip('Run',.5,run);return p
# ---- the walking bomb
@pet
def comp_walkingbomb():
    p=Pet('comp_walkingbomb',500,res=60)
    p.bone('hub',(0,.3,0));p.bone('ball',(0,.36,0),'hub');p.bone('eyes',(0,.33,.14),'hub');p.bone('leg*',(.13,.27,0),'hub');p.bone('foot*',(.16,.14,0),'leg*');p.bone('spark',(-.115,1.0,-.24),'ball')
    c0=V(0,.62,-.01);p.ball('ball','iron',c0,(.275,.275,.275),rot=(-90,0,0),n=17);d=nrm(V(-.2,.86,-.46));e=c0+d*.262
    turned(p,'ball','black',e-d*.01,e+d*.06,[(.052,0),(.068,1),(.054,1),(.05,.6),(0,.6)],8);p.tube('ball','fuse',[e+d*.03,e+d*.10,e+d*.145+V(.004,.012,-.01),e+d*.19+V(.012,.03,-.012)],[.027,.026,.027,.025],8,smooth=2);tip=e+d*.19+V(.012,.03,-.012)
    for a in range(3):
        x,z=np.cos(a*PI/3),np.sin(a*PI/3);p.sheet('spark','flame',[[tip+V(-x*.03,-.05,-z*.03),tip+V(x*.03,-.05,z*.03)],[tip+V(-x*.085,.02,-z*.085),tip+V(x*.085,.02,z*.085)],[tip+V(-x*.05,.12,-z*.05),tip+V(x*.05,.12,z*.05)]],thick=.001,step=(4,6))
    p.ball('spark','glow',tip+V(0,.015,0),.08,n=10)
    # the hexagon on its brow, a cog and a lens on it
    d=nrm(V(0,.6,.8));M=np.degrees(np.arcsin(-d[1]));at=c0+d*.268;hexa=[(.125*np.cos(a),.105*np.sin(a)) for a in np.arange(6)*PI/3];p.plate('ball','brass',hexa,at,(M,0,0),.045,bow=.02);cog=[(r*np.cos(a),r*np.sin(a)) for i in range(6) for a,r in((i*PI/3-.32,.05),(i*PI/3-.2,.074),(i*PI/3+.2,.074),(i*PI/3+.32,.05))];p.plate('ball','cog',cog,at+d*.036,(M,0,0),.03);p.ball('ball','lens',at+d*.052,(.036,.036,.018),look=d,n=10)
    for a in np.arange(6)*PI/3:bolt(p,'ball','bolt',at+eul((M,0,0))@V(.097*np.cos(a),.082*np.sin(a),.018),d,.012)
    # the cradle: a cup, an axle, three arms with banded fingers
    p.lathe('hub','dark',[(0,.22),(.05,.225),(.075,.26),(.08,.31),(.13,.345),(.12,.36)],(0,0,0),n=10);p.lathe('hub','brass',[(.09,.305),(.102,.31),(.102,.335),(.09,.345)],(0,0,0),n=10);p.box('hub','bone',(0,.215,.09),(.04,.02,.09));p.lathe('hub','pipe',[(.0,-.13),(.028,-.13),(.028,.13),(0,.13)],(0,.262,-.01),(0,0,90),8)
    pent=[(.052*S(a),.052*K(a)) for a in np.arange(5)*2*PI/5+PI];pin=[(x*.5,y*.5) for x,y in pent]
    for a,yaw in((V(.7,0,.71),45),(V(-.7,0,.71),-45),(V(.66,0,-.75),138)):
        el=a*.262+V(0,.325,0);rod(p,'hub','pipe',a*.06+V(0,.285,0),el+V(0,.0005,0),.03,7);p.plate('hub','steel',pent,el+a*.02,(0,yaw,0),.075);p.plate('hub','red',pin,el+a*.055,(0,yaw,0),.02);bolt(p,'hub','bolt',el+a*.063,a,.012)
        k1=a*.29+V(0,.405,0);k2=a*.312+V(0,.475,0);k3=a*.262+V(0,.62,0);turned(p,'hub','pipe',el+V(0,.02,0),k1,[(.034,0),(.026,.6),(.032,1)],7);turned(p,'hub','band',k1-V(0,.01,0),k2,[(.03,0),(.039,.95),(0,1)],8);turned(p,'hub','claw',k2-V(0,.008,0),k3,[(.034,0),(.042,.12),(.036,.42),(.012,.9),(0,1)],5)
    for s_ in(1,-1):p.plate('hub','brass',[(.05*np.cos(a),.05*np.sin(a)) for a in np.arange(6)*PI/3],(s_*.15,.35,.0),(0,s_*90,0),.05);p.plate('hub','cog',[(x*.52,y*.52) for x,y in cog],(s_*.18,.35,.0),(0,s_*90,0),.02);p.ball('hub','lens',(s_*.19,.35,0),(.012,.017,.017),n=8)
    # goggles on stalks, a hatch of a mouth
    for s_ in(1,-1):
        g=V(s_*.09,.45,.29);w=nrm(V(s_*.12,.12,1));turned(p,'eyes','dark',(s_*.045,.31,.16),g-w*.03,[(.024,0),(.045,.7),(.07,1)],8);o8=[(.088*np.cos(a),.088*np.sin(a)) for a in (np.arange(8)+.5)*PI/4];rt=(np.degrees(np.arcsin(-w[1])),np.degrees(np.arctan2(w[0],w[2])),0)
        p.plate('eyes','rim',o8,g,rt,.045);p.plate('eyes','dark',[(x*.74,y*.74) for x,y in o8],g+w*.02,rt,.012);p.ball('eyes','eye',g+w*.024,(.05,.05,.02),look=w,n=12)
    p.skin(.012,1);p.ell('hub','pouch',(0,.29,.175),(.058,.055,.045));p.ell('hub','pouch',(0,.255,.18),(.05,.035,.045));p.box('hub','hatch',(0,.285,.222),(.032,.026,.012),(-6,0,0));p.box('hub','brass',(0,.345,.16),(.03,.014,.04))
    # legs: a coiled axle, a pillar, and a great boot
    for i in range(5):wheel(p,'leg*','pipe' if i%2 else 'dark',(.125+i*.02,.235,-.015),.038 if i%2 else .043,.0105,8)
    p.plate('leg*','steel',pent,(.232,.235,-.015),(0,90,0),.03);p.plate('leg*','red',pin,(.25,.235,-.015),(0,90,0),.016);turned(p,'foot*','rust',(.165,.10,-.015),(.165,.225,-.015),[(.07,0),(.042,.55),(.044,1)],8)
    p.lathe('foot*','sole',[(0,.0),(.13,.0),(.137,.012),(.112,.088),(0,.09)],(.165,0,0),n=14,squash=(1,1.28));p.lathe('foot*','dark',[(.112,.082),(.118,.088),(.114,.102),(.0,.104)],(.165,0,0),n=14,squash=(1,1.22))
    p.box('foot*','red',(.165,.118,-.03),(.1,.036,.12),taper=(.7,.72));
    for x,yw in((.258,90),(.072,-90)):p.plate('foot*','red',[(-.1,-.03),(-.03,-.052),(.03,-.052),(.1,-.03),(.085,.02),(.03,.045),(-.03,.045),(-.085,.02)],(x,.125,-.02),(-14,yw,0),.024);p.lathe('foot*','screw',[(.026,-.01),(.026,.01),(.019,.017),(0,.017)],(x+(.012 if yw>0 else -.012),.124,-.02),aim((0,0,0),(np.sign(yw),.25,0)),7)
    p.plate('foot*','red',[(-.075,-.05),(.075,-.05),(.055,.03),(-.055,.03)],(.165,.125,-.135),(-20,180,0),.022)
    for z,y,k,t_ in((.155,.128,1.,-50),(.11,.158,.86,-56)):p.plate('foot*','toe',[(-.125*k,-.05),(-.045*k,-.03),(0,-.022),(.045*k,-.03),(.125*k,-.05),(.105*k,.035),(0,.062),(-.105*k,.035)],(.165,y,z),(t_,0,0),.026,bow=.05)
    def sole(c):
        o=iron('4c4e52','141416',.6,.5)(c);n=18;a=(c.uv[:,0]*n)%1-.5;y=c.uv[:,1];k=np.hypot(a*.06,(y-.455)*.22);o=mix(o,rgb('8c9096')[None],sm(.02,.016,k));return mix(o,rgb('08080a')[None],np.maximum(sm(.015,.012,k),sm(.012,.006,abs(y-.36))*.0))
    def ball(c):
        q=c.P-c0;s_=q[:,0]*.62+q[:,1]*.78;w=(q[:,0]*.78-q[:,1]*.62+.25*abs(q[:,2]));o=iron('2a2820','080806',.35,.12)(c);g=sm(.13,.0,abs(w+.0))*(.35+.65*sm(.25,.65,fbm(c.P*V(4,4,4)+1)))+.5*sm(.05,.0,abs(w-.14));return mix(o,rgb('8a826c')[None],clip(g*.85*(.5+.5*sm(-.28,.2,s_)),0,1))
    p.coat('walkingbomb',iron=ball,black=iron('34322a','0a0a08',.4,.3),dark=iron('2e2c26','0a0a08',.5,.35),bone=iron('b0aa90','4c4838',.4,.5),pipe=iron('68645a','1e1c18',.5,.6),fuse=lambda c:mix(rgb('9a6c44')[None],rgb('3a2010')[None],sm(.1,.7,np.sin(c.uv[:,1]*2*PI*5+c.uv[:,0]*2*PI))),flame=fade(fire('d85c08','ffb840','901c00')),glow=flat('4c2004','401804'),brass=panel('b87420','4a2008',edge=.05),cog=iron('5c5c54','1a1a18',.5,.6),lens=eye('2c88b8','0c3048',size=.25,iris_at=.9),steel=panel('767c82','24282c',edge=.06),red=panel('94241a','340806',edge=.06),band=bands(iron('8c8c7c'),flat('17160f'),4,.5,.12),claw=iron('c07818','50260a',.6,.6),rim=panel('706e5e','2a2a22',edge=.05),eye=_lamp('b89018','f0dc60'),pouch=iron('a4401c','3c1008',.6,.5),hatch=cut(iron('8c8c90',k=.4),'2c2c30',.5,2,(.25,.5,.75),.05),rust=iron('8c3c16','300e06',.7,.4),sole=sole,screw=lambda c:mix(iron('8c8478',k=.5)(c),rgb('16120e')[None],sm(.009,.006,abs(c.P[:,1]-.127-(c.P[:,2]+.02)*.5))),toe=panel('c07c20','4c2408',edge=.09),bolt=metal('c0a080'))
    p.kind(flame='light',glow='halo',eye='glow')
    def idle(t):
        o=dict(ball=(3*S(t),6*S(t),4*S(t+1),0,.006*S(2*t),0),hub=(0,0,1.5*S(t),.006*S(t),0,0),eyes=(4*S(2*t),9*S(t)+3*S(3*t),0),spark=(8*S(5*t),50*S(t),9*S(7*t),0,.01*S(6*t),0));return o
    p.clip('Idle',2.8,idle)
    def run(t):
        o={'leg*':lambda s:(30*S(t+(0 if s>0 else PI)),0,0),'foot*':lambda s:(-30*S(t+(0 if s>0 else PI))+14*max(0,S(t+(0 if s>0 else PI)+PI/2)),0,0)};o['hub']=(5,0,7*S(t),0,.035*abs(S(t+PI/2))-.02,0);o['ball']=(0,0,-13*S(t+.4));o['eyes']=(4*S(2*t),-6*S(t),0);o['spark']=(18,0,9*S(3*t));return o
    p.clip('Run',.66,run);return p
def _lamp(a,k):
    a,k=rgb(a),rgb(k)
    def f(c):x,y,z=c.L.T;r=np.hypot(x,y);o=mix(k[None],a[None],sm(.05,.8,r));return mix(o,a[None]*.35,sm(.03,.0,abs(r-.55))*.45+sm(.85,1,r)*.8)
    return f
# ---- the clockwork yeti: a real one's likeness
@pet
def comp_mechyeti():
    p=Pet('comp_mechyeti',1500,res=110)
    p.bone('hips',(0,.42,-.03));p.bone('chest',(0,.58,-.03),'hips');p.bone('head',(0,.84,.11),'chest');p.bone('jaw',(0,.80,.17),'head');p.bone('arm*',(.24,.80,-.05),'chest');p.bone('fore*',(.38,.58,-.03),'arm*');p.bone('hand*',(.40,.36,.06),'fore*');p.bone('leg*',(.14,.38,-.02),'hips');p.bone('foot*',(.16,.09,-.02),'leg*')
    B=[(0,.66,.18),(0,.5,.245),(0,.36,.25),(0,.24,.225)];p.chain('mane',B,'chest')
    p.skin(.03,1.55,'body')
    p.ell('chest','coat',(0,.78,-.06),(.19,.19,.17));p.ell('chest','coat',(0,.90,-.10),(.13,.11,.12));p.ell('chest','coat',(.16,.86,-.07),(.12,.115,.125),both=True);p.ell('chest','bare',(.075,.68,.09),(.09,.07,.065),both=True);p.ell('chest','coat',(0,.6,-.04),(.195,.16,.17))
    p.ell('hips','bare',(0,.5,.07),(.18,.15,.135));p.ell('hips','coat',(0,.46,-.04),(.205,.15,.165));p.ell('hips','coat',(0,.34,-.04),(.16,.07,.13))
    p.cap('arm*','coat',(.24,.82,-.06),(.375,.60,-.05),.11,.092);p.cap('fore*','coat',(.375,.60,-.05),(.405,.40,.03),.088,.1);p.ell('fore*','shag',(.415,.38,.03),(.075,.085,.095))
    p.cap('leg*','coat',(.13,.37,-.03),(.155,.17,-.03),.125,.1);p.cap('leg*','coat',(.155,.18,-.03),(.16,.075,-.02),.1,.115);p.ell('foot*','skin',(.165,.035,.06),(.095,.04,.13));p.ell('foot*','skin',(.16,.03,-.06),(.095,.035,.08))
    for i in range(4):x=.085+i*.053;p.cap('foot*','skin',(x,.036,.13+.03*S((i+.6)*.9)),(x+(i-1.5)*.014,.027,.185+.035*S((i+.6)*.9)),.03,.026)
    p.skin(.009,.75,'hands')
    p.ell('hand*','skin',(.405,.315,.075),(.05,.06,.062));p.cap('hand*','skin',(.36,.34,.10),(.335,.285,.135),.024,.019)
    for i in range(4):
        z=.015+i*.034;a=V(.425,.29,z+.02);k=V(.428,.235,z+.045);e=V(.385,.205,z+.06);p.run('hand*','skin',[a,k,e],[.024,.021,.017]);p.tube('hand*','claw',[e+(.01,.002,0),e+(-.02,-.012,.008),e+(-.052,-.006,.015)],[.0135,.0105,.002],5,smooth=1)
    p.tube('hand*','claw',[(.337,.29,.132),(.322,.262,.15),(.32,.235,.158)],[.013,.009,.002],5,smooth=2)
    for i in range(4):x=.085+i*.053+(i-1.5)*.017;z=.2+.037*S((i+.6)*.9);p.tube('foot*','claw',[(x,.036,z-.01),(x+(i-1.5)*.004,.034,z+.028),(x+(i-1.5)*.008,.012,z+.052)],[.018,.014,.002],5,smooth=1)
    # the head: small, blue and shouting
    p.skin(.009,1.35,'head')
    p.ell('head','skin',(0,.89,.16),(.07,.07,.075));p.ell('head','skin',(.046,.85,.195),(.028,.036,.04),both=True);p.cap('head','skin',(0,.9,.25),(.064,.928,.208),.0175,.019,both=True);p.cap('head','skin',(0,.905,.235),(0,.882,.262),.014,.021);p.ell('head','skin',(0,.868,.272),(.022,.018,.02));p.ell('head','skin',(.024,.862,.262),(.0145,.0135,.016),both=True)
    p.cap('head','skin',(0,.846,.255),(.044,.832,.218),.0095,.011,both=True);p.cap('head','skin',(.046,.83,.215),(.05,.785,.195),.0115,.012,both=True);p.cap('jaw','skin',(.052,.80,.175),(.034,.742,.235),.02,.018,both=True);p.cap('jaw','skin',(.034,.742,.236),(0,.735,.25),.0175,.017,both=True)
    p.ell('head','gum',(0,.80,.18),(.045,.055,.04));p.brick('head','gum',(0,.793,.25),(.031,.038,.05),soft=.018,cut=True)
    p.ell('jaw','tongue',(0,.762,.212),(.02,.01,.032))
    for x,h,r in((.0085,.016,.0085),(.0245,.02,.009),(.038,.024,.008)):p.tube('head','tooth',[(x*.92,.84-x*.12,.243-x*.55),(x*.95,.84-x*.12-h*.6,.247-x*.55),(x*.95,.84-x*.12-h,.243-x*.55)],[r,r*.95,r*.35],4,both=True,smooth=1)
    for x,h,r in((.008,.017,.0082),(.0225,.021,.0085),(.0335,.026,.008)):p.tube('jaw','tooth',[(x,.754,.258-x*.5),(x*1.02,.754+h*.6,.261-x*.5),(x,.754+h,.256-x*.5)],[r,r*.95,r*.35],4,both=True,smooth=1)
    p.ball('head','eye',(.029,.886,.21),(.0125,.0085,.009),look=(.22,-.05,1),both=True,sit=.6,n=8)
    p.sheet('jaw','beard',[[(.074,.875,.135),(.062,.79,.185),(.03,.722,.226)],[(.092,.845,.125),(.082,.755,.18),(.036,.69,.255)],[(.09,.80,.12),(.082,.71,.175),(.026,.645,.25)]],both=True,thick=.022,step=(12,3),rim=lambda u:.62+.38*abs(np.sin(u*5*PI)))
    p.sheet('head','ear',[[(.062,.915,.165),(.068,.885,.18),(.06,.86,.17)],[(.108,.955,.145),(.113,.91,.16),(.095,.868,.155)],[(.152,.992,.125),(.153,.988,.126),(.150,.984,.126)]],both=True,thick=.02,bulge=-.012,step=(4,4))
    p.tube('head','horn',[(.012,.925,.168),(.08,.955,.17),(.15,.985,.165),(.22,1.0,.16),(.29,.98,.165),(.35,.965,.17),(.40,.985,.17),(.43,1.03,.165)],[.028,.031,.029,.026,.021,.015,.009,.0015],8,both=True,smooth=2)
    # beard, and the long lock down its front
    p.sheet('jaw','beard',[[(-.055,.80,.19),(0,.758,.25),(.055,.80,.19)],[(-.06,.745,.2),(0,.70,.272),(.06,.745,.2)],[(-.03,.70,.21),(0,.63,.27),(.03,.70,.21)]],thick=.03,step=(12,4),rim=lambda u:.72+.28*abs(np.sin(u*5*PI)))
    p.sheet('mane+','lock',[[(-.05,.70,.15),(0,.70,.185),(.05,.70,.15)],[(-.066,.55,.215),(0,.55,.25),(.066,.55,.215)],[(-.05,.42,.225),(0,.42,.27),(.05,.42,.225)],[(-.006,.26,.225),(0,.255,.235),(.006,.26,.225)]],thick=.035,step=(6,8))
    # shag: hems of fur over wrists, knees, haunches
    for part,c,r,h,m in(('fore*',(.41,.375,.035),.098,.10,'shag'),('leg*',(.16,.115,-.02),.112,.055,'coat')):
        ring_=[(c[0]+r*S(a)*.95,c[1],c[2]+r*K(a)) for a in np.linspace(0,2*PI,13)];p.sheet(part,m,[ring_,[(c[0]+(x-c[0])*1.12,y-h*.55,c[2]+(z-c[2])*1.12) for x,y,z in ring_],[(c[0]+(x-c[0])*1.05,y-h,c[2]+(z-c[2])*1.05) for x,y,z in ring_]],thick=.014,step=(17,2),rim=lambda u:.62+.38*abs(np.sin(u*8*PI)))
    base=fur('d6d0c0','a0a698',k=.45,fine=60,way=(0,1,.1))
    def coat(c):
        o=base(c);y=c.P[:,1];n=fbm(c.P*8+2);g=np.clip(sm(.75,.3,y)*.35+sm(.1,-.7,c.N[:,1])*.45+sm(.55,.8,n)*.18,0,.7);o=o*(1-g[:,None]*(1-rgb('74907c')[None]));h=fbm(c.P*V(70,9,70)+fbm(c.P*9)[:,None]*2.5,2);o=mix(o,rgb('56685e')[None],sm(.54,.72,h)*.55);o=mix(o,rgb('fbf6ea')[None],sm(.44,.32,h)*.5);return mix(o,rgb('f0e8dc')[None],sm(.1,.9,c.N[:,1])*.25)
    def bare(c):
        o=coat(c);q=c.P;x=abs(q[:,0]);y=q[:,1];m=sm(-.02,.05,q[:,2]);w=mix(rgb('3a9cac')[None],rgb('1c5468')[None],sm(.3,.7,fbm(q*V(16,9,16),3)));k=np.maximum(spot(c,(.085,.52,.2),(.13,.11,.2),soft=.9),spot(c,(.07,.69,.16),(.13,.06,.16),soft=.8));o=mix(o,w,k*m*(.45+.5*sm(.3,.6,fbm(q*V(40,8,40)+3,2)))*(.35+.65*sm(.0,.07,x)));return mix(o,rgb('16303c')[None],line(c,[(.01,.62,.2),(.08,.605,.19),(.16,.645,.12)],.011)*.75*m)
    sk=skinned('2a6078','123444',k=.6,pores=20)
    def skin(c):o=sk(c);o=mix(o,coat(c),(c.P[:,1]<.2)*sm(.15,.06,c.P[:,2]+.03*fbm(c.P*25))*sm(.015,.045,c.P[:,1]));return mix(o,rgb('6cb0c2')[None],sm(.25,.85,c.N[:,1]*.6+c.N[:,2]*.5+(fbm(c.P*20)-.5))*.55*(1-(c.P[:,1]<.2)*sm(.15,.06,c.P[:,2])))
    sh=fur('6c9aa8','2c5468',k=.7,fine=24,way=(0,1,0))
    p.coat('mechyeti',coat=coat,bare=bare,skin=skin,shag=lambda c:mix(coat(c),sh(c),sm(.50,.34,c.P[:,1]+.05*fbm(c.P*20))),gum='7a1c14',tongue='b04434',tooth=bone('ece2c4','a88c58'),claw=bone('c8aa8c','6c4c38'),horn=lambda c:mix(bone('b08c64','6c4a2c',rings=11)(c),rgb('3a2618')[None],sm(.8,1,c.uv[:,1])*.8),ear=lambda c:mix(skin(c),rgb('103040')[None],sm(.4,.2,abs(c.uv[:,0]-.5))*.6),beard=fur('d4e4e8','78a4b4',k=.7,way=(0,1,0)),lock=fur('dcdcd0','8ca4a0',k=.7,way=(0,1,0)),eye=eye('b8b820','100c06',size=.4,iris_at=.8))
    def face(c,o):
        s_=c.m('skin');o=mix(o,rgb('8cc8d4')[None],s_*clip(spot(c,(0,.876,.285),(.017,.012,.02),soft=1.2)+spot(c,(.05,.868,.23),(.014,.016,.03),soft=1.2)+line(c,[(0,.846,.262),(.044,.832,.225),(.05,.785,.205),(.034,.748,.25),(0,.742,.265)],.0065)+line(c,[(.006,.908,.265),(.06,.936,.22)],.006),0,1)*.6);k=spot(c,(.03,.886,.235),(.027,.0135,.03),soft=.7)+line(c,[(.024,.868,.26),(.046,.858,.236),(.058,.82,.215)],.0045)+line(c,[(0,.912,.25),(.0,.935,.235)],.0035)+line(c,[(.012,.925,.24),(.045,.942,.215)],.0035);o=shadeby(o,clip(k,0,1)*s_,.7);return mix(o,rgb('0c1820')[None],spot(c,(.013,.857,.284),(.0075,.0055,.014))*s_)
    p.over(face);p.fine(head=1.9)
    def idle(t):
        g=max(0,S(t))**2;o=dict(chest=(2.5*S(t),0,1.5*S(t)),head=(-9*g+3*S(t),15*S(t+1.2),0),jaw=(9*g+2*S(2*t),0,0));o['arm*']=lambda s:(5*S(t+.6),0,s*(3+3*S(t)));o['fore*']=lambda s:(-6+5*S(t+s),0,0);o['hand*']=lambda s:(7*S(2*t+s),0,0);return both(o,wave(t,'mane',3,4,.7,0))
    p.clip('Idle',3.4,idle)
    def run(t):
        o=walk2(t,'leg*','arm*',28,30);o['foot*']=lambda s:(-22*S(t+(0 if s>0 else PI))+12*max(0,S(t+(0 if s>0 else PI)+PI/2)),0,0);o['hips']=(8,6*S(t),4*S(t),0,.035*abs(S(t+PI/2))-.02,0);o['chest']=(4+2*S(2*t),-9*S(t),-4*S(t));o['head']=(-9,4*S(t),0);o['jaw']=(5+5*S(2*t),0,0);o['fore*']=lambda s:(-20-8*S(t+(PI if s>0 else 0)),0,0);return both(o,wave(t,'mane',3,8,.7,0,at=1))
    p.clip('Run',.74,run);return p
# ---- Lil' XT
@pet
def comp_xt():
    p=Pet('comp_xt',700,res=64)
    p.bone('hips',(0,.43,0));p.bone('chest',(0,.48,0),'hips');p.bone('head',(0,.61,.01),'chest');p.bone('gem',(0,.9,-.02),'head');p.bone('arm*',(.15,.65,-.02),'chest');p.bone('fore*',(.27,.60,.02),'arm*');p.bone('leg*',(.05,.41,-.01),'hips');p.bone('shin*',(.115,.29,.05),'leg*');p.bone('foot*',(.12,.08,.0),'shin*')
    # one egg of a body, face and all
    p.lathe('hips','gold',[(0,.365),(.02,.368),(.05,.41),(.062,.44),(.055,.455)],(0,0,.01),n=8);p.lathe('chest','dark',[(.05,.44),(.075,.455),(.075,.475),(.06,.485)],(0,0,.0),n=10);p.lathe('chest','belly',[(.065,.478),(.088,.49),(.1,.535),(.096,.575),(.085,.6)],(0,0,0),n=10);p.lathe('chest','dark',[(.08,.592),(.09,.6),(.085,.617)],n=10)
    p.lathe('head','belly',[(.088,.606),(.098,.622),(.1,.665),(.094,.70)],n=10);p.lathe('head','helm',[(.102,.692),(.107,.705),(.1,.735),(.078,.768),(.04,.787),(.034,.79)],n=10);p.lathe('head','dark',[(.036,.784),(.036,.804),(.026,.81),(0,.81)],n=8);p.lathe('head','glow',[(.026,.806),(.022,.818),(0,.82)],n=8)
    p.lathe('chest','dark',[(.036,-.014),(.036,.012),(.028,.02),(.026,.008)],(0,.54,.092),(84,0,0),8);p.ball('chest','lens',(0,.54,.1),(.027,.027,.017),look=(0,.05,1),n=10);p.lathe('hips','glow',[(.017,0),(.014,.008),(0,.01)],(0,.425,.067),(75,0,0),6)
    p.plate('chest','trim',[(-.055,-.018),(.055,-.018),(.065,.012),(.02,.004),(0,-.004),(-.02,.004),(-.065,.012)],(0,.588,.092),(-8,0,0),.02);p.plate('hips','trim',[(-.03,.03),(.03,.03),(.024,-.01),(0,-.04),(-.024,-.01)],(0,.425,.052),(12,0,0),.026)
    # the mask of light, sunk in a dark frame
    p.plate('head','dark',[(-.065,.034),(-.02,.034),(0,.026),(.02,.034),(.065,.034),(.067,.0),(.036,-.028),(.021,-.052),(-.021,-.052),(-.036,-.028),(-.067,0)],(0,.667,.094),(-4,0,0),.022,bow=.012)
    p.plate('head','glow',[(.013,.004),(.056,.025),(.055,.003),(.028,-.017)],(0,.667,.107),(-4,0,0),.014,both=True,bow=.0);p.plate('head','glow',[(-.01,-.015),(-.005,.02),(.005,.02),(.01,-.015),(.014,-.044),(.004,-.037),(-.004,-.037),(-.014,-.044)],(0,.667,.11),(-4,0,0),.014)
    p.plate('head','helm',[(-.085,.022),(.085,.022),(.082,-.004),(.03,.004),(0,-.012),(-.03,.004),(-.082,-.004)],(0,.708,.103),(-14,0,0),.022,bow=.035)
    # behind: a vent of light under the helm
    p.plate('chest','glow',[(-.028,-.02),(.028,-.02),(.02,.028),(-.02,.028)],(0,.648,-.096),(4,180,0),.02);p.plate('chest','trim',[(-.045,-.034),(.045,-.034),(.04,.04),(-.04,.04)],(0,.645,-.09),(4,180,0),.016)
    # its crystal, floating
    p.lathe('gem','crystal',[(0,.845),(.052,.925),(.048,.945),(0,1.06)],(0,0,-.02),(0,20,0),5);p.lathe('gem','crystal',[(0,0),(.013,.02),(0,.05)],(.035,.835,.0),(20,0,-20),4);p.lathe('gem','crystal',[(0,0),(.01,.016),(0,.04)],(-.03,.85,-.045),(-20,0,20),4)
    p.ball('head','aura',(0,.835,0),(.06,.05,.06),n=8);p.ball('gem','aura2',(0,.94,-.02),(.1,.14,.1),n=8)
    # the great shoulder wheels, lightning caught in them
    n=12
    for r0,r1,x0,x1,m in((.112,.155,-.03,.03,'gold'),):
        p.lathe('arm*',m,[(r0,x0*.7),(r1*.94,x0),(r1,x0*.5),(r1,x1*.5),(r1*.94,x1),(r0,x1*.7),(r0*.92,0),(r0,x0*.7)],(.145,.655,-.015),(0,0,-90),n)
    for a in(90,210,330):p.box('arm*','trim',(.15,.655+.08*S(a*PI/180),-.015+.08*K(a*PI/180)),(.014,.034,.018),(a-90 if 0 else 90-a,0,0))
    wheel(p,'arm*','dark',(.145,.655,-.015),.045,.026,8);p.sheet('arm*','bolt_',[[(.15,.56,-.08),(.15,.56,.05)],[(.15,.655,-.11),(.15,.655,.08)],[(.15,.75,-.08),(.15,.75,.05)]],thick=.002,step=(8,8))
    rod(p,'chest','dark',(.15,.65,-.01),(.05,.6501,-.01),.03,8,True)
    # arms: a green strut, a bracer like a barrel, a fist of stone fingers held out, a horned shield beneath
    turned(p,'arm*','stone',(.265,.60,-.01),(.16,.655,-.02),[(0,0),(.04,.0),(.034,1),(0,1)],7);p.ball('arm*','stone',(.268,.60,-.01),.044,n=8)
    p.lathe('fore*','gold',[(.05,-.075),(.085,-.07),(.103,-.045),(.108,.0),(.108,.035),(.097,.06),(.08,.064),(.074,.045)],(.285,.59,.075),(82,0,0),10);p.lathe('fore*','trim',[(.106,-.012),(.114,-.008),(.114,.01),(.106,.014)],(.285,.59,.075),(82,0,0),10);p.lathe('fore*','inner',[(.076,.05),(.05,.03),(0,.03)],(.285,.59,.075),(82,0,0),10)
    p.box('fore*','stone',(.285,.59,.155),(.045,.045,.035),taper=(.9,.9))
    for i in range(4):
        x=.246+i*.026;p.box('fore*','stone',(x,.618-abs(i-1.5)*.004,.205),(.0118,.017,.036),(12,0,0));p.box('fore*','stone',(x,.585,.232),(.0112,.024,.016),(-8,0,0))
    p.box('fore*','stone',(.236,.565,.195),(.014,.014,.034),(10,28,0))
    sh=[(-.048,-.12),(0,-.14),(.048,-.12),(.076,-.05),(.074,.03),(.068,.12),(.036,.065),(0,.05),(-.036,.065),(-.068,.12),(-.074,.03),(-.076,-.05)];p.plate('fore*','shield',sh,(.325,.53,-.01),(38,180,0),.03,bow=.05)
    for y in(-.055,-.015,.025):p.box('fore*','slot',V(.325,.53,-.01)+eul((38,180,0))@V(0,y,.014),(.036,.0085,.005),(38,180,0))
    # legs: struts, slotted knees standing forward, gold greaves, feet of green stone
    turned(p,'leg*','stone',(.112,.28,.02),(.045,.425,-.005),[(0,0),(.04,.0),(.033,1),(0,1)],6)
    p.box('shin*','knee',(.12,.285,.088),(.074,.07,.054),(-14,0,0),taper=(.86,.8),bevel=.25);p.box('shin*','knee',(.12,.35,.06),(.05,.016,.05),(-14,0,0),taper=(.7,.7))
    for x in(-.033,0,.033):p.box('shin*','slot',(.12+x,.287,.139),(.0085,.044,.01),(-18,0,0));
    p.lathe('shin*','gold',[(.08,.09),(.106,.095),(.108,.13),(.09,.16),(.094,.22),(.103,.275),(.08,.295)],(.122,0,-.005),n=8,squash=(.95,1.12));p.lathe('shin*','trim',[(.104,.092),(.114,.099),(.114,.12),(.104,.13)],(.122,0,-.005),n=8,squash=(.95,1.12));p.box('shin*','stone',(.122,.24,-.075),(.05,.05,.034),(6,0,0),taper=(.8,.8))
    p.box('foot*','stone',(.13,.048,.035),(.102,.048,.15),taper=(.76,.55),lean=(0,-.045),bevel=.2);p.box('foot*','stone',(.092,.04,.15),(.04,.034,.05),(0,-6,0),taper=(.6,.4),lean=(0,-.02));p.box('foot*','stone',(.165,.036,.145),(.036,.03,.048),(0,10,0),taper=(.6,.4),lean=(0,-.02))
    au=iron('80541a','2a1408',.75,.7);st=lambda c:mix(stone('34564a','122420',n=7)(c),rgb('6c9484')[None],sm(.3,1,c.N[:,1]*.7+fbm(c.P*20)*.6)*.45)
    def bz(c):x,y=c.uv.T;w=.5+.20*np.sin(y*19+1)+.1*np.sin(y*47);k=sm(.09,.0,abs(x-w));h=sm(.4,.0,abs(x-.5))*sm(1,.6,abs(y*2-1));return (mix(rgb('4020a0')[None],rgb('d0f0ff')[None],k)*(k*.7+h*.25)[:,None])
    p.coat('lilxt',gold=lambda c:mix(au(c),rgb('4c2a14')[None],sm(.45,.62,fbm(c.P*9+4))*.55),belly=iron('946a1e','4a280c',.45,.9),helm=iron('966818','3a200a',.5,.9),dark=iron('38302a','0e0a08',.5,.4),trim=iron('9c6e22','3a200a',.5,.8),glow=flat('08a8b8','30e0e8'),lens=_lamp('066c64','10a898'),crystal=lambda c:mix(rgb('064c44')[None],rgb('20b898')[None],clip(.5*(c.N[:,0]+.6)+.35*c.N[:,1]+.5*(fbm(c.P*22)-.4),0,1)),aura=flat('084448','063438'),aura2=flat('042824','031c1c'),bolt_=bz,stone=st,inner=lambda c:mix(rgb('0c3438')[None],rgb('28b0b8')[None],sm(.5,.95,c.uv[:,1])),shield=panel('8a5e18','341a08',edge=.05),slot=flat('24140c'),knee=panel('4c3a28','1a100a',edge=.08));p.kind(glow='glow',crystal='glow',lens='glow',aura='halo',aura2='halo',bolt_='light')
    def idle(t):
        o=dict(chest=(1.5*S(t),6*S(t),0),head=(3*S(2*t),12*S(t+.8),6*S(t)),gem=(0,t*180/PI if 0 else 25*S(t),4*S(2*t),0,.018*S(2*t),0),hips=(0,0,2*S(t),0,-.004+.004*S(2*t),0));o['arm*']=lambda s:(6*S(t+s),0,s*(2*S(2*t)));o['fore*']=lambda s:(-6+8*S(t+1.5*s),0,0);return o
    p.clip('Idle',3.,idle)
    def run(t):
        o=walk2(t,'leg*','arm*',26,20,'shin*',26);o['foot*']=lambda s:(-18*S(t+(0 if s>0 else PI)),0,0);o['hips']=(4,5*S(t),6*S(t),0,.04*abs(S(t+PI/2))-.022,0);o['chest']=(3,-8*S(t),-4*S(t));o['head']=(-4,3*S(t),5*S(t));o['gem']=(-8,30*S(t),0,0,.02*S(2*t),-.02);return o
    p.clip('Run',.68,run);return p
# ---- the enchanted broom
@pet
def comp_broom():
    p=Pet('comp_broom',300,res=60)
    H=[(0,.12,.09),(0,.27,.03),(0,.46,-.025),(0,.68,-.05),(0,1.0,-.01)];p.bone('sweep',(0,.12,.09));p.chain('pole',H,'sweep');p.bone('spark',(0,.9,0),'pole3')
    p.tube('pole+','wood',[H[0],H[1],H[2],H[3],(0,.77,-.044)],[.017,.017,.0185,.021,.0225],9,smooth=5,cap=False)
    p.tube('pole3','leather',[(0,.755,-.046),(0,.83,-.037),(0,.9,-.027),(0,.965,-.016)],[.025,.0265,.028,.0285],9,smooth=3);p.tube('pole3','wood',[(0,.955,-.018),(0,.985,-.013),(0,1.0,-.01)],[.031,.0325,.029],8,smooth=1)
    for i in range(5):y=.785+i*.04;ring(p,'pole3','thong',(0,y,-.042+i*.0055),.0285+.0004*i,.0055,(1,.18*(-1)**i,0),(0,.1,1),8,4)
    # head: a stitched wooden collar and a fan of straw
    c=V(0,.105,.096);d=nrm(V(0,-1,.42))
    p.box('sweep','collar',c,(.083,.027,.027),(-23,0,0),taper=(.8,.72),bevel=.3);p.box('sweep','collar',c+V(0,.034,-.014),(.036,.014,.02),(-23,0,0),taper=(.55,.8),bevel=.3)
    for y in(-.012,.010):p.box('sweep','twine',c+eul((-23,0,0))@V(0,y,0),(.0845-(y>0)*.007,.0035,.029-(y>0)*.003),(-23,0,0))
    r=np.random.RandomState(4)
    for k in range(3):
        z=(k-1)*.017;n_=eul((-23,0,0));a=[c+n_@V(x,-.02,z*.9) for x in(-.078,-.03,.03,.078)];b=[c+n_@V(x,-.07,z*1.15) for x in(-.084,-.032,.032,.084)];e=[c+n_@V(x,-.128,z*1.45+.004) for x in(-.093,-.035,.035,.093)]
        q=r.rand(24);p.sheet('sweep','straw',[a,b,e],thick=.02,step=(26,4),rim=lambda u,q=q:.93+.07*q[int(min(u*23.9,23))])
    for i in range(16):
        x=-.08+i*.0107;z=(-.022,.024)[i%2];n_=eul((-23,0,0));o=c+n_@V(x,-.022,z);e=c+n_@V(x*1.17+r.uniform(-.006,.006),-.116-r.rand()*.014,z*1.5);p.tube('sweep','straw',[o,(o+e)/2+n_@V(0,0,z*.12),e],[.0065,.0075,.003],4,smooth=1)
    # sparkles by its handle, and the dust it raises: light
    for x,y,z,s_,m in((-.07,.99,.03,.034,'star'),(.075,.87,-.03,.026,'star2'),(-.06,.78,.0,.022,'star'),(.05,1.03,.0,.02,'star2')):
        for a in(0,45,90,135):
            u=V(np.cos(a*PI/180),np.sin(a*PI/180),0)*s_*(1 if a%90==0 else .55);w=V(-u[1],u[0],0)*.2
            for q in(0,1):
                g=(lambda v:v) if not q else (lambda v:V(v[2],v[1],v[0]));p.sheet('spark',m,[[V(x,y,z)+g(-u-w),V(x,y,z)+g(-u+w)],[V(x,y,z)+g(u-w),V(x,y,z)+g(u+w)]],thick=.0008,step=(2,4))
    for x,y,z,s_ in((.09,.05,.12,.09),(-.1,.06,.06,.1),(.02,.05,.0,.09),(-.03,.09,.17,.08)):p.ball('root','dust',(x,y+.02,z),(s_*1.3,s_*.75,s_*1.3),n=8)
    tw=lambda a:(lambda c:rgb(a)[None]*(sm(1,.1,abs(c.uv[:,1]*2-1))*sm(1,.2,abs(c.uv[:,0]*2-1)))[:,None])
    def leather(c):o=cloth('c84628','641c10',fold=.4)(c);return mix(o,rgb('e07850')[None],sm(.5,.8,fbm(c.P*V(20,50,20)))*.4)
    p.coat('enchantedbroom',wood=wood('a8733f','5c3418',n=9),leather=leather,thong=iron('5c1810',k=.4,lit=.3),collar=wood('b07c58','5c3420',n=12,way=1),twine=flat('6c3c24','40200e'),straw=lambda c:mix(mix(rgb('d8b820')[None],rgb('98780c')[None],sm(.42,.72,fbm(c.P*V(120,14,60),2))),rgb('f0e060')[None],sm(.62,.75,fbm(c.P*V(150,12,60)+5,2))*.8),star=tw('1c8408'),star2=tw('80700c'),dust=flat('54380f','38280f'));p.kind(star='light',star2='light',dust='halo')
    def idle(t):return both(dict(root=(0,7*S(t),0,.03*S(t),.012*abs(S(2*t)),0),sweep=(5*S(2*t),0,8*S(t)),spark=(0,40*S(t),8*S(3*t),0,.03*S(2*t),0)),wave(t,'pole',4,2.5,.6,0),wave(t,'pole',4,1.8,.5,2))
    p.clip('Idle',3.,idle)
    def run(t):return both(dict(root=(0,0,0,0,.05*max(0,S(t)),0),sweep=(14+22*S(t+.5),0,0),spark=(0,40*S(t),0,0,.03*S(2*t),-.03)),wave(t,'pole',4,-5,.45,0,at=.5))
    p.clip('Run',.62,run);return p
# ---- the ghostly skull
@pet
def comp_skull():
    p=Pet('comp_skull',3200,res=110)
    p.bone('head',(0,.68,0));p.bone('jaw',(0,.60,-.02),'head');T=[(0,.5,0),(0,.36,-.02),(0,.22,-.05),(0,.05,-.1)];p.chain('mist',T)
    p.skin(.012,1.6,'skull')
    p.ell('head','bone',(0,.795,-.055),(.168,.142,.195));p.ell('head','bone',(0,.80,.07),(.135,.12,.10));p.ell('head','bone',(.09,.835,.085),(.05,.045,.06),both=True)
    p.cap('head','bone',(0,.775,.158),(.115,.788,.125),.024,.026,both=True);p.cap('head','bone',(.128,.79,.115),(.132,.70,.10),.022,.021,both=True);p.cap('head','bone',(.075,.665,.135),(.15,.705,.085),.028,.026,both=True);p.cap('head','bone',(.15,.705,.085),(.146,.715,-.03),.025,.02,both=True)
    p.ell('head','bone',(.045,.665,.15),(.047,.045,.05),both=True);p.ell('head','bone',(0,.616,.142),(.092,.054,.07));p.ell('head','bone',(.085,.65,.06),(.03,.045,.06),both=True);p.cap('head','bone',(0,.77,.165),(0,.725,.195),.02,.013)
    p.ell('head','hollow',(.066,.738,.18),(.041,.038,.075),(0,0,-8),both=True,cut=True);p.ell('head','hollow',(.0135,.678,.205),(.0125,.03,.045),(0,0,-14),both=True,cut=True);p.ell('head','hollow',(0,.60,.07),(.06,.035,.07),cut=True);p.ell('head','hollow',(.112,.685,.03),(.018,.045,.055),both=True,cut=True)
    p.skin(.01,.8,'jaw')
    p.cap('jaw','bone',(.122,.672,-.015),(.116,.54,.01),.05,.042,both=True,flat=(1,0,0,.42));p.cap('jaw','bone',(.114,.525,.01),(.055,.472,.135),.027,.028,both=True);p.cap('jaw','bone',(.055,.472,.135),(0,.462,.155),.028,.03,both=True);p.ell('jaw','bone',(0,.5,.142),(.07,.026,.034));p.ell('jaw','bone',(0,.466,.158),(.055,.04,.032));p.ell('jaw','bone',(.07,.488,.1),(.036,.045,.05),(0,40,0),both=True)
    for i in range(4):
        for x,s_ in((.0135+i*.0245,0),):
            z=.205-.055*(x/.09)**2*1.3
            p.tube('head','tooth',[(x*.95,.59,z-.012),(x,.572,z+.002),(x*1.01,.549+.004*(i==2),z)],[.0115,.0128,.0095],5,both=True,smooth=1);p.tube('jaw','tooth',[(x*.86,.503,z-.028),(x*.88,.522,z-.018),(x*.88,.543,z-.02)],[.0105,.0118,.0085],5,both=True,smooth=1)
    # the cold blue mist it trails
    for i,(c,r) in enumerate((((0,.44,-.0),(.17,.15,.17)),((.03,.32,-.03),(.22,.19,.21)),((-.03,.2,-.05),(.19,.17,.18)),((.0,.1,-.08),(.13,.11,.13)))):p.ball(f'mist{min(i,2)}','mist',c,r,n=10)
    p.ball('head','haze',(0,.68,-.02),(.3,.3,.3),n=10)
    for i in range(7):
        a=i*2*PI/7;x,z=S(a),K(a);w=V(z,0,-x)*.06;p.sheet('mist+','wisp',[[V(x*.10,.60,z*.10)-w*.6,V(x*.10,.60,z*.10)+w*.6],[V(x*.16,.42,z*.15-.02)-w*1.3,V(x*.16,.42,z*.15-.02)+w*1.3],[V(x*.13,.24,z*.12-.05)-w,V(x*.13,.24,z*.12-.05)+w],[V(x*.03,.03,z*.03-.1)-w*.3,V(x*.03,.03,z*.03-.1)+w*.3]],thick=.001,step=(4,8))
    def bn(c):
        q=c.P;n=fbm(q*7,3);o=mix(rgb('a07438')[None],rgb('4c2c10')[None],sm(.4,.7,n)*.8);o=mix(o,rgb('dcb878')[None],sm(.35,1.,c.N[:,2]*.6+c.N[:,1]*.2+(n<.45)*.25)*.6);o=mix(o,rgb('e89030')[None],sm(.64,.48,q[:,1])*sm(-.1,.12,q[:,2])*.35)
        z=fbm(q*V(11,11,11)+20,2);o=mix(o,rgb('50300f')[None],sm(.74,.96,q[:,1])*.6+line(c,[(.03,.795,.2),(.075,.80,.17),(.12,.78,.14)],.012)*.25);o=mix(o,rgb('3c200a')[None],clip(line(c,[(.05,.69,.21),(.085,.645,.17)],.007)+line(c,[(.03,.60,.215),(.03,.635,.215)],.004)+line(c,[(.062,.60,.2),(.064,.63,.2)],.004)+line(c,[(.02,.45,.2),(.024,.49,.19)],.005)+line(c,[(.055,.455,.17),(.06,.495,.17)],.005)+line(c,[(.118,.56,.05),(.118,.65,.02)],.009),0,1)*.55);o=mix(o,rgb('ecc88c')[None],clip(spot(c,(.07,.79,.19),(.05,.015,.05),soft=1.2)+spot(c,(.115,.70,.13),(.035,.018,.05),soft=1.2)+spot(c,(0,.47,.19),(.03,.02,.03),soft=1.2),0,1)*.55);return mix(o,rgb('f0b048')[None],sm(.56,.47,q[:,1])*sm(.02,.14,q[:,2])*.45)
    p.coat('ghostlyskull',bone=bn,hollow='100804',tooth=lambda c:mix(rgb('dcb878')[None],rgb('5c3414')[None],sm(.5,.0,c.uv[:,1])),mist=flat('05165c','040e3c'),haze=flat('030818','020612'),wisp=lambda c:rgb('071e70')[None]*(sm(0,.6,1-abs(c.uv[:,0]*2-1))*sm(0,.3,c.uv[:,1])*sm(1,.35,c.uv[:,1])*(.35+.9*sm(.35,.65,fbm(c.P*V(22,6,22)))))[:,None])
    p.kind(mist='halo',haze='halo',wisp='light');p.fine(skull=1.5,jaw=1.4)
    p.over(lambda c,o:shadeby(o,clip(spot(c,(.068,.737,.15),(.063,.052,.09),soft=.5)*.75+line(c,[(.0,.60,.21),(.09,.603,.15)],.008)*.5,0,1)*c.m('bone'),.85))
    def idle(t):
        k=max(0,S(3*t))*(S(t)>0);o=dict(head=(4*S(t),14*S(t+.7),5*S(2*t),0,.02*S(2*t),0),jaw=(3+13*k,0,0),mist0=(0,20*S(t),0,0,.01*S(2*t),0));return both(o,wave(t,'mist',3,5,.8,0),wave(t,'mist',3,5,.8,2,at=1))
    p.clip('Idle',3.2,idle)
    p.clip('Run',1.1,lambda t:both(dict(head=(12+4*S(t),0,5*S(t),0,.025*S(t),0),jaw=(7+7*S(2*t),0,0),mist0=(26,0,0)),wave(t,'mist',3,8,.9,2),dict(mist1=(12,0,0),mist2=(12,0,0))));return p
# ---- the Sen'jin fetish
@pet
def comp_fetish():
    p=Pet('comp_fetish',200,res=60)
    p.bone('mask',(0,.45,-.02));p.bone('glow',(0,.6,-.12),'mask')
    b=-.12;v={}
    # back, sides and face, plank-cut: up the edge, and a ridge down the middle
    E=[(.205,.965,-.01),(.215,.80,.0),(.20,.795,-.0),(.33,.19,.0),(.225,.0,.0)]
    F=dict(t=(0,1.0,.12),tc=(.205,.955,.045),bt=(.215,.80,.06),b0=(0,.80,.15),l0=(.195,.80,.03),ey=(.155,.62,.045),n0=(0,.72,.10),ck=(.245,.42,.045),lo=(.30,.20,.045),bo=(.20,.012,.05),m0=(0,.42,.085),m1=(0,.012,.07),Bt=(0,.985,b),Btc=(.205,.945,b),Bbt=(.215,.80,b),Bl=(.195,.80,b),Blo=(.33,.19,b),Bbo=(.225,.0,b),Bm=(0,.0,b),slo=(.33,.19,.0),sbo=(.225,.0,.01),sl=(.21,.79,-.01))
    mid=(0,.45,-.04)
    facets(p,'mask',F,[('b0 l0 ey n0','face'),('n0 ey ck m0','face'),('m0 ck lo','face'),('m0 lo bo m1','face'),('l0 sl ey','edge'),('ey sl ck','edge'),('sl slo ck','edge'),('ck slo lo','edge'),('lo slo sbo bo','edge'),('sl Bl Blo slo','edge'),('slo Blo Bbo sbo','edge'),('Bt Btc Bbt Bl Blo Bbo Bm','back'),('m1 bo sbo Bbo Bm','edge')],mid)
    facets(p,'mask',F,[('t tc bt b0','brow'),('tc Btc Bbt bt','edge'),('t Bt Btc tc','edge'),('b0 bt l0','edge'),('bt Bbt Bl l0','edge')],(0,.88,-.02))
    # the great nose: a yellow beak off the brow, a red stone under it
    N=dict(a=(0,.82,.15),b=(.03,.76,.10),c=(0,.665,.175),d=(.045,.665,.09),r0=(.075,.575,.075),r1=(0,.585,.215),r2=(0,.445,.09),r3=(.03,.69,.095));facets(p,'mask',N,[('a b c','brow'),('b d c','beak'),('c r3 r0 r1','stone'),('r1 r0 r2','stone')],(0,.6,.03))
    beads(p,'mask',[[F['bt'],F['b0']],[F['bt'],F['tc'],F['t']]],.008,'edge')
    for y,w in((.90,.05),(.878,.04)):pass
    for a in range(3):p.ball('glow','aura',((a-1)*.09,.55+.12*(a%2),-.2),(.2,.24,.14),n=10)
    p.sheet('glow','wisp',[[(-.26,.1,-.17),(0,.05,-.19),(.26,.1,-.17)],[(-.34,.5,-.18),(0,.5,-.22),(.34,.5,-.18)],[(-.26,1.0,-.17),(0,1.08,-.19),(.26,1.0,-.17)]],thick=.001,step=(8,8))
    # a lashing at its back, with two feathers and beads hung from the brow's corners
    wd=wood('7c5630','3e2814',n=7);we=wood('8e6638','4c3018',n=7)
    def face(c):
        q=c.P;x=abs(q[:,0]);y=q[:,1];o=wd(c);cr=sm(.022,.008,abs(((q[:,0]*7+.35*fbm(q*V(3,3,3)))%1)-.5))*sm(.35,.6,fbm(q*V(9,3,9)+3));P=lambda pts,w:line(c,pts,w)
        # the blue: a mask narrowing to a stem, then round the mouth
        lim=np.interp(y,[.0,.03,.07,.12,.17,.22,.26,.36,.42,.55,.8],[.0,.10,.165,.185,.17,.10,.055,.05,.14,.20,.215]);o=mix(o,mix(rgb('38648c')[None],rgb('203f60')[None],sm(.3,.7,fbm(q*V(24,5,24)))),sm(.006,-.006,x-lim))
        white=np.maximum(P([(0,.028,.07),(.09,.034,.06),(.155,.075,.05),(.178,.125,.05),(.155,.185,.05),(.075,.235,.07),(.048,.28,.07),(.06,.385,.07),(.165,.335,.05),(.225,.425,.05),(.17,.475,.05),(.125,.435,.06)],.0165),0)
        z=c.P*0;o=mix(o,rgb('e8e0d0')[None]*(.8+.3*fbm(q*V(40,12,40)))[:,None],white)
        e=np.hypot((x-.115)/.066,(y-.70-.10*(x-.115))/.055);o=mix(o,rgb('901c14')[None],sm(1.04,.96,e));o=mix(o,rgb('400a08')[None],sm(1.1,1.0,e)*sm(.88,.96,e)*.8);h=abs(y-.70-.35*(x-.115))/.024+(abs(x-.115)/.046)**2;o=mix(o,rgb('ece0d0')[None],sm(1.06,.94,h));o=mix(o,rgb('1c1010')[None],sm(.34,.22,abs(y-.70-.35*(x-.115))/.024+(abs(x-.115)/.036)**2*.3))
        for a,b_,w in((.115,.615,.024),(.145,.622,.022),(.12,.555,.017)):o=mix(o,rgb('d09a24')[None],sm(1.1,.9,np.maximum(abs(x-a)/w,abs(y-b_)/.0185)))
        m_=np.hypot(x/.092,(y-.125)/.05);o=mix(o,rgb('d8b49c')[None],sm(1.14,1.04,m_)*(y>.125));o=mix(o,rgb('94301c')[None],sm(1.04,.96,m_));o=mix(o,rgb('2c0a08')[None],sm(.009,.004,abs(y-.128+.008*np.cos(x*50)))*(x<.085));o=mix(o,rgb('241408')[None],cr*.75);return o
    def brow(c):
        o=we(c);q=c.P;x=abs(q[:,0]);y=q[:,1]
        for k in range(3):o=mix(o,rgb('ece4d4')[None],sm(1.1,.8,np.maximum(abs(x-.115)/.058,abs(y-(.905-k*.02)-.12*(x-.1)-.004*np.sin(x*160))/.0075)))
        o=mix(o,rgb('3a2008')[None],sm(.016,.006,abs(x-.055+.1*(y-.9)))*.5);return o
    p.coat('senjinfetish',face=face,brow=brow,edge=we,back=lambda c:mix(wd(c),rgb('e0b880')[None],sm(.012,.004,abs(((c.P[:,0]*6+.4*fbm(c.P*3))%1)-.5))*sm(.5,.65,fbm(c.P*V(9,3,9)))*.7),beak=iron('d09418','6c3c08',.4,.5),stone=iron('a01c14','3c0606',.5,.5),aura=flat('082474','061a54'),wisp=lambda c:rgb('0c2c90')[None]*(sm(0,.8,1-np.hypot(c.uv[:,0]*2-1,c.uv[:,1]*2-1))*(.3+.9*sm(.35,.65,fbm(c.P*V(9,5,9)))))[:,None]);p.kind(aura='halo',wisp='light')
    p.clip('Idle',3.4,lambda t:dict(mask=(3*S(t),9*S(t+.8),3*S(2*t),0,.025*S(2*t),0),glow=(0,0,9*S(t),0,.03*S(t+1),0)))
    p.clip('Run',1.,lambda t:dict(mask=(15+4*S(2*t),7*S(t),8*S(t),0,.03*S(2*t)+.03,0),glow=(-14,0,9*S(t),0,0,-.05)));return p
# ---- the spirit of summer: a ball of living fire
@pet
def comp_summer():
    p=Pet('comp_summer',300,res=50)
    p.bone('core',(0,.5,0));p.bone('rays',(0,.5,0),'core');p.bone('rays2',(0,.5,0),'core');p.bone('motes',(0,.5,0),'core');c0=V(0,.5,0)
    p.ball('core','heart',c0,(.14,.14,.14),n=14);p.ball('core','inner',c0,(.30,.30,.30),n=14);p.ball('core','outer',c0,(.5,.5,.5),n=14)
    r=np.random.RandomState(7);N=72
    for i in range(N):
        y=1-2*(i+.5)/N;a=i*2.39996;q=np.sqrt(1-y*y);d=V(q*np.cos(a),y,q*np.sin(a));l=.30+.17*r.rand();s_=nrm(np.cross(d,(.3,1,.2)));w=.034+.022*r.rand();b=s_*S(i)*.03
        p.sheet('rays' if i%2 else 'rays2','ray',[[c0+d*.09-s_*w*.8,c0+d*.09+s_*w*.8],[c0+d*l*.6-s_*w+b,c0+d*l*.6+s_*w+b],[c0+d*l-s_*w*.15+b*2,c0+d*l+s_*w*.15+b*2]],thick=.001,step=(2,5))
    for i in range(7):
        y=1-2*(i+.5)/7;a=i*2.39996+1;q=np.sqrt(1-y*y);d=V(q*np.cos(a),y,q*np.sin(a));o=c0+d*(.13+.08*r.rand());p.ball('motes','mote',o,.017+.008*r.rand(),n=6)
    p.coat('spiritofsummer',heart=flat('a8503c','8c3828'),inner=flat('780e14','580a10'),outer=flat('240406','180305'),ray=lambda c:(mix(rgb('d04028')[None],rgb('a00c14')[None],sm(0,.6,c.uv[:,1]))*(sm(0,.9,1-abs(c.uv[:,0]*2-1))*sm(1,.1,c.uv[:,1])*sm(0,.15,c.uv[:,1])*.42)[:,None]),mote=flat('c08070','b06050'));p.kind(heart='halo',inner='halo',outer='halo',ray='light',mote='halo')
    p.clip('Idle',4.,lambda t:dict(core=(0,0,0,0,.03*S(2*t),0),rays=(12*S(t),t*180/PI,0),rays2=(0,-t*180/PI,14*S(t)),motes=(20*S(t),t*180/PI*2,0,0,.02*S(3*t),0)))
    p.clip('Run',1.2,lambda t:dict(core=(0,0,0,.03*S(t),.035*S(2*t),0),rays=(10*S(t),t*180/PI,0,0,0,-.04),rays2=(0,-t*180/PI,10*S(t),0,0,-.05),motes=(0,t*180/PI,20*S(t),0,0,-.05)));return p
# ---- the tiny snowman
@pet
def comp_tinysnowman():
    p=Pet('comp_tinysnowman',2300,res=90)
    p.bone('low',(0,.02,0));p.bone('mid',(0,.46,0),'low');p.bone('head',(0,.71,.0),'mid');p.bone('hat',(0,.86,-.01),'head');p.bone('arm*',(.185,.62,-.01),'mid');p.bone('fore*',(.335,.475,.0),'arm*');p.bone('hand*',(.365,.545,.23),'fore*')
    A=[(.09,.73,-.13),(.185,.685,-.19),(.27,.59,-.22),(.35,.50,-.26)];p.chain('sc*',A,'mid')
    p.skin(.012,1);p.ell('low','snow',(0,.275,0),(.385,.275,.37));p.ell('low','snow',(.03,.12,.02),(.26,.12,.25));p.ell('mid','snow',(0,.60,0),(.222,.185,.215));p.ell('head','snow',(0,.79,.01),(.145,.118,.14))
    # coal, carrot
    g=[(0,.032),(.026,.008),(.018,-.026),(-.012,-.032),(-.026,-.002)]
    for x,y in((.0,.665),(.012,.545)):p.plate('mid','coal',g,p.onto((x,y,0),(0,0,1))+V(0,0,.004),(-8 if y>.6 else 6,0,12),.028,bevel=.4)
    for s_ in(1,-1):p.plate('head','coal',[(x*.95,y*.95) for x,y in g],p.onto((s_*.058,.822,.0),(s_*.35,.08,1))+V(0,0,.0),(-14,s_*20,s_*-14),.026,bevel=.4)
    p.tube('head','carrot',[(0,.797,.11),(.004,.802,.19),(.008,.81,.27),(.01,.795,.35),(.01,.765,.405)],[.036,.033,.026,.017,.003],8,smooth=3)
    # a battered topper: crooked brim, sash and buckle
    p.sheet('hat','felt',[[(.112*S(a),.868,.112*K(a)-.01) for a in np.linspace(0,2*PI,11)],[(.15*S(a),.862+.012*S(3*a)+.014*K(a),.15*K(a)-.01) for a in np.linspace(0,2*PI,11)],[(.195*S(a),.866+.022*S(3*a+1)+.026*K(a),.195*K(a)-.01) for a in np.linspace(0,2*PI,11)]],thick=.024,step=(20,3))
    p.lathe('hat','felt',[(.108,.0),(.103,.055),(.115,.1),(.134,.135),(.128,.147),(.1,.152),(0,.144)],(0,.866,-.012),(-10,0,4),n=11,crease=50);p.lathe('hat','sash',[(.110,.008),(.112,.012),(.1105,.052),(.108,.056)],(0,.866,-.012),(-10,0,4),n=11)
    for a in(-150,):
        d=V(S(a*PI/180),0,K(a*PI/180));o=V(0,.896,-.013)+d*.113;p.plate('hat','brass',[(-.034,-.026),(.034,-.026),(.034,.026),(-.034,.026)],o,(-4,a,0),.014);p.plate('hat','sash',[(-.02,-.014),(.02,-.014),(.02,.014),(-.02,.014)],o+d*.006,(-4,a,0),.008)
    # the scarf: twice round, its frayed ends flying behind
    p.tube('head','scarf',[(.158*S(a),.738+.006*S(3*a),.158*K(a)) for a in np.linspace(0,2*PI,17)],.03,8,.8,(0,1,0),smooth=1,cap=False);p.tube('mid','scarf',[(.186*S(a),.70-.012*K(a),.182*K(a)+.0) for a in np.linspace(0,2*PI,17)],.026,7,.8,(0,1,0),smooth=1,cap=False);p.box('mid','scarf',(0,.715,-.178),(.05,.032,.026),(10,0,0),taper=(.8,.8),bevel=.3)
    p.sheet('sc*+','tail',[[V(*q)+V(0,.03+.012*i,.0)-V(.004*i,0,0),V(*q)+V(.012,0,.012),V(*q)-V(0,.03+.014*i,0)+V(.004*i,0,0)] for i,q in enumerate(A)],thick=.018,step=(12,9),rim=lambda u:.86+.14*abs(np.sin(u*4*PI)))
    # stick arms: out, then forward to a twiggy hand
    p.tube('arm*','twig',[(.17,.635,-.02),(.25,.56,-.02),(.335,.475,.0)],[.018,.016,.02],6,smooth=2);p.tube('arm*','twig',[(.29,.522,-.01),(.32,.53,-.045),(.33,.55,-.06)],[.009,.006,.002],4,smooth=1);p.tube('fore*','twig',[(.335,.475,-.005),(.352,.51,.11),(.365,.545,.23)],[.02,.015,.017],6,smooth=2)
    for d,l in((V(-.30,.05,.8),.14),(V(.12,.22,.9),.155),(V(.55,.05,.7),.135),(V(-.6,.5,.35),.10)):
        a=V(.365,.545,.23);d=nrm(d);p.tube('hand*','twig',[a,a+d*l*.55+V(0,.02,0),a+d*l+V(0,-.02,.01)],[.013,.0105,.002],5,smooth=2)
    p.tube('hand*','twig',[(.355,.535,.21),(.35,.505,.27),(.335,.47,.30)],[.011,.009,.002],5,smooth=2)
    def snow(c):
        q=c.P;n=fbm(q@np.array([[6,3,0],[-3,11,0],[0,3,6]])+2,3);h=fbm(q@np.array([[5,4,0],[-4,17,0],[0,-7,5]])+9,3);o=mix(rgb('e2e8ec')[None],rgb('86aebe')[None],clip(sm(.46,.7,n)*.6+sm(.5,.66,h)*.6,0,.85));o=mix(o,rgb('ffffff')[None],sm(.46,.34,h)*.6);o=mix(o,rgb('6c9cb0')[None],sm(.0,-.95,c.N[:,1])*.55);return o
    def knit(a,b,ax):
        def f(c):
            k=c.uv[:,0] if ax=='tail' else (np.arctan2(c.P[:,1]-.70,.03)*0+c.uv[:,0]);o=mix(rgb(a)[None],rgb('0a1838')[None],clip(.3+.5*np.sin((c.P[:,0]+c.P[:,2])*300)*np.sin(c.P[:,1]*300)+.4*(fbm(c.P*25)-.4),0,1)*.6);st=sm(.07,.045,abs(k-.27))+sm(.05,.03,abs(k-.8));return mix(o,rgb(b)[None],clip(st,0,1)*.85)
        return f
    p.coat('tinysnowman',snow=snow,coal=iron('1c1a20','040406',.5,.45),carrot=lambda c:mix(mix(rgb('e0641a')[None],rgb('8c2c08')[None],sm(.3,.9,np.sin(c.uv[:,1]*60+6*fbm(c.P*20)))*.35),rgb('dcd8cc')[None],sm(.8,.9,c.uv[:,1])),felt=iron('242428','060608',.4,.35),sash=cloth('9c1430','380410'),brass=iron('d08c20','5c3408',.4,.7),scarf=knit('1e3c7c','90a8cc','n'),tail=knit('183060','90a8cc','tail'),twig=wood('7c5a34','34220e',n=16,way=2))
    def idle(t):
        o=dict(low=(1.5*S(t),0,2.5*S(t)),mid=(0,5*S(t),-3*S(t)),head=(2*S(2*t),20*S(t+.7),4*S(t)),hat=(0,0,3*S(2*t+1)));o['arm*']=lambda s:(0,s*(5*S(t+s)),s*(5+7*S(2*t+s)));o['fore*']=lambda s:(9*S(t+s),0,0);o['hand*']=lambda s:(0,0,14*S(2*t+s));return both(o,wave(t,'sc*',3,6,.8,0),wave(t,'sc*',3,7,.8,1))
    p.clip('Idle',3.2,idle)
    def run(t):
        u=max(0,S(t));o=dict(root=(6+7*S(t+.6),0,0,0,.12*u,0),low=(0,0,3*S(t+1)),mid=(4*S(t+.3),0,0,0,.012*S(t+.4),0),head=(-7*S(t+.4),0,0,0,.012*S(t+.2),0),hat=(-5,0,0,0,.022*max(0,S(t-.5)),0));o['arm*']=lambda s:(0,0,s*(8+18*S(t+.5)));o['fore*']=lambda s:(-10*S(t),0,0);return both(o,wave(t,'sc*',3,10,.8,0))
    p.clip('Run',.62,run);return p
