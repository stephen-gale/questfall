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
def seams(p,segs,w,col,mats,dark='17120e',only=None,k=.95):
    """trims along the plates' edges: a bright strip with a dark line each side"""
    a=rgb(col)
    def f(c,o):
        m=c.m(*mats)
        if not m.any():return o
        d=np.zeros(len(o));e=d.copy();h=d.copy()
        for s in segs:d=np.maximum(d,line(c,s,w));e=np.maximum(e,line(c,s,w*1.45));h=np.maximum(h,line(c,[V(*x)+V(0,w*.25,0) for x in s],w*.35))
        g=(.72+.5*fbm(c.P*V(38,38,38),2))[:,None];o=mix(o,rgb(dark)[None],e*m*.8);o=mix(o,a[None]*g,d*m*k);return mix(o,clip(a*1.35+.1,0,1)[None],h*m*.55)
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
    p=Pet(name,1250 if not tanks else 1000,res=72)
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
    p.lathe('jar*','stub',[(0,.1),(.09,.105),(.14,.15)],c,n=n);p.lathe('jar*','band',[(.12,.135),(.166,.15),(.172,.2),(.158,.225),(.132,.228)],c,n=n);p.lathe('jar*','band',[(.132,.445),(.168,.45),(.172,.49),(.15,.512),(.132,.512)],c,n=n);p.lathe('jar*','band',[(.15,.735),(.186,.745),(.184,.79),(.15,.835),(.06,.845)],c,n=n);p.lathe('jar*','stub',[(.072,.835),(.07,.9),(.06,.912),(0,.912)],c,n=10)
    q=_botcoat('3e3a48','121016','584e4c','161110','262829',_lens('c8c8c4','ffffff','70706c'),'c8b8b0','5c5c5a','4c4e50','544a48','0a090c','4c5050')
    q.update(band=iron('3c4040','101212',.5,.55),stub=iron('8c908c','2a2c2c',.4,.7),glass=lambda c:mix(rgb('8ca0a8')[None],rgb('e4ecf0')[None],clip(sm(.05,.02,abs(c.uv[:,0]%.25-.1))*.8+sm(.03,.0,abs(c.uv[:,0]%.25-.16))*.5,0,1)),fuel=lambda c:mix(rgb('9c94b8')[None],rgb('e8e4f4')[None],clip(sm(.35,.7,fbm(c.P*22))+sm(.225,.24,c.P[:,1])*.6,0,1)),front=iron('5c5666','18161e',.45,.9));p.coat('warbot',**q);p.kind(eye='glow',glass='clear')
    _botmoves(p,True);return p
