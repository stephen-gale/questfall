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
def _soft(c,lines,w):
    """soft creases along lines, both sides"""
    q=c.P*V(1,1,1);q[:,0]=abs(q[:,0]);k=np.zeros(len(q))
    for L in lines:
        for a,b in zip(L[:-1],L[1:]):a,b=V(*a),V(*b);h=clip((q-a)@(b-a)/((b-a)@(b-a)+1e-12),0,1);k=np.maximum(k,sm(w,0,np.linalg.norm(q-a-h[:,None]*(b-a),axis=1)))
    return k
def _lid(paint,col,at=.25,tilt=0.):
    """an eye half shut: a lid of `col` over its top, lower towards the nose by `tilt`"""
    return lambda c:mix(paint(c),rgb(col)[None],sm(at-.06,at+.06,c.L[:,1]+tilt*c.L[:,0]*np.sign(c.P[:,0])*-1))
# ---- rabbits
def _rabbit(p,low=0.):
    """the hunched body, feet and tail all of them share"""
    p.bone('hips',(0,.3,-.2));p.bone('chest',(0,.27,.05),'hips');p.bone('neck',(0,.29,.2),'chest');p.bone('head',(0,.31,.28),'neck')
    p.bone('fore*',(.1,.17,.14),'chest');p.bone('hind*',(.17,.22,-.17),'hips');p.bone('foot*',(.18,.06,-.32),'hind*');p.bone('tail',(0,.27,-.44),'hips')
    p.skin(.024,1)
    p.ell('hips','coat',(0,.315-low*.6,-.2),(.205,.225-low*.7,.27));p.ell('hips','coat',(0,.2,-.24),(.2,.16,.24));p.ell('chest','coat',(0,.3,.03),(.17,.18,.2));p.ell('chest','breast',(0,.19,.12),(.155,.135,.17));p.ell('chest','coat',(0,.2,-.05),(.16,.14,.2));p.cap('neck','coat',(0,.29,.12),(0,.3,.26),.145,.105)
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
    p.cap('arm*','coat',(.115,.67,.12),(.125,.565,.22),.048,.032);p.cap('fore*','arm',(.125,.565,.22),(.098,.655,.32),.031,.023)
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
    w=(0,1,-.25);top=_f('82602c','4e3614',way=w,k=.2,fine=50);co=_by(top,_f('6c4414','40270c',way=w,k=.2,fine=50),lambda c:sm(.42,.22,c.P[:,1])*sm(0,-.2,c.P[:,2]))
    be=_f('d8c8a4','a88c5c',way=(0,1,0),k=.25,fine=40)
    p.coat('prairiedog',coat=_by(co,be,lambda c:sm(.085,.055,abs(c.P[:,0])+.03*fbm(c.P*24))*sm(.3,.6,c.N[:,2])*sm(.13,.19,c.P[:,1])*sm(.75,.7,c.P[:,1])),belly=_by(co,be,lambda c:sm(.105,.075,abs(c.P[:,0])+.03*fbm(c.P*24))*sm(.13,.2,c.P[:,1])),arm=_f('b48a50','7c5226'),hand=_f('6e4c22','432c12'),foot=_f('6a4820','402a10'),face=_f('866438','54391a',way=(0,.5,-1)),cheek=_f('c8965a','94602c',way=(0,.5,-1)),muzzle=_f('dcc090','b08a54'),mouth='3a1a0e',tail=_f('b87c48','8a5226'),eye=eye('2a1838','0a060e',size=.7,iris_at=.95),nose='46241a',claw=bone('3a2a1c','2a1a10'),whisker='2c1c12')
    def over(c,o):
        o=_socket(c,o,(.092,.875,.25),(.05,.046,.058),.6,only=('face','cheek'));o=mix(o,rgb('d09a88')[None],spot(c,(.09,.925,.24),(.04,.015,.045),soft=1)*c.m('face')*.7)
        t=sum(line(c,[(.2+x,.06,.17),(.198+x,.06,.1)],.004)*c.m('foot') for x in(-.018,.018));return shadeby(o,t,.6)
    p.over(over)
    p.clip('Idle',3.2,lambda t:{'chest':(1.6*S(t),2*S(t),0),'neck':(0,8*S(t),0),'head':(3*S(2*t),12*S(t),2*S(t)),'arm*':lambda s:(3*S(2*t+s),0,0),'hand*':lambda s:(9*S(4*t+s),0,0),'tail':(14*S(4*t),0,0)})
    p.clip('Run',.5,lambda t:{'root':(10+4*S(2*t),0,5*S(t),.012*S(t),.075+.03*abs(S(t)),0),'chest':(6+3*S(2*t),0,-4*S(t)),'neck':(-8,0,0),'head':(-8,0,-2*S(t)),'foot*':lambda s:(30*S(t+(0 if s>0 else PI))-8,0,0),'arm*':lambda s:(-20*S(t+(0 if s>0 else PI)),0,0),'hand*':lambda s:(8*S(2*t),0,0),'tail':(20*S(2*t),0,0)})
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
    for x in(-.035,-.013,.011,.034):p.tube('foot*','claw',[(.212+x*1.7,.016,.185),(.213+x*1.75,.008,.212)],[.0075,.0015],5,smooth=2,cap=False)
    w=(0,.7,-.7);c0=_f('a3b8bf','6f8a93',way=w,k=.2,fine=44);b0=_f('dfe4e4','a3b0b4',way=(0,1,.5),k=.25,fine=34)
    def pk(c):
        q=c.P;o=rgb('b8625c')[None]*(.8+.4*fbm(q*30))[:,None];return shadeby(o,sm(.2,.7,np.sin((q[:,2]+q[:,1]*.8)*190)),.35)
    p.coat('whiskers',coat=_by(c0,b0,lambda c:sm(.115,.07,abs(c.P[:,0])+.03*fbm(c.P*20))*sm(-.05,.3,c.N[:,2])*sm(.74,.68,c.P[:,1])),belly=b0,face=_f('b4c6cb','7f979e',way=(0,.2,-1),k=.3,fine=44),muzzle=_f('d4dada','9aa8ac'),mouth='5a1c18',pink=pk,tail=lambda c:mix(mix(rgb('a5524a')[None],rgb('cf8076')[None],sm(-.3,.9,np.sin(c.uv[:,1]*34*2*PI))),rgb('6a2c28')[None],sm(-.75,-1,np.sin(c.uv[:,1]*34*2*PI))*.8),ear=_inner('8ea6ae','b08a88'),eye=_lid(eye('c01818','300404',size=.42,iris_at=.9,rim='3a0808'),'a08890',.2,.3),nose='1c2434',tooth=lambda c:shadeby(rgb('e8c86a')[None]*(1.1-.35*c.uv[:,1])[:,None],sm(.05,.02,abs(c.uv[:,0]-.5)),.6),whisker='2a3238',claw=bone('d8c0a8','a87468'))
    def over(c,o):
        o=_socket(c,o,(.09,.86,.41),(.035,.024,.06),.8,'b03830',('face',));o=shadeby(o,line(c,[(.05,.893,.5),(.09,.903,.43),(.112,.89,.37)],.006)*c.m('face')*.6,.55)
        return o
    p.over(over)
    p.clip('Idle',2.8,lambda t:both({'chest':(2*S(t),3*S(t),0),'neck':(2*S(t),7*S(t),0),'head':(2*S(6*t)*max(0,S(t))-2,9*S(t+.3),3*S(t)),'jaw':(3+3*S(6*t)*max(0,S(t)),0,0),'arm*':lambda s:(4*S(2*t+s),0,0),'hand*':lambda s:(10*S(3*t+s),0,0)},wave(t,'tail',5,6,.8,1),wave(t,'tail',5,3,.7,0,1.1)))
    p.clip('Run',.44,lambda t:both({'root':(14+4*S(2*t),0,4*S(t),0,.065+.03*abs(S(t)),0),'chest':(5+4*S(2*t),0,-4*S(t)),'neck':(-9,0,0),'head':(-8,0,0),'foot*':lambda s:(32*S(t+(0 if s>0 else PI))-8,0,0),'arm*':lambda s:(-24*S(t+(0 if s>0 else PI)),0,0),'jaw':(4,0,0)},wave(t,'tail',5,9,.9,1)))
    return p

# ---- hoofed ones
def _hoof(p,part,m,x,z,y=0.,w=.034,h=.06,l=.055):
    """two toes, side by side, cut flat underneath"""
    for s in(-1,1):p.box(part,m,(x+s*w*.52,y+h*.5,z+.012),(w*.46,h*.5,l),taper=(.82,.62),bevel=.25,lean=(0,-l*.28),both=False) if 0 else p.box(part,m,(x+s*w*.52,y+h*.5,z+.012),(w*.46,h*.5,l),taper=(.82,.62),bevel=.25,lean=(0,-l*.28))
