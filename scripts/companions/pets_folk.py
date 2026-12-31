"""Little people: the Winter Veil helpers, the murlocs, the Argent squires, and other small folk of legend (each named in its own function)."""
from petkit import *
# ---- a face painted flat on, as if through a lens from in front: u across, v up from the eyes' level, in heads' halves (`s`); `mask` where it's face
def visage(at,s,paint='face',both=True):
    x0,y0=at
    def f(c):q=c.P;return (abs(q[:,0]-x0) if both else q[:,0]-x0)/s,(q[:,1]-y0)/s,c.m(paint)*sm(.02,.3,c.N[:,2])
    return f
def ln(u,v,pts,w,w1=None):
    """a stroke through (u,v) points, w wide (half), w1 at its end"""
    P=np.array(pts,float);d=np.full(len(u),9.);n=len(P)-1;q=np.stack([u,v],-1);o=np.zeros(len(u))
    for i,(a,b) in enumerate(zip(P[:-1],P[1:])):
        ab=b-a;h=clip((q-a)@ab/(ab@ab+1e-12),0,1);d=np.linalg.norm(q-a-h[:,None]*ab,axis=1);r=w+((w if w1 is None else w1)-w)*(i+h)/n;o=np.maximum(o,sm(1.35,.65,d/np.maximum(r,1e-4)))
    return o
def dab(u,v,x,y,rx,ry=None,soft=.5):return sm(1+soft,1-soft,np.hypot((u-x)/rx,(v-y)/(ry or rx)))
def paint_eye(col,c,u,v,m,x,y,w,h,iris,white='f4f0e8',lid='2a1610',r=.62,pupil=.5,tilt=0.,low=.75,shade=None,look=(0,0),lash=.16,glow=False):
    a=(u-x)/w;b=(v-y)/h-tilt*a;up=(1-abs(a)**2.2);k=np.where(b>0,b/np.maximum(up,.01),-b/np.maximum(low*up,.01));ins=sm(1.08,.92,k)*(abs(a)<1)*m
    if shade is not None:col=mix(col,rgb(shade)[None],dab(u,v,x,y+h*.3,w*1.7,h*2.3,.7)*.55*m)
    o=rgb(white)[None]*np.ones_like(col);o=o*(1-.42*sm(.35,1,b))[:,None];I=rgb(iris);d=np.hypot((u-x)/h-look[0],(v-y)/h-tilt*a-look[1]);z=r*1.25
    o=mix(o,(I[None]*(.75+.75*sm(.4,-.9,(v-y)/h))[:,None]),sm(z+.09,z-.09,d));o=mix(o,I[None]*.3,sm(z*.8,z,d)*sm(z+.12,z,d)*.8);o=mix(o,V(.03,.02,.03)[None],sm(z*pupil+.09,z*pupil-.09,d))
    sx=np.where(c.P[:,0]>0,1,-1);g=np.hypot((u-x)/h*sx-look[0]*sx-.3,(v-y)/h-look[1]-.34);o=mix(o,V(1,1,1)[None],sm(.3,.14,g));col=mix(col,o,ins)
    e=np.minimum(abs(b-up),9);col=mix(col,rgb(lid)[None],sm(lash*2.1,lash*.8,e)*(abs(a)<1.12)*(b>-.2)*m*.95);return mix(col,rgb(lid)[None],sm(lash*1.3,lash*.4,abs(b+low*up))*(abs(a)<1.02)*m*.55)
