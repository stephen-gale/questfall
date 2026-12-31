from boss_e1 import *
# The Qiraji lords, on two legs: the Twin Emperors, General Rajaxx. Words for armour on the KayKit bones (arms straight out along x at rest)
def plate_(a,dark,rim,lit=None,band=.12,streak=.2):
    """a lacquered plate: `a` running to `dark` at its root, a pale line and a coloured border along its rim (v 1)"""
    a,d,r=rgb(a),rgb(dark),rgb(rim);w=V(.75,.62,.5) if lit is None else rgb(lit)
    def f(c):
        u,v=c.uv.T;e=np.minimum(1-v,np.minimum(u,1-u)*2.2)*1.;g=fbm(np.stack([u*14,v*4,v*0],-1),2);m=fbm(c.P/c.S*8,3);o=mix(d[None],a[None],sm(.0,.6,v+.5*(m-.5)))*(1-streak+2*streak*g)[:,None];o=mix(o,clip(a*1.5+.05,0,1)[None],sm(.55,.8,m)*sm(.25,.5,v)*.45)
        o=mix(o,r[None],sm(band+.012,band-.012,e));o=mix(o,w[None],sm(.02,.008,abs(e-band-.012))*.9);return o*(1-.45*sm(.03,.0,e))[:,None]
    return f
def taller(m,*pts):
    """the whole of it, bones and what's sculpted so far, drawn up: heights from -> to, straight between them. Say it last"""
    X,Y=zip(*pts);g=lambda y:np.interp(y,X,Y)
    for n in[b[0] for b in m.bones]:
        i=m.b(n);p=m.bones[i][1];m.bones[i]=(n,V(p[0],g(p[1]),p[2]),m.bones[i][2]);m.moved[i]=m.moved.get(i,0)+V(0,g(p[1])-p[1],0)
    for G in m.groups:
        for q in G['l']:
            if q['k']=='c':q['a']=V(q['a'][0],g(q['a'][1]),q['a'][2]);q['b']=V(q['b'][0],g(q['b'][1]),q['b'][2])
            else:c=q['c'];k=(g(c[1]+.02)-g(c[1]-.02))/.04;q['c']=V(c[0],g(c[1]),c[2]);q['r']=q['r']*(1,max(1,k),1)
    for h in m.hard:h['v']=np.c_[h['v'][:,0],g(h['v'][:,1]),h['v'][:,2]]
def claws(m,x0,y,z,k=1.,skin='glove',nail='talon',n=4):
    """a hand of long clawed fingers, half closed, reaching out along x from the wrist at x0"""
    m.tube('hand.*',skin,[(x0-.04*k,y,z),(x0+.08*k,y,z),(x0+.17*k,y-.01*k,z)],[.075*k,.1*k,.075*k],n=6,flat=.6,up=(0,1,0),smooth=2)
    for i in range(n):
        q=(i-(n-1)/2)*.055*k;m.tube('hand.*',skin,[(x0+.14*k,y,z+q),(x0+.26*k,y-.015*k,z+q*1.3),(x0+.33*k,y-.08*k,z+q*1.35)],[.033*k,.034*k,.026*k],n=5,smooth=1);m.tube('hand.*',nail,[(x0+.31*k,y-.055*k,z+q*1.35),(x0+.39*k,y-.13*k,z+q*1.4),(x0+.39*k,y-.27*k,z+q*1.3)],[.03*k,.027*k,.003],n=5,smooth=1)
    m.tube('hand.*',skin,[(x0+.04*k,y-.02*k,z+.07*k),(x0+.12*k,y-.06*k,z+.15*k)],[.035*k,.03*k],n=5,smooth=1);m.tube('hand.*',nail,[(x0+.11*k,y-.05*k,z+.14*k),(x0+.2*k,y-.12*k,z+.17*k),(x0+.24*k,y-.22*k,z+.13*k)],[.03*k,.024*k,.003],n=5,smooth=1)