def _graze(t,look=8):return{'chest':(1.1*S(t),0,0),'neck':(2.5*S(t),look*S(t),0),'head':(2.5*S(2*t),look*.6*S(t+.4),2*S(t))}
@pet
def comp_reindeer():
    p=Pet('comp_reindeer',1900)
    p.bone('hips',(0,.64,-.22));p.bone('chest',(0,.62,.14),'hips');p.bone('neck',(0,.68,.3),'chest');p.bone('head',(0,.79,.52),'neck');p.bone('tail',(0,.72,-.38),'hips')
    p.bone('fore*',(.09,.56,.22),'chest');p.bone('foreL*',(.1,.29,.23),'fore*');p.bone('hind*',(.095,.58,-.27),'hips');p.bone('hindL*',(.105,.33,-.35),'hind*')
    p.bone('rein',(0,.6,.52),'neck');p.bone('ear*',(.05,.81,.49),'head')
    p.skin(.014,1)
    p.ell('hips','coat',(0,.625,-.22),(.135,.13,.17));p.ell('hips','coat',(0,.585,-.04),(.13,.125,.2));p.ell('chest','coat',(0,.605,.16),(.125,.145,.16));p.ell('chest','breast',(0,.55,.25),(.085,.1,.09));p.ell('hips','coat',(.065,.6,-.26),(.075,.12,.12),both=True)
    p.cap('neck','coat',(0,.63,.22),(0,.75,.46),.11,.072);p.cap('neck','breast',(0,.58,.28),(0,.69,.46),.07,.045)
    p.cap('fore*','coat',(.085,.57,.2),(.1,.3,.225),.066,.031);p.cap('foreL*','leg',(.1,.3,.225),(.105,.09,.215),.027,.021);p.ell('foreL*','leg',(.1,.295,.232),(.029,.036,.03))
    p.cap('foreL*','sock',(.105,.13,.215),(.107,.055,.235),.022,.03)
    p.cap('hind*','coat',(.08,.58,-.26),(.1,.4,-.25),.1,.047);p.cap('hind*','coat',(.1,.4,-.25),(.105,.31,-.355),.042,.027);p.cap('hindL*','leg',(.105,.32,-.36),(.105,.09,-.315),.027,.021);p.cap('hindL*','sock',(.105,.14,-.32),(.107,.055,-.295),.023,.031)
    p.cap('tail','tail',(0,.72,-.37),(0,.725,-.47),.036,.026);p.cap('tail','tail',(0,.725,-.46),(0,.76,-.53),.028,.007)
    p.skin(.011,.6)
    p.cap('neck','coat',(0,.66,.3),(0,.77,.49),.092,.066);p.ell('head','face',(0,.785,.53),(.066,.07,.082));p.cap('head','face',(0,.785,.55),(0,.665,.68),.058,.036);p.ell('head','muzzle',(0,.655,.69),(.041,.036,.042));p.ell('head','muzzle',(0,.63,.665),(.03,.024,.045));p.brick('head','mouth',(0,.638,.7),(.05,.004,.04),rot=(35,0,0),soft=.003,cut=True);p.ell('head','face',(.042,.8,.565),(.026,.02,.035),both=True)
    p.ball('head','eye',(.03,.775,.575),(.02,.021,.016),look=(.9,.12,.42),both=True,sit=.55,n=12);p.ball('head','nose',(0,.68,.725),(.033,.029,.027),look=(0,.1,1),n=11)
    p.sheet('ear*','ear',[[(.035,.835,.5),(.05,.83,.515),(.06,.81,.5)],[(.055,.87,.475),(.085,.86,.49),(.1,.83,.475)],[(.105,.9,.45),(.112,.895,.452),(.118,.885,.45)]],both=True,thick=.018,bulge=-.014,step=(5,5))
    # antlers: a thick beam, forked and blunt, up, out and forward
    def ant(pts,r):p.tube('head','antler',pts,r,5,both=True,smooth=2)
    ant([(.03,.835,.53),(.06,.885,.545),(.11,.96,.6),(.16,1.03,.67),(.2,1.11,.72)],[.026,.024,.022,.022,.022])
    ant([(.055,.885,.55),(.065,.89,.62),(.055,.905,.7)],[.018,.017,.012]);ant([(.11,.955,.6),(.09,.955,.67),(.075,.985,.74)],[.018,.017,.012]);ant([(.12,.975,.6),(.15,1.0,.555)],[.016,.01])
    ant([(.195,1.1,.71),(.24,1.135,.755),(.29,1.14,.81)],[.021,.02,.014]);ant([(.198,1.1,.715),(.175,1.15,.77),(.15,1.165,.83)],[.02,.018,.012])
    for x in(1,-1):_hoof(p,'foreL'+'RL'[x>0],'hoof',x*.107,.245);_hoof(p,'hindL'+'RL'[x>0],'hoof',x*.107,-.285)
    # what it wears: the ruff of holly, the blanket and its fur, the girth and bells, the pack roll, the beaded rein
    c0=V(0,.655,.29);a=nrm(V(0,-.62,.78));b=nrm(V(0,.78,.62));n=12
    for r,(back,ln,off) in enumerate(((-.05,.14,.02),(.02,.13,.036))):
        for i in range(n):
            an=(i+.5*(r%2))/n*2*PI;d=V(1,0,0)*np.sin(an)+b*np.cos(an);q=p.onto(c0+a*back,d);w=np.cross(a,d);k=ln*(1.25 if np.cos(an)<-.3 else 1);e=q+d*(off+.012)-a*k*.55+d*.02;s=.043
            mid=(q+e)/2+d*.016;p.sheet('neck' if r else 'chest','holly'+str((i+r)%2),[[q-w*s*.5,q+d*.012,q+w*s*.5],[mid-w*s*1.15,mid+d*.012,mid+w*s*1.15],[e-w*s*.15,e,e+w*s*.15]],thick=.01,step=(2,2))
    for an in(2.4,3.0,3.7,1.7,4.5):
        d=V(1,0,0)*np.sin(an)+b*np.cos(an);p.ball('neck','berry',p.onto(c0,d)+d*.05,.019,n=6)
    B=[]
    for z in(.2,.1,.0,-.115):B.append([p.onto((0,.6,z),(np.sin(i),np.cos(i),0))+V(np.sin(i),np.cos(i),0)*.012 for i in np.linspace(-1.05,1.05,13)])
    p.sheet('chest','blanket',B,thick=.03,step=(12,3));R=[B[0]]+[[B[k][-1]] for k in(1,2)]+[B[3][::-1]]+[[B[k][0]] for k in(2,1)]+[[B[0][0]]]
    p.tube('chest','trim',[q+nrm(q-V(0,.6,q[2]))*.006 for z in R for q in z][::1],.0165,5,smooth=1,cap=False)
    _band(p,'chest','girth',(0,.6,.045),(0,-1,.0),(1,0,0),.036,16,.004,.016)
    for y in(.0,-.045,-.085):q=p.onto((0,.6+y,.045),(1,0,0));p.ball('chest','bell',q+V(.012,0,0),.021,both=True,n=6)
    p.lathe('chest','roll',[(0,-.2),(.03,-.2),(.062,-.19),(.066,-.17),(.066,-.09),(.07,-.075),(.07,-.05),(.066,-.035),(.068,0),(.066,.035),(.07,.05),(.07,.075),(.066,.09),(.066,.17),(.062,.19),(.03,.2),(0,.2)],(0,.785,-.18),rot=(0,0,90),n=9)
    for x in(1,-1):
        p.tube('neck','rein',[(x*.125,.68,.34),(x*.155,.57,.42),(x*.12,.5,.52),(x*.075,.56,.62),(x*.045,.665,.67)],.0125,5,smooth=4,cap=False)
    p.tube('head','bit',[(0,.7,.655),(.046,.69,.665),(.045,.65,.655),(0,.625,.645),(-.045,.65,.655),(-.046,.69,.665),(0,.7,.655)],.008,5,smooth=3,cap=False)
    co=_f('9a5620','5a2e10',k=.2,fine=50);wh=_f('ded6c6','a89c88',k=.2);dk=_f('3e2212','22120a',k=.2)
    def coat(c):
        q=c.P;o=co(c);r=abs(q[:,0])*1.2+abs(q[:,1]-.6)*.18;k=sm(-.31,-.345,q[:,2]+r*.35)*sm(.38,.44,q[:,1])*sm(.085,.07,abs(q[:,0])+.02*fbm(q*22));e=sm(-.29,-.325,q[:,2]+r*.35)*sm(.35,.41,q[:,1])*sm(.11,.09,abs(q[:,0]));o=mix(o,dk(c),e*.9);o=mix(o,wh(c),k)
        o=mix(o,dk(c),sm(.45,.3,q[:,1])*.75);o=mix(o,rgb('b9782e')[None],sm(-.2,-.75,c.N[:,1])*sm(.42,.47,q[:,1])*.7);return mix(o,dk(c),sm(.03,.012,abs(q[:,0]))*sm(.25,.32,q[:,2])*sm(.2,.6,c.N[:,1])*.8)
    leg=lambda c:mix(dk(c),wh(c),sm(.2,.09,c.P[:,1]+.05*fbm(c.P*30)))
    def face(c):o=co(c);return mix(mix(o,wh(c),sm(.02,.008,abs(c.P[:,0]))*sm(.6,.66,c.P[:,2])*.8),wh(c),sm(-.25,-.7,c.N[:,1])*.9)
    g=lambda a:lambda c:mix(rgb(a)[None]*(.75+.5*fbm(c.P*40))[:,None],rgb('8fb04a')[None],sm(.12,.03,abs(c.uv[:,0]-.5))*.75)*(1-.45*sm(.3,.5,abs(c.uv[:,0]-.5)))[:,None]
    def roll(c):
        x=abs(c.P[:,0]);o=cloth('1e4a34','0c241a',fold=.5)(c);r=np.hypot(c.P[:,1]-.785,c.P[:,2]+.18);o=mix(o,rgb('5a8a5a')[None],sm(.2,.8,np.sin(r*300))*(x>.186)*.7);return mix(o,rgb('a82420')[None],sm(.034,.04,x)*sm(.092,.086,x))
    def blanket(c):o=cloth('b01c22','6a0c12',fold=.3)(c);u,v=c.uv.T;return mix(o,rgb('d8a838')[None],(sm(.01,.004,abs(abs(u-.5)-.4))*sm(.05,.1,v)*sm(.95,.9,v)+sm(.014,.006,abs(abs(v-.5)-.36))*sm(.1,.12,u)*sm(.9,.88,u)+spot(c,(.11,.7,.04),(.03,.022,.022),soft=.2))*.9)
    p.coat('reindeer',coat=coat,breast=lambda c:mix(co(c),wh(c),sm(.06,.03,abs(c.P[:,0]))*sm(.5,.6,c.P[:,2]+c.P[:,1]*.1)),leg=leg,sock=wh,tail=wh,face=face,muzzle=_by(_f('c08a58','8a5a30'),wh,lambda c:sm(.1,-.4,c.N[:,1])),mouth='32160e',eye=eye('4a2814','080404',size=.62,iris_at=.86,white='c8b8a8'),nose=lambda c:mix(rgb('e02418')[None],rgb('ff8068')[None],sm(.4,.9,c.L[:,1]*.7+c.L[:,2]*.5)),ear=_inner('6a3c1a','c89a78'),antler=lambda c:mix(rgb('4a2c1a')[None],rgb('2a170d')[None],sm(.4,.65,fbm(c.P*V(60,16,30)))),hoof=lambda c:mix(rgb('1c2238')[None],rgb('48506e')[None],sm(.5,.9,c.uv[:,1])*.5),holly0=g('2c6420'),holly1=g('1c4a22'),berry='c81c1c',blanket=blanket,trim=lambda c:mix(rgb('e6dcd8')[None],rgb('b08c8c')[None],sm(.4,.7,fbm(c.P*50))),girth=_strap('3a2418'),bell=lambda c:shadeby(metal('d8a830','6a4410')(c),sm(.12,.06,abs(c.L[:,1]))+0,.7),roll=roll,rein=bands('2a1c14','d0a040',22,.45,.05),bit=_strap('3a2418'))
    p.over(lambda c,o:_socket(c,o,(.055,.78,.58),(.02,.034,.038),.55,only=('face',)))
    def idle(t):return both(_graze(t),{'tail':(10*S(4*t)*max(0,S(t)),14*S(4*t)*max(0,S(t)),0),'ear*':lambda s:(0,s*8*max(0,S(3*t+s)),0),'rein':(3*S(t),0,0)})
    p.clip('Idle',4,idle)
    p.clip('Run',.66,lambda t:both(trot(t,amp=30,knee=('foreL*','hindL*'),k=42),{'root':(2*S(2*t),0,0,0,.05+.022*S(2*t),0),'neck':(-4*S(2*t),0,0),'head':(4*S(2*t),0,0),'tail':(12*S(2*t),0,0)}))
    return p