def limb(p,b,m,pts,r,**k):p.run(b,m,pts,r,**k)
def hand(p,b,m,at,down=(0,-1,.1),inw=(-1,0,0),s=.05,curl=.6,n=4,thumb=1,fat=1.,claw=None,spread=.5):
    """a hand: `at` its wrist, `down` where its fingers point, `inw` the way its palm faces; made for the left side, both sides by a bone*"""
    d=nrm(V(*down));w=nrm(V(*inw)-d*(d@V(*inw)));x=np.cross(d,w);o=V(*at);R=np.stack([x,w,d],1)
    for i in(-.45,.45):p.cap(b,m,o+x*i*s*.55,o+d*s*1.05+x*i*s*.95,s*.42,s*.42)
    for i in range(n):
        k=(i-(n-1)/2)/max(1,n-1)*2;q=o+d*s*1.15+x*k*s*.72;l=s*(.95-.18*abs(k+.15));f=nrm(d+x*k*.35*spread+w*curl*.35);g=nrm(d+x*k*.1*spread+w*curl*1.25);a=q+f*l*.75;e=a+g*l*.7;p.run(b,m,[q-d*s*.2,a,e],[s*.25*fat,s*.22*fat,s*.17*fat])
        if claw:p.tube(b,claw,[e-g*s*.05,e+g*s*.3,e+g*s*.55+w*s*.12],[s*.15*fat,s*.11*fat,s*.01],5,smooth=2,cap=False)
    if thumb:
        q=o+d*s*.35+x*s*.6*thumb;f=nrm(d*.75+x*.75*thumb+w*.55);a=q+f*s*.6;e=a+nrm(d+w*.7+x*.1*thumb)*s*.55;p.run(b,m,[q,a,e],[s*.28*fat,s*.24*fat,s*.18*fat])
        if claw:p.tube(b,claw,[e,e+nrm(d+w*.6)*s*.45],[s*.15*fat,s*.01],5,smooth=2,cap=False)
def ring(c,rx,rz,n=14,tilt=0.,y=0.):
    """points round an oval belt, tilted back by `tilt` degrees; closed"""
    t=np.radians(tilt);o=[]
    for i in range(n+1):a=i/n*2*PI;x,z=np.sin(a)*rx,np.cos(a)*rz;o.append((c[0]+x,c[1]+y+z*np.sin(t),c[2]+z*np.cos(t)))
    return o
def buckle(p,b,at,w,h,gold='gold',dark='belt',rot=(0,0,0),t=.018):
    x,y,z=at;p.plate(b,gold,[(-w,-h),(w,-h),(w,h),(-w,h)],at,rot,t);p.plate(b,dark,[(-w*.62,-h*.55),(w*.62,-h*.55),(w*.62,h*.55),(-w*.62,h*.55)],V(x,y,z)+eul(rot)@V(0,0,t*.35),rot,t);p.box(b,gold,V(x,y,z)+eul(rot)@V(w*.25,0,t*.95),(w*.35,h*.13,t*.2),rot)
def fleece(a='f6f5fa',b='a9a6c4',n=26):
    x,y=rgb(a),rgb(b);return lambda c:mix(x[None],y[None],clip(sm(.42,.72,fbm(c.P/c.S*n*V(1,.45,1),3))*.8+.5*sm(.1,-.8,c.N[:,1]),0,1))
def silk(a,dark=None,lit=None,k=.5,n=5):
    """painted cloth: broad soft folds, light above"""
    a=rgb(a);d=a*.45 if dark is None else rgb(dark);l=clip(a*1.3+.03,0,1) if lit is None else rgb(lit)
    def f(c):
        q=c.P/c.S;z=fbm(q*V(n*1.6,n*.8,n*1.6)+3,3);y=fbm(q*V(n*5,n*1.2,n*5)+9,2);o=mix(a[None],d[None],clip(sm(.45,.8,z)*k*1.1+sm(.55,.8,y)*k*.55+k*.6*sm(.1,-.7,c.N[:,1]),0,1));return mix(o,l[None],sm(.6,.36,z)*sm(.0,.8,c.N[:,1]*.7+.4)*.4*k*1.2)*.9
    return f
def flesh(a,dark=None,k=.3):
    a=rgb(a);d=a*V(.78,.6,.55) if dark is None else rgb(dark);return lambda c:mix(a[None],d[None],clip(sm(.45,.8,fbm(c.P/c.S*7+2,3))*k+k*.7*sm(0,-.8,c.N[:,1]),0,1))
def hide(a='3a2c26',lit='6e5648',n=8):
    """boot leather: creased, its bulges rubbed pale"""
    a,l=rgb(a),rgb(lit)
    def f(c):q=c.P/c.S;m=fbm(q*n,3);e=abs(fbm(q*V(n*1.2,n*3,n*1.2)+5,2)-.5);o=mix(a[None],l[None],clip(sm(.45,.75,m)*.55+.35*sm(.2,1,c.N[:,1]),0,1));return o*(1-.45*sm(.04,.0,e))[:,None]
    return f