# ---- the clockwork hen, and the same with two rockets strapped to her
def _hen(name,rocket=False):
    p=Pet(name,600,res=60)
    v=dict(A=(0,.875,.11),Ab=(.03,.865,.10),B=(0,.815,.27),Bs=(.05,.80,.235),K=(0,.785,.30),Ks=(.043,.755,.262),T=(0,.645,.335),J=(.082,.72,.17),Jk=(.098,.70,.115),Ju=(.03,.69,.235),Ju0=(0,.69,.24),
        N=(0,.665,.235),Nf=(.05,.665,.225),Ns=(.105,.66,.14),Nb=(.055,.68,.075),Nm=(0,.70,.055),C=(0,.395,.315),W=(.29,.39,.12),D=(0,.52,.02),Ds=(.07,.51,.01),Rs=(.12,.43,-.27),R=(0,.45,-.32),K0=(0,.27,-.19),Kb=(.15,.28,-.19),Q=(0,.2,.13),Pf=(.165,.115,.07),Pb=(.165,.115,-.13),Pi=(.045,.115,-.11),Pj=(.045,.115,.08),Qb=(0,.2,-.13),X=(.17,.24,.12),Xb=(.185,.24,-.14))
    hd=[('A Ab Bs B','helm'),('Ab Jk Bs','helm'),('B Bs Ks K','brow'),('Bs Jk J Ks','cheek'),('K Ks T','beak'),('Ks Ju T','beak'),('Ks J Ju','cheek'),('Ju Ju0 T','beak'),('Ju Ju0 N Nf','under'),('J Ju Nf Ns','under'),('A Ab Nb Nm','ribs'),('Ab Jk Nb','ribs'),('Jk J Ns','ribs'),('Jk Ns Nb','ribs')]
    bd=[('N Nf C','plate'),('Nf W C','plate'),('Nf Ns W','plate'),('Ns Nb Ds','plate'),('Ns Ds W','plate'),('Nb Nm D Ds','plate'),('Ds D R Rs','plate'),('Ds Rs W','plate'),('C W X','lower'),('C X Q','lower'),('Q X Pf Pj','cuff'),('W X Xb','lower'),('W Xb Kb','ribs'),('X Xb Pb Pf','cuff'),('W Rs Kb','ribs'),('Rs R K0 Kb','plate'),('K0 Kb Xb Qb','plate'),('Qb Xb Pb Pi','cuff'),('Q Pj Pi Qb','under'),('Pj Pf Pb Pi','under')]
    p.bone('hips',(0,.25,0));p.bone('chest',(0,.4,0),'hips');p.bone('head',(0,.68,.12),'chest');p.bone('leg*',(.075,.15,-.02),'hips');p.bone('foot*',(.075,.04,-.02),'leg*');p.bone('tail',(0,.43,-.26),'hips');p.bone('wing*',(.14,.5,.03),'chest');p.bone('drop*',(.09,.7,.14),'head')
    facets(p,'head',v,hd,(0,.74,.17));facets(p,'chest',v,bd,(0,.36,.0));V_=lambda s_:[v[k] for k in s_.split()]
    gold=[V_(x) for x in('A B K','Ab Bs Jk','B Bs Ks J','K Ks J','N Nf Ns Nb Nm','N C W Ns','Nb Ds','D Ds W','R Rs W','Rs Kb','C X','W X','W Xb','W Kb','C W','X Xb','Q X','Kb Xb','R Rs','K0 Kb','Qb Xb')]
    p.over(_henink);seams(p,gold,.0085,'c07a28',('helm','brow','cheek','plate','lower','cuff','ribs','beak'))
    bolts(p,[(.05,.48,.27),(.17,.45,.18),(.09,.6,.18),(.11,.31,.2),(.17,.33,.05),(.1,.135,.08),(.165,.15,0),(.165,.16,-.08),(.04,.5,-.12),(.09,.46,-.2),(.09,.35,-.25)],.0085,('plate','lower','cuff'),'b8b4a8')
    p.ball('head','eye',(.072,.795,.19),(.03,.023,.016),look=(.86,.32,.42),both=True,n=10);ring(p,'head','brow',(.066,.793,.187),.03,.008,nrm(V(-.42,0,.86)),(0,1,0),8,4,True)
    cb=[(-.10,.0),(-.105,.05),(-.115,.115),(-.07,.092),(-.045,.095),(-.052,.125),(-.022,.155),(.015,.15),(.022,.12),(.05,.108),(.06,.125),(.092,.1),(.085,.06),(.1,.02),(.09,-.055),(.0,-.02)]
    for s_ in(1,-1):p.plate('head','comb',cb,(s_*.022,.862,.185),(0,-90,s_*-13),.018)
    # a pair of little drivers hung at the cheeks, coil legs, wedge feet
    p.tube('drop*','wire',[(.098,.705,.16),(.108,.66,.175),(.112,.62,.18)],[.004,.004,.004],5,smooth=2);p.lathe('drop*','brass',[(0,.525),(.013,.53),(.018,.56),(.016,.6),(.008,.615),(0,.62)],(.112,0,.18),n=7)
    for i in range(5):p.lathe('leg*','coil',[(.016,.025+i*.022),(.024,.032+i*.022),(.024,.04+i*.022),(.016,.047+i*.022)],(.075,0,-.01),n=7)
    facets(p,'foot*',dict(a=(.045,.004,-.12),b=(.15,.004,-.10),c=(.115,.004,.10),d=(.17,.004,.33),e=(.055,.004,.2),h=(.09,.05,-.02),g=(.085,.045,-.08)),[('a b g','foot'),('b h g','foot'),('b c h','foot'),('c d h','foot'),('d e h','foot'),('e a h','foot'),('a g h','foot'),('a b c d e','under')],(.1,.01,0))
    # wings of oxblood leather bound in brass, the tail a fan of plates
    if rocket:wg=[[(.12,.50,.09),(.15,.51,.0),(.15,.50,-.08)],[(.27,.44,.1),(.29,.46,.0),(.27,.45,-.09)],[(.44,.345,.07),(.475,.35,.0),(.44,.35,-.06)]]
    else:wg=[[(.135,.44,.06),(.115,.5,.05),(.08,.525,.03)],[(.215,.44,-.09),(.175,.505,-.1),(.11,.53,-.11)],[(.245,.455,-.235),(.215,.5,-.27),(.15,.525,-.25)]]
    p.sheet('wing*','wing',wg,thick=.03,step=(8,10),rim=lambda u:.86+.14*np.sin(u*PI)**.5)
    facets(p,'tail',dict(a=(0,.45,-.24),b=(.07,.42,-.24),c=(.26,.70,-.40),d=(0,.80,-.47),e=(0,.41,-.29),f=(.07,.395,-.28),g=(.26,.685,-.425),h=(0,.775,-.505)),[('a b c d','fan'),('e f g h','fan'),('b c g f','rim'),('c d h g','rim')],(0,.55,-.38))
    p.over(_fanink)
    return p