@pet
def comp_fawn():
    p=Pet('comp_fawn',4000)
    p.bone('hips',(0,.62,-.24));p.bone('chest',(0,.6,.12),'hips');p.bone('neck',(0,.66,.25),'chest');p.bone('head',(0,.88,.39),'neck')
    p.bone('fore*',(.085,.52,.2),'chest');p.bone('foreL*',(.09,.28,.215),'fore*');p.bone('hind*',(.085,.58,-.27),'hips');p.bone('hindL*',(.095,.31,-.36),'hind*');p.bone('ear*',(.05,.92,.36),'head')
    T=[(0,.68,-.38),(0,.65,-.44),(0,.58,-.47),(0,.5,-.48)];p.chain('tail',T,'hips')
    p.skin(.014,1)
    p.ell('hips','coat',(0,.61,-.24),(.13,.125,.16));p.ell('hips','coat',(0,.58,-.05),(.115,.11,.2));p.ell('chest','coat',(0,.585,.13),(.12,.13,.16));p.ell('chest','front',(0,.545,.23),(.075,.1,.08));p.ell('hips','coat',(.06,.57,-.26),(.075,.12,.12),both=True);p.ell('hips','belly',(0,.5,-.02),(.09,.06,.18))
    p.cap('neck','coat',(0,.6,.2),(0,.86,.36),.105,.052);p.cap('neck','front',(0,.56,.26),(0,.8,.375),.06,.035)
    p.cap('fore*','coat',(.08,.56,.18),(.09,.3,.21),.068,.029);p.cap('foreL*','leg',(.09,.3,.212),(.092,.09,.205),.0245,.018);p.ell('foreL*','leg',(.09,.29,.217),(.027,.034,.028));p.cap('foreL*','leg',(.092,.1,.205),(.094,.055,.225),.019,.027)
    p.cap('hind*','coat',(.075,.57,-.26),(.09,.4,-.25),.098,.044);p.cap('hind*','coat',(.09,.4,-.25),(.095,.3,-.36),.038,.025);p.cap('hindL*','leg',(.095,.31,-.365),(.096,.09,-.335),.025,.018);p.cap('hindL*','leg',(.096,.1,-.335),(.098,.055,-.315),.019,.027)
    p.run('tail+','tail',T,[.02,.027,.023,.005])
    p.skin(.011,.7)
    p.cap('neck','coat',(0,.66,.25),(0,.87,.37),.092,.056);p.ell('head','face',(0,.905,.4),(.065,.066,.085));p.cap('head','face',(0,.905,.44),(0,.86,.565),.054,.031);p.ell('head','muzzle',(0,.85,.565),(.034,.03,.04));p.ell('head','muzzle',(0,.832,.53),(.026,.02,.055));p.brick('head','mouth',(0,.838,.575),(.026,.003,.035),rot=(12,0,0),soft=.003,cut=True);p.ell('head','face',(.043,.922,.435),(.024,.018,.035),both=True)
    p.ball('head','eye',(.03,.905,.44),(.019,.02,.0155),look=(.9,.12,.42),both=True,sit=.52);p.ball('head','nose',(0,.866,.54),(.0225,.0175,.015),look=(0,.12,1),sit=.3,n=10)
    p.sheet('ear*','ear',[[(.04,.94,.375),(.05,.93,.392),(.06,.905,.375)],[(.055,1.0,.34),(.1,.975,.36),(.125,.93,.34)],[(.08,1.05,.31),(.13,1.03,.325),(.165,.975,.31)],[(.125,1.075,.285),(.147,1.065,.29),(.168,1.035,.285)]],both=True,thick=.022,bulge=-.02,step=(9,7),rim=lambda u:.93+.07*np.cos(u*2*PI*3))
    for x in(1,-1):_hoof(p,'foreL'+'RL'[x>0],'hoof',x*.094,.235,w=.03,h=.055,l=.048);_hoof(p,'hindL'+'RL'[x>0],'hoof',x*.098,-.305,w=.03,h=.055,l=.048)
    co=_f('8a5f30','563618',k=.18,fine=52);pale=_f('e2cfac','b0946c',k=.15)
    rs=np.random.RandomState(5);SP=[]
    for i in range(60):
        an=rs.uniform(.15,1.15);z=rs.uniform(-.37,.2);q=V(0,0,0)+p.onto((0,.6,z),(np.sin(an),np.cos(an),0))
        if all(np.linalg.norm(q-s[0])>.045 for s in SP) and(z<-.08 or an<.45):SP.append((q,rs.uniform(.0085,.0125)))
    def coat(c):
        q=c.P;o=co(c);o=mix(o,rgb('b98548')[None],sm(.62,.5,q[:,1])*sm(.4,.5,q[:,1])*.5);o=mix(o,pale(c),sm(-.25,-.7,c.N[:,1]+.25*(fbm(q*16)-.5))*sm(.42,.47,q[:,1])*sm(.33,.2,q[:,2]))
        o=mix(o,rgb('4a2c12')[None],sm(.022,.008,abs(q[:,0]))*sm(.3,.7,c.N[:,1])*.7);o=mix(o,pale(c),sm(-.3,-.37,q[:,2])*sm(.05,.03,abs(q[:,0]))*sm(.6,.55,q[:,1])*sm(.4,.44,q[:,1]))
        k=np.max([spot(c,s,(r,r,r*1.3),soft=.5) for s,r in SP],0);return mix(o,rgb('eed8b0')[None],k*.85)
    leg=lambda c:mix(_f('966632','624020',k=.15)(c),rgb('2a1c16')[None],sm(.13,.06,c.P[:,1])*.92)
    p.coat('littlefawn',coat=coat,belly=pale,front=lambda c:mix(co(c),pale(c),sm(.05,.025,abs(c.P[:,0])+.02*fbm(c.P*25))*sm(.1,.5,c.N[:,2])),leg=leg,tail=_by(co,pale,lambda c:sm(-.1,.5,c.N[:,2])),face=_by(_by(co,pale,lambda c:sm(-.2,-.6,c.N[:,1])),'6a4420',lambda c:sm(.022,.008,abs(c.P[:,0]))*sm(.4,.8,c.N[:,1])*.6),muzzle=_by(_f('b88a52','7a5228'),pale,lambda c:sm(.1,-.35,c.N[:,1])),mouth='2a1610',eye=eye('4a2814','080404',size=.68,iris_at=.95),nose='1c1c24',ear=_inner('9a6832','c87a58',.46),hoof=lambda c:mix(rgb('1e1a1c')[None],rgb('4c4644')[None],sm(.5,.9,c.uv[:,1])*.5))
    def over(c,o):
        o=_socket(c,o,(.058,.905,.45),(.024,.03,.042),.6,only=('face',));return mix(o,rgb('ecd8b4')[None],spot(c,(.055,.938,.46),(.02,.009,.03),soft=1)*c.m('face')*.75)
    p.over(over)
    tl=lambda t,k:{'tail0':(14*k,10*S(4*t)*k,0),'tail1':(-10*k,14*S(4*t)*k,0),'tail2':(-14*k,10*S(4*t-.8)*k,0)}
    p.clip('Idle',3.6,lambda t:both(_graze(t,11),tl(t,max(0,S(t))),{'ear*':lambda s:(0,0,s*13*max(0,S(3*t+s*.9)))}))
    p.clip('Run',.58,lambda t:both(trot(t,amp=33,knee=('foreL*','hindL*'),k=46),tl(t,.7),{'root':(3*S(2*t),0,0,0,.06+.03*S(2*t),0),'neck':(-5*S(2*t),0,0),'head':(4*S(2*t),0,0)}))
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
        q=c.P;w=np.stack([fbm(q*9+k*7.3,2)-.5 for k in range(3)],-1);n=fbm(q*V(15,11,15)+w*2.,3);r=np.sin(n*88);b=fbm(q*4+20,2)
        o=mix(rgb('b0a998')[None],rgb('d2cdbf')[None],sm(-1.,.4,r));o=mix(o,rgb('eeebe0')[None],sm(.45,1.,r)*.7);return (o*(.8+.36*b)[:,None])*mix(V(1,1,1)[None],V(.88,.8,.58)[None],sm(.45,.24,q[:,1]+.06*fbm(q*9))*.8)
    dk=_f('3a322c','1e1916',k=.25,fine=40)
    p.coat('elwynnlamb',wool=wool,face=_by(_f('45423e','23211f',way=(0,.5,-1),k=.25,fine=44),'76695e',lambda c:sm(.71,.67,c.P[:,2]*.5+c.P[:,1]*.5)*sm(.64,.7,c.P[:,2])*.6),mouth='180e0c',leg=_by(dk,_f('4e3c1e','2a1e0e'),lambda c:sm(.22,.05,c.P[:,1])),ear=_inner('3a342f','6e5e54'),eye=eye('2e2014','080606',size=.6,iris_at=.86,rim='0a0806'),nose='14100f',hoof=lambda c:mix(rgb('6a4e20')[None],rgb('2a1c0c')[None],sm(.3,.7,fbm(c.P*V(60,10,60)))))
    p.over(lambda c,o:shadeby(_socket(c,o,(.09,.8,.6),(.03,.036,.045),.5,only=('face',)),line(c,[(.0,.72,.76),(.0,.69,.76)],.004)*c.m('face'),.7))
    p.clip('Idle',3.4,lambda t:both(_graze(t,9),{'ear*':lambda s:(6*S(2*t+s),0,s*9*S(2*t+s*.7)),'tail':(0,20*S(5*t)*max(0,S(t)),0)}))
    p.clip('Run',.5,lambda t:both(trot(t,amp=30),{'root':(4*S(2*t),0,2*S(t),0,.02+.028*abs(S(t)),0),'neck':(-4*S(2*t),0,0),'ear*':lambda s:(0,0,-s*16*S(2*t)),'tail':(16*S(2*t),0,0)}))
    return p