def striding(p,arm=26,leg=34,secs=.62,extra=None,elbow='fore*',knee='shin*',bob=.02,hop=0.):
    def f(t):
        o=both(walk2(t,'leg*','arm*',leg,arm,knee,46),dict(root=(4,0,0,0,bob*abs(S(t))-bob*.3,0),chest=(3,7*S(t),0)))
        if elbow:o=both(o,{elbow:lambda s:(-28+8*S(t+(0 if s>0 else PI)),0,0)})
        return both(o,extra(t)) if extra else o
    p.clip('Run',secs,f)
# ---- the Winter Veil helpers: gnomes both, he in green and she in red
def _cap(p,front,back,h,top,tail,pom,rx=.125):
    """the long cap: its fur band from front to back, its crown, tail and bobble"""
    f,b=V(*front),V(*back);c=(f+b)/2;rz=np.hypot(*(f-b)[1:])/2;ti=np.degrees(np.arctan2(f[1]-b[1],f[2]-b[2]));p.skin(.006,1.,'hat')
    for k,g in((-.5,1.),(.02,1.07),(.5,.92)):p.run('head','trim',ring((c[0],c[1]+h*k,c[2]-h*k*.3),rx*g,rz*g,12,ti),[.031]*13)
    p.ell('head','hat',c+V(0,h*.75,-.02),(rx*.92,h*.75,rz*.95),(-ti,0,0));p.run('head','hat',[c+V(0,h*.8,.0),V(*top),V(*tail[0])],[.1,.085,.062]);p.run('tip+','hat',tail,[.058,.04,.03][:len(tail)]);p.ell('tip1','trim',pom,(.062,.068,.06))
def _gnome_common(p):
    p.fine(head=2.,hat=1.05)
    def idle(t):return both(dict(chest=(1.5*S(t),2*S(t),0),head=(-2*S(t)+3*S(2*t),13*S(t),2*S(t)),**{'arm*':lambda s:(4*S(t),0,s*(3+3*S(t))),'fore*':(-8+5*S(t),0,0),'hand*':(5*S(t+1),0,0)}),wave(t,'tip',2,9,.9,0),wave(t,'tip',2,6,.7,2))
    p.clip('Idle',3.4,idle);striding(p,extra=lambda t:wave(2*t,'tip',2,13,.9,0))