def _henink(c,o):
    """ribs of black rubber: nested chevrons under the breast, a fan from the wing's root"""
    q=c.P;x=abs(q[:,0]);g=rgb('6c6c6a');k=rgb('0e0d0e');low=c.m('lower')*(q[:,2]>.13)*(q[:,1]<.39);s=q[:,1]-.62*x*x/.29-.12*x;inn=low*sm(.215,.23,q[:,1]-.62*x);r=mix(k[None],g[None],sm(.25,.8,np.sin(s*300))*.8);o=mix(o,r,inn)
    a=np.arctan2(q[:,1]-.39,q[:,2]-.12);rb=c.m('ribs');side=rb*(q[:,1]<.5);r=mix(k[None],g[None],sm(.3,.85,np.sin(a*34))*.75);o=mix(o,r,side);r=mix(k[None],g[None],sm(.3,.85,np.sin((q[:,1]-q[:,2]*.6)*330))*.75);return mix(o,r,rb*(q[:,1]>.5))
def _fanink(c,o):
    q=c.P;m=c.m('fan');x=abs(q[:,0]);r=np.hypot(x,(q[:,1]-.40)*1.15);
    if not m.any():return o
    a=rgb('c8902c');d=rgb('1a1610');n=(.75+.5*fbm(q*V(30,30,30),2))[:,None];o=mix(o,d[None],m*sm(.012,.006,abs(r-.215))*.85);e=x-(q[:,1]-.42)*.68-.055;gold=np.maximum(np.maximum(sm(.35,.36,r+.05*x),sm(-.03,-.024,e)),sm(.017,.012,x));o=mix(o,d[None],m*np.maximum(sm(.335,.35,r+.05*x),np.maximum(sm(-.04,-.03,e),sm(.024,.018,x)))*.8);return mix(o,a[None]*n,m*gold)