# ---- the pug and the skunk
@pet
def comp_pug():
    p=Pet('comp_pug',2600)
    p.bone('hips',(0,.5,-.28));p.bone('chest',(0,.5,.1),'hips');p.bone('neck',(0,.62,.27),'chest');p.bone('head',(0,.76,.42),'neck')
    p.bone('fore*',(.15,.4,.24),'chest');p.bone('foreL*',(.17,.2,.23),'fore*');p.bone('hind*',(.13,.44,-.33),'hips');p.bone('hindL*',(.15,.22,-.42),'hind*');p.bone('tail',(0,.64,-.46),'hips')
    p.skin(.022,1)
    p.ell('hips','coat',(0,.5,-.26),(.175,.17,.22));p.ell('hips','coat',(0,.48,-.02),(.185,.185,.25));p.ell('chest','coat',(0,.47,.18),(.21,.215,.2));p.ell('chest','coat',(0,.42,.27),(.15,.15,.13));p.ell('chest','coat',(.11,.5,.22),(.09,.15,.12),both=True);p.ell('hips','coat',(.09,.47,-.32),(.09,.15,.14),both=True)
    p.cap('neck','coat',(0,.55,.2),(0,.72,.38),.215,.195)
    p.cap('fore*','coat',(.145,.42,.23),(.17,.21,.235),.09,.058);p.cap('foreL*','coat',(.17,.21,.235),(.176,.06,.24),.056,.046)
    p.cap('hind*','coat',(.12,.45,-.32),(.145,.3,-.3),.115,.075);p.cap('hind*','coat',(.145,.3,-.3),(.15,.2,-.42),.068,.05);p.cap('hindL*','coat',(.15,.2,-.42),(.155,.06,-.38),.049,.043)
    for z,b,x0 in((.262,'foreL*',.178),(-.35,'hindL*',.155)):
        p.ell(b,'coat',(x0,.038,z),(.046,.034,.055))
        for x in(-.03,0,.03):p.ell(b,'coat',(x0+x,.028,z+.052),(.018,.022,.022))
    T=[];
    for i in range(13):a=-.7+i/12*5.6;r=.105-.0055*i;T.append((.03*i/12,.765-r*np.cos(a)*1.0,-.52-r*np.sin(a)*.95+.02))
    p.tube('tail','coat',[(0,.6,-.44),(0,.64,-.47),*T],[.05,.046]+[.043-.0021*i for i in range(13)],9,smooth=2)
    p.skin(.012,.9)
    p.cap('neck','coat',(0,.6,.25),(0,.75,.4),.195,.178);ax=nrm(V(0,.8,.6));rx=nrm(V(0,.6,-.8))
    for o,r,w in((0,.0,0),(.062,.0,0)):
        cc=V(0,.665,.315)+V(0,.72,.69)*o;p.run('neck','coat',[cc+V(1,0,0)*np.sin(a)*(.185-o*.12)-rx*np.cos(a)*(.18-o*.1) for a in np.linspace(-2.3,2.3,11)],[.034]*11)
    p.ell('head','face',(0,.82,.44),(.178,.15,.145));p.ell('head','face',(0,.885,.44),(.14,.08,.11));p.ell('head','face',(.095,.755,.475),(.078,.085,.09),both=True)
    p.ell('head','mask',(.055,.755,.56),(.068,.066,.062),both=True);p.ell('head','mask',(0,.785,.57),(.05,.05,.055));p.ell('head','mask',(.075,.725,.54),(.045,.06,.055),both=True);p.ell('head','mask',(0,.69,.545),(.075,.038,.06))
    p.brick('head','mouth',(0,.722,.615),(.08,.009,.05),soft=.007,cut=True);p.brick('head','mouth',(0,.755,.635),(.004,.03,.03),soft=.003,cut=True)
    p.ell('head','face',(.055,.862,.56),(.042,.02,.024),rot=(0,0,-22),both=True);p.cap('head','face',(0,.89,.565),(0,.85,.58),.018,.014)
    p.ball('head','eye',(.082,.815,.5),(.041,.041,.03),look=(.36,.08,.93),both=True,sit=.55);p.ball('head','nose',(0,.803,.57),(.033,.02,.017),look=(0,.2,1),sit=.4,n=10)
    for x,h in((.03,.04),(-.036,.026)):p.lathe('head','tooth',[(.011,0),(.009,h*.6),(.001,h)],(x,.708,.603),n=6)
    p.sheet('head','tongue',[[(-.03,.72,.575),(0,.727,.575),(.03,.72,.575)],[(-.03,.717,.61),(0,.722,.615),(.03,.717,.61)]],thick=.014,step=(4,3))
    p.sheet('head','ear',[[(.105,.945,.47),(.135,.935,.43),(.15,.905,.39)],[(.135,.962,.485),(.175,.945,.44),(.184,.91,.395)],[(.158,.915,.51),(.198,.9,.47),(.202,.87,.425)],[(.172,.862,.51),(.192,.85,.485),(.197,.838,.455)]],both=True,thick=.034,bulge=.012,step=(5,6))
    # the harness: a wide spiked collar with its great buckle, a strap down the breast, and a girth with a buckle each side
    c0=V(0,.6,.235);u=nrm(V(0,.72,-.55));d=nrm(V(0,-.62,.8));P=nrm(np.cross(u,(1,0,0)));up=nrm(V(0,.8,-.6))
    ax=nrm(V(0,.8,.6));up=nrm(np.cross(ax,(1,0,0)));up=up if up[1]>0 else -up
    _band(p,'chest','collar',c0,up,(1,0,0),.085,30,.012,.03);K_=lambda a:(lambda w:p.onto(c0,w)+w*.022)(up*np.cos(a)+V(1,0,0)*np.sin(a))
    for a in np.linspace(-2.45,2.45,12):
        w=up*np.cos(a)+V(1,0,0)*np.sin(a);q=K_(a);L=.07 if abs(a)<1.9 else .055;p.tube('chest','spike',[q-w*.01,q+w*.012,q+w*L],[.022,.02,.001],6,smooth=1,cap=False)
    def buckle(bone,q,n,hx,hy,r,xx=V(1,0,0)):
        n=nrm(n);yy=nrm(np.cross(n,xx));xx=np.cross(yy,n);k=.32;L=[(1,1-k),(1-k,1),(-1+k,1),(-1,1-k),(-1,-1+k),(-1+k,-1),(1-k,-1),(1,-1+k),(1,1-k)];pts=[q+n*.004+xx*a*hx+yy*b*hy for a,b in L]
        p.tube(bone,'steel',pts,r,5,smooth=1,cap=False);p.tube(bone,'steel',[q+n*.01-xx*hx,q+n*.02,q+n*.01+xx*hx],r*.6,5,smooth=1)
    q=K_(PI);buckle('chest',q,-up,.062,.056,.0135)
    B=[]
    for z,y in((0,0),(1,0)):pass
    for i in range(8):
        a=.12+i/7*1.5;q=p.onto((0,.43,.2),(0,-np.sin(a),np.cos(a)));o_=V(0,-np.sin(a),np.cos(a));B.append([q+V(-.036,0,0)+o_*.004,q+o_*.012,q+V(.036,0,0)+o_*.004])
    p.sheet('chest','strap',B,thick=.022,step=(2,8))
    g0=V(0,.49,.0);ga=nrm(V(0,1,-.06));_band(p,'hips','girth',g0,ga,(1,0,0),.058,30,.01,.022)
    for x in(1,-1):
        for a,big in((1.25,1),(1.95,0)):
            w=ga*np.cos(a)+V(x,0,0)*np.sin(a);q=p.onto(g0,w)+w*.018
            if big:buckle('hips',q,w,.044,.052,.011,V(0,0,1))
            else:p.plate('hips','steel',[(-.036,.0),(-.018,.024),(.018,.024),(.036,0),(.012,-.02),(0,-.045),(-.012,-.02)],q,rot=(8,90*x,0),thick=.018)
        for a in(.35,.75,1.62):w=ga*np.cos(a)+V(x,0,0)*np.sin(a);p.ball('hips','steel',p.onto(g0,w)+w*.02,(.012,.012,.007),look=w,n=6)
    co=_f('9c7f50','62492a',k=.1,fine=60,soft=.4)
    def coat(c):
        q=c.P;o=co(c);o=mix(o,rgb('8a6a3c')[None],sm(.3,.03,q[:,1])*.55+.3*sm(.6,.72,q[:,1])*sm(.25,.1,q[:,2]));o=o*(1-.3*np.max([sm(.02,0,abs((q-V(0,.665,.315))@nrm(V(0,.72,.69))-d+.02*noise(q*9))) for d in(-.035,.032,.095)],0)*sm(.22,.3,q[:,2])*sm(.5,.56,q[:,1]))[:,None];return mix(o,rgb('d4bc8c')[None],sm(.32,.42,q[:,2])*sm(.62,.4,q[:,1])*.35)
    def face(c):
        q=c.P;o=mix(co(c),rgb('bfa26c')[None],.5);w=0
        for L,k in(([(.0,.9,.58),(.03,.915,.56),(.07,.9,.555),(.115,.915,.52)],1),([(.0,.945,.54),(.05,.955,.53),(.1,.945,.5)],.7),([(.135,.8,.54),(.165,.76,.5),(.16,.7,.47)],1),([(.165,.82,.47),(.185,.77,.44)],.7)):w=np.maximum(w,k*sm(.022,.0,(lambda P:np.min([np.linalg.norm((q*(1,1,1)*np.where(np.array([1,0,0])==1,np.sign(q),1))-a-clip(((q*np.where(np.array([1,0,0])==1,np.sign(q),1))-a)@(b-a)/((b-a)@(b-a)),0,1)[:,None]*(b-a),axis=1) for a,b in zip(P[:-1],P[1:])],0))(np.array(L)))*.95)
        m=np.linalg.norm((q-V(0,.755,.62))/V(.15,.115,.15),axis=1);o=o*(1-.5*w)[:,None];return mix(o,rgb('1e1716')[None],sm(1.12,.85,m)*.95)
    st=metal('9aa0a8','30343c',k=.5)
    p.coat('perkypug',coat=coat,face=face,mask=_f('241c1a','0e0a0a',k=.3),mouth='1a0808',tongue='a84a48',ear=_f('201a1c','0c0a0c',k=.3),eye=eye('2c2218','060508',size=.72,iris_at=.93,core='5a4a3a'),nose='0c0a0c',tooth='ece4cc',collar=_strap('6c3a20',n=1),strap=_strap('6c3a20'),girth=_strap('6c3a20'),spike=lambda c:mix(rgb('4a4e56')[None],rgb('d8dce4')[None],sm(.1,.9,c.uv[:,1])),steel=lambda c:mix(rgb('8e949e')[None],rgb('e4e8ee')[None],sm(.2,.9,c.N[:,1]+.4*fbm(c.P*50)-.2)))
    def over(c,o):
        o=_socket(c,o,(.1,.81,.56),(.06,.056,.06),.8,'1c1614',('face','mask'));t=sum(line(c,[(x0+x,.05,z),(x0+x,.02,z)],.004) for x0,z in((.178,.325),(.155,-.29)) for x in(-.015,.015));o=shadeby(o,t*c.m('coat'),.6)
        return shadeby(o,(line(c,[(.16,.62,.3),(.19,.5,.32),(.19,.4,.33)],.008)+line(c,[(.13,.56,-.25),(.19,.44,-.21),(.18,.32,-.24)],.008))*c.m('coat')*.45,.5)
    p.over(over)
    p.clip('Idle',2.4,lambda t:{'chest':(1.8*S(2*t),0,0),'neck':(-5+3*S(t),6*S(t),0),'head':(3*S(2*t),8*S(t),9*S(t)),'tail':(0,0,12*S(5*t)),'hips':(0,3*S(5*t),0),'root':(0,0,0,0,.024,0)})
    p.clip('Run',.46,lambda t:both(trot(t,amp=34,knee=('foreL*','hindL*'),k=30),{'root':(5*S(2*t),0,3*S(t),0,.055+.035*abs(S(t)),0),'neck':(-4*S(2*t),0,0),'head':(5*S(2*t),0,-3*S(t)),'tail':(0,0,14*S(2*t))}))
    return p
