"""Small furred beasts: rabbits, the rat, the prairie dog, the deer, the lamb, the pug, the skunk, the wolpertinger, the stone tigers, the panda cub and the elephants."""
from petkit import *

# ---- shared by several
def _by(a,b,k):
    """paint a, turning to b where k(c) is 1"""
    a,b=(x if callable(x) else flat(x) for x in(a,b));return lambda c:mix(a(c),b(c),clip(k(c),0,1))
def _inner(a,b,edge=.42):
    """an ear: a outside, b within its rim where it faces forward"""
    x,y=rgb(a),rgb(b);return lambda c:mix(x[None]*(.75+.5*fbm(c.P*55))[:,None],y[None]*(.75+.4*sm(0,.8,c.uv[:,1])+.2*(fbm(c.P*40)-.5))[:,None],sm(edge,edge*.6,abs(c.uv[:,0]-.5))*sm(.98,.75,c.uv[:,1])*sm(-.05,.15,c.N[:,2]))
def _band(p,part,m,c,a,b,w,n=26,off=.006,thick=.02,both=False,arc=(0,2*PI)):
    """a strap laid round the skins made so far: from inside at c, the way round going by a and b, `w` how wide"""
    a,b,c=V(*a),V(*b),V(*c);x=nrm(np.cross(a,b));P=[];t=np.linspace(*arc,n)
    for s in(-.5,.5):P.append([p.onto(c+x*w*s,a*np.cos(i)+b*np.sin(i))+nrm(a*np.cos(i)+b*np.sin(i))*off for i in t])
    p.sheet(part,m,[P[0],(np.array(P[0])+P[1])/2,P[1]],thick=thick,step=(int((n-1)*1.0),2),both=both);return np.array(P).mean(0)
def _strap(a,edge=None,n=14,studs=None):
    """leather: dark edges, a light line inside them, stitches; `studs` a colour, one every so often"""
    a=rgb(a);e=a*.35 if edge is None else rgb(edge)
    def f(c):
        u,v=c.uv.T;g=abs(v-.5)*2;o=a[None]*(.72+.5*fbm(c.P*30))[:,None];o=mix(o,clip(a*1.6,0,1)[None],sm(.12,.04,abs(g-.72))*.7);o=mix(o,e[None],sm(.82,.92,g))
        if studs:r=np.hypot((((u*n)%1)-.5)*1.2,(v-.5)*1.1);o=mix(o,e[None],sm(.3,.24,r));o=mix(o,rgb(studs)[None],sm(.22,.16,r))
        return o
    return f
def _hop(t,up=.15,fore='fore*',hind='hind*',foot='foot*',lift=.05):
    """a rabbit's leap: off the hind feet, down on the fore"""
    a=max(0,S(t));c=K(t);return{'root':(-13*c,0,0,0,up*a+lift*max(0,c)*1.6+lift*max(0,-c)*.6+.03,0),hind:(6+38*K(t-.5),0,0),foot:(26*max(0,S(t)),0,0),fore:(22*K(t-.3)-4,0,0),'chest':(-7*K(t-.8),0,0),'head':(9*c,0,0)}

def _f(a,d=None,under=None,k=.2,fine=62,at=-.35,way=(0,.35,1),soft=.3):
    """a finer, quieter coat than `fur`: thin locks, and broad soft light and dark"""
    a=rgb(a);d=a*.55 if d is None else rgb(d);g=fur(a,d,under,k,fine,at,way);return lambda c:mix(g(c),d[None],(soft*sm(.42,.72,fbm(c.P*4/c.S+9,2)))*(1 if under is None else sm(at-.2,at+.25,c.N[:,1])))
def _socket(c,o,at,r,k=.6,col=None,only=None):
    """soft dark (or `col`) round an eye"""
    w=clip(spot(c,at,r,soft=1.1)*k,0,1)
    if only:w=w*c.m(*only)
    return o*(1-w[:,None]) if col is None else mix(o,rgb(col)[None],w)
# ---- rabbits
def _rabbit(p,big=1.,ears=True):
    """the hunched body, feet and tail all of them share"""
    p.bone('hips',(0,.3,-.2));p.bone('chest',(0,.27,.05),'hips');p.bone('neck',(0,.29,.2),'chest');p.bone('head',(0,.31,.28),'neck')
    p.bone('fore*',(.1,.17,.14),'chest');p.bone('hind*',(.17,.22,-.17),'hips');p.bone('foot*',(.18,.06,-.32),'hind*');p.bone('tail',(0,.27,-.44),'hips')
    p.skin(.024,1)
    p.ell('hips','coat',(0,.315,-.2),(.205,.225,.27));p.ell('hips','coat',(0,.2,-.24),(.2,.16,.24));p.ell('chest','coat',(0,.3,.03),(.17,.18,.2));p.ell('chest','breast',(0,.19,.12),(.155,.135,.17));p.ell('chest','coat',(0,.2,-.05),(.16,.14,.2));p.cap('neck','coat',(0,.29,.12),(0,.3,.26),.145,.105)
    p.ell('hind*','coat',(.165,.2,-.2),(.075,.15,.16),rot=(-18,0,0));p.ell('hind*','coat',(.18,.09,-.23),(.055,.075,.13))
    p.skin(.011,.5)
    p.cap('foot*','leg',(.18,.055,-.34),(.195,.045,-.05),.05,.048,flat=(0,1,0,.85));p.ell('foot*','leg',(.18,.09,-.29),(.052,.06,.09))
    for x in(-.034,0,.034):p.cap('foot*','leg',(.195+x,.034,-.05),(.198+x*1.25,.026,.04),.024,.022)
    p.cap('fore*','leg',(.114,.13,.19),(.118,.04,.27),.05,.04)
    for x in(-.027,0,.027):p.cap('fore*','leg',(.118+x,.028,.27),(.12+x*1.3,.022,.35),.021,.0185)
    p.ell('tail','tail',(0,.29,-.485),(.066,.085,.05),rot=(-25,0,0));p.ell('tail','tail',(0,.37,-.52),(.03,.05,.026),rot=(-15,0,0))