def drape(m,part,paint,top,rows,step=(8,5),thick=.02,rim=None):m.sheet(part,paint,rows,step=step,thick=thick,rim=rim)
@boss('veknilosh','veklorr')
def emperor():
    m=Mould('veknilosh',tris=1700,res=130);m.grain=2.3;s=m.skin;m.hold('upperarm.*',(0,0,-24));m.hold('lowerarm.*',(0,4,6));m.hold('hand.*',(0,0,16))
    m.shift({'head':(0,.1,.02)})
    # the body: a deep chest over a wasp's waist
    s(.03,1.,'body')
    m.ell('chest','torso',(0,1.66,.02),(.33,.26,.22));m.ell('chest','torso',(.15,1.72,.06),(.19,.19,.19),both=True);m.ell('chest','torso',(0,1.5,.03),(.25,.24,.18));m.ell('chest','back',(0,1.64,-.13),(.29,.27,.13),(-8,0,0));m.ell('chest','back',(0,1.66,-.24),(.1,.16,.07))
    m.cap('spine','waist',(0,1.42,0),(0,1.12,0),.17,.17);m.ell('hips','waist',(0,1.1,0),(.25,.15,.18));m.cap('chest','neck',(0,1.8,.02),(0,2.05,.05),.13,.11)
    m.cap('upperarm.*','flesh',(.34,1.76,.02),(.75,1.76,.02),.115,.085);m.ell('upperarm.*','flesh',(.5,1.77,.03),(.17,.12,.12));m.cap('lowerarm.*','flesh',(.77,1.76,.02),(1.12,1.76,.02),.08,.07)
    m.cap('upperleg.*','flesh',(.2,1.1,0),(.21,.6,.02),.15,.1);m.cap('lowerleg.*','calf',(.21,.58,.0),(.21,.36,-.05),.09,.105);m.cap('lowerleg.*','calf',(.21,.36,-.05),(.21,.12,-.03),.105,.07)
    # chest: a purple gorget in three steps, the plate of the belly, the V of the back
    m.sheet('chest','gorget',[[(.24*np.sin(a),1.9+.02*np.cos(a),.04+.17*np.cos(a)) for a in np.radians(np.linspace(-150,150,9))],[(.3*np.sin(a),1.78,.04+.25*np.cos(a)) for a in np.radians(np.linspace(-150,150,9))],[(.27*np.sin(a),1.62-.02*np.cos(a),.05+.245*np.cos(a)) for a in np.radians(np.linspace(-150,150,9))]],step=(16,5),thick=.03,rim=lambda u:.9+.1*abs(np.cos(u*PI*3)))
    m.sheet('chest','backplate',[[(x,1.93-.1*abs(x),-.16-.08*(1-abs(x)*2)) for x in(-.3,-.14,0,.14,.3)],[(x*1.12,1.66,-.27-.12*(1-abs(x)*2.6)) for x in(-.3,-.14,0,.14,.3)],[(x*.62,1.42-.12*(1-abs(x)*3.),-.25-.03*(1-abs(x)*2)) for x in(-.3,-.14,0,.14,.3)],[(x*.12,1.2,-.2) for x in(-.3,-.14,0,.14,.3)]],step=(10,8),thick=.04)
    # pauldrons: three shells a side, the lowest with a hooked point
    def shoulder(y,x0,x1,w,drop,lift,p,tip):
        R=[]
        for t in np.linspace(0,1,4):
            x=x0+(x1-x0)*t;ty=y+lift*np.sin(t*PI*.6)-drop*t*t;ww=w*(1-.25*t);R.append([(x+tip*t*(1-abs(q)),ty-ww*.95*abs(q)**2.2-.04*t*(1-q*q)*0,ww*q*1.05+.01) for q in(-1,-.62,-.25,.25,.62,1)])
        m.sheet('chest',p,R,both=True,step=(8,5),thick=.045)
    shoulder(1.8,.3,.86,.25,.17,.07,'pauld2',.17);shoulder(1.92,.2,.76,.29,.17,.13,'pauld',.1)
    # arms: three scales on the upper, a flared gauntlet, knuckle plates, claws
    for x,r in((.46,.15),(.57,.14),(.68,.125)):m.tube('upperarm.*','scale',[(x-.03,1.775,.02),(x+.06,1.78,.02),(x+.125,1.775,.02)],[r*.85,r*1.05,r*1.12],n=8,smooth=1)
    m.tube('lowerarm.*','gaunt',[(.79,1.765,.02),(.86,1.765,.02),(.98,1.765,.02),(1.12,1.76,.02),(1.22,1.76,.02)],[.135,.13,.115,.105,.12],n=8,smooth=2);m.tube('lowerarm.*','cuff',[(.77,1.765,.02),(.83,1.765,.02)],[.155,.145],n=8,smooth=1)
    for q in(-.06,0,.06):m.tube('hand.*','scale',[(1.2,1.82,.02+q),(1.3,1.83,.02+q*1.15),(1.4,1.8,.02+q*1.2)],[.035,.042,.012],n=5,smooth=1)
    claws(m,1.21,1.755,.02,1.12)
    # legs: hip plates with a point, knees, greaves with side blades, pointed sollerets
    m.sheet('upperleg.*','thighp',[[(.2+.145*np.sin(a),1.2+.09*np.sin(a)-.03*np.cos(a),.005+.18*np.cos(a)) for a in np.radians(np.linspace(-50,190,7))],[(.215+.14*np.sin(a),.93,.01+.165*np.cos(a)) for a in np.radians(np.linspace(-60,200,7))],[(.21+.12*np.sin(a),.66,.015+.13*np.cos(a)) for a in np.radians(np.linspace(-70,210,7))]],step=(8,4),thick=.04)
    m.tube('upperleg.*','knee',[(.21,.7,.02),(.21,.62,.03),(.21,.56,.03)],[.12,.13,.1],n=8,smooth=1)
    m.sheet('lowerleg.*','greave',[[(.21+.155*np.sin(a),.62+.16*abs(np.sin(a))**2-.02,.02+.16*np.cos(a)) for a in np.radians(np.linspace(-88,88,7))],[(.21+.115*np.sin(a),.44,.0+.15*np.cos(a)) for a in np.radians(np.linspace(-88,88,7))],[(.21+.05*np.sin(a),.16,.0+.11*np.cos(a)) for a in np.radians(np.linspace(-88,88,7))]],step=(8,6),thick=.035)
    m.tube('foot.*','boot',[(.21,.2,-.03),(.21,.1,-.05),(.215,.02,-.06)],[.085,.1,.115],n=7,smooth=1);m.tube('foot.*','boot',[(.21,.12,-.06),(.215,.09,.08),(.22,.055,.2)],[.1,.11,.09],n=7,smooth=2);m.tube('toes.*','boot',[(.22,.06,.16),(.225,.05,.28),(.23,.03,.42)],[.095,.075,.006],n=7,smooth=2)
    # the red cloth: before and behind
    for z,b in((1,.38),(-1,.4)):m.sheet('hips','cloth',[[(x,1.24+.03*(1-abs(x)*6),z*(.2-.1*abs(x))) for x in(-.15,-.05,.05,.15)],[(x*1.15,.85,z*(.24-.1*abs(x))) for x in(-.15,-.05,.05,.15)],[(x*.8,.62,z*(.25-.05*abs(x))) for x in(-.15,-.05,.05,.15)],[(x*.05,b,z*.25) for x in(-.15,-.05,.05,.15)]],step=(5,6),thick=.02)
    m.sheet('hips','thighp',[[(x,1.4-abs(x)*1.2,.19-.3*abs(x)) for x in(-.17,-.08,0,.08,.17)],[(x,1.18-abs(x)*.2,.23-.3*abs(x)) for x in(-.17,-.08,0,.08,.17)]],step=(6,2),thick=.03)
    m.tube('hips','thighbelt',[(.27*np.sin(a),1.2+.045*np.cos(a),.2*np.cos(a)) for a in np.linspace(0,2*PI,13)],.045,n=5,flat=.6,smooth=1)
    # the head: a hood, a bone mask with a beak's jaw, eyes that burn; the scarf's two tails
    H=V(0,2.12,.07);s(.012,.62,'head')
    m.ell('head','mask',H+(0,-.0,.04),(.1,.13,.12));m.cap('head','mask',H+(0,-.03,.1),H+(0,-.13,.13),.065,.035);m.ell('head','mask',H+(.06,-.03,.09),(.045,.03,.05),both=True);m.ell('head','mask',H+(0,.06,.12),(.09,.025,.04));m.ell('head','pit',H+(.045,.02,.155),(.036,.022,.03),both=True,cut=True)
    m.ball('head','eye',H+(.045,.02,.125),(.03,.02,.02),look=(.2,0,1),both=True,n=8)
    for x in(.018,.05):m.tube('head','fang',[H+(x,-.08,.165),H+(x*1.1,-.16,.165),H+(x*.6,-.22,.14)],[.016,.014,.003],n=5,smooth=1,both=True)
    ring=lambda y,r,rz,z,a=128:[H+(r*np.sin(t),y,z+rz*np.cos(t)) for t in np.radians(np.linspace(180-a,180+a,9))]
    m.sheet('head','hood',[ring(.24,.02,.03,.05),ring(.21,.09,.1,.05),ring(.1,.15,.17,.02),ring(-.05,.15,.16,.0),ring(-.17,.17,.15,-.01),ring(-.24,.21,.17,-.0)],step=(12,7),thick=.035)
    m.sheet('head','hood',[ring(.2,.105,.13,.04,40)[::-1],ring(.13,.12,.16,.03,52)[::-1]],step=(6,2),thick=.03)
    m.tube('chest','cloth',[(.25*np.sin(a),1.93-.05*np.cos(a),.03+.21*np.cos(a)) for a in np.linspace(0,2*PI,13)],.06,n=6,smooth=1)
    for x,l,lean in((-.07,.5,-.02),(.1,.62,.04)):m.sheet('chest','cloth',[[(x-.05,1.93,.24),(x+.05,1.93,.24)],[(x-.055+lean*.5,1.72,.325),(x+.055+lean*.5,1.72,.32)],[(x-.05+lean,1.93-l*.75,.3),(x+.06+lean,1.93-l*.72,.29)],[(x-.02+lean,1.93-l,.28),(x+.05+lean,1.9-l,.27)]],step=(2,7),thick=.02)
    # the great horns, rising from a yoke behind the neck
    m.tube('chest','horn',[(0,1.98,-.2),(.16,2.02,-.22),(.32,2.12,-.22),(.44,2.3,-.18),(.45,2.48,-.1),(.35,2.63,-.0),(.2,2.7,.08)],[.09,.105,.1,.085,.065,.04,.004],n=7,flat=.75,up=(0,0,1),smooth=2,both=True)
    A=dict(a='a8480c',a2='7c1c18',b='4a0c70',b2='220438',flesh='4a423e',rib='a8603c',ribd='4c1410',back='8c4080',eye='ff5a18',boot='38085c',boot2='180328')
    B=dict(a='5c1c98',a2='58203c',b='a05810',b2='4c2008',flesh='4a423e',rib='8c4454',ribd='30103a',back='7c3878',eye='f040ff',boot='5a2a0a',boot2='261004')
    for n,q in(('veknilosh',A),('veklorr',B)):
        g=lambda k:rgb(q[k]);m.coat(n,torso=skinned(q['rib'],q['ribd']),back=skinned(q['back'],'1c0a20'),waist=skinned('34302e','161414'),neck=skinned('34302e','161414'),flesh=skinned(q['flesh'],'1e1a1a',pores=16),calf=ramp((-1,g('boot2')),(0,g('boot')),(1,g('boot')*1.3)),
            gorget=lambda c,b=g('b'),d=g('b2'):mix(mix(d[None],clip(b*1.2,0,1)[None],sm(.05,.8,(c.uv[:,1]*3)%1)*(.6+.6*fbm(c.P*9))),(d*.4)[None],sm(.93,1,(c.uv[:,1]*3)%1)),
            backplate=lambda c,b=g('back'),d=g('b'):backv(c,b,d),pauld=plate_(q['a'],q['a2'],'5c1430','d8b890'),pauld2=plate_(g('a')*.75,q['a2'],'48102c','c8a078',band=.16),scale=ramp((0,g('a2')),(.45,g('a')*.9),(.85,g('a')*1.25),(1,g('a2')),by='v'),gaunt=ramp((0,g('a')*1.1),(.5,g('a')*.85),(1,g('rib')),by='v'),cuff=lambda c,b=g('b'):mix(b[None]*(.8+.4*fbm(c.P*8)[:,None]),V(.75,.62,.5)[None],sm(.7,.78,c.uv[:,1])),
            thighp=plate_(q['a'],g('a')*.8,g('a2'),g('rib')*1.2,band=.07),thighbelt=ramp((-1,g('a2')),(1,g('a'))),knee=ramp((0,g('rib')),(.6,g('a2')),(1,'201818'),by='v'),greave=plate_(g('rib')*.95,g('a')*1.05,g('b2')*1.2,'d0a888',band=.1),boot=ramp((-1,g('boot2')),(0,g('boot')),(.9,g('boot')*1.5)),glove=skinned('302c2c','121112'),talon=bone('9c9078','3a3430'),
            cloth=red(),hood=red(),mask=bonem(),pit=flat('0c0606'),fang=bone('a89c80','4a4030'),horn=bone('5a4c3a','241c14',rings=9),eye=ember(q['eye']))
    def f(c,col):
        P=c.P-V(0,.24,0)*(c.P[:,1:2]>1.2);c.P=P;x=abs(P[:,0]);y=P[:,1];t=c.m('torso');k=t*(P[:,2]>.0)
        s_=((y-1.62)*11+x*7.5)%1;rb=sm(.72,.95,abs(s_-.5)*2);col=shadeby(col,k*rb*sm(.04,.08,x)*sm(1.66,1.6,y),.75);col=mix(col,clip(col*1.6,0,1),k*sm(.55,.2,abs(s_-.5)*2)*sm(1.64,1.58,y)*.5)
        for a in(0,.05,.1):col=shadeby(col,k*line(c,[(a*.2,1.3,.2),(a*1.5,1.52,.25)],.007)*1.,.8)
        w=c.m('flesh');mz=abs(np.sin(P[:,0]*22+P[:,1]*30+P[:,2]*18));col=shadeby(col,w*sm(.25,.05,mz),.45);col=mix(col,clip(col*1.7,0,1),w*sm(.8,1,mz)*.4)
        wa=c.m('waist');col=shadeby(col,wa*sm(.75,1,abs(((y*13)%1)-.5)*2),.5)
        for y0 in(.68,.92,1.08):pass
        g=c.m('gaunt','thighp','greave')
        X=P[:,0];xg=c.m('gaunt');col=shadeby(col,xg*sm(.012,.004,abs(((x-.8+.12*abs(P[:,2]-.02))%.14)-.07)),.6);return col
    m.over(f);taller(m,(0,0),(.15,.15),(1.06,1.3),(4,4.24));m.fine(head=1.9);m.kind(eye='glow');return m