@pet
def comp_skunk():
    p=Pet('comp_skunk',4600)
    p.bone('hips',(0,.33,-.25));p.bone('chest',(0,.31,.03),'hips');p.bone('neck',(0,.3,.2),'chest');p.bone('head',(0,.3,.3),'neck')
    p.bone('fore*',(.11,.24,.1),'chest');p.bone('foreL*',(.13,.11,.11),'fore*');p.bone('hind*',(.12,.26,-.26),'hips');p.bone('hindL*',(.14,.13,-.33),'hind*')
    T=[(0,.42,-.37),(0,.56,-.42),(0,.7,-.41),(0,.84,-.36),(0,.93,-.42),(0,.9,-.54)];p.chain('tail',T,'hips')
    p.skin(.02,1)
    p.ell('hips','coat',(0,.34,-.25),(.165,.165,.2),rot=(-10,0,0));p.ell('hips','coat',(0,.315,-.05),(.145,.145,.2),rot=(16,0,0));p.ell('chest','coat',(0,.285,.1),(.125,.125,.16),rot=(12,0,0));p.ell('hips','under',(0,.2,-.06),(.09,.05,.17));p.ell('hips','coat',(.09,.3,-.27),(.09,.15,.13),both=True);p.ell('chest','coat',(.085,.26,.08),(.06,.1,.09),both=True)
    p.cap('neck','coat',(0,.29,.1),(0,.3,.27),.12,.09)
    p.cap('fore*','coat',(.105,.24,.09),(.13,.11,.1),.062,.045);p.cap('foreL*','foot',(.13,.11,.1),(.135,.045,.12),.043,.036)
    p.cap('hind*','coat',(.12,.26,-.26),(.14,.14,-.32),.085,.053);p.cap('hindL*','foot',(.14,.14,-.32),(.145,.045,-.3),.048,.04)
    p.skin(.01,.35)
    for b,x0,z in(('foreL*',.137,.13),('hindL*',.147,-.28)):
        p.ell(b,'foot',(x0,.035,z),(.044,.035,.065))
        for x in(-.028,-.009,.01,.029):p.cap(b,'foot',(x0+x,.024,z+.045),(x0+x*1.25,.018,z+.08),.0155,.012)
    p.skin(.016,.9)
    p.run('tail+','tail',[(0,.38,-.33),(0,.45,-.39),(0,.56,-.42),(0,.68,-.415)],[.085,.075,.068,.075])
    p.ell('tail2','plume',(0,.76,-.385),(.105,.12,.09));p.ell('tail3','plume',(0,.87,-.36),(.135,.12,.135));p.ell('tail3','plume',(0,.96,-.41),(.06,.06,.09));p.ell('tail4','plume',(0,.885,-.46),(.13,.1,.13),rot=(20,0,0));p.cap('tail4','plume',(0,.86,-.5),(0,.69,-.68),.12,.012)
    for x,a in((.07,14),(-.07,-14)):p.cap('tail4','plume',(x,.87,-.47),(x*1.35,.73,-.58),.065,.012);p.cap('tail3','plume',(x,.83,-.34),(x*1.55,.7,-.36),.06,.012)
    p.skin(.012,.75)
    p.cap('neck','coat',(0,.29,.14),(0,.31,.3),.105,.085);p.ell('head','face',(0,.325,.34),(.1,.09,.105));p.ell('head','face',(.055,.29,.35),(.052,.05,.07),both=True);p.cap('head','snout',(0,.32,.4),(0,.29,.485),.055,.028);p.ell('head','snout',(.021,.272,.472),(.028,.025,.032),both=True);p.ell('head','snout',(0,.247,.445),(.032,.02,.045));p.brick('head','mouth',(0,.258,.485),(.045,.0045,.035),soft=.004,cut=True)
    p.ell('head','ear',(.082,.395,.31),(.032,.036,.02),rot=(-8,25,-22),both=True)
    p.ball('head','eye',(.045,.33,.385),(.032,.034,.024),look=(.72,.12,.72),both=True,sit=.58);p.ball('head','nose',(0,.31,.455),(.022,.016,.015),look=(0,.2,1),sit=.4,n=10)
    for b,x0,z in(('foreL*',.137,.205),('hindL*',.147,-.205)):
        for x in(-.028,-.009,.01,.029):p.tube(b,'claw',[(x0+x*1.25,.02,z),(x0+x*1.3,.008,z+.03)],[.0075,.0015],5,both=False,smooth=1,cap=False)
    bk=_f('17130f','060505',k=.3,fine=40);cr=_f('e0d6bc','a89468',k=.2,fine=36,way=(0,.7,-1))
    def coat(c):
        q=c.P;o=bk(c);o=mix(o,rgb('4a4234')[None],sm(.1,.02,abs(abs(q[:,0])-.055+.02*fbm(q*V(20,20,4))))*sm(.3,.7,c.N[:,1])*sm(.2,-.2,q[:,2])*.55);return mix(o,cr(c),sm(.03,.012,abs(q[:,0])+.02*fbm(q*V(30,30,6)))*sm(.35,.7,c.N[:,1])*sm(-.02,.12,q[:,2])*.95)
    def tail(c):
        q=c.P;f=c.N[:,2];return mix(bk(c),cr(c),sm(-.1,.35,f+.5*(fbm(q*V(26,5,10))-.5)+1.1*(q[:,1]-.6))*sm(.44,.56,q[:,1]+.1*(fbm(q*V(26,4,4))-.5)))
    def plume(c):
        q=c.P;o=cr(c);s=fbm(q*V(34,7,7),2);o=mix(o,rgb('b89c60')[None],sm(.5,.66,s)*.45);o=mix(o,rgb('f6f0de')[None],sm(.48,.34,s)*.5);under=sm(-.1,-.55,c.N[:,1]*.6+(-c.N[:,2])*.55-.35)
        return mix(o,bk(c),sm(.79,.7,q[:,1]+.1*(fbm(q*V(30,4,4))-.5))*sm(.1,-.35,c.N[:,2])*sm(-.53,-.47,q[:,2]))
    p.coat('stinker',coat=coat,under=_f('a88858','6a4e2c'),foot=_f('14100e','060505'),tail=tail,plume=plume,face=lambda c:mix(mix(bk(c),cr(c),sm(.02,.011,abs(c.P[:,0]))*sm(.345,.37,c.P[:,1])),rgb('b48e5c')[None],sm(.29,.268,c.P[:,1])*sm(.33,.39,c.P[:,2])*.85),snout=_f('c49c66','8a6438'),mouth='2a100c',ear=lambda c:mix(bk(c),rgb('5a4838')[None],sm(.3,.8,c.N[:,2])*.7),eye=eye('26303a','050507',size=.6,iris_at=.8,white='8ea2ac',core='4c6070'),nose='1a0f0c',claw=bone('6a6054','2a2420'))
    def over(c,o):
        a=nrm(c.P*V(0,1,1)-V(0,0,0));o=mix(o,rgb('70787a')[None],(spot(c,(.068,.335,.4),(.05,.052,.055),soft=.6)-spot(c,(.068,.335,.4),(.04,.042,.05),soft=.4)).clip(0,1)*c.m('face')*.55)
        return mix(o,rgb('30281f')[None],(line(c,[(.09,.42,-.2),(.16,.34,-.17),(.17,.22,-.2)],.01)+line(c,[(.1,.36,.03),(.14,.28,.05),(.135,.2,.06)],.009))*c.m('coat')*.7)
    p.over(over)
    p.clip('Idle',3.2,lambda t:both({'chest':(1.4*S(t),0,0),'neck':(5*S(t),7*S(t),0),'head':(4*S(3*t)*max(0,S(t)),7*S(t),4*S(t))},wave(t,'tail',5,3.5,.6,0,1.05),wave(t,'tail',5,4,.7,1,1.05)))
    p.clip('Run',.52,lambda t:both(trot(t,amp=36,knee=('foreL*','hindL*'),k=30),wave(t*1,'tail',5,5,.7,0,1.0),{'root':(4*S(2*t),4*S(t),4*S(t),0,.045+.03*abs(S(t)),0),'head':(-4*S(2*t),-4*S(t),0),'neck':(-2*S(2*t),0,0)}))
    return p