def _hencoat():
    gr=panel('6e7468','20221e',edge=.05,k=.6);ox=lambda c:_wing(c)
    return dict(helm=iron('4c5048','14140f',.6),brow=iron('b87a2a',k=.5),cheek=iron('6c1c18','20060a',.5,.3),beak=iron('d4d4d0','70706c',.35,.8),under=metal('2c2824'),ribs=flat('141212'),plate=gr,lower=iron('5c6258','1a1c18',.6),cuff=iron('c8801e','5a2c08',.6,.6),comb=panel('d84414','5c0c04',edge=.07),eye=eye('20b050','085828',size=.3,iris_at=.85,core='80ffb0'),wire=metal('1c1a1c'),brass=iron('c08838',k=.5),coil=lambda c:mix(rgb('8c8c88')[None],rgb('141214')[None],sm(.0,.4,np.sin(c.P[:,1]*2*PI/.022*.5))),foot=iron('74201a','200608',.6,.55),wing=ox,fan=iron('767c70','20221e',.55,.45),rim=iron('c08a30',k=.5))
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
    a,b=V(.37,.47,-.60),V(.45,.72,.72);l=np.linalg.norm(b-a);n=8
    turned(p,'rocket*','bore',a+.012*(b-a),b,[(0,.10),(.06,.10),(.105,.07),(.15,.035),(.195,.0)],n,squash=(1,1.05))
    turned(p,'rocket*','log',a,b,[(.19,.012),(.225,.0),(.235,.05),(.235,.115),(.205,.125),(.198,.155),(.215,.2),(.225,.33),(.215,.46),(.2,.505),(.198,.56),(.2,.6)],n,squash=(1,1.05))
    turned(p,'rocket*','nose',a,b,[(.17,.585),(.245,.575),(.262,.6),(.25,.66),(.165,.80),(.075,.93),(.0,1.0)],n,squash=(1,1.05))
    R=eul(aim(a,b))
    for y,r in((.14,.212),(.175,.216),(.505,.212),(.54,.212)):ring(p,'rocket*','rope',a+R@V(0,y*l,0),r,.021,R@V(1,0,0),R@V(0,0,1.05),16,6)
    p.box('rocket*','cuff',(.17,.53,-.03),(.07,.028,.075),(0,0,18));p.box('rocket*','cuff',(.15,.47,-.16),(.06,.02,.03),(0,0,24))
    def nose(c):
        u,v=c.uv.T;o=_plank('a8301a','5a100c')(c);w=rgb('e4bc94');x=(abs((u-.02+.5)%1-.5))*2*PI*(1.25-v*1.05);y=v;ink=np.zeros(len(u));g=lambda d,k:sm(k*1.25,k*.75,d)
        e=lambda cx,cy,r:g(abs(np.hypot((x-cx)*1.0,(y-cy)*1.9)-r),.022);ink=np.maximum(ink,g(np.hypot(x-.22,(y-.64)*1.9),.05));br=y-(.70+.14*x);ink=np.maximum(ink,g(abs(br),.013)*(x<.4)*(x>.06));m=.40+.35*x*x;top=g(abs(y-m-.05),.014)*(x<.5);bot=g(abs(y-m+.045),.014)*(x<.42);teeth=g(abs((x+.0)%.16-.08),.014)*(abs(y-m)<.05)*(x<.46);ink=np.maximum.reduce([ink,top,bot,teeth]);o=mix(o,w[None],ink*(.75+.3*fbm(c.P*40)));o=mix(o,rgb('40100c')[None],sm(.16,.1,v)*.7);return mix(o,rgb('e8dcc0')[None],sm(.9,.94,v+.03*fbm(c.P*50)))
    q=_hencoat();q.update(log=_log,nose=nose,bore=lambda c:mix(rgb('160a0a')[None],rgb('6c3a30')[None],sm(.2,.8,np.sin(c.uv[:,1]*70))*sm(.0,.5,c.uv[:,1])),rope=lambda c:mix(rgb('7c6470')[None],rgb('281a24')[None],sm(.1,.8,np.sin(c.uv[:,1]*2*PI*26+c.uv[:,0]*2*PI))));p.coat('rocketchicken',**q);p.kind(eye='glow');_henmoves(p,True);return p
def _plank(a,d):
    w=wood(a,d,n=9,way=2);D=rgb(d)*.4
    def f(c):o=w(c);k=abs((c.uv[:,0]*8+.5)%1-.5);o=mix(o,rgb('d06a30')[None],sm(.045,.02,k)*.55);return o*(.8+.4*fbm(c.P*7))[:,None]
    return f
def _log(c):
    o=_plank('8c2c18','3c0c0c')(c);v=c.uv[:,1];d=cells(np.stack([c.uv[:,0]*7,v*3,v*0],-1),'near');o=mix(o,rgb('2c0a10')[None],sm(.2,.1,d)*.7+sm(.03,.015,abs(d-.27))*.6);return mix(o,rgb('d87830')[None],sm(.02,.008,abs(v-.055))*.6)