def backv(c,b,d):
    u,v=c.uv.T;a=abs(u*2-1);n=fbm(np.stack([abs(c.P[:,0])*9,c.P[:,1]*9,c.P[:,2]*0],-1),3);o=mix(d[None]*.9,clip(b*1.25,0,1)[None],sm(.2,.65,v+.3*(n-.5)));ray=abs(((v*5+a*2.4)%1)-.5)*2;o=o*(1-.4*sm(.75,1,ray))[:,None];o=mix(o,V(.03,.01,.02)[None],np.maximum(sm(.16,.08,a+.3*(n-.5)*1.4),sm(.34,.28,cells(np.stack([a*3.2,v*9,v*0],-1),'near'))*sm(.5,.35,a)*sm(.1,.2,v))*sm(.98,.9,v));return o*(1-.5*sm(.9,1,np.maximum(a,v)))[:,None]
def red():
    a,d,l=rgb('7c140a'),rgb('300604'),rgb('a02c14')
    def f(c):
        u,v=c.uv.T;n=fbm(np.stack([u*9,v*3,v*0],-1),3);z=np.sin(u*17+n*7);o=mix(a[None],d[None],sm(.1,.9,z)*.75);o=mix(o,l[None],sm(.3,.9,-z)*.6);w=cells(c.P/c.S*22,'near');o=o*(1-.18*sm(.3,.5,w))[:,None];return mix(o,(d*.7)[None],sm(.93,1,abs(u*2-1))*.7)
    return f