# ---- the wolpertinger
@pet
def comp_wolpertinger():
    p=Pet('comp_wolpertinger',2700);_rabbit(p,.05)
    p.bone('ear*',(.055,.43,.3),'head')
    W=[(.12,.42,.08),(.2,.47,-.08),(.24,.45,-.26)];p.chain('wing*',[*W,(.26,.4,-.42)],'chest')
    p.skin(.013,.85)
    p.cap('neck','coat',(0,.29,.08),(0,.33,.28),.16,.115);p.ell('head','face',(0,.34,.34),(.122,.115,.135));p.ell('head','face',(.07,.275,.36),(.07,.065,.09),both=True);p.cap('head','face',(0,.36,.41),(0,.31,.5),.072,.044);p.ell('head','muzzle',(.032,.265,.485),(.042,.038,.043),both=True);p.ell('head','chin',(0,.222,.45),(.04,.026,.05));p.cap('head','face',(.022,.372,.482),(.11,.42,.42),.021,.027,both=True);p.cap('head','face',(.045,.335,.475),(.11,.35,.425),.016,.02,both=True)
    p.brick('head','mouth',(0,.24,.52),(.035,.005,.035),soft=.004,cut=True);p.brick('head','mouth',(0,.275,.535),(.003,.026,.022),soft=.002,cut=True)
    p.sheet('ear*','ear',[[(.03,.43,.34),(.06,.435,.32),(.075,.42,.28)],[(.045,.53,.3),(.1,.545,.265),(.12,.52,.205)],[(.09,.645,.25),(.15,.65,.2),(.165,.615,.13)],[(.13,.715,.19),(.17,.715,.16),(.178,.695,.115)]],both=True,thick=.032,bulge=-.024,step=(6,8))
    p.ball('head','eye',(.058,.366,.4),(.032,.026,.02),look=(.62,.06,.78),both=True,sit=.55);p.ball('head','nose',(0,.312,.48),(.026,.017,.016),look=(0,.12,1),sit=.42,n=10)
    for s in(1,-1):p.tube('head','fang',[(s*.022,.25,.515),(s*.03,.205,.525),(s*.034,.15,.515)],[.021,.021,.001],6,flat=.7,smooth=3,cap=False)
    for y,k in((.285,.06),(.275,.025),(.265,-.01),(.255,-.045)):p.tube('head','whisker',[(.06,y,.505),(.13,y+k*.6,.51),(.2,y+k*1.5,.475)],[.0042,.0034,.001],4,both=True,smooth=2,cap=False)
    def ant(pts,r):p.tube('head','antler',pts,r,6,both=True,smooth=2,cap=False)
    ant([(.055,.42,.37),(.1,.465,.375),(.17,.515,.38),(.225,.61,.37),(.25,.73,.36),(.285,.87,.36)],[.024,.028,.024,.015,.011,.001]);ant([(.1,.46,.375),(.105,.505,.41),(.1,.57,.44)],[.017,.012,.001]);ant([(.165,.505,.38),(.22,.52,.41),(.3,.555,.44)],[.017,.013,.001]);ant([(.12,.47,.38),(.17,.465,.45),(.23,.47,.53)],[.02,.014,.001]);ant([(.245,.7,.362),(.27,.74,.385),(.31,.77,.4)],[.01,.008,.001])
    # wings: laid back along the flanks, three rows of feathers one over another
    def feathers(n,a0,a1,l0,l1,w,m,lift,base):
        base=[V(*b)-V(0,.035,0) for b in base]
        for i in range(n):
            k=i/(n-1);an=np.radians(a0+(a1-a0)*k);L=l0+(l1-l0)*k;r=V(*base[0])*(1-k)+V(*base[1])*k;d=nrm(V(np.sin(an)*.55,-.12-.2*k,-np.cos(an)));o=V(.35,1,0)*lift;s=nrm(np.cross(d,V(.55,1,0)))*w
            e=r+d*L;p.sheet('wing*+' if 0 else 'wing0*' if m=='cover' else 'wing1*',m,[[r+o-s*.5,r+o*1.4,r+o+s*.5],[r+d*L*.55+o-s*1.05,r+d*L*.55+o*1.5+V(0,.012,0),r+d*L*.55+o+s*1.05],[e+o*.4-s*.35,e+o*.4,e+o*.4+s*.35]],thick=.014,step=(2,3))
    feathers(6,-6,34,.45,.3,.043,'prim',.0,((.165,.515,-.12),(.19,.46,-.02)))
    feathers(5,-4,36,.27,.2,.048,'sec',.018,((.15,.51,-.05),(.185,.46,.03)))
    p.sheet('wing0*','cover',[[(.1,.4,.13),(.12,.47,.12),(.15,.45,.15)],[(.12,.485,.05),(.19,.5,.06),(.21,.42,.1)],[(.15,.525,-.05),(.22,.525,-.05),(.255,.42,.03)],[(.17,.53,-.13),(.235,.52,-.14),(.285,.42,-.06)]],thick=.045,bulge=.012,step=(6,6))
    co=_f('6e6044','3a2c1c',k=.22,fine=50);lo=_f('54392a','2a1a12',k=.25);pal=_f('989070','5e5234',k=.2)
    def coat(c):q=c.P;return mix(mix(co(c),lo(c),sm(.28,.1,q[:,1]+.12*(fbm(q*7)-.5))*.9),pal(c),(spot(c,(.21,.32,-.18),(.1,.13,.14),soft=1.3)*.95+spot(c,(.17,.27,.02),(.06,.12,.09),soft=1.3)*.8).clip(0,1))
    leg=lambda c:mix(_f('5e4c36','32231a',k=.2)(c),rgb('a05a52')[None]*(.85+.3*fbm(c.P*20))[:,None],sm(-.45,-.8,c.N[:,1])*sm(.05,.02,c.P[:,1])+0)
    def face(c):
        q=c.P;o=_f('84785a','463826',k=.2,way=(0,.4,-1))(c);o=mix(o,rgb('b8ae8c')[None],sm(.045,.01,abs(q[:,0]))*sm(.36,.42,q[:,2])*.6);return o
    grey=quill('b0a6a4','4a444c',tip_at=.6)
    p.coat('wolpertinger',coat=coat,breast=_f('6a5a40','3a2a1c',k=.2),leg=leg,tail=_f('c4b88c','8a7a4c'),face=face,muzzle=_f('bab092','8a7c5a',k=.15),chin=_f('c0b48e','8a7a54'),mouth='2c1210',ear=_inner('8e845c','5e3a30',.4),eye=_lid(eye('d89818','100804',slit=.7,size=.5,iris_at=.86,rim='1a0e08',core='ffe070'),'2a1c12',.12,.45),nose='4a2622',fang=lambda c:mix(rgb('d8cc9c')[None],rgb('f8f4e0')[None],sm(.1,.7,c.uv[:,1])),whisker='14100e',antler=lambda c:mix(mix(rgb('4a241c')[None],rgb('28120e')[None],sm(.4,.65,fbm(c.P*V(50,14,30)))),rgb('241010')[None],sm(.5,1,c.uv[:,1])*.7),prim=quill('8a8088','38323c',tip_at=.55),sec=grey,cover=lambda c:mix(mix(rgb('86826f')[None],rgb('545054')[None],sm(.2,1,c.uv[:,1])*.8)*(.8+.4*fbm(c.P*22))[:,None],rgb('4a4644')[None],sm(.62,.95,abs(((c.uv[:,1]*4)%1)-.0-.0+.28*(2*abs(((c.uv[:,0]*4+.5*np.floor(c.uv[:,1]*4))%1)-.5))**2))*.45))
    def over(c,o):
        o=_socket(c,o,(.085,.365,.43),(.06,.036,.05),.72,'2a1a10',('face',));o=mix(o,rgb('efe6c4')[None],spot(c,(.075,.425,.44),(.05,.012,.045),soft=1)*c.m('face')*.6)
        d=[line(c,L,.0065) for L in([(.06,.3,.51),(.1,.325,.47),(.135,.33,.41)],[(.065,.285,.52),(.115,.295,.46),(.145,.29,.4)],[(.065,.268,.52),(.11,.262,.47),(.14,.25,.41)])];o=mix(o,rgb('1c120c')[None],np.max(d,0)*c.m('face','muzzle')*.85);dt=np.max([spot(c,(x,y,.52),(.006,.006,.03),soft=.3) for x,y in((.035,.285),(.05,.275),(.04,.262))],0);o=mix(o,rgb('2a1a12')[None],dt*c.m('muzzle')*.8)
        t=sum(line(c,[(.118+x,.062,.36),(.118+x,.03,.29)],.0045)+line(c,[(.197+x,.07,.04),(.196+x,.06,-.05)],.0045) for x in(-.0145,.0145));return shadeby(o,clip(t,0,1)*c.m('leg'),.65)
    p.over(over)
    fl=lambda t,a,m:{'wing0*':lambda s:(0,0,s*(m+a*S(t))),'wing1*':lambda s:(0,0,s*(a*.5*S(t-.7)))}
    p.clip('Idle',3.2,lambda t:both({'chest':(1.4*S(t),0,0),'head':(3*S(2*t),9*S(t),2*S(t)),'ear*':lambda s:(4*S(2*t+s),0,s*4*S(t+s)),'tail':(0,9*S(4*t)*max(0,S(t)),0)},fl(4*t,5*max(0,S(t)),2)))
    p.clip('Run',.62,lambda t:both(_hop(t,up=.17),fl(t,26,24),{'ear*':(12*S(t),0,0)}))
    return p

# ---- the stone tigers
@pet
def comp_tigercub():
    p=Pet('comp_tigercub',4300,res=110)
    p.bone('hips',(0,.46,-.36));p.bone('chest',(0,.46,.1),'hips');p.bone('neck',(0,.48,.3),'chest');p.bone('head',(0,.43,.46),'neck');p.bone('jaw',(0,.36,.5),'head')
    p.bone('fore*',(.12,.42,.2),'chest');p.bone('foreL*',(.15,.23,.2),'fore*');p.bone('foreF*',(.155,.07,.22),'foreL*');p.bone('hind*',(.11,.44,-.38),'hips');p.bone('hindL*',(.135,.24,-.49),'hind*');p.bone('hindF*',(.14,.08,-.44),'hindL*')
    T=[(0,.51,-.5),(0,.525,-.6),(0,.53,-.7),(0,.545,-.8),(0,.575,-.89),(0,.62,-.97)];p.chain('tail',T,'hips')
    p.skin(.017,1)
    p.ell('hips','coat',(0,.44,-.36),(.155,.155,.18));p.ell('hips','coat',(0,.4,-.12),(.15,.15,.25));p.ell('chest','coat',(0,.41,.12),(.165,.19,.21));p.ell('chest','coat',(.055,.59,.12),(.06,.085,.13),both=True);p.ell('chest','coat',(.115,.45,.16),(.09,.17,.125),both=True);p.ell('hips','coat',(.095,.41,-.37),(.105,.17,.16),both=True);p.ell('hips','coat',(0,.33,-.05),(.09,.07,.26))
    p.cap('neck','coat',(0,.48,.22),(0,.46,.42),.135,.108)
    p.cap('fore*','coat',(.125,.4,.18),(.15,.23,.18),.092,.066);p.cap('foreL*','coat',(.15,.23,.18),(.155,.08,.2),.067,.055)
    p.cap('hind*','coat',(.11,.41,-.37),(.13,.29,-.32),.12,.082);p.cap('hind*','coat',(.13,.29,-.32),(.137,.22,-.48),.073,.054);p.cap('hindL*','coat',(.137,.22,-.48),(.14,.08,-.43),.055,.05)
    p.run('tail+','coat',[(0,.5,-.47),*T[1:]],[.05,.044,.04,.038,.036,.03])
    p.skin(.009,.6)
    for b,x0,z in(('foreF*',.157,.225),('hindF*',.142,-.405)):
        p.ell(b,'coat',(x0,.05,z),(.074,.052,.085))
        for i,x in enumerate((-.05,-.018,.018,.05)):p.ell(b,'coat',(x0+x,.038,z+.07-.012*(i in(0,3))),(.02,.034,.034));
    p.skin(.011,.8)
    p.cap('neck','coat',(0,.48,.24),(0,.455,.44),.13,.105);p.ell('head','face',(0,.46,.48),(.135,.12,.125));p.ell('head','face',(.08,.405,.5),(.064,.068,.08),both=True);p.cap('head','face',(0,.47,.53),(0,.41,.635),.062,.044);p.ell('head','face',(.035,.375,.625),(.042,.038,.042),both=True);p.cap('jaw','face',(0,.335,.51),(0,.325,.605),.05,.03);p.cap('head','face',(.02,.475,.585),(.09,.525,.53),.02,.024,both=True);p.brick('head','mouth',(0,.353,.62),(.055,.008,.07),soft=.006,cut=True)
    p.sheet('head','ear',[[(.055,.545,.49),(.085,.54,.5),(.115,.5,.465)],[(.075,.59,.47),(.105,.58,.48),(.132,.545,.455)],[(.112,.63,.45),(.12,.625,.452),(.13,.61,.448)]],both=True,thick=.03,bulge=-.014,step=(4,4))
    L=[p.onto(V(x*.6,y,.5),(x*.55,0,1))+V(0,0,-.001) for x,y in((.024,.438),(.05,.448),(.078,.462),(.1,.478))]
    p.tube('head','eye',L,[.003,.0135,.0145,.002],7,up=(.4,0,1),flat=.7,both=True,smooth=3,cap=False)
    for s in(1,-1):p.ball('head','aura',(s*.066,.455,L[1][2]-.004),(.043,.036,.034),n=14);p.tube('head','fang',[(s*.036,.36,.65),(s*.038,.32,.655),(s*.038,.28,.645)],[.012,.01,.001],5,smooth=2,cap=False)
    p.ball('head','nose',(0,.42,.6),(.026,.018,.016),look=(0,.15,1),sit=.42,n=8)
    for b,x0,z in(('foreF*',.157,.225),('hindF*',.142,-.405)):
        for i,x in enumerate((-.05,-.018,.018,.05)):p.tube(b,'claw',[(x0+x,.045,z+.09-.012*(i in(0,3))),(x0+x*1.05,.036,z+.13),(x0+x*1.1,.008,z+.155)],[.0125,.01,.001],5,smooth=1,cap=False)
    def stone_(a,dk,lt,hi):
        A,D,L,H=map(rgb,(a,dk,lt,hi))
        def f(c):
            q=c.P;w=np.stack([fbm(q*4),fbm(q*4+7),fbm(q*4+13)],-1)-.5;e=cells(q*6.5+w*1.6);i=cells(q*6.5+w*1.6,'id');n=fbm(q*5+w*2+3,2)
            o=mix(D[None],A[None],clip(.35+.35*i+1.1*(n-.5)+.4*c.N[:,1],0,1));r=abs(fbm(q*5.5+w*2.4+21,2)-.5);o=mix(o,L[None],sm(.085,.0,r)*sm(.42,.62,n+.12*c.N[:,1])*.85);o=mix(o,H[None],sm(.022,.0,r)*sm(.5,.68,n+.15*c.N[:,1])*.9);o=o*(1-.22*sm(.16,.0,e))[:,None];g=abs(fbm(q*3.2+w*3+40,2)-.5);o=mix(o,L[None],sm(.06,.0,g)*.4)
            y=(q[:,2]*13+q[:,1]*5);b=abs(y-np.floor(y)-.5)*2;return mix(o,D[None]*.7,sm(.72,1,b)*sm(-.36,-.24,q[:,2])*sm(.06,-.02,q[:,2])*sm(.56,.5,q[:,1])*sm(.28,.33,q[:,1])*.75)
        return f
    def one(a,d,l,h,eye2=None):
        s=stone_(a,d,l,h);return dict(coat=s,face=s,mouth=rgb(d)*.4,ear=s,nose=flat(rgb(d)*.8,rgb(a)*.6),claw=lambda c:mix(rgb(a)[None],rgb(d)[None]*.4,sm(.2,.9,c.uv[:,1])),fang=lambda c:mix(rgb(l)[None],rgb(h)[None],c.uv[:,1]),eye=lambda c:mix(rgb('fff6e8')[None],rgb('ff5a38')[None],sm(.3,.0,np.minimum(c.uv[:,1],1-c.uv[:,1]))),aura=flat('7c0c08','7c0c08') if eye2 is None else lambda c:mix(rgb('8c100a')[None],(rgb(eye2)*.6)[None],sm(.075,.03,abs(c.P[:,0]))))
    p.kind(eye='glow',aura='halo')
    p.coat('jadetiger',**one('175a34','062a16','349458','98dcb0'));p.coat('onyxpanther',**one('202026','060609','4a4662','a098cc'));p.coat('zipaotiger',**one('4a1c5e','200830','84409c','d294de','0a7a54'))
    p.over(lambda c,o:shadeby(o,(line(c,[(.0,.41,.7),(.0,.37,.7)],.005)+line(c,[(.02,.445,.62),(.06,.47,.6),(.1,.51,.55)],.008)+line(c,[(.03,.41,.62),(.08,.4,.58),(.11,.42,.53)],.006)*.6)*c.m('face'),.6))
    p.clip('Idle',3.2,lambda t:both({'hips':(1*S(t),0,0),'chest':(2.2*S(t),0,2*S(t)),'neck':(3+2*S(t),8*S(t),0),'head':(-2*S(t),8*S(t+.4),0),'jaw':(5+4*S(2*t),0,0),'fore*':lambda s:(-17 if s>0 else 9,0,0),'foreL*':lambda s:(6 if s>0 else -2,0,0),'foreF*':lambda s:(11 if s>0 else -7,0,0),'hind*':lambda s:(12 if s>0 else -11,0,0),'hindL*':lambda s:(4 if s>0 else 3,0,0),'hindF*':lambda s:(-16 if s>0 else 8,0,0),'root':(0,0,0,0,.016,0)},wave(t,'tail',5,8,.7)))
    p.clip('Run',.6,lambda t:both(trot(t,amp=30,knee=('foreL*','hindL*'),k=36),wave(t,'tail',5,6,.8),{'root':(3*S(2*t),0,2*S(t),0,.075+.025*abs(S(t)),0),'neck':(2,0,0),'head':(-3*S(2*t),0,0),'jaw':(9,0,0),'chest':(0,4*S(t),0)}))
    return p