@pet
def comp_rabbit():
    p=Pet('comp_rabbit',4200);_rabbit(p)
    E=[(.045,.41,.29),(.06,.51,.24),(.08,.61,.18),(.09,.7,.11)];p.chain('ear*',E,'head')
    p.skin(.013,.75);p.cap('neck','coat',(0,.29,.08),(0,.315,.28),.155,.1)
    p.ell('head','face',(0,.33,.33),(.106,.102,.13));p.ell('head','face',(.06,.275,.34),(.062,.062,.085),both=True);p.cap('head','face',(0,.345,.38),(0,.29,.475),.062,.036);p.ell('head','muzzle',(.024,.254,.462),(.032,.03,.036),both=True);p.ell('head','chin',(0,.222,.435),(.032,.024,.045));p.ell('head','face',(.05,.36,.375),(.032,.026,.04),both=True)
    p.brick('head','mouth',(0,.236,.49),(.026,.004,.03),soft=.003,cut=True);p.brick('head','mouth',(0,.262,.505),(.003,.022,.02),soft=.002,cut=True)
    p.sheet('ear*+','ear',[[(.024,.405,.325),(.055,.41,.305),(.066,.4,.262)],[(.014,.5,.305),(.074,.505,.25),(.098,.49,.18)],[(.022,.61,.26),(.094,.615,.19),(.126,.595,.105)],[(.042,.7,.185),(.1,.705,.125),(.122,.68,.055)],[(.076,.738,.122),(.094,.738,.098),(.102,.728,.075)]],thick=.03,bulge=-.024,step=(6,9))
    p.ball('head','eye',(.045,.335,.375),(.029,.031,.021),look=(.85,.1,.62),both=True,sit=.6);p.ball('head','nose',(0,.288,.45),(.02,.013,.013),look=(0,.12,1),sit=.45,n=10)
    for y,k in((.262,.03),(.252,.0),(.242,-.03)):p.tube('head','whisker',[(.05,y,.475),(.11,y+k*.6,.485),(.165,y+k*1.4,.465)],[.0034,.0028,.001],4,both=True,smooth=2,cap=False)
    def one(a,d,under,ear,inn,nose,**k):
        c=_f(a,d,under,at=-.45);return{**dict(coat=c,breast=_f(under),leg=_f(mix(rgb(a),rgb(under),.3),d),tail=fur(under,k=.35),face=_f(mix(rgb(a),rgb(under),.2),d),muzzle=fur(under,k=.3),chin=fur(under,k=.3),mouth='2c1812',ear=_inner(ear,inn),eye=eye('4a2a14','080606',slit=1,size=.72,iris_at=.93),nose=nose,whisker='1c1612'),**k}
    p.coat('brownrabbit',**one('7a6048','46331f','977b5a','46342a','5e4838','4e3020'))
    p.coat('snowshoerabbit',**one('d2cec0','8e8878','e6e2d6','9a9584','b4aa9a','7a6450'))
    s=one('e4d9c8','b89c80','eee6da','46321e','66502e','574022');d=_f('5c4a2c','32240f',k=.5,fine=44)
    def saddle(c):
        q=c.P;n=fbm(q*11,2)-.5;k=sm(-.03,.03,q[:,1]-.37+.16*n-.35*clip(q[:,2]+.02,0,1))*sm(.1,.02,q[:,2]+.12*n)*sm(-.49,-.4,q[:,2]+.1*n)
        for x,y,z,r in((.16,.3,.06,.034),(.16,.22,.1,.02),(.2,.19,-.1,.022),(.21,.16,-.18,.03),(.2,.3,-.39,.022),(.16,.33,.13,.018)):k=np.maximum(k,spot(c,(x,y,z),(.08,r*.8,r)))
        return k
    s['coat']=_by(s['coat'],d,saddle);s['face']=_by(s['face'],_f('7a5e3c','503a20'),lambda c:np.maximum(spot(c,(.085,.36,.385),(.06,.062,.075)),spot(c,(0,.27,.5),(.036,.036,.05))));s['muzzle']=_by(s['muzzle'],'6e5630',lambda c:sm(.265,.28,c.P[:,1])*.9);p.coat('springrabbit',**s)
    def lines(c,o):
        o=_socket(c,o,(.09,.34,.375),(.05,.043,.058),.62,only=('face',));o=mix(o,V(1,.96,.88)[None],spot(c,(.085,.392,.4),(.03,.012,.03),soft=1)*c.m('face')*.35)
        t=sum(line(c,[(.118+x,.062,.36),(.118+x,.03,.29)],.004)+line(c,[(.197+x,.07,.04),(.196+x,.06,-.05)],.004) for x in(-.0145,.0145));return shadeby(o,clip(t,0,1)*c.m('leg'),.65)
    p.over(lines)
    p.clip('Idle',3.4,lambda t:both(dict(chest=(1.4*S(t),0,0),head=(3*S(2*t)-1,9*S(t),1.5*S(t)),tail=(0,8*S(4*t)*max(0,S(t)),0)),{'ear*':(0,0,0)} and wave(t,'ear*',3,3,.5,0,1.2),{'ear0*':lambda s:(0,0,(5 if s>0 else 2)*S(t*2+s))}))
    p.clip('Run',.62,lambda t:both(_hop(t),wave(t,'ear*',3,10,.6,0,1.15),dict(tail=(12*S(t),0,0))))
    return p