def bonem():
    a,d=rgb('8c8470'),rgb('2c2820')
    def f(c):s=abs(np.sin(c.P[:,1]*70+abs(c.P[:,0])*26));return mix(a[None],d[None],clip(sm(.25,.0,s)*.8+.5*sm(.45,.7,fbm(c.P*13)),0,1))
    return f

@boss('rajax')
def rajaxx():
    m=Mould('rajax',like='qirajiwarrior',tris=1250,res=130);m.grain=2.7;s=m.skin;m.shift({'head':(0,.05,.1)});m.hold('upperarm.*',(0,0,2));m.hold('lowerarm.*',(0,6,-6))
    s(.04,1,'body')
    m.ell('chest','plate',(0,1.82,.02),(.46,.34,.3));m.ell('spine','plate',(0,1.5,.03),(.31,.28,.24));m.ell('hips','plate',(0,1.24,0),(.33,.2,.24));m.ell('chest','plate',(0,2.05,.0),(.42,.24,.28))
    m.ell('chest','plate',(.55,2.14,-.02),(.44,.15,.24),(0,0,12),both=True)
    m.cap('upperarm.*','flesh',(.45,1.97,.06),(.95,1.97,.07),.17,.13);m.ell('upperarm.*','flesh',(.74,2.02,.09),(.15,.12,.12));m.cap('lowerarm.*','flesh',(.95,1.97,.07),(1.4,1.97,.08),.12,.1)
    m.cap('upperleg.*','leg',(.25,1.22,0),(.29,.66,.05),.19,.13);m.ell('upperleg.*','leg',(.29,1.0,.05),(.17,.26,.18));m.cap('lowerleg.*','leg',(.29,.6,.03),(.29,.2,-.03),.14,.11);m.ell('lowerleg.*','leg',(.3,.42,-.05),(.13,.17,.13));m.ell('foot.*','heel',(.29,.09,-.04),(.13,.12,.17))
    # segmented plates round the trunk and the thighs
    for y,r_,z in((1.62,.36,.27),(1.49,.34,.26),(1.36,.335,.255)):m.tube('spine','seg',[(np.sin(a)*r_,y+.025*np.cos(a*2),.02+np.cos(a)*z) for a in np.linspace(0,2*PI,13)],.085,n=6,flat=.45,up=(0,0,1) if 0 else (0,1,0),smooth=1) if 0 else m.sheet('spine','seg',[[(np.sin(a)*(r_-.02),y+.09-.03*np.cos(a),.02+np.cos(a)*(z-.02)) for a in np.linspace(-PI,PI,11)],[(np.sin(a)*(r_+.035),y-.05-.04*np.cos(a),.02+np.cos(a)*(z+.035)) for a in np.linspace(-PI,PI,11)]],step=(14,2),thick=.04)
    for y,r_ in((1.12,.215),(.94,.2),(.78,.165)):m.sheet('upperleg.*','seg',[[(.28+np.sin(a)*(r_-.03),y+.08,.03+np.cos(a)*(r_-.03)) for a in np.linspace(-PI,PI,9)],[(.28+np.sin(a)*(r_+.015),y-.07-.03*np.cos(a),.03+np.cos(a)*(r_+.015)) for a in np.linspace(-PI,PI,9)]],step=(10,2),thick=.035)
    # greaves with a red stone, armoured toes
    m.sheet('lowerleg.*','plate2',[[(.29+.17*np.sin(a),.74+.05*np.cos(a),.03+.19*np.cos(a)) for a in np.radians(np.linspace(-110,110,7))],[(.29+.19*np.sin(a),.46,.02+.19*np.cos(a)) for a in np.radians(np.linspace(-110,110,7))],[(.29+.11*np.sin(a),.18,.0+.15*np.cos(a)) for a in np.radians(np.linspace(-110,110,7))]],step=(8,5),thick=.04)
    m.ball('lowerleg.*','gem',(.29,.58,.215),(.045,.075,.035),n=7);m.tube('lowerleg.*','rim',[(.29+.065*np.sin(a),.58+.1*np.cos(a),.21) for a in np.linspace(0,2*PI,9)],.016,n=4,smooth=1)
    for q in(-.1,0,.1):m.tube('toes.*','toe',[(.29+q,.13,.06),(.29+q*1.25,.12,.2),(.29+q*1.4,.02,.4)],[.075,.075,.01],n=6,smooth=2)
    # the long tabard and its stone
    m.sheet('hips','tabard',[[(-.1,1.36,.3),(0,1.38,.32),(.1,1.36,.3)],[(-.13,.95,.36),(0,.95,.38),(.13,.95,.36)],[(-.18,.3,.38),(0,.28,.4),(.18,.3,.38)]],step=(4,7),thick=.03);m.sheet('hips','tabard',[[(-.1,1.2,-.24),(.1,1.2,-.24)],[(-.13,.8,-.32),(.13,.8,-.32)],[(-.17,.36,-.32),(.17,.36,-.32)]],step=(3,5),thick=.03)
    m.ball('hips','gem',(0,1.24,.36),(.06,.095,.04),n=10);m.tube('hips','rim',[(.085*np.sin(a),1.24+.125*np.cos(a),.35) for a in np.linspace(0,2*PI,11)],.02,n=4,smooth=1)
    # the shell he carries: a lower mantle, and the great one, a V before and behind, its corners hooked up
    def mantle(p,sx,sy,sz,y,zz,cw,th=.05,st=(24,7)):
        a=np.linspace(-PI,PI,17);R=[]
        for t in(0,.35,.7,1.):
            row=[]
            for q in a:
                sn,cs=np.sin(q),np.cos(q);w=abs(sn);f=(abs(cs)**1.15)
                x=sn*(.24+(sx-.24)*t)*(1+.12*w**6*t);hz=(cs*(.2+(sz-.2)*t));yy=y-(sy*t**1.25)*f+(cw*t**1.6)*w**5-.12*np.sin(t*PI)*w*0+.1*np.sin(t*PI)*w
                row.append((x,yy,zz+hz))
            R.append(row)
        m.sheet('chest',p,R,step=st,thick=th)
    mantle('mantle2',.98,.56,.46,2.08,.0,-.12);mantle('mantle',1.14,.66,.54,2.36,-.04,.26)
    m.ell('chest','mantlein',(0,2.18,-.1),(.34,.26,.3)) if 0 else None
    for x,z,to in((.8,.12,(1.2,2.26,.2)),(.84,-.12,(1.3,2.16,-.16))):m.tube('chest','spk',[(x,1.96,z),(x*.4+to[0]*.6,1.98,z),to],[.1,.07,.004],n=6,smooth=2,both=True)
    # the head, set low in its cowl: a beaked face between three horns
    H=V(0,2.26,.3);s(.02,.45,'head');m.ell('head','face',H,(.17,.18,.2));m.ell('head','face',H+(.08,.03,.12),(.07,.06,.09),both=True);m.cap('head','face',H+(0,-.04,.12),H+(0,-.14,.28),.1,.05);m.ell('head','cowl',(0,2.36,.06),(.25,.23,.26));m.tube('head','spk',[(0,2.44,.0),(0,2.62,-.04),(0,2.98,-.16)],[.17,.115,.004],n=6,smooth=1)
    m.tube('head','spk',[H+(0,.14,.12),H+(0,.32,.22),H+(0,.5,.22),H+(0,.66,.12)],[.075,.06,.04,.004],n=6,smooth=2)
    m.ball('head','eye',H+(.075,.04,.1),(.035,.022,.03),look=(.45,.15,.9),both=True,n=7,sit=.4)
    for x,y0,z1,x1 in((.13,-.02,.46,.22),(.075,-.1,.52,.1)):m.tube('head','mand',[H+(x,y0,.1),H+(x1,y0-.02,.28),H+(x1*.85,y0-.14,z1),H+(x1*.4,y0-.18,z1+.1)],[.05,.05,.034,.003],n=5,smooth=2,both=True)
    # his gorget: a hollow, shining V under the chin
    m.sheet('chest','gorget',[[(x*1.1,2.3,.36+.0*(1-abs(x)*4)) for x in(-.25,-.12,0,.12,.25)],[(x*1.0,2.1-.05*(1-abs(x)*4),.44+.07*(1-abs(x)*4)) for x in(-.25,-.12,0,.12,.25)],[(x*.2,1.8,.58) for x in(-.25,-.12,0,.12,.25)]],step=(8,5),thick=.04)
    # arms: a band, a jointed vambrace, and the great pincers
    for x in(.92,.98):m.tube('upperarm.*','rim',[(x,1.97+.15*np.cos(a),.07+.15*np.sin(a)) for a in np.linspace(0,2*PI,9)],.028,n=4,smooth=1)
    m.tube('lowerarm.*','plate2',[(1.04,1.98,.07),(1.12,1.98,.07),(1.24,1.98,.07),(1.34,1.97,.08)],[.15,.2,.18,.12],n=7,smooth=2);m.tube('lowerarm.*','plate2',[(1.28,1.975,.08),(1.4,1.975,.08),(1.52,1.97,.08)],[.17,.18,.11],n=7,smooth=2)
    m.tube('hand.*','rim',[(1.5,1.97,.08),(1.62,1.97,.08),(1.72,1.97,.08)],[.12,.16,.12],n=7,smooth=2)
    for q in(1,-1):
        m.tube('hand.*','pincer',[(1.62,1.97,.08+q*.05),(1.78,1.96,.08+q*.24),(2.02,1.94,.08+q*.31),(2.3,1.91,.08+q*.22),(2.64,1.88,.08+q*.02)],[.1,.135,.15,.11,.004],n=6,flat=.5,up=(0,1,0),smooth=1)
        for t,z in((1.9,.21),(2.06,.215),(2.22,.16),(2.36,.1)):m.tube('hand.*','pincer',[(t,1.94,.08+q*(z+.03)),(t+.07,1.93,.08+q*(z-.11))],[.06,.003],n=4,smooth=1)
    v_=rgb('201d3c');k_=rgb('08070f');sil=rgb('5c574e')
    def carap(vein=1.,b=v_):
        def f(c):
            u,v=c.uv.T;P=c.P/c.S;n=fbm(P*5+3,3);o=mix(k_[None],b[None]*1.5,sm(.5,.8,n)*.7+.06);A=np.stack([abs(P[:,0]),P[:,1],P[:,2]],-1);w=abs(fbm(A*V(6,10,6)+9,2)-.5);band=sm(.8,.98,v)
            o=mix(o,sil[None]*(.6+.8*n)[:,None],sm(.04,.012,w)*sm(.25,.6,v)*vein);return mix(o,sil[None]*(.7+.7*fbm(P*30,2))[:,None],np.maximum(sm(.9,.93,v),sm(.965,.985,abs(u*2-1))*0))
        return f
    m.coat('rajax',plate=skinned(v_*.9,k_,pores=14,k=.7),leg=skinned(v_,k_,pores=14,k=.6),flesh=skinned('94683a','4c2e18'),heel=skinned('94683a','4c2e18'),plate2=carap(.8,v_*1.25),seg=plate_(v_*1.15,k_,k_,'6c665c',band=.1),toe=ramp((-1,k_),(.9,v_*1.4)),mantle=carap(),mantle2=carap(1.,v_*1.1),spk=ramp((0,k_),(.5,v_),(1,v_*2),by='v'),cowl=ramp((-1,k_),(.2,v_*.8),(1,v_*1.35)),face=skinned('5c544c','1c1a20',pores=20,k=.6),mand=bone('7c7468','2c2828'),gorget=lambda c:mix(mix(k_[None],V(.52,.5,.72)[None],sm(.1,.9,c.uv[:,1]+.25*(fbm(c.P*8)-.5))*sm(1,.3,abs(c.uv[:,0]*2-1))),sil[None],np.maximum(sm(.9,.95,c.uv[:,1]),sm(.86,.92,abs(c.uv[:,0]*2-1)))),
        tabard=lambda c:tab(c,v_,k_,sil),gem=gem_('a80c10'),rim=metal('6c665c','242226'),eye=ember('ff1808'),pincer=blade('4c4844','0c0b14','2c2856',tip='060608',ridge=.7))
    def f(c,col):
        P=c.P-V(0,.17,0)*(c.P[:,1:2]>1.3);c.P=P;x=abs(P[:,0]);k=c.m('face');col=shadeby(col,k*line(c,[H+(.01,.04,.24),H+(.1,.1,.17),H+(.17,.13,.02)],.02),.75);col=shadeby(col,k*spot(c,H+(.085,.04,.16),(.06,.045,.07)),.7)
        fl=c.m('flesh');col=shadeby(col,fl*sm(.2,.05,abs(np.sin(x*19+P[:,1]*16))),.4);l=c.m('leg','plate');y=P[:,1];return shadeby(col,l*sm(.85,1,abs(((y*8+.5*np.cos(P[:,0]*9))%1)-.5)*2),.5)
    m.over(f);taller(m,(0,0),(.15,.15),(1.15,1.32),(4,4.17));m.fine(head=1.8);m.kind(eye='glow');return m
def tab(c,v_,k_,sil):
    u,v=c.uv.T;a=abs(u*2-1);o=mix(k_[None],v_[None]*1.2,sm(.62,.3,a)*(.4+.8*fbm(c.P*7,3)));o=mix(o,sil[None],sm(.1,.05,abs(a-.86)));o=mix(o,sil[None],sm(.09,.04,abs(np.hypot(a*.8,(v-.84)*3.4)-.42))*(v>.72));o=mix(o,sil[None],sm(.05,.02,abs(a-.5-.1*np.sin(v*7)))*sm(.3,.4,v)*sm(.8,.72,v));return mix(o,sil[None],sm(.965,.98,v))
def gem_(a):
    a=rgb(a);return lambda c:mix(mix(a[None]*.35,a[None],sm(-.6,.5,c.L[:,1]*-1+c.L[:,2]*.6)),V(1,.85,.8)[None],sm(.28,.12,np.hypot(c.L[:,0]-.3,c.L[:,1]-.4))*(c.L[:,2]>0))