# ---- the panda cub
@pet
def comp_panda():
    p=Pet('comp_panda',4700)
    p.bone('hips',(0,.5,-.35));p.bone('chest',(0,.48,.08),'hips');p.bone('neck',(0,.47,.26),'chest');p.bone('head',(0,.47,.44),'neck');p.bone('tail',(0,.66,-.58),'hips')
    p.bone('fore*',(.15,.42,.14),'chest');p.bone('foreL*',(.18,.2,.13),'fore*');p.bone('hind*',(.15,.42,-.35),'hips');p.bone('hindL*',(.18,.22,-.38),'hind*');p.bone('ear*',(.12,.68,.4),'head')
    p.skin(.026,1)
    p.ell('hips','coat',(0,.53,-.34),(.24,.235,.27),rot=(-12,0,0));p.ell('hips','coat',(0,.45,-.1),(.225,.21,.27));p.ell('chest','coat',(0,.45,.1),(.215,.2,.2));p.ell('chest','coat',(0,.37,.16),(.15,.15,.18));p.ell('hips','coat',(.13,.44,-.36),(.12,.2,.18),both=True);p.ell('chest','coat',(.13,.46,.1),(.1,.16,.13),both=True);p.ell('hips','coat',(0,.29,-.1),(.13,.07,.2))
    p.cap('neck','coat',(0,.45,.14),(0,.46,.42),.225,.2)
    p.cap('fore*','coat',(.15,.42,.12),(.18,.2,.12),.125,.09);p.cap('foreL*','coat',(.18,.2,.12),(.185,.07,.16),.09,.092)
    p.cap('hind*','coat',(.15,.42,-.34),(.18,.22,-.33),.145,.1);p.cap('hindL*','coat',(.18,.22,-.35),(.185,.07,-.34),.097,.092)
    p.cap('tail','coat',(0,.66,-.54),(0,.665,-.62),.055,.042);p.cap('tail','coat',(0,.66,-.61),(0,.69,-.68),.036,.012)
    p.skin(.011,.45)
    for b,x0,z in(('foreL*',.187,.185),('hindL*',.187,-.31)):
        p.ell(b,'coat',(x0,.05,z),(.09,.05,.1))
        for i,x in enumerate((-.058,-.02,.02,.058)):p.ell(b,'coat',(x0+x,.036,z+.09-.014*(i in(0,3))),(.0235,.034,.035))
    p.skin(.014,.9)
    p.cap('neck','coat',(0,.44,.16),(0,.47,.43),.222,.195);p.ell('head','face',(0,.5,.47),(.2,.185,.18));p.ell('head','face',(.11,.43,.48),(.11,.12,.13),both=True);p.ell('head','face',(0,.37,.44),(.13,.13,.17));p.cap('head','face',(0,.52,.6),(0,.495,.765),.09,.055);p.ell('head','face',(.028,.46,.745),(.042,.036,.045),both=True);p.ell('head','face',(0,.418,.685),(.05,.032,.07));p.brick('head','mouth',(0,.437,.765),(.05,.004,.05),soft=.003,cut=True);p.brick('head','mouth',(0,.47,.8),(.0035,.03,.025),soft=.002,cut=True);p.ell('head','face',(.06,.6,.58),(.045,.03,.05),both=True)
    p.ell('ear*','ear',(.15,.7,.41),(.07,.074,.032),rot=(-8,22,-24));p.ell('ear*','ear',(.153,.705,.444),(.038,.04,.02),rot=(-8,22,-24),cut=True)
    p.ball('head','eye',(.055,.545,.55),(.0265,.0265,.021),look=(.62,.14,.76),both=True,sit=.55,n=12);p.ball('head','nose',(0,.525,.74),(.036,.024,.022),look=(0,.3,1),sit=.45,n=12)
    for b,x0,z in(('foreL*',.187,.185),('hindL*',.187,-.31)):
        for i,x in enumerate((-.058,-.02,.02,.058)):p.tube(b,'claw',[(x0+x,.034,z+.115-.014*(i in(0,3))),(x0+x*1.05,.026,z+.145),(x0+x*1.08,.006,z+.162)],[.0125,.0095,.001],5,smooth=1,cap=False)
    wh=_f('cdc8ba','8c8676',k=.24,fine=40);bk=_f('241e1c','0a0808',k=.35,fine=40)
    def dark(c):
        q=c.P;w=.09*(fbm(q*V(12,5,12))-.5);z=q[:,2]+w;band=sm(-.1,-.05,z)*sm(.315,.27,z+.1*abs(q[:,0]))*sm(.29,.36,q[:,1]+w*.5)
        x=abs(q[:,0]);legf=sm(.5,.42,q[:,1]+w)*sm(.075,.11,x)*sm(-.1,-.05,z)*sm(.36,.3,z);legb=sm(.47,.31,q[:,1]+w*1.4)*sm(.07,.12,x)*sm(-.1,-.17,z);return np.maximum(np.maximum(band*sm(.02,.09,x+.35*sm(.3,.5,q[:,1])),legf),legb)*sm(.5,.42,z)
    def coat(c):o=mix(wh(c),rgb('b0a894')[None],sm(-.2,-.8,c.N[:,1])*.6);return mix(o,bk(c),dark(c))
    def face(c):
        q=c.P;o=mix(wh(c),rgb('b4ad9c')[None],sm(-.1,-.8,c.N[:,1])*.45);k=spot(c,(.105,.53,.6),(.055,.06,.085),soft=.5);k=np.maximum(k,spot(c,(.13,.5,.57),(.045,.05,.07),soft=.5));return mix(o,bk(c),k*.97)
    p.coat('pandacub',coat=coat,face=face,mouth='3a201c',ear=lambda c:mix(bk(c),rgb('443a36')[None],spot(c,(.14,.69,.42),(.036,.038,.03),soft=1)*.5),eye=eye('32221a','040404',size=.64,iris_at=.9),nose=lambda c:mix(rgb('14100f')[None],rgb('46403e')[None],sm(.3,.9,c.L[:,1])),claw=bone('5a5450','1c1818'))
    iv=_f('dcd8c6','a09a84',k=.4,fine=40);p.coat('poley',coat=lambda c:mix(iv(c),rgb('a8a28c')[None],sm(-.1,-.8,c.N[:,1])*.6),face=lambda c:mix(iv(c),rgb('4a4438')[None],spot(c,(.075,.545,.585),(.05,.03,.06),soft=.7)*.6),ear=lambda c:mix(iv(c),rgb('8c8070')[None],spot(c,(.14,.69,.42),(.036,.038,.03),soft=1)*.8),eye=eye('2c6c78','040404',size=.6,iris_at=.9),claw=bone('4c4640','1c1818'))
    def over(c,o):
        o=mix(o,rgb('a8786c')[None],_soft(c,[[(0,.442,.82),(.04,.445,.79),(.066,.45,.7)]],.02)*c.m('face')*.6);t=sum(line(c,[(.187+x,.06,z),(.187+x,.02,z)],.005) for z in(.3,-.195) for x in(-.039,0,.039));return shadeby(o,clip(t,0,1)*c.m('coat'),.6)
    p.over(over)
    p.clip('Idle',3.8,lambda t:{'root':(0,0,0,0,.014,0),'hips':(1*S(t),0,1.5*S(t)),'chest':(1.5*S(t),0,0),'neck':(-4+4*S(t),7*S(t),0),'head':(-12+4*S(t+.5),7*S(t),5*S(t)),'ear*':lambda s:(0,0,s*9*max(0,S(3*t+s))),'tail':(0,16*S(5*t)*max(0,S(t)),0)})
    p.clip('Run',.68,lambda t:both(trot(t,amp=26,knee=('foreL*','hindL*'),k=30),{'root':(3*S(2*t),0,7*S(t),0,.075+.025*abs(S(t)),0),'chest':(0,4*S(t),0),'head':(-3*S(2*t),0,-6*S(t)),'neck':(0,-3*S(t),0),'tail':(12*S(2*t),0,0)}))
    return p