# ---- the ones that sit up
@pet
def comp_prairiedog():
    p=Pet('comp_prairiedog',4300)
    p.bone('hips',(0,.22,-.12));p.bone('chest',(0,.5,.0),'hips');p.bone('neck',(0,.74,.11),'chest');p.bone('head',(0,.82,.17),'neck')
    p.bone('arm*',(.11,.67,.14),'chest');p.bone('fore*',(.12,.56,.23),'arm*');p.bone('hand*',(.095,.66,.33),'fore*');p.bone('foot*',(.17,.07,-.06),'hips');p.bone('tail',(0,.2,-.38),'hips')
    p.skin(.028,1)
    p.ell('hips','coat',(0,.24,-.13),(.255,.19,.27));p.ell('hips','coat',(0,.4,-.09),(.225,.25,.24),rot=(18,0,0));p.ell('chest','coat',(0,.58,.01),(.155,.2,.17),rot=(24,0,0));p.ell('chest','coat',(0,.7,.08),(.115,.12,.12));p.ell('chest','belly',(0,.42,.07),(.12,.24,.09));p.ell('chest','belly',(0,.62,.135),(.075,.13,.06))
    p.ell('hips','coat',(.15,.17,-.05),(.09,.13,.16),both=True)
    p.cap('arm*','coat',(.115,.67,.12),(.125,.565,.22),.055,.04);p.cap('fore*','arm',(.125,.565,.22),(.098,.655,.32),.038,.027)
    p.skin(.012,.35)
    p.cap('hand*','hand',(.098,.655,.325),(.09,.64,.38),.03,.027)
    for x in(-.02,.002,.024):p.cap('hand*','hand',(.09+x,.638,.385),(.088+x*1.2,.6,.425),.0135,.008)
    p.cap('foot*','foot',(.175,.05,-.1),(.195,.04,.12),.05,.045,flat=(0,1,0,.8));p.ell('foot*','foot',(.185,.08,.0),(.042,.05,.07))
    for x in(-.035,0,.035):p.cap('foot*','foot',(.198+x,.028,.12),(.202+x*1.3,.018,.215),.021,.013)
    p.skin(.013,.75)
    p.cap('neck','coat',(0,.64,.05),(0,.84,.19),.13,.098);p.ell('head','face',(0,.865,.215),(.102,.1,.115));p.cap('head','face',(0,.89,.22),(0,.945,.15),.085,.045);p.ell('head','cheek',(.06,.815,.255),(.053,.05,.068),both=True);p.cap('head','face',(0,.87,.28),(0,.81,.365),.064,.036)
    p.ell('head','muzzle',(.024,.795,.352),(.03,.029,.033),both=True);p.ell('head','muzzle',(0,.765,.325),(.03,.022,.04));p.brick('head','mouth',(0,.777,.375),(.026,.004,.028),soft=.003,cut=True);p.brick('head','mouth',(0,.8,.392),(.003,.02,.02),soft=.002,cut=True)
    p.ell('head','coat',(.092,.9,.155),(.022,.028,.015),rot=(0,35,-15),both=True)
    p.ell('tail','tail',(0,.2,-.4),(.04,.045,.05));p.ell('tail','tail',(0,.24,-.44),(.032,.05,.026),rot=(-20,0,0))
    p.ball('head','eye',(.05,.875,.24),(.029,.033,.021),look=(.82,.08,.6),both=True,sit=.6);p.ball('head','nose',(0,.828,.35),(.02,.0155,.014),look=(0,.1,1),sit=.45,n=10)
    for x in(-.02,.002,.024):p.tube('hand*','claw',[(.088+x*1.2,.602,.424),(.087+x*1.25,.578,.43)],[.0065,.0015],5,smooth=2,cap=False)
    for x in(-.035,0,.035):p.tube('foot*','claw',[(.202+x*1.3,.022,.222),(.203+x*1.35,.012,.25)],[.009,.002],5,smooth=2,cap=False)
    for y,k in((.803,.02),(.795,-.01)):p.tube('head','whisker',[(.045,y,.365),(.1,y+k,.375),(.14,y+k*2,.36)],[.003,.0024,.001],4,both=True,smooth=2,cap=False)
    w=(0,1,-.25);top=_f('8c5c26','553512',way=w,k=.2,fine=50);co=_by(top,_f('70400f','42240a',way=w,k=.2,fine=50),lambda c:sm(.42,.22,c.P[:,1])*sm(0,-.2,c.P[:,2]))
    be=_f('d8c8a4','a88c5c',way=(0,1,0),k=.25,fine=40)
    p.coat('prairiedog',coat=_by(co,be,lambda c:sm(.085,.055,abs(c.P[:,0])+.03*fbm(c.P*24))*sm(.3,.6,c.N[:,2])*sm(.13,.19,c.P[:,1])*sm(.75,.7,c.P[:,1])),belly=_by(co,be,lambda c:sm(.105,.075,abs(c.P[:,0])+.03*fbm(c.P*24))*sm(.13,.2,c.P[:,1])),arm=_f('b48a50','7c5226'),hand=_f('7a4c1c','4a2c0e'),foot=_f('74491e','46290e'),face=_f('8e6030','5a3816',way=(0,.5,-1)),cheek=_f('c8965a','94602c',way=(0,.5,-1)),muzzle=_f('dcc090','b08a54'),mouth='3a1a0e',tail=_f('b87c48','8a5226'),eye=eye('2a1838','0a060e',size=.7,iris_at=.95),nose='46241a',claw=bone('3a2a1c','2a1a10'),whisker='2c1c12')
    def over(c,o):
        o=_socket(c,o,(.092,.875,.25),(.05,.046,.058),.6,only=('face','cheek'));o=mix(o,rgb('d09a88')[None],spot(c,(.09,.925,.24),(.04,.015,.045),soft=1)*c.m('face')*.7)
        t=sum(line(c,[(.2+x,.06,.17),(.198+x,.06,.1)],.004)*c.m('foot') for x in(-.018,.018));return shadeby(o,t,.6)
    p.over(over)
    p.clip('Idle',3.2,lambda t:{'chest':(1.6*S(t),2*S(t),0),'neck':(0,8*S(t),0),'head':(3*S(2*t),12*S(t),2*S(t)),'arm*':lambda s:(3*S(2*t+s),0,0),'hand*':lambda s:(9*S(4*t+s),0,0),'tail':(14*S(4*t),0,0)})
    p.clip('Run',.5,lambda t:{'root':(10+4*S(2*t),0,5*S(t),.012*S(t),.045+.035*abs(S(t)),0),'chest':(6+3*S(2*t),0,-4*S(t)),'neck':(-8,0,0),'head':(-8,0,-2*S(t)),'foot*':lambda s:(30*S(t+(0 if s>0 else PI))-8,0,0),'arm*':lambda s:(-20*S(t+(0 if s>0 else PI)),0,0),'hand*':lambda s:(8*S(2*t),0,0),'tail':(20*S(2*t),0,0)})
    return p