@pet
def comp_helper():
    p=Pet('comp_helper',4300,res=120)
    p.bone('hips',(0,.33,0));p.bone('chest',(0,.4,0),'hips');p.bone('neck',(0,.6,.01),'chest');p.bone('head',(0,.65,.02),'neck');p.chain('tip',[(0,.95,-.19),(0,.88,-.25),(0,.74,-.25)],'head')
    p.bone('arm*',(.135,.545,-.01),'chest');p.bone('fore*',(.225,.44,-.01),'arm*');p.bone('hand*',(.275,.365,.01),'fore*');p.bone('leg*',(.085,.29,0),'hips');p.bone('shin*',(.12,.18,0),'leg*')
    p.skin(.011,1.25,'body')
    p.ell('hips','pants',(0,.285,0),(.14,.07,.11));p.ell('chest','jacket',(0,.4,.01),(.142,.1,.115));p.ell('chest','jacket',(0,.51,0),(.128,.085,.1));p.ell('chest','jacket',(.07,.545,-.01),(.07,.05,.075),both=True);p.ell('chest','jacket',(0,.43,.06),(.1,.08,.062))
    p.cap('leg*','pants',(.085,.29,.0),(.105,.225,.005),.078,.082);p.cap('leg*','pants',(.105,.23,.005),(.118,.175,.0),.08,.056)
    p.cap('arm*','jacket',(.13,.55,-.01),(.225,.445,-.015),.06,.054);p.cap('fore*','jacket',(.225,.445,-.015),(.252,.402,-.005),.054,.05)
    p.skin(.0045,1.5,'hands');p.cap('fore*','trim',(.243,.42,-.01),(.256,.398,-.003),.057,.06);p.cap('fore*','glove',(.256,.395,0),(.285,.345,.01),.05,.045);hand(p,'hand*','skin',(.285,.352,.012),(.33,-.92,.16),(-.75,-.3,.5),.056,curl=.6,thumb=1,spread=1.2)
    p.skin(.006,1.1,'boots')
    p.cap('shin*','stock',(.12,.185,0),(.125,.14,0),.064,.066);p.cap('shin*','boot',(.13,.13,-.01),(.128,.04,-.02),.074,.056);p.cap('shin*','boot',(.13,.142,-.012),(.13,.132,-.012),.083,.08,flat=(0,1,0,.4));p.brick('shin*','boot',(.145,.036,.035),(.052,.03,.1),(0,12,0),.028);p.ell('shin*','boot',(.148,.06,.03),(.045,.04,.07),(14,12,0));p.ell('shin*','boot',(.163,.035,.13),(.048,.034,.05));p.brick('shin*','sole',(.145,.006,.035),(.06,.009,.118),(0,12,0),.008)
    p.skin(.008,1.4,'head')
    p.ell('head','face',(0,.785,.035),(.098,.115,.112));p.ell('head','face',(0,.71,.055),(.082,.07,.085));p.ell('head','face',(.052,.722,.085),(.04,.036,.045),both=True);p.ell('head','face',(0,.675,.105),(.045,.03,.035));p.cap('neck','face',(0,.57,.0),(0,.68,.02),.06,.062)
    p.ell('head','face',(.045,.812,.118),(.036,.014,.03),(0,0,-6),both=True);p.cap('head','face',(0,.785,.135),(0,.745,.185),.02,.025);p.ell('head','face',(0,.74,.196),(.029,.026,.028));p.ell('head','face',(.022,.733,.175),(.017,.015,.02),both=True);p.ell('head','face',(0,.712,.135),(.045,.012,.025));p.ell('head','face',(0,.692,.133),(.034,.011,.022));p.ell('head','face',(.046,.783,.132),(.02,.016,.012),both=True)
    p.skin(.005,.4,'head')
    p.ell('head','ear',(.118,.75,.022),(.026,.05,.032),(0,20,-24),both=True);p.cap('head','ear',(.13,.77,.015),(.152,.828,.0),.022,.006,both=True);p.ell('head','inner',(.134,.75,.034),(.012,.03,.018),(0,30,-22),both=True,cut=True)
    p.skin(.005,.7,'head')
    for x,z,y in((.092,.1,.69),(.103,.075,.675),(.106,.05,.685)):p.run('head','hair',[(x-.006,.86,z-.02),(x+.004,.77,z),(x+.012,y,z+.012)],[.024,.026,.006],both=True)
    p.ell('head','hair',(.05,.838,.125),(.052,.016,.026),(0,20,-8),both=True)
    p.run('head','hair',[(0,.683,.14),(0,.64,.158),(.004,.565,.15)],[.03,.03,.006]);p.run('head','hair',[(.016,.68,.137),(.024,.63,.145),(.02,.585,.14)],[.018,.02,.005],both=True)
    _cap(p,(0,.905,.145),(0,.775,-.135),.08,(0,.97,-.04),[(0,.95,-.17),(0,.885,-.245),(0,.76,-.255)],(0,.71,-.25))
    p.lathe('chest','trim',[(.066,0),(.085,.018),(.07,.034),(.055,.03)],(0,.57,.0),(6,0,0),14,squash=(1,.95))
    p.lathe('hips','belt',[(.142,-.02),(.15,-.016),(.151,.016),(.143,.02)],(0,.338,.004),n=18,squash=(1,.83));p.lathe('hips','trim',[(.147,.012),(.155,-.03),(.145,-.034)],(0,.312,.002),n=18,squash=(1,.83));buckle(p,'hips',(0,.338,.128),.034,.022)
    b=hide('2c221e','5a463a');p.coat('fatherwinter',face=flesh('e29c70'),skin=flesh('e09c72'),ear=flesh('eeaa84'),inner='b8684e',hair=_locks('8fb2ea','4866b0','c4dcff'),jacket=silk('128a24','064e12','2fc23c',.6),pants=silk('0f8a22','054a10','3cc83e',.7),hat=silk('10a03a','05601c','2ada5a',.5),trim=fleece(),stock=fleece('f0eef6'),glove=silk('b9b2be','6e6880','dcd8e2',.6),belt=hide('1c1614','3c302a'),boot=b,sole='14100e',gold=metal('d8b048','6a4a18'))
    F=visage((0,.782),.1)
    def over(c,o):
        u,v,m=F(c);o=mix(o,rgb('d87a5e')[None],(dab(u,v,.55,-.55,.35,.28,.8)*.45+dab(u,v,0,-.42,.3,.2,.8)*.5)*m)
        o=shadeby(o,clip(ln(u,v,[(.24,-.2),(.2,.12)],.09)*.5+ln(u,v,[(.33,-.55),(.52,-.72),(.55,-.9)],.035)*.8+dab(u,v,.13,-.52,.09,.05)*.9+ln(u,v,[(.27,-.17),(.5,-.24),(.7,-.14)],.03)*.6,0,1)*m,.55)
        o=paint_eye(o,c,u,v,m,.47,0,.21,.115,'7a4820',shade='a05a40',r=.66,tilt=-.12);o=mix(o,rgb('b05a48')[None],dab(u,v,0,-.86,.32,.05,.6)*.6*m);o=shadeby(o,ln(u,v,[(0,-.77),(.3,-.745),(.42,-.7)],.03)*m,.8)
        q=c.P;k=c.m('jacket')*(c.N[:,2]>0)*(q[:,1]>.35);w=.042-.07*(q[:,1]-.42)*(q[:,1]<.5)+.22*np.maximum(0,q[:,1]-.5)+.008*np.sin(q[:,1]*190+3*S(q[:,1]*60));o=mix(o,fleece('e6e2f0','9a92b4')(c),sm(w+.006,w-.004,abs(q[:,0]))*k);o=shadeby(o,sm(.007,.002,abs(abs(q[:,0])-w-.006))*k,.45)
        g=c.m('boot');strap=ln(q[:,2]+.02,q[:,1],[(-.06,.078),(.05,.092)],.0075)*g*(c.N[:,0]*np.sign(q[:,0])>-.9);o=mix(o,rgb('8f8448')[None],strap*.85);return o
    p.over(over);_gnome_common(p);return p