# ---- the elephants
@pet
def comp_elephant():
    p=Pet('comp_elephant',3600)
    p.bone('hips',(0,.48,-.24));p.bone('chest',(0,.5,.1),'hips');p.bone('neck',(0,.6,.24),'chest');p.bone('head',(0,.7,.36),'neck');p.bone('jaw',(0,.52,.44),'head')
    p.bone('fore*',(.16,.42,.17),'chest');p.bone('foreL*',(.185,.2,.17),'fore*');p.bone('hind*',(.15,.4,-.27),'hips');p.bone('hindL*',(.175,.2,-.33),'hind*')
    TR=[(0,.68,.56),(0,.57,.655),(0,.45,.71),(0,.33,.725),(0,.23,.745),(0,.17,.79)];p.chain('trunk',TR,'head');E0=(.17,.74,.3);p.bone('ear*',E0,'head');p.bone('earb*',(.29,.66,.14),'ear*')
    T=[(0,.6,-.43),(0,.5,-.485),(0,.38,-.5),(0,.29,-.52)];p.chain('tail',T,'hips')
    p.skin(.026,1)
    p.ell('hips','coat',(0,.49,-.22),(.21,.215,.23));p.ell('hips','coat',(0,.46,-.05),(.225,.225,.24));p.ell('chest','coat',(0,.5,.12),(.2,.215,.19));p.ell('chest','coat',(0,.42,.2),(.16,.17,.13));p.ell('hips','coat',(.12,.42,-.26),(.12,.19,.16),both=True);p.ell('chest','coat',(.13,.45,.17),(.1,.17,.12),both=True)
    p.cap('neck','coat',(0,.55,.16),(0,.66,.32),.185,.165)
    p.cap('fore*','coat',(.16,.42,.17),(.185,.2,.18),.115,.092);p.cap('foreL*','coat',(.185,.2,.18),(.19,.105,.2),.09,.096);p.cap('hind*','coat',(.15,.4,-.26),(.175,.24,-.24),.135,.1);p.cap('hind*','coat',(.175,.24,-.24),(.178,.18,-.32),.095,.082);p.cap('hindL*','coat',(.178,.18,-.32),(.182,.1,-.3),.083,.092)
    p.brick('foreL*','coat',(.19,.058,.205),(.1,.05,.105),soft=.04);p.brick('hindL*','coat',(.182,.058,-.29),(.095,.05,.1),soft=.04)
    p.run('tail+','coat',T,[.034,.024,.017,.012])
    p.skin(.018,1.)
    p.cap('neck','coat',(0,.57,.16),(0,.7,.34),.175,.17);p.ell('head','face',(0,.79,.39),(.205,.2,.2));p.ell('head','face',(.08,.925,.38),(.105,.09,.125),both=True);p.ell('head','face',(.09,.66,.42),(.095,.12,.13),both=True);p.cap('head','face',(0,.8,.44),(0,.68,.56),.125,.095)
    p.run('trunk+','trunk',TR,[.105,.092,.076,.06,.05,.052]);p.ell('trunk4','trunk',(0,.185,.8),(.036,.018,.026))
    p.ell('head','face',(.1,.62,.52),(.05,.05,.065),both=True);p.cap('jaw','face',(0,.54,.44),(0,.5,.56),.07,.032);p.ell('head','face',(.125,.815,.475),(.05,.024,.05),rot=(0,40,-10),both=True);p.ell('head','face',(.13,.725,.485),(.045,.02,.045),rot=(0,40,0),both=True)
    q=p.onto((.09,.77,.4),(.72,.02,.7));p.ball('head','eye',(.09,.77,.4),(.043,.042,.032),look=(.72,.02,.7),both=True,sit=.72,n=12)
    p.tube('head','tusk',[(.1,.615,.54),(.13,.595,.6),(.152,.565,.65),(.162,.555,.675)],[.04,.052,.032,.002],7,both=True,smooth=3,cap=False)
    # an ear: a great flap from the side of the head, out and back, cut to a point below
    p.sheet('ear*','ear',[[(.165,.9,.33),(.175,.8,.335),(.175,.69,.34),(.165,.62,.35)],[(.225,1.0,.25),(.255,.85,.24),(.255,.68,.25),(.22,.5,.3)],[(.31,1.0,.1),(.36,.85,.08),(.355,.66,.1),(.3,.37,.19)],[(.375,.92,-.02),(.42,.8,-.045),(.42,.62,-.02),(.365,.45,.05)],[(.415,.82,-.09),(.44,.75,-.1),(.44,.6,-.075),(.41,.54,-.05)]],both=True,thick=.045,bulge=-.02,step=(9,8))
    p.tube('ear*','rim',[(.165,.9,.33),(.222,1.0,.25),(.31,1.005,.1),(.378,.925,-.02),(.418,.82,-.09)],[.012,.021,.019,.014,.004],6,both=True,smooth=3,cap=False)
    for b,x0,z in(('foreL*',.19,.205),('hindL*',.182,-.29)):
        for a in(-48,0,48):d=V(np.sin(np.radians(a)),0,np.cos(np.radians(a)));p.ball(b,'nail',V(x0,.052,z)+d*V(.108,1,.112),(.036,.045,.022),look=d,n=8)
    p.sheet('tail2','tuft',[[(-.012,.32,-.51),(0,.32,-.52),(.012,.32,-.51)],[(-.028,.26,-.53),(0,.255,-.545),(.028,.26,-.53)],[(-.004,.17,-.55),(0,.165,-.552),(.004,.17,-.55)]],thick=.024,step=(4,5))
    def one(body,dark,head,crown,flank,ear,earrim,eardk,nail,tusk,back):
        s0=skinned(body,dark,k=.45,pores=22);h0=skinned(head,mix(rgb(head),rgb(dark),.5),k=.3,pores=20)
        def wr(c,o,k=.35):q=c.P;return shadeby(o,sm(.45,.95,np.sin((q[:,1]*17+.8*fbm(q*7))*2*PI))*k)
        def coat(c):
            q=c.P;o=s0(c);o=mix(o,rgb(head)[None],sm(.18,.3,q[:,2])*sm(.5,.7,q[:,1])*.6);o=mix(o,rgb(flank)[None]*(.75+.5*fbm(q*9))[:,None],spot(c,(.2,.56,-.06),(.14,.24,.14),soft=1.2)*.95);return wr(c,o,.4)*(1-.12*sm(.42,.35,q[:,1]))[:,None] if 0 else mix(wr(c,o,.0),wr(c,o,.4),sm(.36,.28,q[:,1]))
        def face(c):
            q=c.P;o=mix(h0(c),rgb(crown)[None]*(.85+.3*fbm(q*12))[:,None],sm(.82,1.02,q[:,1]+.08*fbm(q*9))*.7);return mix(o,s0(c),sm(.66,.52,q[:,1])*.75)
        def trunk(c):o=mix(rgb(head)[None],s0(c),sm(.62,.4,c.P[:,1])*.85);return shadeby(o,sm(.3,.95,np.sin(c.uv[:,1]*25*2*PI))*sm(-.2,.3,c.N[:,2]),.38)
        def earp(c):
            u,v=c.uv.T;m=fbm(c.P*8,3);i=mix(rgb(ear)[None],rgb(earrim)[None],sm(.4,1,v*.7+u*.4+(m-.5)*.5));i=mix(i,rgb(eardk)[None],sm(.3,.02,v)*.75+sm(.3,.0,u)*.6);r=abs(fbm(V(1,1,0)*0+np.stack([u*3,v*9,u*0],-1)+8,2)-.5);i=i*(1-.22*sm(.22,.0,r))[:,None];i=mix(i,rgb(eardk)[None],sm(.5,.72,fbm(c.P*6+3,2))*.45);o=rgb(back)[None]*(.7+.55*fbm(c.P*7))[:,None];return mix(o,i,sm(-.15,.2,c.N[:,2]*.6+c.N[:,0]*np.sign(c.P[:,0])*.8))
        return dict(coat=coat,face=face,trunk=trunk,ear=earp,rim=back,nail=lambda c:mix(rgb(nail)[None],rgb(nail)[None]*.5,sm(.2,-.8,c.L[:,1])),tusk=lambda c:mix(rgb(tusk)[None]*.7,rgb(tusk)[None],sm(.05,.6,c.uv[:,1])),eye=_lid(eye('2c50c8','060814',size=.42,iris_at=.62,white='d8d8dc',core='7aa8ff',rim='2a2022'),mix(rgb(head),rgb(dark),.35),.42,-.25),tuft=lambda c:rgb(body)[None]*(.5+.5*fbm(c.P*40))[:,None],jaw='5a2a24')
    p.coat('peanut',**one('302c36','18131e','625d5e','7c6c48','6a4a22','7a5630','7e3a2a','3a381e','96683a','c09070','303034'))
    p.coat('pachyderm',**one('5e2230','2e101e','8c5042','a87452','30303c','58483f','483c3a','34201f','86868a','b4b4ba','6a3430'))
    def over(c,o):
        w=_soft(c,([(.09,.845,.56),(.15,.85,.51),(.2,.81,.44)],[(.1,.7,.56),(.15,.69,.51),(.2,.71,.44)],[(.12,.665,.55),(.17,.655,.48)],[(.03,.88,.57),(.1,.9,.55),(.17,.89,.46)],[(.0,.95,.54),(.07,.965,.52),(.14,.95,.46)],[(.19,.74,.42),(.2,.66,.4)]),.022)*c.m('face');o=_socket(c,o,(.155,.77,.5),(.05,.055,.055),.55,only=('face',));o=mix(o,clip(o*1.45,0,1),_soft(c,([(.1,.815,.56),(.16,.82,.5)],[(.1,.675,.56),(.16,.67,.5)],[(.04,.915,.56),(.12,.925,.53)]),.018)*c.m('face')*.6);return shadeby(o,w,.3)
    p.over(over)
    p.clip('Idle',3.8,lambda t:both({'chest':(1.2*S(t),0,1.5*S(t)),'neck':(2*S(t),7*S(t),0),'head':(-2+3*S(t),7*S(t+.4),5*S(t)),'jaw':(6+5*S(2*t),0,0),'ear*':lambda s:(0,s*(-7+9*S(2*t)),0)},wave(t,'trunk',5,7,.8,1),wave(t,'trunk',5,5,.7,0),wave(2*t,'tail',3,9,.7)))
    p.clip('Run',.68,lambda t:both(trot(t,amp=25,knee=('foreL*','hindL*'),k=30),{'root':(3*S(2*t),0,4*S(t),0,.05+.028*abs(S(t)),0),'neck':(-3*S(2*t),0,0),'head':(-5,0,-3*S(t)),'jaw':(9,0,0),'ear*':lambda s:(0,s*(-6+17*S(2*t)),0)},wave(t,'trunk',5,5,.7,1),{f'trunk{i}':(-9,0,0) for i in range(1,5)},wave(2*t,'tail',3,10,.7)))
    return p