@pet
def comp_whiskers():
    p=Pet('comp_whiskers',4000)
    p.bone('hips',(0,.24,-.12));p.bone('chest',(0,.5,.08),'hips');p.bone('neck',(0,.72,.25),'chest');p.bone('head',(0,.81,.31),'neck');p.bone('jaw',(0,.8,.42),'head')
    p.bone('arm*',(.11,.66,.22),'chest');p.bone('fore*',(.145,.53,.27),'arm*');p.bone('hand*',(.11,.5,.37),'fore*');p.bone('foot*',(.19,.13,-.02),'hips')
    T=[(0,.19,-.4),(0,.17,-.56),(0,.18,-.72),(0,.23,-.87),(0,.31,-.99),(0,.41,-1.07)];p.chain('tail',T,'hips')
    p.skin(.028,1)
    p.ell('hips','coat',(0,.24,-.16),(.235,.175,.25),rot=(-20,0,0));p.ell('hips','coat',(.145,.22,-.1),(.105,.14,.16),both=True);p.ell('hips','coat',(0,.37,-.02),(.205,.21,.21),rot=(35,0,0));p.ell('chest','coat',(0,.54,.12),(.17,.19,.18),rot=(35,0,0));p.ell('chest','coat',(0,.68,.23),(.13,.14,.14),rot=(30,0,0));p.ell('chest','belly',(0,.36,.11),(.13,.2,.09),rot=(28,0,0));p.ell('chest','belly',(0,.58,.27),(.08,.12,.06),rot=(28,0,0))
    p.cap('neck','coat',(0,.66,.22),(0,.8,.32),.13,.115);p.cap('hips','coat',(0,.2,-.32),(0,.19,-.42),.1,.056)
    p.cap('arm*','coat',(.115,.66,.21),(.15,.535,.265),.058,.043);p.cap('fore*','coat',(.15,.535,.265),(.12,.5,.35),.041,.028)
    p.skin(.01,.4)
    p.cap('hand*','pink',(.122,.502,.34),(.108,.497,.39),.023,.027)
    for x,y in((-.024,.008),(-.008,-.004),(.009,-.006),(.025,.002)):p.cap('hand*','pink',(.108+x,.494+y,.395),(.106+x*1.35,.478+y,.45),.0105,.007)
    p.cap('foot*','pink',(.185,.17,-.05),(.195,.05,-.045),.036,.026);p.cap('foot*','pink',(.195,.035,-.075),(.205,.03,.06),.028,.034,flat=(0,1,0,.7))
    for x in(-.035,-.013,.011,.034):p.cap('foot*','pink',(.206+x,.022,.06),(.212+x*1.7,.014,.18),.0145,.009)
    p.tube('tail+','tail',[(0,.19,-.38),*T[1:],(0,.47,-1.09)],[.057,.052,.047,.041,.033,.023,.008],10,smooth=5)
    p.skin(.012,.7)
    p.cap('neck','coat',(0,.64,.2),(0,.83,.34),.14,.098);p.ell('head','face',(0,.835,.35),(.098,.092,.12));p.ell('head','face',(.05,.8,.37),(.052,.055,.08),both=True);p.cap('head','face',(0,.85,.41),(0,.835,.55),.074,.036);p.ell('head','muzzle',(.022,.82,.545),(.029,.028,.04),both=True);p.cap('jaw','muzzle',(0,.775,.42),(0,.775,.515),.045,.023);p.brick('head','mouth',(0,.797,.53),(.05,.006,.085),soft=.005,cut=True);p.ell('head','face',(.045,.875,.42),(.03,.02,.045),both=True)
    p.sheet('head','ear',[[(.045,.9,.33),(.075,.905,.345),(.095,.875,.315)],[(.055,.945,.305),(.09,.94,.315),(.12,.905,.295)],[(.1,.985,.28),(.111,.982,.28),(.126,.955,.275)]],both=True,thick=.018,bulge=-.018,step=(6,6))
    p.ball('head','eye',(.045,.855,.4),(.0215,.021,.016),look=(.85,.25,.5),both=True,sit=.55);p.ball('head','nose',(0,.85,.53),(.021,.018,.017),look=(0,.2,1),sit=.4,n=10)
    p.sheet('head','tooth',[[(-.021,.812,.568),(0,.814,.576),(.021,.812,.568)],[(-.02,.785,.57),(0,.787,.578),(.02,.785,.57)],[(-.017,.752,.56),(0,.756,.568),(.017,.752,.56)]],thick=.016,step=(4,3))
    for y,k in((.83,.05),(.82,.005),(.81,-.04)):p.tube('head','whisker',[(.04,y,.555),(.11,y+k*.6,.575),(.18,y+k*1.5,.55)],[.0034,.0028,.001],4,both=True,smooth=2,cap=False)
    for x in(-.035,-.013,.011,.034):p.tube('foot*','claw',[(.212+x*1.7,.016,.185),(.213+x*1.75,.008,.212)],[.0075,.0015],5,smooth=2,cap=False)
    w=(0,.7,-.7);c0=_f('a3b8bf','6f8a93',way=w,k=.2,fine=44);b0=_f('dfe4e4','a3b0b4',way=(0,1,.5),k=.25,fine=34)
    def pk(c):
        q=c.P;o=rgb('b8625c')[None]*(.8+.4*fbm(q*30))[:,None];return shadeby(o,sm(.2,.7,np.sin((q[:,2]+q[:,1]*.8)*190)),.35)
    p.coat('whiskers',coat=_by(c0,b0,lambda c:sm(.115,.07,abs(c.P[:,0])+.03*fbm(c.P*20))*sm(.1,.5,c.N[:,2])*sm(.74,.68,c.P[:,1])),belly=b0,face=_f('b4c6cb','7f979e',way=(0,.2,-1),k=.3,fine=44),muzzle=_f('d4dada','9aa8ac'),mouth='5a1c18',pink=pk,tail=lambda c:mix(mix(rgb('a5524a')[None],rgb('cf8076')[None],sm(-.3,.9,np.sin(c.uv[:,1]*34*2*PI))),rgb('6a2c28')[None],sm(-.75,-1,np.sin(c.uv[:,1]*34*2*PI))*.8),ear=_inner('8ea6ae','b08a88'),eye=eye('d01818','300404',size=.42,iris_at=.9,rim='3a0808'),nose='1c2434',tooth=lambda c:shadeby(rgb('e8c86a')[None]*(1.1-.35*c.uv[:,1])[:,None],sm(.05,.02,abs(c.uv[:,0]-.5)),.6),whisker='2a3238',claw=bone('d8c0a8','a87468'))
    def over(c,o):
        o=_socket(c,o,(.09,.86,.41),(.035,.024,.06),.8,'b03830',('face',));o=shadeby(o,line(c,[(.05,.893,.5),(.09,.903,.43),(.112,.89,.37)],.006)*c.m('face')*.6,.55)
        return o
    p.over(over)
    p.clip('Idle',2.8,lambda t:both({'chest':(2*S(t),3*S(t),0),'neck':(2*S(t),7*S(t),0),'head':(2*S(6*t)*max(0,S(t))-2,9*S(t+.3),3*S(t)),'jaw':(3+3*S(6*t)*max(0,S(t)),0,0),'arm*':lambda s:(4*S(2*t+s),0,0),'hand*':lambda s:(10*S(3*t+s),0,0)},wave(t,'tail',5,6,.8,1),wave(t,'tail',5,3,.7,0,1.1)))
    p.clip('Run',.44,lambda t:both({'root':(14+4*S(2*t),0,4*S(t),0,.05+.03*abs(S(t)),0),'chest':(5+4*S(2*t),0,-4*S(t)),'neck':(-9,0,0),'head':(-8,0,0),'foot*':lambda s:(32*S(t+(0 if s>0 else PI))-8,0,0),'arm*':lambda s:(-24*S(t+(0 if s>0 else PI)),0,0),'jaw':(4,0,0)},wave(t,'tail',5,9,.9,1)))
    return p

# ---- hoofed ones
def _hoof(p,part,m,x,z,y=0.,w=.034,h=.06,l=.055):
    """two toes, side by side, cut flat underneath"""
    for s in(-1,1):p.box(part,m,(x+s*w*.52,y+h*.5,z+.012),(w*.46,h*.5,l),taper=(.82,.62),bevel=.25,lean=(0,-l*.28),both=False) if 0 else p.box(part,m,(x+s*w*.52,y+h*.5,z+.012),(w*.46,h*.5,l),taper=(.82,.62),bevel=.25,lean=(0,-l*.28))