def _locks(a,b,l,n=60,way=1):
    """hair in strands"""
    a,b,l=rgb(a),rgb(b),rgb(l)
    def f(c):
        q=c.P/c.S;z=np.array([1.,1.,1.]);z[way]=.14;s=fbm(q*n*z+1,2);o=mix(a[None],b[None],sm(.5,.75,s)*.85);return mix(o,l[None],sm(.42,.22,s)*.8)
    return f
@pet
def comp_helperf():
    p=Pet('comp_helperf',4300,res=120)
    p.bone('hips',(0,.33,0));p.bone('chest',(0,.4,0),'hips');p.bone('neck',(0,.61,.0),'chest');p.bone('head',(0,.655,.01),'neck');p.chain('tip',[(0,.96,-.19),(0,.88,-.25),(0,.74,-.25)],'head')
    p.bone('arm*',(.125,.565,-.01),'chest');p.bone('fore*',(.18,.45,-.01),'arm*');p.bone('hand*',(.22,.365,.01),'fore*');p.bone('leg*',(.075,.29,0),'hips');p.bone('shin*',(.095,.17,0),'leg*')
    p.skin(.01,1.2,'body')
    p.ell('hips','skin',(0,.31,-.01),(.115,.07,.098));p.cap('chest','skin',(0,.36,0),(0,.5,0),.088,.09,flat=(0,0,1,.8));p.ell('chest','skin',(0,.55,-.01),(.11,.05,.068));p.ell('chest','top',(.048,.505,.05),(.056,.055,.05),both=True);p.ell('chest','top',(0,.5,-.02),(.108,.062,.072));p.cap('neck','skin',(0,.57,-.01),(0,.66,.015),.044,.046)
    p.cap('leg*','skin',(.07,.29,-.005),(.092,.18,.01),.075,.055);p.cap('shin*','skin',(.092,.18,.01),(.1,.12,-.01),.054,.05)
    p.cap('arm*','skin',(.12,.575,-.01),(.152,.5,-.012),.042,.04)
    p.skin(.0045,1.5,'hands');p.cap('arm*','top',(.15,.51,-.012),(.18,.45,-.012),.045,.047);p.cap('fore*','top',(.18,.45,-.012),(.205,.395,-.002),.047,.056);p.cap('fore*','trim',(.205,.396,-.002),(.21,.384,.0),.061,.062,flat=(.3,-.9,0,.7));p.cap('fore*','glove',(.208,.39,0),(.226,.34,.01),.038,.034);hand(p,'hand*','skin',(.226,.345,.012),(.25,-.95,.16),(-.75,-.3,.5),.047,curl=.6,fat=.92,spread=1.2)
    p.skin(.006,1.1,'boots')
    p.cap('shin*','trim',(.1,.128,-.008),(.1,.108,-.008),.068,.074,flat=(0,1,0,.75));p.cap('shin*','boot',(.1,.095,-.015),(.1,.04,-.02),.056,.05);p.brick('shin*','boot',(.112,.034,.03),(.048,.028,.092),(0,8,0),.026);p.ell('shin*','boot',(.112,.055,.03),(.042,.036,.066),(14,8,0));p.ell('shin*','boot',(.122,.032,.11),(.044,.032,.05));p.brick('shin*','sole',(.112,.006,.03),(.054,.009,.11),(0,8,0),.008)
    p.skin(.008,1.4,'head')
    p.ell('head','face',(0,.82,.03),(.106,.115,.112));p.ell('head','face',(0,.745,.062),(.082,.075,.075));p.ell('head','face',(.05,.757,.082),(.042,.036,.042),both=True);p.ell('head','face',(0,.69,.1),(.032,.027,.032));p.cap('head','face',(0,.81,.128),(0,.765,.152),.0095,.012);p.ell('head','face',(0,.758,.157),(.0135,.0115,.012));p.ell('head','face',(0,.719,.133),(.026,.0075,.014));p.ell('head','face',(0,.707,.13),(.023,.0085,.014));p.ell('head','face',(.047,.8,.118),(.03,.022,.018),both=True)
    p.skin(.005,.4,'head');p.ell('head','ear',(.12,.762,.0),(.02,.046,.036),(0,22,-14),both=True);p.ell('head','ear',(.127,.79,-.012),(.018,.028,.028),(0,22,-14),both=True);p.ell('head','inner',(.137,.767,.012),(.01,.026,.018),(0,30,-14),both=True,cut=True)
    p.skin(.005,.4,'head')
    for x,z in((.1,.07),(.108,.045)):p.run('head','hair',[(x-.004,.86,z-.02),(x+.004,.8,z),(x+.004,.76,z+.004)],[.02,.016,.005],both=True)
    p.ell('head','hair',(0,.76,-.05),(.085,.06,.045))
    _cap(p,(0,.925,.13),(0,.785,-.13),.085,(0,1.0,-.05),[(0,.965,-.175),(0,.89,-.25),(0,.76,-.262)],(0,.705,-.258),.122)
    def hem(b,m,y0,y1,r0,r1,wav=.0,sq=.82,n=9):  # (a skirt or hem hung round)
        A=np.linspace(0,2*PI,17);f=lambda y,r,w:[((r+w*S(a*n))*S(a),y,(r+w*S(a*n))*K(a)*sq) for a in A];return [f(y0,r0,0),f((y0+y1)/2,(r0+r1)/2+.008,wav*.5),f(y1,r1,wav)]
    p.sheet('hips','skirt',hem('','',.385,.232,.106,.182,.006),thick=.012,step=(34,5));p.sheet('chest','trim',hem('','',.462,.432,.098,.108,.004),thick=.018,step=(26,2))
    p.lathe('hips','belt',[(.112,-.017),(.128,-.015),(.127,.015),(.108,.018)],(0,.352,0),n=18,squash=(1,.83));buckle(p,'hips',(0,.352,.11),.03,.02)
    p.tube('chest','trim',[(.105,.59,-.03),(.085,.57,.045),(.05,.535,.09),(.006,.478,.1)],[.011,.013,.015,.012],7,both=True);p.tube('chest','trim',[(.105,.59,-.03),(.06,.59,-.066),(0,.585,-.078)],[.011,.013,.013],6,both=True)
    p.tube('arm*','trim',ring((.142,.53,-.012),.043,.043,10,0),.0085,5,cap=False,smooth=1)
    for q in([(0,.478,.106),(.022,.492,.116),(.036,.478,.112),(.004,.474,.108)],[(0,.476,.108),(.014,.45,.115),(.02,.425,.112)]):p.tube('chest','cord',q,.0042,5,both=True)
    p.coat('winterslittle',face=flesh('f0be96','d09068',.35),skin=flesh('ecb88e','cc8c66',.4),ear=flesh('f4bc98','d08a6c'),inner='c07a60',hair=_locks('8a84a4','4c4868','c0bcd4'),top=silk('c01c10','74080c','e6501c',.7),skirt=_edge(silk('b8180e','6e060a','e23c18',.7),fleece(),.7,.05),hat=silk('d42a08','7c0c04','f26a18',.6),trim=fleece(),glove=silk('b9b2be','6e6880','dcd8e2',.6),belt=hide('1c1614','3c302a'),boot=hide('2c221e','5a463a'),sole='14100e',gold=metal('d8b048','6a4a18'),cord='c8241a')
    F=visage((0,.797),.1)
    def over(c,o):
        u,v,m=F(c);o=mix(o,rgb('ec9a80')[None],dab(u,v,.6,-.5,.3,.25,.8)*.45*m);o=shadeby(o,clip(ln(u,v,[(.15,.1),(.1,-.3)],.06)*.35+dab(u,v,.075,-.47,.055,.035)*.8+dab(u,v,0,-.55,.12,.05)*.3+dab(u,v,0,-1.0,.16,.05)*.35,0,1)*m,.5)
        o=paint_eye(o,c,u,v,m,.43,0,.255,.16,'3f9a2c',lid='2c1a14',shade='8a5c4c',r=.68,tilt=.1,lash=.17,pupil=.42);o=mix(o,rgb('5a382c')[None],ln(u,v,[(.14,.26),(.34,.36),(.55,.42),(.75,.3)],.05,.02)*m*.95)
        lip=np.maximum(dab(u,v,.08,-.795,.13,.05,.25),dab(u,v,0,-.9,.17,.065,.25));o=mix(o,rgb('c4604a')[None],lip*m*.95);o=shadeby(o,ln(u,v,[(0,-.85),(.1,-.838),(.25,-.845)],.02,.012)*m,.75);o=mix(o,V(1,.85,.75)[None],dab(u,v,.06,-.905,.06,.02)*m*.5)
        q=c.P;k=c.m('top')*(c.N[:,2]>.1)*(q[:,1]>.44);o=mix(o,rgb('f08018')[None],k*dab(abs(q[:,0]),q[:,1],.055,.485,.04,.03,.9)*.5)
        s=c.m('skin');o=shadeby(o,(ln(abs(q[:,0]),q[:,1],[(0,.56),(.0,.5)],.007)*(q[:,2]>.05)+dab(q[:,0],q[:,1],0,.405,.008,.011)*(q[:,2]>.04))*s,.5);g=c.m('boot');o=mix(o,rgb('8f8448')[None],ln(q[:,2]+.02,q[:,1],[(-.05,.068),(.05,.08)],.007)*g*.85);return o
    p.over(over);_gnome_common(p);return p
def _edge(a,b,at,j=.03):
    """a hem of `b` along a sheet's rim, raggedly joined"""
    return lambda c:mix(a(c),b(c),sm(at-.02,at+.03,c.uv[:,1]+j*np.sin(c.uv[:,0]*150)+j*(fbm(c.P*50)-.5)))