def _graze(t,look=8):return{'chest':(1.1*S(t),0,0),'neck':(2.5*S(t),look*S(t),0),'head':(2.5*S(2*t),look*.6*S(t+.4),2*S(t))}
@pet
def comp_reindeer():
    p=Pet('comp_reindeer',3400)
    p.bone('hips',(0,.64,-.22));p.bone('chest',(0,.62,.14),'hips');p.bone('neck',(0,.68,.3),'chest');p.bone('head',(0,.79,.52),'neck');p.bone('tail',(0,.72,-.38),'hips')
    p.bone('fore*',(.09,.56,.22),'chest');p.bone('foreL*',(.1,.29,.23),'fore*');p.bone('hind*',(.095,.58,-.27),'hips');p.bone('hindL*',(.105,.33,-.35),'hind*')
    p.bone('rein',(0,.6,.52),'neck');p.bone('ear*',(.05,.81,.49),'head')
    p.skin(.022,1)
    p.ell('hips','coat',(0,.625,-.22),(.135,.13,.17));p.ell('hips','coat',(0,.585,-.04),(.13,.125,.2));p.ell('chest','coat',(0,.605,.16),(.125,.145,.16));p.ell('chest','breast',(0,.55,.25),(.085,.1,.09));p.ell('hips','coat',(.065,.6,-.26),(.075,.12,.12),both=True)
    p.cap('neck','coat',(0,.63,.22),(0,.75,.46),.11,.072);p.cap('neck','breast',(0,.58,.28),(0,.69,.46),.07,.045)
    p.cap('fore*','coat',(.085,.57,.2),(.1,.3,.225),.062,.036);p.cap('foreL*','leg',(.1,.3,.225),(.105,.09,.215),.033,.027);p.ell('foreL*','leg',(.1,.295,.232),(.035,.04,.035))
    p.cap('foreL*','sock',(.105,.13,.215),(.107,.055,.235),.028,.034)
    p.cap('hind*','coat',(.08,.58,-.26),(.1,.4,-.25),.095,.052);p.cap('hind*','coat',(.1,.4,-.25),(.105,.31,-.355),.045,.032);p.cap('hindL*','leg',(.105,.32,-.36),(.105,.09,-.315),.032,.027);p.cap('hindL*','sock',(.105,.14,-.32),(.107,.055,-.295),.029,.035)
    p.cap('tail','tail',(0,.72,-.37),(0,.725,-.47),.036,.026);p.cap('tail','tail',(0,.725,-.46),(0,.76,-.53),.028,.007)
    p.skin(.011,.6)
    p.cap('neck','coat',(0,.66,.3),(0,.77,.49),.092,.066);p.ell('head','face',(0,.785,.53),(.066,.07,.082));p.cap('head','face',(0,.785,.55),(0,.665,.68),.058,.036);p.ell('head','muzzle',(0,.655,.69),(.041,.036,.042));p.ell('head','muzzle',(0,.63,.665),(.03,.024,.045));p.brick('head','mouth',(0,.638,.7),(.05,.004,.04),rot=(35,0,0),soft=.003,cut=True);p.ell('head','face',(.042,.8,.565),(.026,.02,.035),both=True)
    p.ball('head','eye',(.03,.775,.575),(.02,.021,.016),look=(.9,.12,.42),both=True,sit=.55);p.ball('head','nose',(0,.68,.725),(.033,.029,.027),look=(0,.1,1),n=14)
    p.sheet('ear*','ear',[[(.035,.835,.5),(.05,.83,.515),(.06,.81,.5)],[(.055,.87,.475),(.085,.86,.49),(.1,.83,.475)],[(.105,.9,.45),(.112,.895,.452),(.118,.885,.45)]],both=True,thick=.018,bulge=-.014,step=(5,5))
    # antlers: a thick beam, forked and blunt, up, out and forward
    def ant(pts,r):p.tube('head','antler',pts,r,8,both=True,smooth=2)
    ant([(.03,.835,.53),(.06,.885,.545),(.11,.96,.6),(.16,1.03,.67),(.2,1.11,.72)],[.026,.024,.022,.022,.022])
    ant([(.055,.885,.55),(.065,.89,.62),(.055,.905,.7)],[.018,.017,.012]);ant([(.11,.955,.6),(.09,.955,.67),(.075,.985,.74)],[.018,.017,.012]);ant([(.12,.975,.6),(.15,1.0,.555)],[.016,.01])
    ant([(.195,1.1,.71),(.24,1.135,.755),(.29,1.14,.81)],[.021,.02,.014]);ant([(.198,1.1,.715),(.175,1.15,.77),(.15,1.165,.83)],[.02,.018,.012])
    for x in(1,-1):_hoof(p,'foreL'+'RL'[x>0],'hoof',x*.107,.245);_hoof(p,'hindL'+'RL'[x>0],'hoof',x*.107,-.285)
    # what it wears: the ruff of holly, the blanket and its fur, the girth and bells, the pack roll, the beaded rein
    c0=V(0,.655,.29);a=nrm(V(0,-.62,.78));b=nrm(V(0,.78,.62));n=17
    for r,(back,ln,off) in enumerate(((-.05,.125,.02),(.0,.115,.034),(.045,.1,.045))):
        for i in range(n):
            an=(i+.5*(r%2))/n*2*PI;d=V(1,0,0)*np.sin(an)+b*np.cos(an);q=p.onto(c0+a*back,d);w=np.cross(a,d);k=ln*(1.25 if np.cos(an)<-.3 else 1);e=q+d*(off+.012)-a*k*.55+d*.02;s=.034
            mid=(q+e)/2+d*.016;p.sheet('neck' if r else 'chest','holly'+str((i+r)%2),[[q-w*s*.5,q+d*.012,q+w*s*.5],[mid-w*s*1.15,mid+d*.012,mid+w*s*1.15],[e-w*s*.15,e,e+w*s*.15]],thick=.01,step=(2,3))
    for an in(2.4,3.0,3.7,1.7,4.5):
        d=V(1,0,0)*np.sin(an)+b*np.cos(an);p.ball('neck','berry',p.onto(c0,d)+d*.05,.017,n=8)
    B=[]
    for z in(.17,.09,.0,-.1):B.append([p.onto((0,.6,z),(np.sin(i),np.cos(i),0))+V(np.sin(i),np.cos(i),0)*.012 for i in np.linspace(-1.05,1.05,13)])
    p.sheet('chest','blanket',B,thick=.03,step=(14,5));R=[B[0]]+[[B[k][-1]] for k in(1,2)]+[B[3][::-1]]+[[B[k][0]] for k in(2,1)]+[[B[0][0]]]
    p.tube('chest','trim',[q+nrm(q-V(0,.6,q[2]))*.006 for z in R for q in z][::1],.0165,6,smooth=1,cap=False)
    _band(p,'chest','girth',(0,.6,.045),(0,-1,.0),(1,0,0),.036,20,.004,.016)
    for y in(.0,-.045,-.085):q=p.onto((0,.6+y,.045),(1,0,0));p.ball('chest','bell',q+V(.012,0,0),.021,both=True,n=10)
    p.lathe('chest','roll',[(0,-.2),(.03,-.2),(.062,-.19),(.066,-.17),(.066,-.09),(.07,-.075),(.07,-.05),(.066,-.035),(.068,0),(.066,.035),(.07,.05),(.07,.075),(.066,.09),(.066,.17),(.062,.19),(.03,.2),(0,.2)],(0,.785,-.15),rot=(0,0,90),n=12)
    for x in(1,-1):
        p.tube('neck','rein',[(x*.125,.68,.34),(x*.155,.57,.42),(x*.12,.5,.52),(x*.075,.56,.62),(x*.045,.665,.67)],.0125,6,smooth=5,cap=False)
    p.tube('head','bit',[(0,.7,.655),(.046,.69,.665),(.045,.65,.655),(0,.625,.645),(-.045,.65,.655),(-.046,.69,.665),(0,.7,.655)],.008,5,smooth=3,cap=False)
    co=_f('9a5620','5a2e10',k=.2,fine=50);wh=_f('ded6c6','a89c88',k=.2);dk=_f('3e2212','22120a',k=.2)
    def coat(c):
        q=c.P;o=co(c);r=abs(q[:,0])*1.2+abs(q[:,1]-.6)*.18;k=sm(-.31,-.345,q[:,2]+r*.35)*sm(.38,.44,q[:,1])*sm(.085,.07,abs(q[:,0])+.02*fbm(q*22));e=sm(-.29,-.325,q[:,2]+r*.35)*sm(.35,.41,q[:,1])*sm(.11,.09,abs(q[:,0]));o=mix(o,dk(c),e*.9);o=mix(o,wh(c),k)
        o=mix(o,dk(c),sm(.45,.3,q[:,1])*.75);o=mix(o,rgb('b9782e')[None],sm(-.2,-.75,c.N[:,1])*sm(.42,.47,q[:,1])*.7);return mix(o,dk(c),sm(.03,.012,abs(q[:,0]))*sm(.25,.32,q[:,2])*sm(.2,.6,c.N[:,1])*.8)
    leg=lambda c:mix(dk(c),wh(c),sm(.2,.09,c.P[:,1]+.05*fbm(c.P*30)))
    def face(c):o=co(c);return mix(mix(o,wh(c),sm(.02,.008,abs(c.P[:,0]))*sm(.6,.66,c.P[:,2])*.8),wh(c),sm(-.25,-.7,c.N[:,1])*.9)
    g=lambda a:lambda c:mix(rgb(a)[None]*(.75+.5*fbm(c.P*40))[:,None],rgb('8fb04a')[None],sm(.12,.03,abs(c.uv[:,0]-.5))*.75)*(1-.45*sm(.3,.5,abs(c.uv[:,0]-.5)))[:,None]
    def roll(c):
        x=abs(c.P[:,0]);o=cloth('1e4a34','0c241a',fold=.5)(c);r=np.hypot(c.P[:,1]-.785,c.P[:,2]+.15);o=mix(o,rgb('5a8a5a')[None],sm(.2,.8,np.sin(r*300))*(x>.186)*.7);return mix(o,rgb('a82420')[None],sm(.034,.04,x)*sm(.092,.086,x))
    def blanket(c):o=cloth('b01c22','6a0c12',fold=.3)(c);u,v=c.uv.T;return mix(o,rgb('d8a838')[None],(sm(.01,.004,abs(abs(u-.5)-.4))*sm(.05,.1,v)*sm(.95,.9,v)+sm(.014,.006,abs(abs(v-.5)-.36))*sm(.1,.12,u)*sm(.9,.88,u)+spot(c,(.11,.7,.04),(.03,.022,.022),soft=.2))*.9)
    p.coat('reindeer',coat=coat,breast=lambda c:mix(co(c),wh(c),sm(.06,.03,abs(c.P[:,0]))*sm(.5,.6,c.P[:,2]+c.P[:,1]*.1)),leg=leg,sock=wh,tail=wh,face=face,muzzle=_by(_f('c08a58','8a5a30'),wh,lambda c:sm(.1,-.4,c.N[:,1])),mouth='32160e',eye=eye('4a2814','080404',size=.62,iris_at=.86,white='c8b8a8'),nose=lambda c:mix(rgb('e02418')[None],rgb('ff8068')[None],sm(.4,.9,c.L[:,1]*.7+c.L[:,2]*.5)),ear=_inner('6a3c1a','c89a78'),antler=lambda c:mix(rgb('4a2c1a')[None],rgb('2a170d')[None],sm(.4,.65,fbm(c.P*V(60,16,30)))),hoof=lambda c:mix(rgb('1c2238')[None],rgb('48506e')[None],sm(.5,.9,c.uv[:,1])*.5),holly0=g('2c6420'),holly1=g('1c4a22'),berry='c81c1c',blanket=blanket,trim=lambda c:mix(rgb('e6dcd8')[None],rgb('b08c8c')[None],sm(.4,.7,fbm(c.P*50))),girth=_strap('3a2418'),bell=lambda c:shadeby(metal('d8a830','6a4410')(c),sm(.12,.06,abs(c.L[:,1]))+0,.7),roll=roll,rein=bands('2a1c14','d0a040',22,.45,.05),bit=_strap('3a2418'))
    p.over(lambda c,o:_socket(c,o,(.055,.78,.58),(.02,.034,.038),.55,only=('face',)))
    def idle(t):return both(_graze(t),{'tail':(10*S(4*t)*max(0,S(t)),14*S(4*t)*max(0,S(t)),0),'ear*':lambda s:(0,s*8*max(0,S(3*t+s)),0),'rein':(3*S(t),0,0)})
    p.clip('Idle',4,idle)
    p.clip('Run',.66,lambda t:both(trot(t,amp=30,knee=('foreL*','hindL*'),k=42),{'root':(2*S(2*t),0,0,0,.02+.022*S(2*t),0),'neck':(-4*S(2*t),0,0),'head':(4*S(2*t),0,0),'tail':(12*S(2*t),0,0)}))
    return p
@pet
def comp_fawn():
    p=Pet('comp_fawn',4300)
    p.bone('hips',(0,.62,-.24));p.bone('chest',(0,.6,.12),'hips');p.bone('neck',(0,.66,.25),'chest');p.bone('head',(0,.88,.39),'neck')
    p.bone('fore*',(.085,.52,.2),'chest');p.bone('foreL*',(.09,.28,.215),'fore*');p.bone('hind*',(.085,.58,-.27),'hips');p.bone('hindL*',(.095,.31,-.36),'hind*');p.bone('ear*',(.05,.92,.36),'head')
    T=[(0,.68,-.38),(0,.65,-.44),(0,.58,-.47),(0,.5,-.48)];p.chain('tail',T,'hips')
    p.skin(.022,1)
    p.ell('hips','coat',(0,.61,-.24),(.13,.125,.16));p.ell('hips','coat',(0,.58,-.05),(.115,.11,.2));p.ell('chest','coat',(0,.585,.13),(.12,.13,.16));p.ell('chest','front',(0,.545,.23),(.075,.1,.08));p.ell('hips','coat',(.06,.57,-.26),(.075,.12,.12),both=True);p.ell('hips','belly',(0,.5,-.02),(.075,.045,.17))
    p.cap('neck','coat',(0,.6,.2),(0,.86,.36),.115,.058);p.cap('neck','front',(0,.56,.26),(0,.8,.375),.06,.035)
    p.cap('fore*','coat',(.08,.56,.18),(.09,.3,.21),.064,.034);p.cap('foreL*','leg',(.09,.3,.212),(.092,.09,.205),.029,.0235);p.ell('foreL*','leg',(.09,.29,.217),(.032,.038,.032));p.cap('foreL*','leg',(.092,.1,.205),(.094,.055,.225),.024,.029)
    p.cap('hind*','coat',(.075,.57,-.26),(.09,.4,-.25),.092,.05);p.cap('hind*','coat',(.09,.4,-.25),(.095,.3,-.36),.043,.03);p.cap('hindL*','leg',(.095,.31,-.365),(.096,.09,-.335),.029,.0235);p.cap('hindL*','leg',(.096,.1,-.335),(.098,.055,-.315),.024,.029)
    p.run('tail+','tail',T,[.03,.034,.03,.008])
    p.skin(.011,.7)
    p.cap('neck','coat',(0,.66,.25),(0,.87,.37),.092,.056);p.ell('head','face',(0,.905,.4),(.065,.066,.085));p.cap('head','face',(0,.905,.44),(0,.86,.565),.054,.031);p.ell('head','muzzle',(0,.85,.565),(.034,.03,.04));p.ell('head','muzzle',(0,.832,.53),(.026,.02,.055));p.brick('head','mouth',(0,.838,.575),(.05,.004,.05),rot=(12,0,0),soft=.003,cut=True);p.ell('head','face',(.043,.922,.435),(.024,.018,.035),both=True)
    p.ball('head','eye',(.03,.905,.44),(.019,.02,.0155),look=(.9,.12,.42),both=True,sit=.52);p.ball('head','nose',(0,.868,.578),(.0225,.017,.016),look=(0,.25,1),n=10)
    p.sheet('ear*','ear',[[(.04,.94,.375),(.05,.93,.392),(.06,.905,.375)],[(.055,1.0,.34),(.1,.975,.36),(.125,.93,.34)],[(.08,1.05,.31),(.13,1.03,.325),(.165,.975,.31)],[(.125,1.075,.285),(.147,1.065,.29),(.168,1.035,.285)]],both=True,thick=.022,bulge=-.02,step=(9,7),rim=lambda u:.93+.07*np.cos(u*2*PI*3))
    for x in(1,-1):_hoof(p,'foreL'+'RL'[x>0],'hoof',x*.094,.235,w=.03,h=.055,l=.048);_hoof(p,'hindL'+'RL'[x>0],'hoof',x*.098,-.305,w=.03,h=.055,l=.048)
    co=_f('93602a','5c3614',k=.18,fine=52);pale=_f('e2cfac','b0946c',k=.15)
    rs=np.random.RandomState(5);SP=[]
    for i in range(60):
        an=rs.uniform(.15,1.15);z=rs.uniform(-.37,.2);q=V(.14*np.sin(an),.61+.14*np.cos(an),z)
        if all(np.linalg.norm(q-s[0])>.045 for s in SP) and(z<-.08 or an<.45):SP.append((q,rs.uniform(.008,.0125)))
    def coat(c):
        q=c.P;o=co(c);o=mix(o,rgb('b98548')[None],sm(.62,.5,q[:,1])*sm(.4,.5,q[:,1])*.5);o=mix(o,pale(c),sm(-.25,-.7,c.N[:,1]+.25*(fbm(q*16)-.5))*sm(.42,.47,q[:,1])*sm(.33,.2,q[:,2]))
        o=mix(o,rgb('4a2c12')[None],sm(.022,.008,abs(q[:,0]))*sm(.3,.7,c.N[:,1])*.7);o=mix(o,pale(c),sm(-.3,-.37,q[:,2])*sm(.05,.03,abs(q[:,0]))*sm(.6,.55,q[:,1])*sm(.4,.44,q[:,1]))
        k=np.max([spot(c,s,(r,r,r*1.3),soft=.5) for s,r in SP],0);return mix(o,rgb('eed8b0')[None],k*.85)
    leg=lambda c:mix(_f('a06a30','6a4018',k=.15)(c),rgb('2a1c16')[None],sm(.13,.06,c.P[:,1])*.92)
    p.coat('littlefawn',coat=coat,belly=pale,front=lambda c:mix(co(c),pale(c),sm(.05,.025,abs(c.P[:,0])+.02*fbm(c.P*25))*sm(.1,.5,c.N[:,2])),leg=leg,tail=_by(co,pale,lambda c:sm(-.1,.5,c.N[:,2])),face=_by(_by(co,pale,lambda c:sm(-.2,-.6,c.N[:,1])),'6a4420',lambda c:sm(.022,.008,abs(c.P[:,0]))*sm(.4,.8,c.N[:,1])*.6),muzzle=_by(_f('b88a52','7a5228'),pale,lambda c:sm(.1,-.35,c.N[:,1])),mouth='2a1610',eye=eye('4a2814','080404',size=.68,iris_at=.95),nose='1c1c24',ear=_inner('9a6832','c87a58',.46),hoof=lambda c:mix(rgb('1e1a1c')[None],rgb('4c4644')[None],sm(.5,.9,c.uv[:,1])*.5))
    def over(c,o):
        o=_socket(c,o,(.058,.905,.45),(.024,.03,.042),.6,only=('face',));return mix(o,rgb('ecd8b4')[None],spot(c,(.055,.938,.46),(.02,.009,.03),soft=1)*c.m('face')*.75)
    p.over(over)
    tl=lambda t,k:{'tail0':(14*k,10*S(4*t)*k,0),'tail1':(-10*k,14*S(4*t)*k,0),'tail2':(-14*k,10*S(4*t-.8)*k,0)}
    p.clip('Idle',3.6,lambda t:both(_graze(t,11),tl(t,max(0,S(t))),{'ear*':lambda s:(0,0,s*13*max(0,S(3*t+s*.9)))}))
    p.clip('Run',.58,lambda t:both(trot(t,amp=33,knee=('foreL*','hindL*'),k=46),tl(t,.7),{'root':(3*S(2*t),0,0,0,.025+.03*S(2*t),0),'neck':(-5*S(2*t),0,0),'head':(4*S(2*t),0,0)}))
    return p
@pet
def comp_lamb():
    p=Pet('comp_lamb',4600)
    p.bone('hips',(0,.52,-.25));p.bone('chest',(0,.52,.15),'hips');p.bone('neck',(0,.62,.34),'chest');p.bone('head',(0,.78,.5),'neck');p.bone('ear*',(.065,.87,.47),'head');p.bone('tail',(0,.66,-.48),'hips')
    p.bone('fore*',(.12,.34,.22),'chest');p.bone('hind*',(.13,.34,-.28),'hips')
    p.skin(.03,1)
    p.ell('hips','wool',(0,.535,-.24),(.245,.255,.27));p.ell('hips','wool',(0,.5,.0),(.225,.24,.28));p.ell('chest','wool',(0,.51,.2),(.2,.23,.22));p.ell('chest','wool',(0,.42,.27),(.13,.15,.14));p.ell('hips','wool',(.12,.42,-.27),(.12,.2,.17),both=True);p.ell('chest','wool',(.105,.4,.2),(.095,.17,.12),both=True)
    p.cap('neck','wool',(0,.56,.25),(0,.74,.44),.175,.11);p.ell('neck','wool',(0,.83,.44),(.08,.06,.07))
    rs=np.random.RandomState(9)
    for i in range(46):
        a=rs.uniform(-2.2,2.2);z=rs.uniform(-.47,.3);k=np.sqrt(max(.1,1-((z+.05)/.52)**2));p.ell('hips' if z<-.03 else 'chest','wool',(.225*np.sin(a)*k,.515+.23*np.cos(a)*k,z),rs.uniform(.045,.062))
    p.cap('tail','wool',(0,.65,-.47),(0,.665,-.56),.052,.04);p.ell('tail','wool',(0,.7,-.6),(.036,.045,.034))
    p.skin(.013,.55)
    p.ell('head','face',(0,.79,.53),(.09,.092,.105));p.cap('head','face',(0,.785,.57),(0,.7,.71),.074,.043);p.ell('head','face',(0,.675,.7),(.043,.034,.045));p.ell('head','face',(.045,.83,.585),(.032,.024,.045),both=True);p.brick('head','mouth',(0,.688,.735),(.06,.005,.05),rot=(25,0,0),soft=.004,cut=True)
    p.cap('fore*','leg',(.115,.33,.215),(.12,.06,.22),.056,.043);p.ell('fore*','leg',(.12,.055,.24),(.046,.04,.055));p.cap('hind*','leg',(.13,.34,-.27),(.135,.2,-.3),.066,.05);p.cap('hind*','leg',(.135,.2,-.3),(.135,.06,-.28),.048,.043);p.ell('hind*','leg',(.135,.055,-.262),(.046,.04,.055))
    p.ball('head','eye',(.045,.8,.6),(.023,.022,.018),look=(.86,.12,.5),both=True,sit=.55);p.ball('head','nose',(0,.725,.735),(.027,.016,.014),look=(0,.35,1),n=10)
    p.sheet('ear*','ear',[[(.06,.88,.49),(.068,.865,.5),(.068,.845,.485)],[(.12,.935,.465),(.135,.895,.485),(.13,.85,.465)],[(.2,.95,.44),(.205,.91,.455),(.195,.87,.44)],[(.258,.935,.42),(.26,.925,.42),(.254,.912,.42)]],both=True,thick=.024,bulge=-.02,step=(6,7))
    for x in(1,-1):_hoof(p,'fore'+'RL'[x>0],'hoof',x*.12,.265,w=.046,h=.06,l=.065);_hoof(p,'hind'+'RL'[x>0],'hoof',x*.135,-.24,w=.046,h=.06,l=.065)
    def wool(c):
        q=c.P*V(1,1,.8);w=np.stack([fbm(q*7),fbm(q*7+5),fbm(q*7+9)],-1);e=cells((q+w*.05)*17);r=abs(fbm((q+w*.08)*11,2)-.5)
        o=mix(rgb('5f5a4e')[None],rgb('cfccc4')[None],sm(.0,.32,e)*.75+.25*sm(.0,.07,r));o=o*(.92+.2*sm(.25,.6,e))[:,None];return o*mix(V(1,1,1)[None],V(.88,.8,.58)[None],sm(.45,.24,c.P[:,1]+.06*fbm(c.P*9))*.8)
    dk=_f('3a322c','1e1916',k=.25,fine=40)
    p.coat('elwynnlamb',wool=wool,face=_by(_f('453e38','241e1b',way=(0,.5,-1),k=.25,fine=44),'76695e',lambda c:sm(.71,.67,c.P[:,2]*.5+c.P[:,1]*.5)*sm(.64,.7,c.P[:,2])*.6),mouth='180e0c',leg=_by(dk,_f('4e3c1e','2a1e0e'),lambda c:sm(.22,.05,c.P[:,1])),ear=_inner('3a342f','6e5e54'),eye=eye('6a4a20','080606',size=.6,iris_at=.86,rim='0a0806'),nose='14100f',hoof=lambda c:mix(rgb('6a4e20')[None],rgb('2a1c0c')[None],sm(.3,.7,fbm(c.P*V(60,10,60)))))
    p.over(lambda c,o:shadeby(_socket(c,o,(.09,.8,.6),(.03,.036,.045),.5,only=('face',)),line(c,[(.0,.72,.76),(.0,.69,.76)],.004)*c.m('face'),.7))
    p.clip('Idle',3.4,lambda t:both(_graze(t,9),{'ear*':lambda s:(6*S(2*t+s),0,s*9*S(2*t+s*.7)),'tail':(0,20*S(5*t)*max(0,S(t)),0)}))
    p.clip('Run',.5,lambda t:both(trot(t,amp=30),{'root':(4*S(2*t),0,2*S(t),0,.02+.028*abs(S(t)),0),'neck':(-4*S(2*t),0,0),'ear*':lambda s:(0,0,-s*16*S(2*t)),'tail':(16*S(2*t),0,0)}))
    return p
