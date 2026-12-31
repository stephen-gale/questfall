"""Little people: the Winter Veil helpers, the murlocs, the Argent squires, and other small folk of legend (each named in its own function)."""
import petkit
from petkit import *
# how far each one's lowest foot would go through the ground as it runs, in thousandths, at sixteen moments of a stride (measured from its made model): it's borne up by as much
LIFT=dict(comp_helper='64 44 28 24 24 28 34 56 64 45 30 24 24 28 35 56',
    comp_helperf='55 37 20 13 14 18 27 49 56 34 17 14 14 19 27 49',
    comp_murkimus='0 0 0 0 0 0 0 1 0 0 0 0 10 30 47 38',
    comp_grunty='62 44 26 12 2 9 48 71 62 45 26 12 0 8 48 69',
    comp_argentsquire='35 3 0 0 1 9 24 40 35 3 0 0 0 9 24 40',
    comp_argentgruntling='13 0 0 0 0 0 5 19 14 0 0 0 0 0 4 18',
    comp_pandaren='102 86 65 44 17 19 31 79 101 86 65 43 14 15 41 82',
    comp_diablo='54 38 23 15 10 14 23 31 49 34 18 11 5 10 19 36',
    comp_soultrader='11 0 0 0 0 0 0 12 15 0 0 0 0 0 0 7',
    comp_thor='69 54 34 15 0 0 27 51 69 54 34 15 0 0 27 51',
    comp_oracle='153 137 108 68 21 27 79 137 149 133 103 63 18 24 83 141',
    comp_wolvar='75 49 23 5 0 0 29 60 71 45 19 1 0 0 34 65',
    comp_marionette='3 0 0 0 0 0 0 0 14 0 0 0 0 0 0 0')
def Pet(name,*a,**k):
    p=petkit.Pet(name,*a,**k);p.strict=1;L=LIFT.get(name)
    if L:
        L=[int(x)/1000 for x in L.split()];L.append(L[0]);was=p.clip
        def up(f):
            def g(t):d=dict(f(t));r=list(d.get('root',(0,0,0)));r+=[0]*(6-len(r));r[4]+=float(np.interp((t/(2*PI))%1,np.linspace(0,1,17),L));d['root']=tuple(r);return d
            return g
        p.clip=lambda n,secs,f,*r:was(n,secs,up(f) if n=='Run' else f,*r)
    return p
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
def mark(p):return len(p.groups),len(p.hard)
def grow(p,at,k,o,d=(0,0,0)):
    """all that's been made since `at` (a `mark`), `k` as large about `o`, then moved by `d`"""
    o,d=V(*o),V(*d);m=lambda x:(x-o)*k+o+d
    for g in p.groups[at[0]:]:
        for q in g['l']:
            for n in('c','a','b'):
                if n in q:q[n]=m(q[n])
            for n in('r','ra','rb','soft'):
                if n in q:q[n]=q[n]*k
    for h in p.hard[at[1]:]:
        z=V(-1,1,1) if h['part'][-1]=='R' else 1;h['v']=m(h['v']*z)*z
def ring(c,rx,rz,n=14,tilt=0.,y=0.):
    """points round an oval belt, tilted back by `tilt` degrees; closed"""
    t=np.radians(tilt);o=[]
    for i in range(n+1):a=i/n*2*PI;x,z=np.sin(a)*rx,np.cos(a)*rz;o.append((c[0]+x,c[1]+y+z*np.sin(t),c[2]+z*np.cos(t)))
    return o
def buckle(p,b,at,w,h,gold='gold',dark='belt',rot=(0,0,0),t=.018):
    x,y,z=at;p.plate(b,gold,[(-w,-h),(w,-h),(w,h),(-w,h)],at,rot,t);p.plate(b,dark,[(-w*.62,-h*.55),(w*.62,-h*.55),(w*.62,h*.55),(-w*.62,h*.55)],V(x,y,z)+eul(rot)@V(0,0,t*.35),rot,t);p.box(b,gold,V(x,y,z)+eul(rot)@V(w*.25,0,t*.95),(w*.35,h*.13,t*.2),rot)
def fleece(a='f6f5fa',b='a9a6c4',n=26):
    x,y=rgb(a),rgb(b);return lambda c:mix(x[None],y[None],clip(sm(.42,.72,fbm(c.P/c.S*n*V(1,.45,1),3))*.8+.5*sm(.1,-.8,c.N[:,1]),0,1))
def _brim(c):
    q=c.P;a=np.arctan2(q[:,0],q[:,2]);o=fleece('f2f1f8','c4c2d8')(c);low=sm(.15,-.75,c.N[:,1]);f=sm(.35,.8,np.sin(a*15+2*fbm(q*14)));return mix(o,rgb('8e8ab4')[None],clip(low*(.35+.6*f),0,1))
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
    f,b=V(*front),V(*back);c=(f+b)/2;rz=np.hypot(*(f-b)[1:])/2;ti=np.degrees(np.arctan2(f[1]-b[1],f[2]-b[2]));p.skin(.011,.8,'hat')
    for k,g in((-.5,1.),(.02,1.07),(.5,.92)):p.run('head','brim',ring((c[0],c[1]+h*k,c[2]-h*k*.3),rx*g,rz*g,12,ti),[.027]*13)
    p.ell('head','hat',c+V(0,h*.75,-.02),(rx*.92,h*.75,rz*.95),(-ti,0,0));p.run('head','hat',[c+V(0,h*.8,.0),V(*top),V(*tail[0])],[.1,.08,.058]);p.run('tip+','hat',tail,[.058,.04,.03][:len(tail)]);p.ell('tip1','trim',pom,(.062,.068,.06))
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
    p.cap('arm*','jacket',(.13,.55,-.01),(.215,.44,-.015),.054,.049);p.cap('fore*','jacket',(.215,.44,-.015),(.238,.4,-.005),.049,.047)
    p.skin(.0045,1.5,'hands');p.cap('fore*','trim',(.23,.415,-.01),(.24,.395,-.003),.053,.056);p.cap('fore*','glove',(.24,.388,0),(.262,.33,.01),.046,.043);hand(p,'hand*','skin',(.262,.338,.012),(.24,-.95,.16),(-.75,-.3,.5),.056,curl=.6,thumb=1,spread=1.2)
    p.skin(.006,1.1,'boots')
    p.cap('shin*','stock',(.12,.185,0),(.125,.14,0),.064,.066);p.cap('shin*','boot',(.13,.13,-.01),(.128,.04,-.02),.074,.056);p.cap('shin*','boot',(.13,.142,-.012),(.13,.132,-.012),.083,.08,flat=(0,1,0,.4));p.brick('shin*','boot',(.145,.036,.035),(.052,.03,.1),(0,12,0),.028);p.ell('shin*','boot',(.148,.06,.03),(.045,.04,.07),(14,12,0));p.ell('shin*','boot',(.163,.035,.13),(.048,.034,.05));p.brick('shin*','sole',(.145,.006,.035),(.06,.009,.118),(0,12,0),.008)
    M=mark(p);p.skin(.008,1.5,'head')
    p.ell('head','face',(0,.785,.035),(.098,.115,.112));p.ell('head','face',(0,.71,.055),(.082,.07,.085));p.ell('head','face',(.052,.722,.085),(.04,.036,.045),both=True);p.ell('head','face',(0,.675,.105),(.045,.03,.035));p.cap('neck','face',(0,.57,.0),(0,.68,.02),.06,.062)
    p.ell('head','face',(.045,.812,.118),(.036,.014,.03),(0,0,-6),both=True);p.cap('head','face',(0,.785,.135),(0,.748,.19),.018,.024);p.ell('head','face',(0,.746,.208),(.028,.025,.028));p.ell('head','face',(.022,.733,.175),(.017,.015,.02),both=True);p.ell('head','face',(0,.712,.135),(.045,.012,.025));p.ell('head','face',(0,.692,.133),(.034,.011,.022));p.ell('head','face',(.046,.783,.132),(.02,.016,.012),both=True)
    p.skin(.005,.4,'head')
    p.ell('head','ear',(.118,.75,.022),(.026,.05,.032),(0,20,-24),both=True);p.cap('head','ear',(.13,.77,.015),(.152,.828,.0),.022,.006,both=True);p.ell('head','inner',(.134,.75,.034),(.012,.03,.018),(0,30,-22),both=True,cut=True)
    p.skin(.005,.7,'head')
    for x,z,y in((.092,.1,.69),(.103,.075,.675),(.106,.05,.685)):p.run('head','hair',[(x-.006,.86,z-.02),(x+.004,.77,z),(x+.012,y,z+.012)],[.024,.026,.006],both=True)
    p.ell('head','hair',(.05,.838,.125),(.052,.016,.026),(0,20,-8),both=True)
    p.run('head','hair',[(0,.666,.142),(0,.625,.158),(.004,.55,.152)],[.026,.028,.006]);p.run('head','hair',[(.016,.664,.138),(.024,.618,.145),(.02,.575,.142)],[.016,.018,.005],both=True)
    grow(p,M,1.14,(0,.66,.03),(0,-.024,0));_cap(p,(0,.89,.15),(0,.762,-.135),.075,(0,.93,-.07),[(0,.925,-.175),(0,.865,-.25),(0,.73,-.262)],(0,.685,-.255),.132)
    p.lathe('chest','trim',[(.066,0),(.085,.018),(.07,.034),(.055,.03)],(0,.57,.0),(6,0,0),14,squash=(1,.95))
    p.lathe('hips','belt',[(.142,-.02),(.15,-.016),(.151,.016),(.143,.02)],(0,.338,.004),n=18,squash=(1,.83));p.lathe('hips','trim',[(.152,.012),(.166,-.034),(.15,-.04)],(0,.312,.002),n=18,squash=(1,.83));buckle(p,'hips',(0,.338,.128),.034,.022)
    b=hide('201814','44352c');p.coat('fatherwinter',face=flesh('eaa67c'),skin=flesh('e09c72'),ear=flesh('eeaa84'),inner='b8684e',hair=_locks('8fb2ea','4866b0','c4dcff'),jacket=silk('0c8a1c','044a0c','22b430',.7),pants=silk('0a8a1c','033f0a','30c034',.9),hat=silk('0a9a34','034a16','18cc50',.6),trim=fleece(),brim=_brim,stock=fleece('f0eef6'),glove=silk('b9b2be','6e6880','dcd8e2',.6),belt=hide('1c1614','3c302a'),boot=b,sole='14100e',gold=metal('d8b048','6a4a18'))
    F=visage((0,.775),.114)
    def over(c,o):
        u,v,m=F(c);o=mix(o,rgb('d87a5e')[None],(dab(u,v,.55,-.55,.35,.28,.8)*.45+dab(u,v,0,-.42,.3,.2,.8)*.5)*m)
        o=shadeby(o,clip(ln(u,v,[(.24,-.2),(.2,.12)],.09)*.5+ln(u,v,[(.33,-.5),(.52,-.66)],.04,.02)*.45+dab(u,v,.13,-.52,.09,.05)*.9+ln(u,v,[(.27,-.17),(.5,-.24),(.7,-.14)],.03)*.6,0,1)*m,.55)
        o=paint_eye(o,c,u,v,m,.46,0,.24,.15,'8a5222',shade='a05a40',r=.66,tilt=-.12);o=mix(o,rgb('b05a48')[None],dab(u,v,0,-.86,.32,.05,.6)*.6*m);o=shadeby(o,ln(u,v,[(0,-.77),(.3,-.745),(.42,-.7)],.03)*m,.8)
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
    p=Pet('comp_helperf',3200,res=120)
    p.bone('hips',(0,.33,0));p.bone('chest',(0,.4,0),'hips');p.bone('neck',(0,.61,.0),'chest');p.bone('head',(0,.655,.01),'neck');p.chain('tip',[(0,.96,-.19),(0,.88,-.25),(0,.74,-.25)],'head')
    p.bone('arm*',(.125,.565,-.01),'chest');p.bone('fore*',(.18,.45,-.01),'arm*');p.bone('hand*',(.22,.365,.01),'fore*');p.bone('leg*',(.075,.29,0),'hips');p.bone('shin*',(.095,.17,0),'leg*')
    p.skin(.01,1.2,'body')
    p.ell('hips','skin',(0,.31,-.01),(.115,.07,.098));p.cap('chest','skin',(0,.36,0),(0,.5,0),.088,.09,flat=(0,0,1,.8));p.ell('chest','skin',(0,.55,-.01),(.11,.05,.068));p.ell('chest','top',(.048,.505,.05),(.056,.055,.05),both=True);p.ell('chest','top',(0,.5,-.02),(.108,.062,.072));p.ell('chest','top',(0,.545,-.035),(.1,.05,.052));p.cap('neck','skin',(0,.57,-.01),(0,.66,.015),.046,.05)
    p.cap('leg*','skin',(.07,.29,-.005),(.092,.18,.01),.075,.055);p.cap('shin*','skin',(.092,.18,.01),(.1,.12,-.01),.054,.05)
    p.cap('arm*','skin',(.12,.575,-.01),(.152,.5,-.012),.042,.04)
    p.skin(.0045,1.5,'hands');p.cap('arm*','top',(.15,.51,-.012),(.18,.45,-.012),.045,.047);p.cap('fore*','top',(.18,.45,-.012),(.205,.395,-.002),.047,.056);p.cap('fore*','trim',(.205,.396,-.002),(.21,.384,.0),.061,.062,flat=(.3,-.9,0,.7));p.cap('fore*','glove',(.208,.39,0),(.226,.34,.01),.038,.034);hand(p,'hand*','skin',(.226,.345,.012),(.25,-.95,.16),(-.75,-.3,.5),.047,curl=.6,fat=.92,spread=1.2)
    p.skin(.006,1.1,'boots')
    p.cap('shin*','trim',(.1,.128,-.008),(.1,.108,-.008),.068,.074,flat=(0,1,0,.75));p.cap('shin*','boot',(.1,.095,-.015),(.1,.04,-.02),.056,.05);p.brick('shin*','boot',(.112,.034,.03),(.048,.028,.092),(0,8,0),.026);p.ell('shin*','boot',(.112,.055,.03),(.042,.036,.066),(14,8,0));p.ell('shin*','boot',(.122,.032,.11),(.044,.032,.05));p.brick('shin*','sole',(.112,.006,.03),(.054,.009,.11),(0,8,0),.008)
    M=mark(p);p.skin(.008,1.5,'head')
    p.ell('head','face',(0,.82,.03),(.106,.115,.112));p.ell('head','face',(0,.745,.062),(.082,.075,.075));p.ell('head','face',(.05,.757,.082),(.045,.04,.04),both=True);p.ell('head','face',(0,.695,.095),(.042,.03,.034));p.ell('head','face',(.04,.72,.075),(.045,.038,.045),both=True);p.cap('head','face',(0,.81,.128),(0,.765,.152),.0095,.012);p.ell('head','face',(0,.758,.157),(.0135,.0115,.012));p.ell('head','face',(0,.719,.133),(.026,.0075,.014));p.ell('head','face',(0,.707,.13),(.023,.0085,.014));p.ell('head','face',(.047,.8,.118),(.03,.022,.018),both=True)
    p.skin(.005,.4,'head');p.ell('head','ear',(.12,.762,.0),(.022,.05,.04),(0,30,-14),both=True);p.ell('head','ear',(.127,.79,-.012),(.02,.034,.032),(0,30,-14),both=True);p.ell('head','inner',(.137,.767,.012),(.01,.026,.018),(0,30,-14),both=True,cut=True)
    p.skin(.005,.4,'head')
    for x,z in((.1,.07),(.108,.045)):p.run('head','hair',[(x-.004,.86,z-.02),(x+.004,.8,z),(x+.004,.76,z+.004)],[.02,.016,.005],both=True)
    p.ell('head','hair',(0,.76,-.05),(.085,.06,.045))
    grow(p,M,1.13,(0,.67,.02),(0,-.026,0));_cap(p,(0,.915,.135),(0,.765,-.135),.082,(0,.965,-.07),[(0,.945,-.18),(0,.875,-.255),(0,.74,-.265)],(0,.69,-.258),.132)
    def hem(b,m,y0,y1,r0,r1,wav=.0,sq=.82,n=9):  # (a skirt or hem hung round)
        A=np.linspace(0,2*PI,17);f=lambda y,r,w:[((r+w*S(a*n))*S(a),y,(r+w*S(a*n))*K(a)*sq) for a in A];return [f(y0,r0,0),f((y0+y1)/2,(r0+r1)/2+.008,wav*.5),f(y1,r1,wav)]
    p.sheet('hips','skirt',hem('','',.385,.235,.106,.2,.006),thick=.012,step=(26,3));p.sheet('chest','trim',hem('','',.462,.432,.098,.108,.004),thick=.018,step=(26,2))
    p.lathe('hips','belt',[(.112,-.017),(.128,-.015),(.127,.015),(.108,.018)],(0,.352,0),n=18,squash=(1,.83));buckle(p,'hips',(0,.352,.11),.03,.02)
    p.tube('chest','trim',[(.105,.59,-.03),(.085,.57,.045),(.05,.535,.09),(.006,.478,.1)],[.011,.013,.015,.012],7,both=True);p.tube('chest','trim',[(.105,.59,-.03),(.06,.59,-.066),(0,.585,-.078)],[.011,.013,.013],6,both=True)
    p.tube('arm*','trim',ring((.142,.53,-.012),.043,.043,10,0),.0085,5,cap=False,smooth=1)
    for q in([(0,.478,.106),(.022,.492,.116),(.036,.478,.112),(.004,.474,.108)],[(0,.476,.108),(.014,.45,.115),(.02,.425,.112)]):p.tube('chest','cord',q,.0042,5,both=True)
    p.coat('winterslittle',face=flesh('f0be96','d09068',.35),skin=flesh('ecb88e','cc8c66',.4),ear=flesh('f4bc98','d08a6c'),inner='c07a60',hair=_locks('8a84a4','4c4868','c0bcd4'),top=silk('b4170e','68060a','dc4418',.8),skirt=_edge(silk('b0140c','62050a','d83014',.8),fleece(),.68,.02),hat=silk('c82406','6e0a04','e85a10',.7),trim=fleece(),brim=_brim,glove=silk('b9b2be','6e6880','dcd8e2',.6),belt=hide('1c1614','3c302a'),boot=hide('201814','44352c'),sole='14100e',gold=metal('d8b048','6a4a18'),cord='c8241a')
    F=visage((0,.787),.113)
    def over(c,o):
        u,v,m=F(c);o=mix(o,rgb('ec9a80')[None],dab(u,v,.6,-.5,.3,.25,.8)*.45*m);o=shadeby(o,clip(ln(u,v,[(.15,.1),(.1,-.3)],.06)*.35+dab(u,v,.075,-.47,.055,.035)*.8+dab(u,v,0,-.55,.12,.05)*.3+dab(u,v,0,-1.0,.16,.05)*.35,0,1)*m,.5)
        o=paint_eye(o,c,u,v,m,.43,0,.255,.16,'3f9a2c',lid='2c1a14',shade='8a5c4c',r=.68,tilt=.1,lash=.17,pupil=.42);o=mix(o,rgb('5a382c')[None],ln(u,v,[(.16,.31),(.36,.39),(.57,.42),(.75,.3)],.05,.02)*m*.95)
        lip=np.maximum(dab(u,v,.09,-.79,.16,.06,.25),dab(u,v,0,-.91,.2,.08,.25));o=mix(o,rgb('c4604a')[None],lip*m*.95);o=shadeby(o,ln(u,v,[(0,-.85),(.1,-.838),(.25,-.845)],.02,.012)*m,.75);o=mix(o,V(1,.85,.75)[None],dab(u,v,.06,-.905,.06,.02)*m*.5)
        q=c.P;k=c.m('top')*(c.N[:,2]>.1)*(q[:,1]>.44);o=mix(o,rgb('f08018')[None],k*dab(abs(q[:,0]),q[:,1],.055,.485,.04,.03,.9)*.5)
        s=c.m('skin');o=shadeby(o,(ln(abs(q[:,0]),q[:,1],[(0,.56),(.0,.5)],.007)*(q[:,2]>.05)+dab(q[:,0],q[:,1],0,.405,.008,.011)*(q[:,2]>.04))*s,.5);g=c.m('boot');o=mix(o,rgb('8f8448')[None],ln(q[:,2]+.02,q[:,1],[(-.05,.068),(.05,.08)],.007)*g*.85);return o
    p.over(over);_gnome_common(p);return p
def _edge(a,b,at,j=.03):
    """a hem of `b` along a sheet's rim, raggedly joined"""
    return lambda c:mix(a(c),b(c),sm(at-.02,at+.03,c.uv[:,1]+j*np.sin(c.uv[:,0]*150)+j*(fbm(c.P*50)-.5)))
# ---- the murlocs
def _murhead(p,at=(0,.655,.2),k=1.,fins=True):
    """a murloc's egg of a head: goggling at both sides, a sour wide mouth with one tooth"""
    M=mark(p);p.skin(.01,1.1,'head')
    p.ell('head','brow',(0,.7,.2),(.125,.125,.165),(12,0,0));p.ell('head','brow',(0,.645,.255),(.108,.115,.115));p.ell('head','brow',(0,.655,.1),(.12,.12,.13))
    p.ell('head','chin',(0,.555,.235),(.098,.05,.125),(8,0,0));p.ell('head','chin',(0,.515,.19),(.07,.05,.11));p.ell('head','lip',(0,.6,.325),(.075,.018,.045),(14,0,0));p.ell('head','lip',(.06,.592,.29),(.04,.016,.05),(10,30,-12),both=True)
    p.ell('head','lip',(0,.556,.32),(.07,.016,.042));p.ell('head','lip',(.056,.558,.288),(.036,.016,.05),(0,30,10),both=True)
    p.ell('head','mouth',(0,.579,.345),(.074,.012,.05),cut=True);p.ell('head','mouth',(.06,.576,.305),(.045,.009,.05),(0,35,-6),both=True,cut=True)
    p.ell('head','patch',(.092,.69,.24),(.045,.075,.08),(0,-20,0),both=True)
    p.ball('head','eye',(.05,.69,.262),(.068,.07,.05),look=(.86,.06,.5),both=True,sit=.66,n=14);p.ball('head','tooth',(0,.572,.352),(.024,.02,.013),n=10);p.ball('head','tooth',(.042,.57,.338),(.009,.014,.008),both=True,n=6)
    if fins:p.sheet('head','ear',[[(.105,.765,.1),(.115,.7,.085),(.105,.62,.09)],[(.2,.785,.045),(.205,.69,.03),(.17,.59,.05)],[(.32,.79,-.03),(.275,.665,-.02),(.195,.53,.01)]],both=True,thick=.022,step=(9,4),rim=lambda u:1-.2*abs(np.sin(u*3*PI))**.7*(1),bulge=-.01)
    grow(p,M,k,(0,.655,.2),V(*at)-V(0,.655,.2))
def _murbody(p,back=((.8,.13,.0,.84,.175,.015),),arms=True):
    p.bone('hips',(0,.52,-.16));p.bone('chest',(0,.58,0),'hips');p.bone('head',(0,.62,.1),'chest');p.bone('arm*',(.14,.62,.07),'chest');p.bone('fore*',(.275,.36,.1),'arm*');p.bone('hand*',(.27,.2,.2),'fore*')
    p.bone('leg*',(.1,.46,-.14),'hips');p.bone('shin*',(.2,.34,.0),'leg*');p.bone('foot*',(.275,.1,-.13),'shin*');p.chain('fin',[(0,.45,-.32),(0,.44,-.42),(0,.43,-.52)],'hips')
    p.skin(.018,1.25,'body')
    p.ell('chest','body',(0,.61,.0),(.14,.15,.16),(18,0,0));p.ell('chest','belly',(0,.52,.07),(.1,.1,.09));p.cap('hips','body',(0,.6,-.05),(0,.5,-.3),.125,.05);p.ell('hips','body',(0,.52,-.16),(.12,.1,.16),(28,0,0));p.ell('chest','belly',(0,.47,-.02),(.06,.08,.11));p.cap('chest','belly',(0,.6,.06),(0,.6,.16),.1,.09)
    p.ell('arm*','body',(.135,.62,.065),(.06,.07,.065));p.cap('arm*','limb',(.145,.62,.07),(.275,.36,.09),.047,.037);p.cap('fore*','limb',(.275,.36,.09),(.262,.22,.19),.038,.037)
    p.cap('leg*','thigh',(.09,.47,-.15),(.205,.345,.0),.085,.062);p.cap('shin*','limb',(.205,.345,.0),(.265,.13,-.12),.057,.054)
    p.skin(.007,1.1,'feet');p.cap('shin*','limb',(.25,.18,-.09),(.275,.09,-.13),.058,.066);p.ell('foot*','foot',(.285,.055,-.1),(.082,.05,.1))
    for x,z,l in((.215,.065,.03),(.325,.08,.032),(.425,-.0,.03)):p.cap('foot*','foot',(.285,.045,-.1),(x,.018,z),.05,.018,flat=(0,1,0,.75))
    p.ell('foot*','foot',(.3,.018,-.04),(.1,.013,.085),(0,24,0));p.ell('foot*','foot',(.28,.02,-.2),(.055,.02,.05))
    if arms:
        p.skin(.004,.9,'hands');p.cap('fore*','limb',(.268,.27,.155),(.262,.215,.195),.04,.036);hand(p,'hand*','paw',(.262,.225,.19),(-.22,-.9,.25),(-.75,-.1,-.1),.06,curl=.75,n=3,spread=1.4,thumb=1)
    for a in back:
        x=0;(y0,z0,y1,z1,r)=a;q=V(0,y0,z0);e=V(0,y1,z1);d=e-q;side=V(0,-d[2],d[1])*.1;p.tube('chest' if z0>-.12 else 'hips','spine',[q-d*.12,q+d*.3+side*.3,q+d*.52+side*.55,q+d*.68+side*.4,e],[r*.55,r*.52,r*1.05,r*.95,.001],6,flat=.5,up=(1,0,0),smooth=2,cap=False)
    p.sheet('fin+','tailfin',[[(0,.6,-.3),(0,.52,-.35),(0,.45,-.35),(0,.38,-.26)],[(0,.61,-.4),(0,.52,-.45),(0,.42,-.42),(0,.33,-.3)],[(0,.6,-.5),(0,.49,-.55),(0,.36,-.49),(0,.27,-.33)]],thick=.02,step=(15,3),rim=lambda u:1-.27*abs(np.sin(u*5*PI))**.7)
SPINES=((.79,.27,.93,.285,.024),(.8,.16,.99,.12,.027),(.755,.06,1.08,-.12,.037),(.7,-.1,.88,-.5,.04),(.6,-.27,.53,-.51,.032))
def _murclips(p,run=None,idle=None):
    def f(t):
        o=both(dict(hips=(0,0,0,0,.008*S(t),0),chest=(2*S(t),0,1.5*S(t)),head=(-3*S(t)+5*max(0,S(3*t))*(S(t)>0),14*S(t),8*S(t+1)),**{'arm*':lambda s:(5*S(t+s),0,s*(4+4*S(t))),'fore*':lambda s:(-6+6*S(t+1+s),0,0),'hand*':(8*S(2*t),0,0)}),wave(t,'fin',2,9,.9));return both(o,idle(t)) if idle else o
    p.clip('Idle',2.6,f)
    def g(t):
        o=both(walk2(t,'leg*','arm*',30,26,'shin*',34),dict(root=(6,0,5*S(t),0,.035*abs(S(t+.5)),0),chest=(0,9*S(t),0),head=(-6+3*S(2*t),-8*S(t),0),**{'foot*':lambda s:(-14*S(t+(0 if s>0 else PI)),0,0),'arm*':lambda s:(0,0,s*(14+5*S(2*t)))}),wave(t,'fin',2,16,.9));return both(o,run(t)) if run else o
    p.clip('Run',.52,g)
def _murover(patch,stripe,spots,edge=None):
    def f(c,o):
        q=c.P;x=abs(q[:,0]);b=c.m('body');l=clip((-q[:,2]+.1)/.4,0,1);yy=.745-.24*l**1.7;k=b*sm(.03,.018,abs(q[:,1]-yy))*(q[:,2]<.12)*sm(-.42,-.3,q[:,2])*(x>.02)
        o=mix(o,mix(rgb(patch)[None],rgb(stripe)[None],sm(-.05,-.13,q[:,2])),k*.95)
        L=c.m('thigh','limb')*sm(-.1,.2,c.N[:,0]*np.sign(q[:,0]))
        for (a,y,z,r) in((.13,.47,-.1,(.1,.045,.07)),(.2,.375,-.02,(.07,.028,.07)),(.24,.3,-.05,(.06,.022,.06))):o=mix(o,rgb(spots)[None],spot(c,(a,y,z),r,soft=.25)*c.m('thigh','limb','body')*(q[:,1]<.53))
        o=mix(o,rgb(patch)[None],c.m('patch')*.0);d=np.linalg.norm((np.stack([x,q[:,1],q[:,2]],-1)-V(.1,.69,.275))/V(1,1,1.0),axis=1);h=c.m('brow','patch','chin');z=q[:,2]-.27;y=q[:,1]-.69
        sq=np.maximum(abs(y*.9+z*.15)/.076,abs(z+.018-y*.15)/.1);o=mix(o,rgb(patch)[None],sm(1.04,.94,sq)*h*(x>.07)*sm(.17,.12,d));o=shadeby(o,sm(.0,.02,sq-1)*sm(.12,.03,sq-1)*h*(x>.08)*.6,.4)
        return o
    return f
def _webbed(a,rib,tip,n):
    a,r,t=rgb(a),rgb(rib),rgb(tip)
    def f(c):
        u,v=c.uv.T;g=abs(u*n-np.round(u*n));o=mix(a[None]*(.72+.4*fbm(np.stack([u*20,v*5,u*0],-1),2))[:,None],a[None]*.62,sm(.4,.0,v)*.6);k=mix(r[None],t[None],sm(.5,1,v));return mix(o,k,np.maximum(sm(.19,.08,g*(1+.5*v)),sm(.9,1,v)*.8))
    return f
def _fade(a,b,axis,lo,hi):
    x,y=(q if callable(q) else flat(q) for q in(a,b));return lambda c:mix(x(c),y(c),sm(lo,hi,c.P[:,axis]))
def _spine(a,b):
    a,b=rgb(a),rgb(b);return lambda c:mix(a[None],b[None],sm(.3,.85,c.uv[:,1]))*(.78+.3*abs(c.N[:,0])+.1*(fbm(c.P*V(40,40,40))-.5))[:,None]
@pet
def comp_murloc():
    p=Pet('comp_murloc',3300,res=120);_murbody(p,SPINES);_murhead(p);p.fine(head=1.5);_murclips(p)
    def one(skin,dark,low,head,belly,patch,iris,core,sp,ear,rib,tip,lip,foot):
        k=_fade(skinned(low,low and None,k=.35),skinned(skin,dark,k=.45),1,.18,.42);return dict(body=skinned(skin,dark,k=.5,under=belly,at=-.55),belly=skinned(belly,skin,k=.3),limb=k,thigh=skinned(skin,dark,k=.45),foot=skinned(foot,low,k=.5),paw=skinned(foot,low,k=.4),brow=skinned(head,skin,k=.28),chin=skinned(belly,skin,k=.3),lip=skinned(lip,dark,k=.4),patch=skinned(head,skin,k=.28),mouth='5a1c1c',tooth=flat('f0dca8','c8a060',.3),eye=eye(iris,pupil='2a100c',slit=.55,size=.42,iris_at=.86,rim='3a0c0c',core=core),spine=_spine(*sp),ear=_webbed(ear,rib,tip,3),tailfin=_webbed(ear,rib,tip,5))
    w=one('cdc2a4','8e8a68','7c8068','ece8dc','dcd0b8','a00c24','e8441a','ffd890',('e8780c','b01440'),'e4dcc0','e87a10','f0a020','b4a488','8f9478')
    p.coat('terky',**w);p.coat('lurky',**w);g=one('d08478','9c4a44','94524a','ecc0b8','e8a89c','5e0c10','18c4b4','a0fff0',('2430c0','0c5a9c'),'dca088','3438c8','5a50d8','6e8cb4','b89884');p.coat('gurky',**g)
    p.over(_murover('a00c20','e0b010','c4101c'),['terky','lurky']);p.over(_murover('5e0c10','6a1c18','7c1614'),['gurky']);return p
def _lined(a,b,edge,rim='f0d890',w=.1):
    """a painted leather or enamel board with a gilt rim, by its own u and v"""
    g=metal(edge,k=.5)
    def f(c):
        o=skinned(a,b,k=.6)(c);q=c.P*30;o=o*(.8+.4*sm(.3,.7,fbm(np.stack([q[:,0]*.4,q[:,1]*.2,q[:,2]],-1))))[:,None];e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(c.uv[:,1],1-c.uv[:,1]));o=mix(o,g(c),sm(w+.015,w-.015,e));o=shadeby(o,sm(w+.05,w+.01,e)*sm(w-.02,w,e),.7);return mix(o,rgb(rim)[None],sm(.025,.01,abs(e-w*.45))*.45)
    return f
@pet
def comp_murkimus():
    p=Pet('comp_murkimus',2300,res=120);_murbody(p,((.72,-.03,.93,-.45,.042),(.6,-.22,.56,-.46,.032)));_murhead(p,k=1.);p.fine(head=1.5)
    # (the helm: a ridged dome, its brow band, nose guard and cheek plates)
    p.sheet('head','helm',[[(-.0,.86,.02),(0,.93,.12),(0,.99,.26),(0,.955,.4),(0,.8,.505)],[(.075,.83,.03),(.09,.9,.13),(.095,.925,.25),(.08,.88,.39),(.05,.785,.47)],[(.142,.765,.05),(.156,.79,.14),(.158,.785,.24),(.128,.775,.38),(.065,.765,.46)]],both=True,thick=.03,step=(6,5),along='u')
    p.tube('head','gold',[(0,.86,.015),(0,.94,.12),(0,1.0,.26),(0,.966,.41),(0,.8,.515)],[.01,.012,.013,.013,.01],5,smooth=2)
    p.tube('head','gold',[(.146,.755,.045),(.156,.78,.14),(.163,.775,.25),(.134,.765,.39),(.0,.75,.515)],[.024,.027,.03,.03,.03],5,both=True,flat=.55,up=(0,1,0),smooth=2)
    for a in((.172,.782,.13),(.172,.777,.25),(.13,.768,.415)):p.ball('head','ruby',a,(.014,.014,.014),both=True,n=5)
    p.plate('head','gold',[(-.022,.1),(.022,.1),(.026,.03),(.0,-.02),(-.026,.03)],(0,.68,.392),(-14,0,0),.022)
    p.sheet('head','cheek',[[(.15,.735,.24),(.153,.735,.17),(.15,.735,.1)],[(.142,.63,.27),(.15,.62,.19),(.15,.64,.11)],[(.1,.51,.3),(.115,.5,.22),(.125,.55,.13)]],both=True,thick=.022,step=(5,5));p.tube('head','gold',[(.152,.735,.255),(.146,.63,.283),(.104,.51,.312)],[.013,.013,.011],5,both=True,smooth=2)
    # (plates down his back)
    for i,(y,z,w,l,r) in enumerate(((.775,.0,.15,.17,8),(.715,-.15,.135,.17,24))):
        c=V(0,y,z);R=eul((r,0,0));row=lambda s,k:[c+R@V(u*w*k,-.10*abs(u)**1.8*1.15+(.012 if abs(u)<.01 else 0),s) for u in(-1.05,-.6,0,.6,1.05)]
        p.sheet('chest' if not i else 'hips','helm',[row(l*.5,.85),row(0,1),row(-l*.62,.82)],thick=.03,step=(8,3))
        for s in(1,-1):p.ball('chest' if not i else 'hips','ruby',c+R@V(s*w*.93,-.09,0),(.015,.015,.012),n=5)
    p.sheet('chest','gold',[[(-.09,.79,.1),(0,.82,.1),(.09,.79,.1)],[(-.07,.86,.02),(0,.89,.02),(.07,.86,.02)]],thick=.02,step=(6,3))
    # (shield on his left arm, spear in his right hand)
    s=(4,44,-14);p.plate('foreL','board',[(-.17,.25),(.15,.21),(.19,.02),(.2,-.16),(.12,-.13),(.1,-.27),(-.0,-.2),(-.1,-.25),(-.17,-.13),(-.2,.0)],(.37,.335,.27),s,.035,bow=.03);grow(p,(len(p.groups),len(p.hard)-1),1.15,(.37,.335,.27))
    p.bones.append(('spear',V(-.25,.17,.24),p.b('handR')));d=nrm(V(.3,1.35,1));o=V(-.235,.165,.26)+d*.3;p.tube('spear','shaft',[o-d*.41,o,o+d*.5],[.017,.017,.017],7,smooth=1);p.tube('spear','iron',[o+d*.47,o+d*.55,o+d*.56,o+d*.8],[.03,.036,.062,.001],4,flat=.75,up=(0,1,0),smooth=1);p.tube('spear','gold',[o+d*.44,o+d*.48],[.024,.026],7,smooth=1)
    k=skinned('1a6684','0c4058',k=.6,under='4c9ca4',at=-.5);lm=_fade(skinned('0c3a50','062434'),skinned('1a6480','0c4058'),1,.1,.4)
    p.coat('murkimus',body=k,belly=skinned('6cc0c4','2f8aa0',k=.35),limb=lm,thigh=skinned('1a6684','0c4058',k=.6),foot=skinned('0c3a50','062434'),paw=skinned('145068','0a3244'),brow=skinned('2a7c98','124c68',k=.4),chin=skinned('58b0bc','2a7c94',k=.3),lip=skinned('2a7088','154458'),patch=skinned('2c84a2','175a74'),mouth='301818',tooth='f0e6c0',eye=eye('e8d018',pupil='4a140c',slit=.6,size=.42,iris_at=.86,rim='1c2410',core='fff890'),spine=_spine('141f0c','081006'),ear=_webbed('3aa0a4','1c6c84','2a8698',3),tailfin=_webbed('3a989c','1c6c84','2a8698',5),
        helm=_lined('62200e','300a06','96763a',w=.13),gold=metal('94733c','3e2a12',k=.6),ruby=flat('8c1420','e04048',.3),cheek=metal('26282c','0e0e10',k=.6),board=_board,shaft=wood('4a3a26','2a2014',way=2),iron=metal('9a9a98','4c4844',k=.7))
    p.over(_murover('145672','1c6484','145068'));_murclips(p,run=lambda t:dict(armL=(12,0,8),armR=(0,0,0)),idle=lambda t:dict(armR=(4*S(t),0,0)));return p
def _board(c):
    u,v=c.uv.T;x,y=u-.5,v-.5;o=silk('6a2410','300a06','94401a',.8)(c);o=o*(.75+.4*sm(.35,.65,fbm(np.stack([x*9+y*5,y*2-x*1.5,x*0],-1),2)))[:,None];e=np.minimum(np.minimum(u-.09,.93-u),np.minimum(v-.16,.94-v));g=metal('a08048','4c3216',k=.6)(c);o=mix(o,g,sm(.085,.065,e));o=shadeby(o,sm(.11,.085,e)*sm(.06,.075,e),.8);b=(e<.07)*1.
    for a,h in((.14,.3),(.86,.36),(.5,.16),(.88,.72)):d=np.hypot(u-a,(v-h)*1.15);o=mix(o,rgb('4a2c14')[None],sm(.058,.048,d)*b);o=mix(o,rgb('a01c24')[None],sm(.043,.033,d)*b)
    return np.where((c.N@V(.75,.05,.55)<-.3)[:,None],wood('5c4a34','35281a')(c),o)
@pet
def comp_grunty():
    p=Pet('comp_grunty',2000,res=120)
    p.bone('hips',(0,.4,-.08));p.bone('chest',(0,.48,-.03),'hips');p.bone('head',(0,.6,.08),'chest');p.bone('gun',(0,.44,.3),'chest');p.bone('leg*',(.13,.36,-.08),'hips');p.bone('shin*',(.23,.26,-.03),'leg*');p.bone('foot*',(.3,.12,-.05),'shin*');p.chain('fin',[(0,.44,-.22),(0,.42,-.33),(0,.4,-.45)],'hips')
    _murhead(p,(0,.665,.215),1.0,False)
    p.skin(.012,1.2,'suit')
    p.ell('chest','suit',(0,.62,-.04),(.19,.2,.2),(20,0,0));p.ell('chest','hood',(0,.74,.09),(.165,.2,.15),(-14,0,0));p.ell('chest','under',(0,.5,.05),(.14,.12,.13));p.ell('hips','suit',(0,.42,-.1),(.14,.1,.14));p.ell('head','hood',(0,.66,.31),(.137,.17,.2),(-10,0,0),cut=True)
    p.ell('chest','plate',(.32,.64,.11),(.14,.15,.155),(0,0,-8),both=True)
    p.cap('leg*','under',(.11,.38,-.08),(.24,.27,-.03),.085,.075);p.ell('shin*','plate',(.245,.265,.01),(.085,.09,.085));p.cap('shin*','plate',(.245,.25,-.03),(.29,.13,-.06),.07,.085);p.ell('leg*','plate',(.17,.36,-.02),(.07,.06,.09),(0,0,-30))
    p.skin(.01,.8,'suit');p.ell('foot*','boot',(.33,.05,-.02),(.18,.13,.2),(0,20,0));p.ell('foot*','boot',(.345,.03,.08),(.13,.075,.12),(0,20,0));p.brick('foot*','boot',(.32,-.09,-.02),(.3,.09,.3),cut=True)
    p.cap('gun','plate',(-.33,.55,.14),(-.31,.41,.24),.065,.055);p.cap('gun','under',(-.31,.4,.25),(-.24,.36,.33),.058,.05);p.cap('gun','plate',(.33,.55,.14),(.28,.43,.24),.065,.05);p.cap('gun','under',(.28,.42,.25),(.21,.38,.31),.05,.045)
    p.skin(.005,.8,'hands')
    for x,y,z in((-.2,.35,.37),(.17,.355,.365)):
        x*=1.0;z+=.02;p.ell('gun','glove',(x,y,z-.01),(.055,.055,.05))
        for i in(-1,0,1):p.run('gun','glove',[(x+i*.04,y-.005,z+.02),(x+i*.045,y+.02,z+.09),(x+i*.04,y+.09,z+.1)],[.024,.023,.018])
        p.run('gun','glove',[(x+.04,y-.02,z),(x+.07,y-.06,z+.03),(x+.05,y-.09,z+.05)],[.02,.018,.014])
    p.ball('head','visor',(0,.675,.215),(.163,.18,.2),(-10,0,0),n=14)
    # (the hood's crest and collar)
    for a,m,w in((-.0,'blue',.03),(.055,'gold',.018),(-.055,'gold',.018),(.105,'blue',.02),(-.105,'blue',.02)):p.tube('chest',m,[(a*1.0,.945-abs(a)*.3,.2),(a*1.0,.965-abs(a)*.35,.1),(a*.9,.905-abs(a)*.3,-.04)],[w*.7,w,w*.8],6,flat=.6,up=(0,1,0),smooth=2)
    p.tube('head','grey',[(-.15,.55,.22),(-.165,.68,.22),(-.13,.81,.2),(0,.875,.215),(.13,.81,.2),(.165,.68,.22),(.15,.55,.22)],[.02,.024,.026,.03,.026,.024,.02],7,smooth=3)
    p.tube('head','grey',[(-.15,.55,.22),(-.09,.49,.3),(0,.475,.335),(.09,.49,.3),(.15,.55,.22)],[.02,.022,.024,.022,.02],6,smooth=2)
    # (jets, the pack and the pods at his hips)
    p.lathe('chest','jet',[(.0,0),(.07,0),(.062,.05),(.085,.17),(.09,.185),(.074,.19),(.055,.13),(.0,.12)],(.19,.78,-.12),(-8,0,-12),9,both=True,crease=25);p.box('chest','blue',(.17,.74,-.13),(.075,.06,.09),(-10,0,-14),(.85,.85),both=True)
    p.plate('chest','grey',[(-.13,-.14),(0,-.2),(.13,-.14),(.12,.08),(0,.2),(-.12,.08)],(0,.66,-.245),(-22,180,0),.06);p.plate('chest','dark',[(-.075,-.07),(0,-.1),(.075,-.07),(.065,.05),(0,.12),(-.065,.05)],(0,.665,-.285),(-22,180,0),.03);p.box('chest','grey',(.15,.6,-.2),(.04,.1,.05),(-20,25,0),(.8,.8),both=True)
    p.plate('hips','pod',[(-.05,-.1),(.05,-.1),(.085,-.0),(.05,.11),(-.05,.11),(-.085,0)],(.17,.5,-.27),(0,62,-14),.07,both=True);p.tube('hips','blue',[(.13,.42,-.12),(.16,.48,-.25)],[.05,.045],7,both=True,smooth=1)
    p.sheet('fin+','tail',[[(0,.5,-.2),(0,.43,-.23),(0,.37,-.2)],[(0,.5,-.37),(0,.41,-.37),(0,.31,-.33)],[(0,.43,-.52),(0,.38,-.53),(0,.31,-.47)]],thick=.05,bulge=.0,step=(8,5))
    for x in(.0,):p.box('hips','dark',(0,.4,.07),(.06,.05,.04));p.box('leg*','grey',(.2,.31,-.12),(.04,.05,.03),(20,0,-25))
    p.ball('shin*','stud',(.3,.265,.05),(.03,.03,.02),look=(.8,0,.6),n=7);p.ball('gun','stud',(-.375,.47,.19),(.035,.035,.02),look=(-1,.1,.3),n=7);p.ball('gun','stud',(.365,.5,.2),(.035,.035,.02),look=(1,.1,.3),n=7)
    # (the gauss rifle, across him)
    G=(0,-10,1.5)
    def g(b,m,x,y,z,sx,sy,sz,**k):R=eul(G);p.box(b,m,V(.03,.41,.42)+R@V(x,y,z),(sx,sy,sz),G,**k)
    g('gun','gun',-.05,0,0,.42,.07,.055);g('gun','gun',.44,.0,0,.12,.088,.068);g('gun','grey',-.38,-.01,0,.1,.085,.06);g('gun','dark',.05,.068,0,.3,.022,.035);g('gun','grey',-.02,-.09,0,.1,.05,.04,taper=(1.3,1));g('gun','dark',-.02,-.14,0,.055,.03,.03);g('gun','dark',.562,0,0,.008,.05,.035)
    for i in range(5):g('gun','grey',.22+i*.055,.055,.05,.012,.03,.012);
    for i in range(3):g('gun','dark',-.2+i*.1,.0,.052,.035,.025,.01)
    g('gun','grey',.4,-.0,.062,.13,.02,.012);g('gun','grey',-.05,-.045,.05,.25,.012,.012)
    B=_plated('101f6a','060a30','2a54b4');D=metal('2e3036','101014',k=.6)
    p.coat('grunty',body='caa080',brow=skinned('dcae80','a8764c',k=.3),chin=skinned('d8aa84','a0705a',k=.3),lip=skinned('b88468','7c4c3c',k=.4),patch=skinned('dcae80','a8764c',k=.3),mouth='4a1c1c',tooth='f4ecd8',eye=eye('e8c020',pupil='5a200c',slit=.6,size=.42,iris_at=.86,rim='3a200c',core='fff6b0'),
        suit=silk('0c1442','040620','162678',.7),hood=_plated('0f1c60','05082a','2444a0',5),under=silk('171c3a','090a18','2a3468',.6),plate=B,blue=metal('12246c','060c30'),boot=_boots,glove=hide('8a4c0c','c07c20'),visor=lambda c:V(.75,.85,1)[None]*(.05+.8*dab(c.P[:,0],c.P[:,1],-.08,.775,.018,.04,.8)*(c.N[:,2]>0)+.3*dab(c.P[:,0],c.P[:,1],.1,.57,.012,.03,.9)*(c.N[:,2]>0))[:,None],gold=metal('b89838','4c3a14'),grey=metal('3a3c40','141518',k=.6),dark=metal('1c1e22','08080a',k=.5),jet=_jet,pod=_lined('122a80','080f38','1c389a',rim='88b0ff',w=.16),tail=_leaf,stud=metal('8c7c4c','3c3420'),gun=metal('1e2023','08080a',k=.7))
    p.kind(visor='light')
    p.clip('Idle',2.8,lambda t:both(dict(hips=(0,0,0,0,.008*S(t),0),chest=(1.5*S(t),7*S(t),1.2*S(t)),head=(-2*S(t),9*S(t+.6),4*S(t)),gun=(2*S(t+.6),0,1.5*S(t+1))),wave(t,'fin',2,8,.9)))
    p.clip('Run',.56,lambda t:both(walk2(t,'leg*',None,24,0,'shin*',26),dict(root=(5,0,5*S(t),0,.03*abs(S(t+.5)),0),chest=(2,6*S(t),0),head=(-4+3*S(2*t),-5*S(t),0),gun=(3*S(2*t),0,2*S(t)),**{'foot*':lambda s:(-10*S(t+(0 if s>0 else PI)),0,0)}),wave(t,'fin',2,14,.9)));return p
def _plated(a,b,l,n=6.5):
    """enamel plates over a suit: seams between, a light along each edge"""
    a,b,l=rgb(a),rgb(b),rgb(l)
    def f(c):d=cells(c.P*n+.37);o=mix(b[None],a[None],sm(.0,.05,d));o=mix(o,l[None],sm(.12,.06,d)*sm(.04,.06,d)*.8);return mix(o,l[None],sm(.5,1,c.N[:,1])*.28+.25*sm(.55,.75,fbm(c.P*14)))*(.85+.3*fbm(c.P*20))[:,None]
    return f
def _boots(c):
    o=hide('1c1a24','3c3a4c',10)(c);q=c.P;e=abs(((q[:,1]*14+abs(q[:,0])*3+fbm(q*9)*.5)%1)-.5);return shadeby(mix(o,rgb('50506a')[None],sm(.12,.05,e)*.35),sm(.05,.02,e),.6)
def _jet(c):v=c.uv[:,1];o=metal('101f64','050924')(c);return mix(mix(o,rgb('3a62d0')[None],sm(.62,.6,v)*sm(.5,.56,v)*.6),rgb('0a0a0c')[None],sm(.66,.7,v))
def _leaf(c):
    u,v=c.uv.T;o=mix(rgb('a4603a')[None],rgb('5c2c16')[None],sm(.3,.75,fbm(np.stack([u*9,v*3,u*0],-1)))*.8);e=abs((u*3+v*.4)%1-.5);return shadeby(mix(o,rgb('c88a5c')[None],sm(.1,.2,e)*sm(.3,.2,e)*.5),sm(.08,.03,e),.75)
# ---- the Argent Tournament's squires: a Human boy and an Orc boy, each under the same great basket
def hem(y0,y1,r0,r1,wav=0.,sq=.82,n=9,k=17,cz=0.,mid=.006):
    A=np.linspace(0,2*PI,k);f=lambda y,r,w:[((r+w*S(a*n))*S(a),y,cz+(r+w*S(a*n))*K(a)*sq) for a in A];return [f(y0,r0,0),f((y0+y1)/2,(r0+r1)/2+mid,wav*.5),f(y1,r1,wav)]
def _squire(name,orc):
    p=Pet(name,3100,res=130);g=orc
    p.bone('hips',(0,.5,-.01));p.bone('chest',(0,.57,-.01),'hips');p.bone('neck',(0,.8,-.02),'chest');p.bone('head',(0,.845,-.01),'neck');p.bone('arm*',(.095,.765,-.02),'chest');p.bone('fore*',(.14,.64,-.025),'arm*');p.bone('hand*',(.165,.53,-.005),'fore*')
    p.bone('leg*',(.055,.47,-.01),'hips');p.bone('shin*',(.075,.28,.005),'leg*');p.bone('foot*',(.085,.08,-.025),'shin*');p.bone('pack',(0,.75,-.07),'chest');p.bone('lamp',(-.17,.87,-.13),'pack');p.bone('pan',(.14,.82,-.13),'pack');p.fine(head=3.2)
    p.skin(.009,1.2,'body')
    p.cap('chest','tabard',(0,.6,.0),(0,.72,-.005),.092,.092,flat=(0,0,1,.72));p.ell('chest','tabard',(0,.755,-.012),(.1,.045,.06));p.ell('hips','tabard',(0,.53,.0),(.1,.06,.073))
    p.cap('leg*','legs',(.052,.49,-.01),(.075,.28,.008),.056,.041);p.cap('shin*','legs',(.075,.28,.006),(.082,.2,-.012),.041,.044);p.cap('shin*','legs',(.082,.2,-.012),(.085,.1,-.022),.044,.031);p.cap('shin*','cuff',(.085,.108,-.022),(.085,.096,-.022),.034,.036)
    p.cap('arm*','shirt',(.09,.765,-.018),(.14,.645,-.027),.045,.041);p.cap('fore*','shirt',(.14,.645,-.027),(.155,.575,-.018),.041,.039);p.cap('fore*','shirt',(.155,.575,-.018),(.16,.548,-.013),.039,.03)
    p.skin(.0035,1.,'hands');p.cap('fore*','skin',(.158,.56,-.014),(.165,.525,-.006),.021,.022);hand(p,'hand*','skin',(.165,.53,-.006),(.08,-.98,.16),(-.8,-.1,-.05),.04 if not g else .042,curl=.5,spread=1.1)
    p.skin(.006,.9,'feet')
    if g:
        p.ell('foot*','skin',(.088,.055,-.025),(.038,.05,.045));p.ell('foot*','skin',(.095,.035,.05),(.042,.034,.075),(12,8,0))
        for i,x in enumerate((-.03,-.01,.009,.026,.04)):p.ell('foot*','skin',(.103+x,.017,.128-.012*i),(.0125 if i else .017,.016,.024))
    else:p.ell('foot*','boot',(.088,.055,-.025),(.05,.05,.055));p.ell('foot*','boot',(.105,.03,.05),(.062,.05,.115),(12,8,0));p.ell('foot*','boot',(.112,.02,.12),(.06,.034,.06));p.brick('foot*','sole',(.105,.006,.045),(.062,.008,.125),(0,8,0),.007)
    p.brick('foot*','skin' if g else 'sole',(.1,-.04,.03),(.12,.04,.2),cut=True)
    # the head, sculpted at the origin of its eyes' level then set
    E=.92;M=mark(p);p.skin(.0045,1.6,'head')
    p.ell('head','face',(0,E+.026,.0),(.058,.056 if not g else .06,.072));p.ell('head','face',(0,E-.018,.022),(.055,.045,.052));p.ell('head','face',(.03,E-.03,.04),(.025,.022,.026),both=True);p.cap('neck','face',(0,.79,-.028),(0,.875,-.014),.034,.031)
    if g:p.ell('head','face',(0,E-.058,.042),(.036,.022,.032));p.ell('head','face',(.0,E-.05,.03),(.04,.022,.035));p.ell('head','face',(0,E-.046,.068),(.024,.008,.016));p.ell('head','face',(0,E-.018,.078),(.0175,.0115,.014));p.cap('head','face',(0,E+.006,.066),(0,E-.012,.076),.009,.011);p.ell('head','face',(.028,E+.016,.062),(.022,.008,.012),(0,0,8),both=True)
    else:p.ell('head','face',(0,E-.062,.045),(.026,.018,.027));p.ell('head','face',(0,E-.045,.068),(.02,.006,.012));p.ell('head','face',(0,E-.021,.086),(.0095,.0085,.011));p.cap('head','face',(0,E+.004,.068),(0,E-.016,.082),.0065,.0075);p.ell('head','face',(.027,E+.014,.06),(.02,.007,.012),both=True)
    if g:
        p.sheet('head','ear',[[(.05,E+.008,.018),(.05,E-.02,.026),(.047,E-.045,.012)],[(.075,E+.022,-.002),(.08,E-.018,.008),(.066,E-.042,-.002)],[(.096,E+.034,-.026),(.095,E+.026,-.025),(.092,E+.02,-.024)]],both=True,thick=.012,step=(6,6),bulge=-.008)
        for i in range(9):
            a=i/8;z=.022-.1*a;y=E+.078+.009*np.sin(a*PI)-(.05*max(0,a-.55)/.45)
            for s in(-1,1):
                l=.078*(1-.3*abs(a-.4));d=nrm(V(s*(.2+.5*(i%2)),1,-.1-1.0*max(0,a-.45)));p.tube('head','mane',[V(s*.004,y-.012,z),V(s*.006,y,z)+d*l*.45,V(s*.004,y,z)+d*l],[.005,.0062,.0005],4,flat=.5,up=(1,0,0),smooth=1,cap=False)
        p.tube('head','tusk',[(.021,E-.05,.077),(.0245,E-.04,.085),(.024,E-.027,.083)],[.0055,.0045,.0007],5,both=True,smooth=2)
    else:
        p.ell('head','ear',(.067,E-.017,.0),(.0095,.026,.02),(0,25,-10),both=True);p.ell('head','inner',(.076,E-.016,.008),(.005,.016,.011),(0,32,-10),both=True,cut=True)
        p.skin(.005,.7,'head');p.ell('head','hair',(0,E+.033,-.006),(.0605,.054,.074));p.ell('head','hair',(0,E-.005,-.042),(.047,.035,.038));p.ell('head','hair',(.056,E+.008,.008),(.006,.02,.012),both=True)
        p.ell('head','hair',(0,E+.004,.082),(.075,.05,.052),cut=True)
        for a,b in(((.004,.012,-.012),(.012,.03,-.022)),((-.002,.014,-.014),(-.006,.024,-.03)),((.002,.012,-.02),(.004,.015,-.036))):o=V(0,E+.075,-.03);p.tube('head','hair',[o,o+V(*a),o+V(*b)],[.003,.0025,.0006],4,smooth=2)
    # tabard's skirt, belt
    b=.312 if g else .36;p.sheet('hips','skirt',hem(.55,b,.103,.128,.0,.78,k=17,cz=.002),thick=.012,step=(24,4),rim=lambda u:1-.16*sm(.18,.25,min(u,1-u))*sm(.32,.25,min(u,1-u))-.0*u)
    p.lathe('hips','belt',[(.097,-.016),(.109,-.014),(.108,.014),(.096,.017)],(0,.567,.0),n=16,squash=(1,.78));p.box('hips','bone',(0,.567,.088),(.03,.014,.01));p.lathe('chest','collar',[(.09,-.008),(.06,.02),(.036,.034)],(0,.772,-.016),(12,0,0),12,squash=(1,.85))
    # the basket, and all that's hung on it
    p.lathe('pack','basket',[(.0,0),(.092,.002),(.106,.03),(.118,.2),(.124,.37),(.13,.372),(.13,.4),(.122,.402),(.112,.38),(0,.37)],(0,.475,-.155),(-3,0,0),16,squash=(1,.62),crease=50)
    p.tube('pack','roll',[(-.15,.432,-.15),(-.146,.432,-.15),(0,.432,-.15),(.146,.432,-.15),(.15,.432,-.15)],[.04,.052,.055,.052,.04],10,smooth=1)
    p.tube('pack','bread',[(.066,.83,-.15),(.082,.93,-.155),(.102,1.045,-.165),(.108,1.075,-.168)],[.03,.032,.028,.012],8,smooth=2);p.lathe('pack','paper',[(.0,0),(.018,0),(.024,.12),(.03,.135),(.02,.132),(0,.1)],(-.07,.82,-.15),(-4,0,16),8)
    p.ball('pack','leaf',(.02,.862,-.13),(.036,.03,.03),n=8);p.ball('pack','carrot',(-.018,.86,-.17),(.032,.026,.03),n=8);p.box('pack','book',(-.02,.875,-.115),(.04,.034,.012),(0,0,4));p.box('pack','bone',(-.02,.872,-.114),(.036,.036,.008),(0,0,4))
    p.lathe('pan','iron',[(.0,.0),(.044,.003),(.062,.022),(.058,.024),(.04,.01),(0,.008)],(.172,.655,-.175),(0,0,-84),12);p.tube('pan','iron',[(.176,.71,-.17),(.168,.78,-.158),(.146,.835,-.15),(.128,.835,-.148)],[.011,.013,.011,.006],6,flat=.5,up=(1,0,0),smooth=2)
    p.tube('lamp','iron',[(-.12,.85,-.15),(-.15,.885,-.14),(-.175,.875,-.135),(-.18,.84,-.135)],[.007]*4,5,smooth=2);R=(6,20,-16)
    p.lathe('lamp','iron',[(.0,.155),(.014,.15),(.02,.135),(.05,.112),(.046,.104),(0,.104)],(-.205,.69,-.135),R,6);L=mark(p);p.lathe('lamp','lamp',[(.034,.022),(.042,.06),(.038,.106)],(-.205,.69,-.135),R,6,crease=30);p.lathe('lamp','iron',[(0,-.004),(.052,-.004),(.05,.014),(.036,.024),(0,.024)],(-.205,.69,-.135),R,6);grow(p,(L[0],L[1]-1),1.28,(-.18,.84,-.135));p.kind(lamp='glow')
    skin=skinned('8c8f1a','62680c',k=.3,pores=60) if g else flesh('e09a70','b0683c',.3)
    p.coat(name[5:],face=skin,skin=skin,ear=(lambda c:mix(skin(c),rgb('5a6410')[None],sm(.4,.1,abs(c.uv[:,0]-.5))*sm(1,.5,c.uv[:,1])*.6)) if g else flesh('dc9468','a8603c'),inner='8a4c30',hair=_locks('a07006','6a4604','bc921c',34),mane=_locks('0c2478','040c38','2a4cc0',50),tusk=bone('f4ecd8','b09c70'),
        tabard=silk('8a8ea6','4c4e66','c4c8dc',.6),skirt=silk('8a8ea6','4c4e66','c4c8dc',.6),collar=_quilt('5c4634','2c2018'),legs=silk('17150c' if g else '241610','080804' if g else '0c0604','2c2a16' if g else '43281a',.8),cuff='a88458',shirt=silk('c4ccdc','8490aa','f0f4fc',.7),boot=hide('38280e','5a4420'),sole='241a0c',belt=hide('54301a','8a5430'),bone=metal('d8c8a0','8a7448',k=.4),
        basket=_basket,roll=_bedroll,bread=bands(_loaf,_loaf,1),paper=silk('d0b888','8c7448','f0dcb4',.5),leaf=skinned('8c9a3c','4c5c1c',k=.6),carrot=skinned('d0641c','8a3408',k=.5),book=_lined('1c4438','0c2018','5c7c50',w=.1),iron=metal('2c2a30','0c0c10',k=.6),lamp=_panes)
    F=visage((0,E),.056);n=lambda c:c.m('tabard')+c.m('skirt')
    def over(c,o):
        q=c.P;x=abs(q[:,0]);y=q[:,1];f=sm(.0,.35,c.N[:,2]);w=n(c);k=rgb('24222e')
        # the Argent sun: silver above and below, a dark star, a pale half sun at the belly, dark edges, quilted sides
        side=(1-f)*w;o=mix(o,_quilt('4c3628','241812')(c),side)
        up=(y>.575);edge=sm(.055,.062,x+.16*np.maximum(0,y-.7)+.012*sm(.64,.58,y));star=np.maximum(sm(1.08,.92,x/.068+abs(y-.69)/.032),sm(1.08,.92,x/.022+abs(y-.69)/.1));sun=np.hypot(x/.036,(y-.6)/.042)
        t=np.maximum(np.maximum(edge,star),sm(1.45,1.3,sun)*sm(.95,1.05,sun)+sm(.02,.012,abs(y-.655+x*.6))*0);o2=mix(o,k[None],t*.95);o2=mix(o2,rgb('dcc48c')[None],sm(1.05,.95,sun));o=np.where(up[:,None],mix(o,o2,f*w),o)
        lo=(1-up)*f*w;v=sm(.012,.006,abs(x-.0-.32*np.maximum(0,y-(b+.045))))*(y>b+.04);e=sm(.066,.074,x)+v+sm(b+.03,b+.022,y)*(x<.09);o=mix(o,k[None],clip(e,0,1)*lo*.95)
        rim=c.m('skirt')*sm(.86,.9,c.uv[:,1]);o=mix(o,rgb('b49468')[None],rim)
        u,v,m=F(c)
        if g:
            o=shadeby(o,clip(dab(u,v,0,.12,.1,.2)*.4+ln(u,v,[(.22,-.4),(.5,-.62),(.6,-.9)],.05,.03)*.4+dab(u,v,.13,-.42,.07,.04)*.9+dab(u,v,.55,.12,.4,.3,.9)*.35,0,1)*m,.55);o=paint_eye(o,c,u,v,m,.56,.0,.27,.17,'c82818',white='f0e8d8',lid='1a1a08',r=.52,pupil=.4,tilt=.03,shade='4c5010',look=(0,0))
            o=mix(o,rgb('16140c')[None],ln(u,v,[(.2,.3),(.5,.46),(.92,.36)],.08,.03)*m*.95);o=mix(o,rgb('4a4c10')[None],dab(u,v,0,-.82,.5,.1,.3)*m*.5);o=mix(o,rgb('1c1408')[None],ln(u,v,[(0,-.76),(.3,-.78),(.52,-.86)],.05,.02)*m)
        else:
            o=mix(o,rgb('c8603c')[None],dab(u,v,.6,-.5,.3,.22,.9)*m*.3);o=shadeby(o,clip(dab(u,v,.09,-.43,.06,.04)*.8+dab(u,v,0,-1.0,.2,.05)*.3+ln(u,v,[(.2,-.36),(.42,-.6)],.04,.02)*.3,0,1)*m,.5);o=paint_eye(o,c,u,v,m,.5,0,.25,.16,'3c88c8',lid='5a3018',r=.62,pupil=.38,shade='a86440',lash=.12)
            o=mix(o,rgb('8a5a10')[None],ln(u,v,[(.2,.3),(.5,.42),(.8,.3)],.055,.03)*m*.85);o=mix(o,rgb('a84c34')[None],np.maximum(dab(u,v,0,-.75,.26,.04,.3),dab(u,v,0,-.85,.22,.05,.3))*m*.55);o=shadeby(o,ln(u,v,[(0,-.79),(.25,-.77),(.38,-.72)],.022,.012)*m,.75)
        return o
    p.over(over)
    sw=lambda t,a:dict(lamp=(a*S(2*t+.6),0,a*.8*S(2*t)),pan=(0,0,-a*.7*S(2*t+1)),pack=(0,0,.8*S(t)))
    p.clip('Idle',3.4,lambda t:both(sw(t,3),dict(chest=(1.2*S(t),2*S(t),0),head=(-2*S(t)+3*S(2*t),15*S(t),2*S(t)),**{'arm*':lambda s:(3*S(t),0,s*(2+2*S(t))),'fore*':(-10+4*S(t),0,0)})));striding(p,extra=lambda t:sw(t,9),bob=.018);return p
def _quilt(a,b,n=13.):
    a,b=rgb(a),rgb(b)
    def f(c):x=np.arctan2(c.P[:,0],c.P[:,2]+1e-6)*.11;u,v=(x+c.P[:,1])*n*2,(x-c.P[:,1])*n*2;e=np.minimum(abs(u-np.round(u)),abs(v-np.round(v)));return mix(b[None],a[None]*(.8+.45*sm(.1,.4,e))[:,None],sm(.03,.13,e))
    return f
def _basket(c):
    """tooled leather with gilt scrolls and a stitched seam each side"""
    a=np.arctan2(c.P[:,0],-(c.P[:,2]+.155));v=(c.P[:,1]-.475)/.4;o=hide('86560a','b88620',7)(c);x=abs(a);g=np.zeros(len(a))
    for pts in([(-.62,.6),(-.72,.66),(-.86,.62),(-.84,.52),(-.62,.5),(-.35,.58),(-.1,.44),(.0,.14)],[(-.75,.88),(-.35,.8),(-.05,.62),(.1,.36)],[(-.1,.9),(.25,.74),(.3,.54),(.62,.5),(.84,.6),(.8,.7),(.62,.68)],[(.2,.3),(.5,.34),(.75,.26)],[(-.8,.1),(-.45,.13),(-.6,.2)],[(.8,.1),(.45,.13),(.6,.2)]):g=np.maximum(g,ln(a,v,pts,.055,.015))
    s=abs(x-1.3);st=sm(.1,.07,s)*(abs((v*16+s*4)%1-.5)<.27);o=shadeby(o,sm(.15,.6,fbm(np.stack([a*3,v*3,a*0],-1))),.35);o=mix(o,rgb('d8bc70')[None],np.maximum(g,st));z=(v>.925);d=np.hypot((a*2.6)%1-.5,(v-.965)*9);o=np.where(z[:,None],mix(rgb('5c3410')[None],rgb('e0d0a0')[None],sm(.26,.2,d)+.8*(sm(.945,.93,v)+sm(.985,.995,v))),o);return shadeby(o,sm(.06,.02,v),.4)
def _loaf(c):v=c.uv[:,1];return mix(rgb('c8a468')[None],rgb('ecd8a4')[None],sm(.35,.65,fbm(c.P*V(30,14,30))))*(1-.12*sm(.2,.02,abs((v*5+c.uv[:,0])%1-.5)))[:,None]
def _bedroll(c):
    x=abs(c.P[:,0]);o=silk('b8ac90','7c705c','dcd2b8',.7)(c);a=np.arctan2(c.P[:,1]-.432,c.P[:,2]+.15);k=sm(.1,.105,x)*sm(.148,.143,x);p_=.5+.5*np.sin(a*4+x*90);b=mix(mix(rgb('6c7c68')[None],rgb('b8b090')[None],sm(.3,.4,p_)),rgb('c04814')[None],sm(.72,.8,p_));r=np.hypot(c.P[:,1]-.432,c.P[:,2]+.15);e=sm(.147,.149,x);return mix(mix(o,b,k),mix(rgb('5c6854')[None],rgb('b4a888')[None],sm(.35,.65,.5+.5*np.sin(r*260+a))),e)
def _panes(c):
    a=np.arctan2(c.P[:,0]+.205,c.P[:,2]+.135);u,v=(c.uv[:,0]*6)%1,c.uv[:,1];e=np.minimum(np.minimum(u,1-u),np.minimum(v,1-v)*.8);x=np.minimum(abs(u-v),abs(u-1+v));return mix(rgb('1a1408')[None],mix(rgb('a87400')[None],rgb('e8c020')[None],sm(.5,.0,np.hypot(u-.5,v-.5))),sm(.07,.12,np.minimum(e,x*.8+.02)))
@pet
def comp_squire():p=_squire('comp_argentsquire',False);p.name='comp_squire';return p
@pet
def comp_gruntling():p=_squire('comp_argentgruntling',True);p.name='comp_gruntling';return p
@pet
def comp_pandaren():
    """the monk: a great-bellied panda in black silk, straw hat, a bottle at his hip"""
    p=Pet('comp_pandaren',2800,res=130);p.fine(head=1.8,front=1.25)
    p.bone('hips',(0,.3,-.01));p.bone('chest',(0,.45,-.01),'hips');p.bone('head',(0,.74,.05),'chest');p.bone('arm*',(.2,.66,-.02),'chest');p.bone('fore*',(.31,.49,.0),'arm*');p.bone('hand*',(.35,.31,.03),'fore*');p.bone('leg*',(.12,.28,.0),'hips');p.bone('shin*',(.145,.13,-.01),'leg*');p.bone('jug',(-.225,.44,.08),'hips')
    p.skin(.014,1.5,'front')
    p.ell('hips','robe',(0,.38,.0),(.205,.14,.175));p.ell('hips','robe',(0,.42,.055),(.17,.12,.14));p.ell('chest','robe',(0,.57,-.015),(.2,.15,.165));p.ell('chest','robe',(0,.7,-.05),(.17,.1,.12));p.ell('chest','robe',(.12,.67,-.03),(.11,.08,.1),both=True);p.lathe('hips','robe',[(.2,.0),(.21,-.05),(.205,-.1),(.19,-.1)],(0,.34,.0),n=18,squash=(1,.86))
    p.skin(.009,1.,'legs');p.ell('leg*','pants',(.125,.225,.0),(.115,.12,.125));p.cap('leg*','pants',(.14,.2,-.0),(.145,.115,-.012),.115,.092);p.cap('shin*','wrap',(.15,.12,-.014),(.155,.05,-.018),.079,.085)
    p.ell('shin*','shoe',(.165,.032,.02),(.092,.042,.14),(0,10,0));p.ell('shin*','shoe',(.18,.028,.12),(.098,.034,.07),(0,10,0));p.brick('shin*','shoe',(.165,-.06,.02),(.2,.06,.3),cut=True)
    p.skin(.009,1.1,'arms');p.cap('arm*','robe',(.2,.665,-.02),(.305,.5,-.004),.095,.078);p.cap('fore*','robe',(.305,.5,-.004),(.34,.4,.012),.078,.08)
    p.skin(.0045,1.1,'hands');p.cap('fore*','paw',(.34,.38,.012),(.352,.28,.03),.052,.062);hand(p,'hand*','paw',(.352,.3,.03),(-.1,-1,.22),(-.85,-.1,.15),.074,curl=.75,n=3,fat=1.15,claw='claw')
    p.sheet('fore*','cuff',[[tuple(V(.335,.425,.01)+eul((8,0,14))@V(np.sin(a)*.084,.0,np.cos(a)*.084)) for a in np.linspace(0,2*PI,13)],[tuple(V(.345,.37,.018)+eul((8,0,14))@V(np.sin(a)*.1,.0,np.cos(a)*.1)) for a in np.linspace(0,2*PI,13)],[tuple(V(.352,.315,.024)+eul((8,0,14))@V(np.sin(a)*.111,.0,np.cos(a)*.111)) for a in np.linspace(0,2*PI,13)]],both=True,thick=.022,step=(14,1))
    p.sheet('arm*','wing',[[(.2,.74,.04),(.21,.755,-.03),(.2,.735,-.1)],[(.26,.73,.03),(.275,.74,-.03),(.26,.72,-.09)],[(.295,.735,.03),(.315,.752,-.03),(.295,.728,-.085)]],both=True,thick=.02,step=(5,4))
    # skirts of the coat: a point before, a curve behind
    def flap(s,pts0,pts1):p.sheet('hips','flap',[pts0,[tuple((V(*a)+V(*b))/2+V(0,0,.02*s)) for a,b in zip(pts0,pts1)],pts1],thick=.014,step=(10,3))
    flap(1,[(-.185,.33,.075),(-.1,.34,.16),(0,.345,.185),(.1,.34,.16),(.185,.33,.075)],[(-.215,.27,.08),(-.12,.215,.17),(0,.125,.185),(.12,.215,.17),(.215,.27,.08)])
    flap(-1,[(.19,.33,.04),(.17,.33,-.11),(0,.33,-.185),(-.17,.33,-.11),(-.19,.33,.04)],[(.225,.27,.04),(.19,.21,-.15),(0,.19,-.22),(-.19,.21,-.15),(-.225,.27,.04)])
    # braided belt, frogs
    A=np.linspace(0,2*PI,21)
    for k in(0,1):p.tube('hips','rope',[(np.sin(a)*(.213+.006*np.cos(a*10+k*PI)),.402-.035*sm(.55,1,np.cos(a))+.012*np.sin(a*10+k*PI),np.cos(a)*(.196+.006*np.cos(a*10+k*PI))+.012) for a in A],.0165,4,smooth=1,cap=False)
    for i,y in enumerate((.655,.6,.545,.492,.44)):
        for m,x0,x1,r in(('red',0,.045,.0075),('knob',.045,.06,.0095)):
            a=p.onto((x0,y,0),(0,0,1));b=p.onto((x1,y+.004,0),(0,0,1));p.tube('chest',m,[a+V(0,0,.004),b+V(0,0,.004)],r,4,both=True,smooth=1)
    for i,(y,z,w) in enumerate(((.315,.205,.036),(.275,.205,.032),(.235,.2,.026))):p.tube('hips','red',[(0,y,z),(w,y+.006,z-.01)],.006,4,both=True,smooth=1);p.ball('hips','knob',(w,y+.006,z-.008),(.011,.008,.008),both=True,n=5)
    # the head
    p.skin(.008,1.6,'head');p.ell('head','face',(0,.79,.06),(.125,.115,.125));p.ell('head','face',(0,.755,.06),(.128,.075,.11));p.ell('head','face',(.07,.75,.09),(.058,.05,.07),both=True);p.ell('head','face',(0,.785,.17),(.064,.052,.07));p.ell('head','face',(.036,.768,.185),(.042,.035,.05),both=True);p.ell('head','face',(0,.722,.16),(.06,.03,.055));p.ell('head','face',(0,.835,.15),(.052,.03,.06));p.ell('head','face',(.05,.85,.135),(.034,.016,.03),(0,0,-8),both=True);p.ell('head','mouth',(0,.742,.225),(.062,.0075,.06),cut=True)
    p.ell('head','nose',(0,.822,.232),(.027,.017,.017));p.cap('chest','robe',(0,.67,.02),(0,.705,.045),.115,.118,flat=(0,1,.35,.35))
    for x,l in((.034,.021),(.012,.013),(.024,.011)):p.tube('head','fang',[(x,.735,.226-x*.6),(x*1.03,.735+l,.236-x*.6)],[.0065 if l>.02 else .006,.001],5,both=True,smooth=1)
    p.tube('chest','trim',[(.0,.665,.135),(.06,.69,.115),(.11,.725,.04),(.09,.76,-.05)],.009,5,both=True,smooth=3)
    # hat and bottle
    p.lathe('head','straw',[(.13,-.03),(.235,-.022),(.268,-.026),(.294,-.006),(.294,.02),(.266,.038),(.17,.062),(.06,.09),(.0,.1)],(0,.9,.07),(-19,0,0),18,crease=60);p.lathe('head','strawin',[(.0,.02),(.1,.0),(.14,-.029)],(0,.9,.07),(-19,0,0),12);p.ball('head','rope',(0,.995,.038),(.016,.012,.016),n=6)
    p.lathe('jug','glass',[(.0,0),(.04,.003),(.05,.03),(.05,.12),(.036,.165),(.02,.19),(.018,.2)],(-.245,.2,.07),(4,0,-7),10);p.lathe('jug','red',[(.02,.188),(.022,.225),(.024,.23),(.024,.245),(.014,.25)],(-.245,.2,.07),(4,0,-7),8);p.lathe('jug','knob',[(.015,.247),(.02,.255),(.016,.272),(0,.274)],(-.245,.2,.07),(4,0,-7),8)
    lx=V(-.245,.2,.07)+eul((4,0,-7))@V(-.047,.082,0);p.ball('jug','label',lx,(.036,.04,.007),look=(-1,.12,.0),n=12)
    blk=silk('12191c','050708','323f42',1.);p.coat('pandarenmonk',robe=blk,pants=blk,flap=_edge(blk,fleece('8c8c8c','54565c',30),.8,.015),wrap=silk('8e9288','565c58','c0c4b8',.7),shoe=hide('0c1214','223034'),paw=fur('2c1a12','120a06',k=.6),claw=bone('8a6030','2c1808'),cuff=silk('a4aaa2','666e6c','d4d8d0',.8),wing=_edge(silk('16262a','081012','34484c',.6),flat('8c9a98'),.8,.0),rope=silk('6c5a22','2c2008','a89448',.8),red=silk('8c1418','4a080c','c03034',.6),knob=metal('c0a070','5c4020',k=.4),
        face=fur('9c929a','6c626a',k=.35),nose='0e0a0a',mouth='140808',fang=bone('d8a840','8a5a18'),trim=silk('24383c','0c1618','48605f',.5),straw=_straw,strawin=_straw,glass=silk('d8ccbc','a09080','f4ecdc',.5),label=_label)
    F=visage((0,.845),.13)
    def over(c,o):
        q=c.P;u,v,m=F(c);x=abs(q[:,0]);h=c.m('face');n=fbm(q*30);o0=fur('231a18','0c0808',k=.5)(c);k=clip(sm(.05,-.03,q[:,2]-.075-.03*n)+sm(.0,.05,q[:,1]-.822+.02*n)*sm(.055,.075,np.hypot(x,(q[:,1]-.79)*1.1))+dab(x,q[:,1],.052,.845,.045,.03,.4)*(q[:,2]>.1)+dab(x,q[:,1],0,.842,.03,.02,.7),0,1);o=mix(o,rgb('c4bcc4')[None],dab(x,q[:,1],.03,.775,.05,.03,.8)*h*(q[:,2]>.15)*.55);o=mix(o,o0,k*h)
        o=mix(o,rgb('54484c')[None],dab(x,q[:,1],0,.885,.05,.02,.8)*h*.5);o=shadeby(o,(ln(x,q[:,1],[(0,.805),(0,.752)],.003)+ln(x,q[:,1],[(0,.75),(.035,.746),(.062,.73)],.005))*h*(q[:,2]>.15),.7)
        o=paint_eye(o,c,u,v,m,.38,.0,.14,.085,'a8a020',white='b8b060',lid='080404',r=.8,pupil=.42,tilt=.15);r=c.m('robe');o=shadeby(o,ln(x,q[:,1],[(0,.42),(0,.67)],.004)*r*(c.N[:,2]>.3),.8)
        s=c.m('shoe');z=np.abs(((np.abs(q[:,0])-.165)/.06+.5)%1-.5);o=mix(o,rgb('9a7434')[None],s*sm(.13,.05,z)*sm(.06,.09,q[:,2])*sm(.26,.2,q[:,2])*sm(.0,.4,c.N[:,1]));return o
    p.over(over)
    j=lambda t,a:dict(jug=(a*S(t),0,a*.6*S(t+1)))
    p.clip('Idle',3.6,lambda t:both(j(t,3),dict(hips=(0,0,1*S(t)),chest=(1.5*S(t),0,-1*S(t)),head=(-3*S(t),10*S(t),2*S(t)),**{'arm*':lambda s:(3*S(t),0,s*(2+3*S(t))),'hand*':(6*S(2*t),0,0)})));striding(p,arm=22,leg=28,secs=.72,extra=lambda t:both(j(t*2,9),dict(hips=(0,0,4*S(t)))),elbow=None,bob=.022);return p
def _straw(c):
    v=c.uv[:,1];q=c.P-V(0,.9,.07);a=np.arctan2(q[:,0],q[:,2]);n=fbm(np.stack([a*16,v*6,v*0],-1),2);o=mix(rgb('b0a08c')[None],rgb('6e5c4e')[None],sm(.4,.7,n)*.7);o=mix(o,rgb('d8ccb8')[None],sm(.42,.25,n)*.6);o=mix(o,fleece('d0c4b0','8a7a68',22)(c),sm(.24,.262,np.hypot(q[:,0],q[:,2]*.98)));under=c.N[:,1]<-.2;r=np.hypot(q[:,0],q[:,2]);o=np.where(under[:,None],mix(rgb('d8c4b4')[None],rgb('947e70')[None],sm(.35,.65,fbm(np.stack([a*30,r*4,r*0],-1)))),o);d=np.hypot(((a/PI*8)%1-.5)*r*.4,r-.222);return mix(o,rgb('e0d8d0')[None],under*sm(.011,.007,d))
def _label(c):r=np.hypot(c.L[:,0],c.L[:,1]);o=mix(rgb('7ca818')[None],rgb('3c5c08')[None],sm(.3,.7,fbm(c.P*60)));return mix(o,rgb('1c2008')[None],sm(.72,.8,r)*sm(1.0,.93,r))
@pet
def comp_tyrael():
    """a hooded, faceless archangel in gilt plate, his wings strands of light"""
    p=Pet('comp_tyrael',2500,res=130);p.fine(head=1.3)
    p.bone('hips',(0,.5,0));p.bone('chest',(0,.6,0),'hips');p.bone('head',(0,.78,.01),'chest');p.bone('arm*',(.2,.73,-.01),'chest');p.bone('fore*',(.255,.53,-.01),'arm*');p.bone('hand*',(.27,.4,.02),'fore*');p.bone('leg*',(.075,.46,.0),'hips');p.bone('shin*',(.09,.29,.03),'leg*');p.bone('foot*',(.075,.13,-.1),'shin*');p.chain('cla',[(0,.5,.12),(0,.38,.135),(0,.17,.14)],'hips');p.chain('clb',[(0,.52,-.12),(0,.38,-.16),(0,.15,-.2)],'hips')
    W=dict(wa=[(.05,.76,-.13),(.16,.98,-.18),(.3,1.13,-.22),(.44,1.05,-.25),(.6,1.05,-.27),(.8,1.0,-.28)],wb=[(.05,.72,-.13),(.2,.82,-.18),(.32,.86,-.21),(.45,.77,-.23),(.58,.77,-.24),(.75,.7,-.25)],wc=[(.05,.68,-.13),(.17,.66,-.17),(.27,.6,-.2),(.36,.5,-.21),(.47,.45,-.22)])
    for k,P in W.items():p.chain(k+'*',P[::2]+([P[-1]] if len(P)%2==0 else []),'chest')
    p.skin(.008,1.4,'body')
    p.ell('chest','plate',(0,.68,.0),(.15,.1,.11));p.ell('chest','plate',(.065,.7,.055),(.07,.06,.06),both=True);p.cap('chest','plate',(0,.64,.0),(0,.54,.0),.12,.105,flat=(0,0,1,.85));p.ell('hips','tasset',(0,.48,.0),(.135,.07,.105));p.ell('hips','tasset',(.085,.45,.02),(.075,.07,.085),both=True)
    p.cap('leg*','plate',(.08,.45,.01),(.095,.31,.04),.078,.06);p.ell('shin*','knee',(.098,.3,.065),(.05,.055,.045));p.cap('shin*','plate',(.092,.28,.03),(.08,.16,-.07),.062,.055);p.cap('foot*','boot',(.078,.15,-.085),(.075,.07,-.1),.056,.05);p.ell('foot*','boot',(.08,.06,-.065),(.058,.06,.07),(35,0,0));p.ell('foot*','boot',(.082,.022,-.012),(.04,.034,.065),(48,0,0));p.lathe('foot*','silver',[(.06,-.01),(.068,.0),(.06,.012)],(.079,.115,-.09),(-12,0,0),9,both=True)
    p.cap('arm*','plate',(.2,.71,-.01),(.25,.55,-.012),.072,.062);p.ell('fore*','plate',(.262,.5,.0),(.068,.085,.072));p.cap('fore*','plate',(.262,.5,.0),(.27,.42,.012),.064,.06)
    p.skin(.0045,.8,'hands');p.cap('fore*','glove',(.268,.42,.01),(.272,.38,.02),.045,.04);hand(p,'hand*','glove',(.272,.39,.02),(-.12,-1,.2),(-.9,-.1,.1),.05,curl=1.0,fat=1.15)
    p.lathe('fore*','silver',[(.07,-.008),(.08,.004),(.072,.02)],(.27,.425,.012),(6,0,10),10,both=True)
    # hood: hollow, its peak drawn forward
    p.skin(.006,1.2,'head');p.ell('head','hood',(0,.865,.0),(.108,.125,.125));p.ell('head','hood',(0,.945,.045),(.08,.055,.09),(18,0,0));p.ell('head','hood',(0,.775,-.01),(.125,.06,.11));p.ell('head','dark',(0,.862,.095),(.077,.105,.13),(-6,0,0),cut=True);p.ell('head','dark',(0,.86,.02),(.075,.09,.09),cut=True)
    p.tube('head','rim',[(0,.757,.092),(.05,.782,.09),(.083,.85,.078),(.07,.935,.09),(0,.985,.115)],[.014,.018,.019,.017,.014],6,both=True,smooth=3)
    p.ball('head','gem',(0,.985,.125),(.012,.02,.01),n=6)
    # shoulders: three plates and four spikes each
    for i,(y,z,r,w) in enumerate(((.8,.0,.105,1),(.755,.0,.115,1.),(.71,.0,.112,.95))):p.lathe('arm*','pad' if i else 'pad',[(r*1.02,-.03),(r*1.0,-.022),(r*.8,.03),(r*.4,.062),(0,.07)],(.195+.022*i,y,z),(0,0,-34-14*i),9,both=True,squash=(.9,1.05),crease=40)
    for x,y,z,a,l in((.13,.845,.03,.1,.075),(.19,.85,.02,.4,.1),(.245,.82,.01,.8,.1),(.285,.775,.0,1.15,.085),(.17,.84,-.06,.3,.085),(.24,.81,-.07,.75,.085)):d=V(np.sin(a),np.cos(a),-.1);p.tube('arm*','spike',[V(x,y,z)-d*.02,V(x,y,z)+d*l*.35,V(x,y,z)+d*l],[.022,.019,.001],5,both=True,smooth=1,cap=False)
    for x,s in((.1,1),):p.lathe('chest','boss',[(.05,0),(.05,.014),(.04,.02),(.032,.012),(.022,.022),(0,.026)],(.108,.715,.098),(82,14,0),12,both=True)
    # belt, cloths, back plates
    p.lathe('hips','silver',[(.122,-.014),(.136,-.012),(.135,.012),(.12,.015)],(0,.52,.0),n=16,squash=(1,.84));p.box('hips','boss',(0,.52,.115),(.03,.022,.012));p.plate('chest','cloth',[(-.045,-.09),(.045,-.09),(.055,.06),(.03,.09),(-.03,.09),(-.055,.06)],(0,.65,.118),(4,0,0),.014)
    p.sheet('cla+','cloth',[[(-.05,.51,.115),(0,.51,.123),(.05,.51,.115)],[(-.055,.34,.135),(0,.34,.15),(.055,.34,.135)],[(-.068,.155,.14),(0,.15,.155),(.068,.155,.14)]],thick=.012,step=(4,6));p.sheet('clb+','cloth',[[(.05,.53,-.1),(0,.53,-.115),(-.05,.53,-.1)],[(.06,.34,-.155),(0,.34,-.17),(-.06,.34,-.155)],[(.072,.14,-.21),(0,.13,-.225),(-.072,.14,-.21)]],thick=.012,step=(4,6))
    p.tube('chest','plate',[(0,.52,-.1),(0,.7,-.125),(0,.83,-.115)],[.055,.05,.035],7,flat=.5,up=(0,0,1));p.plate('chest','pad',[(-.035,-.09),(.03,-.075),(.02,.0),(.06,.09),(-.01,.05),(-.045,.0)],(.085,.72,-.135),(0,180,0),.025,both=True)
    for y in(.47,.42):p.box('hips','boss',(.118,y,.075),(.03,.018,.018),(0,40,-10),both=True)
    def ribbon(k,w):
        P=np.array(W[k]);Q=curve(P,3);n=len(Q);T=nrm(np.gradient(Q,axis=0));rows=[]
        for i,(q,t) in enumerate(zip(Q,T)):s=i/(n-1);r=w*(.55+.75*np.sin(min(1,s*2.2)*PI/2)*(1-s))*(1-.8*s**2)*(1+.34*S(i*2.1)+.24*S(i*3.7+1))+.008;o=nrm(np.cross(t,V(0,0,1)));rows.append([q-o*r,q+V(0,0,.01),q+o*r])
        p.sheet(k+'*+','wing',rows,both=True,thick=.004,step=(2,n-1))
        for i,l,sg in((5,.13,1),(8,.1,-1),(11,.08,1)):
            if i<n-3:q,t=Q[i],T[i];o=nrm(np.cross(t,V(0,0,1)))*sg;p.sheet(k+'*+','barb',[[q-t*.03,q+t*.03],[q+o*l*.6+t*.03,q+o*l*.6+t*.055],[q+o*l+t*.1,q+o*l+t*.105]],both=True,thick=.003,step=(1,2),along='u')
    ribbon('wa',.062);ribbon('wb',.054);ribbon('wc',.044);p.ball('chest','aura',(0,.74,-.16),(.17,.2,.05),n=9)
    p.kind(wing='light',barb='light',aura='halo')
    g=_gilt;p.coat('minityrael',plate=g('70420c','2c1604'),tasset=g('50300e','1c0e04',6),knee=g('7c4c10','341c06'),pad=_padded,boot=metal('48403c','1a1614',k=.7),glove=hide('5c2e08','a05c18'),silver=metal('8c8880','38342e',k=.5),spike=bone('c4bcac','5c3410'),hood=silk('94765a','4c3422','ccb490',.7),dark=lambda c:mix(rgb('4a2206')[None],rgb('100602')[None],sm(.08,.0,c.P[:,2])),rim=silk('b49a7c','6a4c34','e4d4b8',.4),gem=metal('4c6a4c','18281c'),boss=metal('b0701c','4c2808',k=.5),
        cloth=_edge(silk('c4a484','745640','ecd8bc',.9),flat('70422a'),.93,.0),wing=lambda c:V(.95,1,1)[None]*(sm(.0,.55,1-abs(c.uv[:,0]*2-1))*sm(1.0,.75,c.uv[:,1])*(.75+.5*fbm(c.P*12)))[:,None]+V(.02,.12,.16)[None]*sm(0,.3,1-abs(c.uv[:,0]*2-1))[:,None],barb=lambda c:V(.75,.95,1)[None]*(sm(1,.3,c.uv[:,1])*sm(0,.5,1-abs(c.uv[:,0]*2-1)))[:,None],aura='1c242a')
    wv=lambda t,a:{f'{k}{i}*':(lambda i,j:(lambda s:(0,s*a*.5*S(t-i*.8+j),s*a*(1+.25*i)*S(t-i*.75-j*.6))))(i,j) for j,k in enumerate(W) for i in range(3 if k!='wc' else 2)}
    cl=lambda t,a:both({f'cla{i}':(-a*(.6+S(t-i*.8)),0,0) for i in range(2)},{f'clb{i}':(a*(.6+S(t-i*.8)),0,0) for i in range(2)})
    p.clip('Idle',3.2,lambda t:both(wv(t,6),cl(t,3),dict(root=(0,0,0,0,.02+.02*S(t),0),chest=(1.5*S(t),0,0),head=(2*S(t),9*S(t),0),**{'arm*':lambda s:(3*S(t),0,s*(4+3*S(t))),'leg*':lambda s:(4*S(t+s),0,0),'shin*':lambda s:(5+4*S(t+s),0,0)})))
    p.clip('Run',1.1,lambda t:both(wv(t,13),cl(t,8),dict(root=(16,0,0,0,.05+.03*S(t),0),chest=(3*S(t),0,0),head=(-10,0,0),**{'arm*':lambda s:(16+5*S(t),0,s*(10+4*S(t))),'leg*':lambda s:(16+5*S(t+s),0,0),'shin*':lambda s:(14+5*S(t+s),0,0)})));return p
def _padded(c):v=c.uv[:,1];o=metal('6c400e','2c1604',k=.8)(c);return shadeby(mix(o,metal('84827c','38342e')(c),sm(.3,.24,v)),sm(.03,.0,abs(v-.29)),.7)
def _gilt(a,b,n=5.5):
    """gilt bronze plate, each piece edged with worn silver"""
    m=metal(a,b,k=.7);s=metal('8c8a84','3c3834',k=.5)
    def f(c):
        q=c.P*V(1,1.25,1)*n+3.1;d=cells(q);o=m(c);o=mix(o,clip(rgb(a)*1.9,0,1)[None],sm(.4,.8,d)*.55);o=mix(o,s(c),sm(.1,.06,d));return shadeby(o,sm(.03,.01,d)+sm(.09,.12,d)*sm(.2,.13,d)*.7,.75)
    return f
@pet
def comp_diablo():
    """a small lord of terror: horned, snarling, bladed down his back"""
    p=Pet('comp_diablo',3300,res=130);p.fine(head=1.9)
    p.bone('hips',(0,.44,-.03));p.bone('chest',(0,.54,-.01),'hips');p.bone('head',(0,.75,.05),'chest');p.bone('jaw',(0,.785,.07),'head');p.bone('arm*',(.155,.66,-.01),'chest');p.bone('fore*',(.255,.5,.0),'arm*');p.bone('hand*',(.32,.38,.13),'fore*');p.bone('leg*',(.075,.42,-.02),'hips');p.bone('shin*',(.14,.265,.09),'leg*');p.bone('foot*',(.175,.12,-.0),'shin*');T=[(0,.46,-.12),(0,.4,-.17),(0,.32,-.2),(0,.24,-.21),(0,.17,-.2)];p.chain('tail',T,'hips')
    p.skin(.01,1.4,'body')
    p.ell('chest','torso',(0,.65,-.01),(.125,.1,.09));p.ell('chest','torso',(.055,.655,.045),(.066,.06,.05),both=True);p.cap('chest','torso',(0,.62,.0),(0,.47,-.01),.085,.066);p.ell('hips','torso',(0,.44,-.025),(.085,.055,.075));p.cap('chest','red',(0,.7,-.02),(0,.77,.03),.075,.055)
    p.ell('arm*','ball',(.165,.665,-.005),(.062,.06,.062));p.cap('arm*','red',(.17,.65,-.005),(.25,.51,-.0),.05,.046);p.ell('fore*','red',(.262,.485,.02),(.058,.062,.062));p.cap('fore*','red',(.262,.48,.02),(.325,.385,.12),.064,.056)
    p.cap('leg*','red',(.075,.43,-.02),(.135,.285,.075),.076,.055);p.ell('leg*','red',(.11,.38,.02),(.058,.075,.06),(-20,0,18));p.cap('shin*','red',(.138,.275,.08),(.17,.135,-.005),.052,.047);p.cap('foot*','red',(.17,.15,.0),(.185,.055,.04),.05,.066);p.ell('foot*','red',(.19,.045,.07),(.085,.045,.1),(12,14,0))
    for x,z,a in((.115,.13,-14),(.2,.165,12),(.268,.115,34)):p.ell('foot*','red',(x,.03,z),(.035,.032,.045),(0,a,0))
    p.brick('foot*','red',(.19,-.05,.05),(.2,.05,.25),cut=True)
    p.run('tail+','red',T,[.05,.048,.042,.032,.012])
    p.skin(.005,1.,'hands')
    M=mark(p)
    for s,q in((1,None),):
        o=V(.325,.375,.13);d=nrm(V(.12,-.62,.75));x=nrm(np.cross(d,V(-.6,-.5,-.35)));w=np.cross(x,d);p.ell('hand*','red',o+d*.02,(.055,.055,.055))
        for i,k in enumerate((-1,0,1)):
            f=nrm(d+x*k*.42);g=nrm(d+x*k*.2+w*.45);a=o+x*k*.035+f*.03;b=a+f*.062;e=b+g*.045;p.run('hand*','red',[a,b,e],[.03,.03,.024]);p.tube('hand*','claw',[e-g*.012,e+g*.03,e+g*.065+w*.012],[.021,.014,.001],6,both=False,smooth=2,cap=False)
        f=nrm(d*.6-x*1.+w*.5);a=o-x*.04;b=a+f*.05;p.run('hand*','red',[a,b],[.028,.022]);p.tube('hand*','claw',[b,b+nrm(f+w*.5)*.05],[.019,.001],6,smooth=1,cap=False)
    grow(p,(M[0]-1,M[1]),1.22,(.325,.375,.13))
    for x,z,a in((.118,.168,-14),(.206,.205,12),(.288,.143,34)):d=eul((0,a,0))@V(0,-.28,1);p.tube('foot*','claw',[V(x,.036,z)-d*.02,V(x,.034,z)+d*.022,V(x,.028,z)+d*.055],[.03,.027,.002],7,flat=.85,up=(0,1,0),smooth=2,cap=False)
    # head: brows, blunt snout, a mouth full of teeth
    p.skin(.0055,1.5,'head');p.ell('head','face',(0,.83,.045),(.068,.062,.08));p.ell('head','face',(0,.815,.105),(.056,.036,.05));p.ell('head','face',(.03,.856,.108),(.036,.014,.03),(0,0,14),both=True);p.ell('head','face',(0,.82,.145),(.031,.021,.022));p.ell('head','face',(.014,.817,.158),(.012,.009,.009),both=True);p.ell('head','face',(.045,.8,.09),(.03,.024,.045),both=True)
    p.ell('jaw','face',(0,.735,.09),(.054,.024,.056),(8,0,0));p.ell('jaw','face',(.046,.762,.06),(.018,.034,.035),both=True);p.ell('jaw','face',(0,.725,.12),(.036,.02,.032));p.ell('head','maw',(0,.772,.115),(.046,.029,.075),cut=True)
    for i,x in enumerate((.0075,.021,.033,.043)):l=(.02,.034,.022,.026)[i];z=.152-.9*x*x*18;p.tube('head','tooth',[(x,.802,z),(x*1.02,.802-l,z+.004)],[.0072,.001],5,both=True,smooth=1,cap=False);l=(.018,.022,.034,.024)[i];p.tube('jaw','tooth',[(x*1.03,.742,z-.004),(x*1.08,.742+l,z+.004)],[.0072,.001],5,both=True,smooth=1,cap=False)
    p.tube('jaw','claw',[(0,.72,.145),(0,.69,.16),(0,.64,.165)],[.019,.014,.001],6,smooth=2,cap=False);p.tube('head','crest',[(0,.862,.105),(0,.91,.135),(0,.965,.185),(0,1.0,.235)],[.026,.022,.013,.001],6,smooth=2,cap=False)
    p.tube('head','horn',[(.045,.845,.035),(.12,.865,.015),(.2,.85,.035),(.25,.8,.11),(.265,.755,.21)],[.045,.05,.044,.031,.001],8,both=True,smooth=3,cap=False)
    # blades down the back, by pairs, each red at its root and black at its point
    for y,z,h,tx,ty,tz,b in((.68,-.08,.09,.2,.985,-.24,'chest'),(.6,-.09,.08,.22,.78,-.31,'chest'),(.5,-.1,.06,.16,.6,-.29,'hips')):p.sheet(b,'blade',[[(.0,y+h,z+.03),(.01,y,z),(.0,y-h,z+.0)],[(tx*.5,y+h*.85+(ty-y)*.28,z-.05),(tx*.55,y+(ty-y)*.25,z-.09),(tx*.42,y-h*.62+(ty-y)*.2,z-.08)],[(tx,ty,tz),(tx,ty-.004,tz),(tx,ty-.008,tz)]],both=True,thick=.05,step=(4,5),bulge=-.02)
    for i,(y,z,l) in enumerate(((.4,-.2,.085),(.33,-.235,.07),(.26,-.245,.055),(.2,-.23,.04))):p.tube(f'tail{i}','spine',[(.0,y,z+.02),(.028+.0*i,y+.016,z-l*.45),(.05*l/.08,y+.03,z-l)],[.022,.017,.001],5,both=True,smooth=1,cap=False)
    R=_demon;p.coat('minidiablo',torso=R,red=R,ball=_fade(R,skinned('a8380a','641404',k=.6),1,.6,.66),face=R,maw=_fade('1c0404','7c1408',2,.03,.14),tooth=bone('ecdcb0','8a5c30'),claw=bone('e8d8b4','8c6a48'),crest=bone('ecc878','a83c0c'),horn=bone('a89070','5a4230',rings=5),blade=_blade,spine=bone('1c1216','6c1c10'))
    F=visage((0,.842),.068)
    def over(c,o):
        q=c.P;x=abs(q[:,0]);y=q[:,1];t=c.m('torso')*sm(.1,.4,c.N[:,2]);w=.105*sm(.45,.68,y)+.03;r=sm(w,w-.03,x);z=np.where(y<.585,.5+.5*np.sin(y*190+x*30+fbm(q*14)*1.5),fbm(q*V(20,34,20),2)*.9);b=mix(rgb('7c665c')[None],rgb('2c1814')[None],sm(.4,.75,z));b=mix(b,rgb('b8a088')[None],sm(.25,.0,z)*.8);o=mix(o,b,r*t*.92)
        l=c.m('red')*c.N[:,1]*0;ft=c.m('red')*(q[:,2]<-.13)*sm(-.1,.4,q[:,2]*0-c.N[:,2]*-1)*0
        u,v,m=F(c);e=ln(u,v,[(.2,-.05),(.72,.18)],.16,.1)*m;o=mix(o,rgb('240404')[None],sm(.2,.9,ln(u,v,[(.12,-.08),(.85,.26)],.3,.2)*m)*.85);o=mix(o,V(1,.96,.86)[None],ln(u,v,[(.26,.0),(.66,.16)],.11,.06)*m);o=shadeby(o,dab(u,v,.2,-.36,.1,.07)*m,.8);o=shadeby(o,(ln(u,v,[(.15,-.12),(.5,-.2),(.8,-.5)],.05,.03)+ln(u,v,[(.0,.3),(.14,.1),(.1,-.1)],.045,.03)+ln(u,v,[(.3,.42),(.75,.6)],.045,.02))*m,.5);return o
    p.over(over);TW=lambda t,a:wave(t,'tail',4,a,.8)
    p.clip('Idle',2.6,lambda t:both(TW(t,8),dict(hips=(0,0,1.5*S(t),0,.008*S(t),0),chest=(3*S(t),4*S(t),0),head=(-3*S(t),14*S(t),4*S(t+1)),jaw=(5+6*S(2*t),0,0),**{'arm*':lambda s:(5*S(t+s*.6),0,s*(4+4*S(t))),'fore*':lambda s:(-6+6*S(t+1),0,0),'hand*':(8*S(2*t+1),0,0)})))
    p.clip('Run',.66,lambda t:both(TW(t,12),walk2(t,'leg*','arm*',30,24,'shin*',34),dict(root=(6,0,3*S(t),0,.03*abs(S(t)),0),chest=(4,8*S(t),0),head=(-6,-6*S(t),0),jaw=(8+5*S(2*t),0,0),**{'foot*':lambda s:(-10*S(t+(0 if s>0 else PI)),0,0)})));return p
def _demon(c):
    q=c.P;m=fbm(q*9+4,3);e=abs(fbm(q*V(11,6,11)+1,2)-.5);o=mix(rgb('9c2a12')[None],rgb('561006')[None],sm(.42,.72,m));o=mix(o,rgb('c4522a')[None],sm(.52,.3,m)*sm(-.2,.7,c.N[:,1]*.6+c.N[:,2]*.4)*.75);o=shadeby(o,sm(.05,.0,e),.55);return mix(o,rgb('3a0a08')[None],sm(.2,.06,q[:,1])*.35)
def _blade(c):
    v=c.uv[:,1]+.12*(fbm(c.P*16)-.5);o=mix(rgb('a83414')[None],rgb('2a1c20')[None],sm(.3,.78,v));s=abs(fbm(np.stack([c.uv[:,0]*11,c.uv[:,1]*2.5,v*0],-1),2)-.5);o=mix(o,rgb('8c7470')[None],sm(.07,.0,s)*sm(.2,.45,v)*.35);return o*(1-.4*sm(.1,.0,abs(c.uv[:,0]-.5)))[:,None]
@pet
def comp_peddlefeet():
    """a goblin at Cupid's work: wings, a bow with a heart at each end, and nothing to be ashamed of but the grin"""
    p=Pet('comp_peddlefeet',2500,res=130);p.fine(head=2.)
    p.bone('hips',(0,.43,-.03));p.bone('chest',(0,.52,-.01),'hips');p.bone('head',(0,.76,.06),'chest');p.bone('armL',(.12,.67,.0),'chest');p.bone('foreL',(.25,.52,.08),'armL');p.bone('handL',(.31,.4,.2),'foreL');p.bone('armR',(-.12,.67,.0),'chest');p.bone('foreR',(-.3,.58,.0),'armR');p.bone('handR',(-.44,.5,.03),'foreR')
    p.bone('leg*',(.06,.4,-.03),'hips');p.bone('shin*',(.09,.26,-.13),'leg*');p.bone('foot*',(.095,.12,-.2),'shin*');p.bone('wing*',(.035,.62,-.11),'chest');p.bone('tip*',(.2,.78,-.16),'wing*');p.bone('knot',(0,.93,.04),'head')
    p.skin(.009,1.2,'body')
    p.cap('chest','skin',(0,.66,-.01),(0,.5,.0),.1,.078,flat=(0,0,1,.75));p.ell('chest','skin',(.05,.635,.045),(.048,.036,.028),both=True);p.ell('hips','skin',(0,.44,-.02),(.085,.05,.068));p.cap('chest','skin',(0,.68,.01),(0,.78,.055),.045,.04)
    p.ell('armL','skin',(.125,.67,.0),(.05,.048,.05));p.cap('armL','skin',(.13,.665,.0),(.25,.52,.08),.038,.033);p.cap('foreL','skin',(.25,.52,.08),(.31,.41,.19),.04,.032)
    p.ell('armR','skin',(-.125,.67,.0),(.05,.048,.05));p.cap('armR','skin',(-.13,.665,.0),(-.3,.58,.0),.038,.033);p.cap('foreR','skin',(-.3,.58,.0),(-.43,.505,.03),.042,.032)
    p.cap('leg*','skin',(.058,.41,-.03),(.09,.265,-.125),.058,.043);p.cap('shin*','skin',(.09,.265,-.125),(.093,.13,-.195),.042,.036)
    p.skin(.0045,1.3,'hands');p.ell('foot*','skin',(.095,.11,-.198),(.04,.05,.04));p.ell('foot*','skin',(.1,.055,-.165),(.045,.056,.034),(28,0,0))
    for i,x in enumerate((-.033,-.011,.012,.034)):p.run('foot*','skin',[(.1+x*.9,.04,-.15),(.1+x*1.35,.0+.006*i,-.125)],[.017,.015-.001*i]);p.tube('foot*','claw',[(.1+x*1.35,-.0+.006*i,-.118),(.1+x*1.4,-.02+.006*i,-.108)],[.0095,.002],5,smooth=1)
    M=mark(p)
    hand(p,'handR','skin',(.43,.505,.03),(.95,-.3,.2),(-.1,-.9,.3),.058,curl=.55,n=3,fat=1.1,claw='claw',spread=1.6);
    for g in p.groups[-1:]:
        for q in g['l'][-14:]:
            if q['part']=='handR':q['x']=-1
    for h in p.hard[M[1]:]:
        if h['part']=='handR':h['v']=h['v']*(-1,1,1);h['n']=h['n']*(-1,1,1);h['f']=h['f'][:,::-1]
    hand(p,'handL','skin',(.31,.415,.19),(.1,-.75,.65),(-.75,-.45,-.4),.056,curl=1.1,n=3,fat=1.1,claw='claw')
    # vest, belt, kilt, quiver
    p.sheet('chest','vest',[[(.125,.71,.04),(.115,.73,-.03),(.05,.735,-.075),(0,.73,-.085)],[(.1,.6,.085),(.135,.6,-.0),(.09,.6,-.09),(0,.6,-.1)],[(.05,.45,.088),(.11,.45,.02),(.08,.45,-.075),(0,.45,-.09)]],both=True,thick=.018,step=(6,3));p.tube('chest','vest',[(.045,.45,.09),(.062,.55,.093),(.075,.65,.085),(.09,.715,.04)],.013,5,both=True,smooth=2)
    p.lathe('hips','belt',[(.092,-.026),(.108,-.024),(.107,.022),(.09,.027)],(0,.445,-.01),n=16,squash=(1,.86));p.sheet('hips','kilt',hem(.43,.345,.095,.135,.012,.9,5,k=17,cz=-.012),thick=.012,step=(24,3),rim=lambda u:1-.22*abs(np.sin(u*9*PI)))
    for a,s in((0,1.),(.55,.7),(-.55,.7)):p.plate('hips','heart',[(x*.024*s,y*.024*s) for x,y in _HEART],(np.sin(a)*.112,.446,-.01+np.cos(a)*.097),(0,np.degrees(a),0),.01)
    p.tube('chest','quiver',[(-.012,.46,-.105),(-.0,.52,-.125),(.02,.74,-.135),(.022,.76,-.135)],[.028,.036,.042,.043],9,smooth=1);p.tube('chest','grey',[(.02,.735,-.135),(.024,.765,-.135)],[.047,.048],9,smooth=1)
    for x,z,l in((.01,-.125,.09),(.035,-.13,.075),(.022,-.15,.1),(.0,-.145,.07)):o=V(x,.755,z);p.tube('chest','arrow',[o,o+V(.006,l*.5,0),o+V(.01,l,0)],[.006,.011,.009],4,smooth=1);p.tube('chest','red',[o+V(.01,l,0),o+V(.012,l+.02,0)],[.01,.002],4,smooth=1)
    # head: a hatchet of a face
    p.skin(.0055,1.6,'head');p.ell('head','face',(0,.85,.055),(.075,.072,.08));p.ell('head','face',(0,.8,.085),(.062,.05,.062));p.ell('head','face',(0,.752,.115),(.03,.028,.032));p.cap('head','face',(0,.77,.1),(0,.735,.135),.028,.017);p.ell('head','face',(.043,.81,.1),(.03,.022,.032),both=True);p.ell('head','face',(.034,.878,.11),(.034,.012,.024),(0,0,14),both=True)
    p.run('head','face',[(0,.87,.12),(0,.856,.16),(0,.832,.195),(0,.79,.212)],[.017,.0175,.016,.006]);p.ell('head','face',(.017,.818,.165),(.012,.012,.02),both=True);p.ell('head','teeth',(0,.782,.125),(.05,.012,.024),(6,0,0));p.ell('head','face',(0,.765,.125),(.044,.0075,.036))
    p.sheet('head','ear',[[(.065,.9,.045),(.072,.855,.07),(.066,.81,.05)],[(.135,.955,.01),(.145,.875,.035),(.115,.825,.01)],[(.215,.985,-.04),(.217,.965,-.035),(.21,.95,-.04)]],both=True,thick=.016,step=(5,5),bulge=-.022)
    p.tube('knot','vest',[(0,.905,.035),(0,.935,.025),(0,.95,.02)],[.024,.017,.022],7,smooth=1);p.tube('knot','tuft',[(0,.94,.02),(0,.985,.012),(0,1.005,-.03),(0,.985,-.08),(0,.94,-.1)],[.02,.036,.036,.024,.002],7,flat=.85,up=(1,0,0),smooth=2)
    # wings and bow
    for i in range(8):
        a=i/7;an=np.radians(47-72*a);r0=V(.05+.17*(1-a)*.9,.62+.15*(1-a)-.06*a,-.125-.03*(1-a));l=.33*(1-.55*a);d=V(np.cos(an),np.sin(an),-.22);e=r0+d*l;b='tip*' if i<4 else 'wing*';p.tube(b,'feather',[r0-d*.03,r0+d*l*.35,r0+d*l*.75+V(.006,-.004,0),e],[.012,.031,.03,.003],4,both=True,flat=.18,up=(.2,.1,1),smooth=1,cap=False)
    for i in range(5):a=i/4;an=np.radians(40-62*a);r0=V(.045+.14*(1-a),.61+.13*(1-a)-.04*a,-.112-.02*(1-a));d=V(np.cos(an),np.sin(an),-.2);p.tube('wing*','down',[r0,r0+d*.08,r0+d*.17],[.018,.03,.006],4,both=True,flat=.3,up=(.2,.1,1),smooth=1)
    p.tube('wing*','down',[(.02,.57,-.1),(.07,.65,-.12),(.15,.74,-.145),(.23,.79,-.16)],[.02,.024,.02,.012],6,both=True,smooth=2)
    c=V(.335,.385,.245);u=nrm(V(-.42,.12,.9));w=nrm(V(.1,1,.0)-u*(V(.1,1,.0)@u))
    for s in(1,-1):
        p.tube('handL','horn',[c+u*s*.04,c+u*s*.11-w*.022,c+u*s*.2+w*.0,c+u*s*.25+w*.06,c+u*s*.235+w*.115,c+u*s*.2+w*.13],[.02,.026,.024,.019,.012,.002],6,flat=.8,smooth=2);h=c+u*s*.175+w*.105;R=facing(np.cross(u,w));p.hard.append(None);p.hard.pop();p.plate('handL','gold',[((x*.032),(y*.032)) for x,y in _HEART],h,(0,np.degrees(np.arctan2(*np.cross(u,w)[[0,2]])),0),.018)
    p.tube('handL','red',[c-u*.055,c+u*.055],[.017,.017],7,smooth=1);p.kind(gold='glow')
    G=skinned('5c5c0c','2e3006',k=.75,pores=16);p.coat('peddlefeet',skin=G,face=skinned('626612','363a08',k=.4,pores=30),teeth='e8dcb0',claw=bone('d4c890','5a5020'),vest=silk('c4b27c','7a6840','ece0b4',.7),kilt=silk('b4a27c','6c5a3c','dccca0',.8),belt=_ribbed('5c0e12','24060a'),heart=metal('c86c6c','7c2024',k=.4),quiver=_stitched,grey=metal('80888c','30383c'),arrow=wood('8a8040','4c4818'),red=silk('7a0c1c','34040c','a8283c',.6),tuft=_locks('4c0a10','1c0406','84202a',50),
        ear=lambda c:mix(skinned('4e5e14','2c380a',k=.4)(c),rgb('1c2206')[None],sm(.34,.1,abs(c.uv[:,0]-.52))*sm(.95,.4,c.uv[:,1])*sm(.0,.12,c.uv[:,1])*(c.N[:,2]>.0)*.85),feather=quill('8ab4ac','d0eae6','dcf0ee',tip_at=.55),down=quill('b0d0cc','dcf0ee'),horn=silk('b8a860','6a5c28','e0d490',.6),gold=lambda c:mix(rgb('d8c040')[None],rgb('fff490')[None],sm(.3,.7,fbm(c.P*40))))
    F=visage((0,.853),.08)
    def over(c,o):
        q=c.P;u,v,m=F(c);h=c.m('face');o=shadeby(o,(ln(u,v,[(.15,-.1),(.35,-.35),(.72,-.45)],.06,.03)+ln(u,v,[(.0,.48),(.1,.2)],.05,.03)+ln(u,v,[(.35,.42),(.75,.52)],.04,.02)+dab(u,v,.2,-.52,.07,.06)+ln(u,v,[(.62,-.68),(.85,-.45)],.07,.03))*m,.6)
        o=paint_eye(o,c,u,v,m,.45,.03,.25,.14,'8c1c10',white='d8b0a0',lid='100c04',r=.6,pupil=.5,tilt=.22,shade='20280a');o=mix(o,rgb('1c2008')[None],ln(u,v,[(.16,.13),(.5,.32),(.85,.42)],.08,.03)*m*.8)
        t=c.m('teeth');x=q[:,0]+.0;k=abs((x/.0125)%1-.5);o=shadeby(o,t*np.maximum(sm(.36,.46,k),sm(.0022,.0008,abs(q[:,1]-.783+x*x*2))),.85);o=mix(o,rgb('241408')[None],t*sm(.038,.048,abs(x))*.7)
        s=c.m('skin');o=mix(o,rgb('8c1c3c')[None],spot(c,(.185,.625,.05),(.045,.045,.045),both=False)*s*.8);o=shadeby(o,(ln(abs(q[:,0]),q[:,1],[(0,.68),(0,.5)],.004)+ln(abs(q[:,0]),q[:,1],[(0,.6),(.05,.595),(.075,.62)],.004)+ln(abs(q[:,0]),q[:,1],[(0,.55),(.04,.55)],.003))*s*(q[:,2]>.03),.5);return o
    p.over(over);fl=lambda t,a,m:{'wing*':lambda s:(0,s*a*.3*S(t-.5),s*(m+a*S(t))),'tip*':lambda s:(0,0,s*a*.7*S(t-.9)),'knot':(5*S(t-1),0,0)}
    p.clip('Idle',1.5,lambda t:both(fl(t,24,-16),dict(root=(0,0,0,0,.03-.022*S(t),0),chest=(2*S(t),4*S(t),0),head=(-3*S(t+1),9*S(t),5*S(t)),armR=(0,0,6*S(t)),handR=(0,10*S(t+1),8*S(t+.5)),armL=(3*S(t),0,2*S(t)),**{'leg*':lambda s:(6*S(t+s),0,0),'shin*':lambda s:(8*S(t+s*1.2),0,0)})))
    p.clip('Run',.62,lambda t:both(fl(t,34,-10),dict(root=(14,0,0,0,.05-.02*S(t),0),chest=(2*S(t),0,3*S(t)),head=(-12,3*S(t),0),armR=(0,-16,8*S(t)),armL=(-10+4*S(t),0,0),**{'leg*':lambda s:(16+7*S(t+s),0,0),'shin*':lambda s:(12+8*S(t+s),0,0)})));return p
_HEART=[(0,-1.1),(.55,-.5),(1,.05),(1.02,.45),(.78,.8),(.42,.86),(.12,.66),(0,.42),(-.12,.66),(-.42,.86),(-.78,.8),(-1.02,.45),(-1,.05),(-.55,-.5)]
def _ribbed(a,b):
    a,b=rgb(a),rgb(b);return lambda c:mix(a[None]*(.8+.5*fbm(c.P*30))[:,None],b[None],np.maximum(sm(.12,.04,np.minimum(c.uv[:,1]-.12,.88-c.uv[:,1])),.0))
def _stitched(c):
    o=skinned('7c2c14','40100a',k=.6)(c);x=abs(((c.uv[:,0]*2)%1)-.5);v=c.uv[:,1];o=mix(o,rgb('dcd4cc')[None],sm(.09,.06,x)*(abs((v*14+x*3)%1-.5)<.22)*.9);w=abs(((c.uv[:,0]*2)%1)-.0);return mix(o,rgb('d4ccc4')[None],ln((c.uv[:,0]*2)%1,v,[(.75,.3),(.9,.45),(.85,.65),(.95,.8)],.035,.01)*.85)
@pet
def comp_soultrader():
    """an ethereal: white fire bound in grave wrappings, and purple, gilt plate over them"""
    p=Pet('comp_soultrader',3000,res=130);p.fine(head=1.4)
    p.bone('hips',(0,.59,0));p.bone('chest',(0,.66,0),'hips');p.bone('head',(0,.84,.015),'chest');p.bone('arm*',(.12,.79,-.01),'chest');p.bone('fore*',(.215,.62,-.015),'arm*');p.bone('hand*',(.27,.46,.03),'fore*');p.bone('leg*',(.075,.55,0),'hips');p.bone('shin*',(.14,.31,.035),'leg*');p.bone('foot*',(.185,.075,-.015),'shin*');p.chain('cla',[(0,.62,.075),(0,.46,.1),(-.01,.17,.11)],'hips');p.chain('clb',[(0,.62,-.075),(0,.46,-.11),(0,.17,-.14)],'hips');p.chain('ra',[(.17,.73,-.05),(.18,.6,-.08),(.17,.45,-.1)],'chest');p.chain('rb',[(0,.93,-.05),(.05,.9,-.13),(.09,.86,-.22)],'head')
    p.skin(.006,1.5,'body')
    p.cap('chest','wrap',(0,.77,-.005),(0,.66,.0),.105,.075,flat=(0,0,1,.75));p.ell('hips','wrap',(0,.59,.0),(.085,.05,.068));p.cap('chest','wrap',(0,.8,-.005),(0,.86,.01),.042,.038);p.ell('chest','wrap',(.05,.775,.035),(.055,.04,.04),both=True)
    p.cap('leg*','wrap',(.07,.57,.0),(.13,.33,.03),.066,.044);p.cap('shin*','wrap',(.135,.33,.032),(.18,.1,-.02),.044,.034);p.ell('shin*','wrap',(.165,.215,-.012),(.045,.07,.045));p.ell('arm*','wrap',(.125,.79,-.01),(.045,.042,.042));p.cap('arm*','wrap',(.13,.785,-.01),(.21,.63,-.015),.036,.031);p.cap('fore*','wrap',(.215,.62,-.015),(.262,.48,.02),.031,.024)
    p.ell('foot*','foot',(.187,.05,-.015),(.036,.045,.05));p.ell('foot*','foot',(.2,.03,.06),(.042,.032,.075),(8,14,0));p.brick('foot*','foot',(.19,-.05,.03),(.2,.05,.2),cut=True)
    p.skin(.0045,.8,'hands');p.cap('fore*','foot',(.257,.495,.015),(.27,.45,.03),.025,.028);hand(p,'hand*','foot',(.27,.46,.03),(.02,-1,.2),(-.85,-.1,.15),.05,curl=.65,spread=1.4)
    p.skin(.006,.9,'head');p.ell('head','wrap',(0,.925,.012),(.055,.066,.066));p.ell('head','wrap',(0,.89,.04),(.043,.045,.045));p.ell('head','wrap',(0,.922,.07),(.017,.026,.012));p.ell('head','wrap',(0,.94,.06),(.045,.012,.018))
    # what burns through at the joints
    for b,at,r in(('fore*',(.21,.63,-.015),.052),('shin*',(.135,.32,.04),.06)):p.ball(b,'soul',at,(r*.72,r*.85,r*.72),both=True,n=7);p.ball(b,'aura',at,(r*1.9,r*1.9,r*1.9),both=True,n=8)
    p.ball('chest','soul',(-.115,.835,.005),(.035,.05,.035),n=8);p.ball('chest','aura',(-.12,.86,.0),(.11,.12,.11),n=10);p.ball('head','aura',(0,.95,-.02),(.1,.1,.06),n=10)
    # the great lopsided mantle: high at his left, a horn at his right
    A=lambda a,r,y:(np.sin(a)*r,y,np.cos(a)*r*.82)
    T=np.linspace(-1.5,4.0,12);top=[A(a,.085+.075*sm(-1.,1.5,a)*sm(4.2,2.6,a),.815+.12*sm(-.5,1.5,a)*sm(4.0,2.6,a)-.015*S(a*2)) for a in T];mid=[A(a,.125+.05*sm(-.6,1.5,a)*sm(4.2,2.8,a),.815+.03*sm(-.6,1.4,a)*sm(4.4,2.8,a)) for a in T];low=[A(a,.15+.045*sm(-.8,1.5,a)*sm(4.2,2.8,a),.752-.03*S(a*3)+.02*sm(.2,-1.2,a)-.0*a) for a in T]
    p.sheet('chest','mantle',[top,mid,low],thick=.03,step=(20,4),rim=lambda u:1-.12*abs(np.sin(u*4*PI)));p.sheet('arm*','mantle',[[(.12,.835,.06),(.15,.85,.0),(.12,.835,-.07)],[(.185,.8,.065),(.215,.805,-.005),(.185,.8,-.075)],[(.215,.71,.05),(.245,.7,-.01),(.215,.71,-.065)]],both=True,thick=.024,step=(8,5),rim=lambda u:.72+.28*np.sin(u*PI))
    p.tube('chest','rim',[(-.13,.83,.04),(-.15,.9,.02),(-.165,.965,-.01)],[.03,.022,.001],5,flat=.5,smooth=2,cap=False)
    # bracers and greaves, each drawn out to a point behind the joint
    def shell(b,top,bot,c,r0,r1,peak,out,k=.09):
        B=np.linspace(-1.75,1.75,7);C=V(*c);f=lambda y,r,s:[C+V(np.sin(a+out)*r,y+peak*s*np.cos(a)**2*(abs(a)<1.8),np.cos(a+out)*r) for a in B];p.sheet(b,'plate',[f(top,r0,1.),f((top*.55+bot*.45),(r0+r1)/2+.006,.4),f(bot,r1,-.12)],both=True,thick=.024,step=(8,3))
    shell('fore*',.085,-.06,(.255,.525,.0),.066,.038,.08,1.7);shell('shin*',.14,-.135,(.165,.225,-.0),.076,.048,.11,.9)
    # sash and long cloths; loose ends
    p.lathe('hips','sash',[(.082,-.03),(.094,-.024),(.092,.026),(.08,.032)],(0,.63,0),n=14,squash=(1,.82))
    p.sheet('cla+','cloth',[[(-.062,.635,.072),(0,.635,.084),(.062,.635,.072)],[(-.055,.42,.1),(0,.42,.115),(.055,.42,.1)],[(-.03,.16,.105),(-.015,.14,.11),(.0,.16,.105)]],thick=.012,step=(4,7));p.sheet('clb+','cloth',[[(.062,.635,-.075),(0,.635,-.088),(-.062,.635,-.075)],[(.055,.42,-.115),(0,.42,-.13),(-.055,.42,-.115)],[(.02,.15,-.145),(.005,.13,-.15),(-.01,.15,-.145)]],thick=.012,step=(4,7))
    p.sheet('ra+','strip',[[(.165,.75,-.055),(.19,.745,-.05)],[(.185,.62,-.09),(.212,.62,-.085)],[(.16,.5,-.1),(.19,.49,-.095)],[(.165,.42,-.11),(.185,.41,-.105)]],thick=.008,step=(2,9));p.sheet('rb+','strip',[[(-.005,.945,-.05),(.0,.92,-.052)],[(.06,.94,-.13),(.065,.915,-.13)],[(.115,.875,-.22),(.12,.86,-.22)]],thick=.008,step=(2,8))
    p.kind(soul='glow',aura='halo');pl=_scrolled;p.coat('soultrader',wrap=_wrapped,foot=_wrapped2,soul=lambda c:mix(rgb('e8e8ff')[None],rgb('ffffff')[None],sm(.4,.6,fbm(c.P*30))),aura='3a3648',mantle=pl(5,1.6),plate=pl(2.6,2.2),rim=silk('b04a34','5c1c1c','e08c60',.5),sash=silk('7c3430','3c1420','b05c48',.7),cloth=lambda c:mix(silk('7c3034','3c1420','a85048',.8)(c),silk('3c1450','180624','6c2c84',.8)(c),sm(.05,.45,c.uv[:,1])),strip=silk('8c8468','4c4834','b8b090',.8))
    def over(c,o):
        x=abs(c.P[:,0]);y=c.P[:,1];h=(c.m('wrap')*(y>.86)*(c.N[:,2]>.2));k=ln(x,y,[(.012,.925),(.034,.935)],.011,.007)*h;return mix(o,V(1,1,1)[None],k)
    p.over(over);cl=lambda t,a:both({f'cla{i}':(-a*(.5+S(t-i*.8)),0,2*S(t)) for i in range(2)},{f'clb{i}':(a*(.5+S(t-i*.8)),0,2*S(t)) for i in range(2)},wave(t,'ra',2,a*2,.9,0),wave(t,'rb',2,a*2.6,.9,0),wave(t,'rb',2,a*2,.9,1,at=1))
    p.clip('Idle',3.0,lambda t:both(cl(t,4),dict(hips=(0,0,1.5*S(t)),chest=(2*S(t),5*S(t),-1.5*S(t)),head=(-2*S(t),12*S(t),4*S(t+1)),**{'arm*':lambda s:(4*S(t),0,s*(8+3*S(t))),'fore*':(-10+5*S(t+1),0,0),'hand*':(7*S(t+2),0,0)})));striding(p,arm=26,leg=30,secs=.7,extra=lambda t:cl(2*t,9));return p
def _wrapped(c):
    """grave wrappings laid round, askew, white fire in the gaps"""
    q=c.P;n=fbm(q*7+2);s=q[:,1]*17+abs(q[:,0])*3.5*np.sign(np.sin(q[:,1]*9))+n*2.2;k=s-np.floor(s);i=np.floor(s);h=_T_(i);o=mix(rgb('8e866c')[None],rgb('4a4a4a')[None],h*.8);o=o*(.62+.65*sm(.0,.4,k)-.35*sm(.62,.9,k)+.2*fbm(q*V(16,60,16)))[:,None];o=o*.82;g=sm(.69,.74,k)*(h>.22)*sm(.36,.44,fbm(q*9+7));return mix(o,V(1,1,1)[None],g)
def _T_(i):return np.modf(np.abs(np.sin(i*12.9898)*43758.5453))[0]
def _wrapped2(c):q=c.P;s=q[:,1]*26+q[:,2]*12+fbm(q*9)*1.6;k=s-np.floor(s);return mix(rgb('6a685c')[None],rgb('2c3038')[None],_T_(np.floor(s))*.8)*(.6+.6*sm(0,.4,k)-.35*sm(.6,.95,k))[:,None]
def _scrolled(nu,nv):
    """purple enamel, gilt scrolls, a copper rim, by its own u and v"""
    def f(c):
        u,v=c.uv.T;o=mix(rgb('581468')[None],rgb('2a0834')[None],sm(.35,.7,fbm(c.P*16)));a,b=u*nu,v*nv;fl=np.floor(a)%2;x=(a-np.floor(a)-.5)*np.where(fl>0,-1,1);y=b-np.floor(b)-.5;r=np.hypot(x,y);t=np.arctan2(y,x);d=np.abs(((r*2.6-t/(2*PI))+.5)%1-.5);g=sm(.2,.1,d)*sm(.52,.4,r)+ln(x,y,[(.35,-.3),(.5,.0),(.4,.4)],.08,.02);o=shadeby(o,sm(.32,.2,d)*sm(.55,.45,r),.4);o=mix(o,rgb('c4ac74')[None]*(.8+.4*sm(.5,.1,y))[:,None],clip(g,0,1)*.95)
        e=np.minimum(np.minimum(u,1-u)*1.3,np.minimum(v,1-v));o=mix(o,rgb('a8482c')[None],sm(.1,.075,e));o=mix(o,rgb('e8b088')[None],sm(.03,.012,abs(e-.05))*.7);return shadeby(o,sm(.13,.105,e)*sm(.09,.105,e),.7)
    return f
@pet
def comp_thor():
    """a great walking gun platform, very small"""
    p=Pet('comp_thor',900,res=70)
    p.bone('hips',(0,.38,-.03));p.bone('chest',(0,.47,-.05),'hips');p.bone('arm*',(.33,.62,-.13),'chest');p.bone('gun*',(.24,.78,-.03),'chest');p.bone('leg*',(.13,.38,-.03),'hips');p.bone('shin*',(.16,.24,-.0),'leg*');p.bone('foot*',(.17,.1,-.02),'shin*')
    B=lambda b,m,c,s,r=(0,0,0),t=(1,1),bv=.14,l=(0,0),both=True:p.box(b,m,c,s,r,t,bv,both,l)
    # feet, shins, thighs
    B('foot*','dark',(.175,.045,.045),(.155,.045,.215),(0,4,0),(.82,.72),.1,(0,-.03));B('foot*','grey',(.18,.092,-.01),(.105,.03,.12),(0,4,0),(.8,.75));B('foot*','dark',(.18,.022,.2),(.13,.022,.07),(0,4,0),(.9,.5));B('foot*','dark',(.115,.1,-.18),(.045,.1,.03),(-10,0,0),(.8,1.));B('foot*','dark',(.235,.1,-.18),(.045,.1,.03),(-10,0,0),(.8,1.))
    for x in(.1,.175,.25):B('foot*','grey',(x,.075,.15),(.024,.02,.07),(14,4,0))
    B('shin*','trim',(.17,.14,.01),(.125,.035,.12),(0,4,0),(.92,.92));B('shin*','blue',(.17,.21,.005),(.12,.07,.115),(0,4,0),(.78,.74),.22);p.plate('shin*','blue',[(-.06,-.075),(.06,-.075),(.075,.02),(.04,.075),(-.04,.075),(-.075,.02)],(.175,.21,.118),(-10,4,0),.03,both=True);p.lathe('shin*','disc',[(.042,0),(.042,.014),(.028,.02),(.022,.012),(0,.014)],(.268,.235,.0),(0,0,-90),8,both=True);p.lathe('shin*','disc',[(.03,0),(.03,.014),(.018,.016),(0,.01)],(.205,.24,.115),(80,0,0),8,both=True)
    B('leg*','grey',(.145,.33,-.02),(.07,.085,.08),(0,0,0),(.9,.9));B('leg*','dark',(.145,.345,.062),(.045,.05,.015));B('leg*','dark',(.145,.3,-.1),(.05,.06,.02))
    # pelvis with its gold mark
    B('hips','grey',(0,.385,-.02),(.115,.1,.12),(0,0,0),(1.15,1.05),.3,(0,0),False);p.plate('hips','plate',[(-.05,-.1),(.05,-.1),(.085,.03),(.07,.085),(-.07,.085),(-.085,.03)],(0,.38,.112),(4,0,0),.035);p.plate('hips','gold',[(-.026,.02),(0,-.02),(.026,.02)],(0,.41,.135),(4,0,0),.012);B('hips','blue',(0,.3,.09),(.028,.012,.02),both=False);p.plate('hips','gold',[(-.024,.02),(0,-.018),(.024,.02)],(0,.4,-.155),(0,180,0),.012)
    # the hull: broad, its front lip a shallow chevron; a blue dome with a gold arrow
    B('chest','grey',(0,.575,-.05),(.25,.1,.17),(0,0,0),(1.18,1.05),.2,(0,0),False);B('chest','dark',(0,.49,-.03),(.17,.05,.14),(0,0,0),(1.25,1.15),.2,(0,0),False)
    p.plate('chest','plate',[(-.31,-.03),(-.17,-.055),(0,-.09),(.17,-.055),(.31,-.03),(.31,.055),(.17,.045),(0,.08),(-.17,.045),(-.31,.055)],(0,.63,.135),(-8,0,0),.05);p.plate('chest','trim',[(-.31,.03),(-.17,.02),(0,.055),(.17,.02),(.31,.03),(.31,.05),(.17,.042),(0,.078),(-.17,.042),(-.31,.05)],(0,.635,.164),(-8,0,0),.012)
    for x in(.09,.2):B('chest','dark',(x,.56,.13),(.035,.016,.012),(8,0,0))
    p.skin(.012,1.,'dome');p.ell('chest','dome',(0,.7,-.0),(.155,.09,.17));p.brick('chest','dome',(0,.68,-.02),(.15,.04,.17),soft=.03);p.plate('chest','gold',[(-.06,-.016),(-.045,-.022),(0,.012),(.045,-.022),(.06,-.016),(0,.038)],(0,.745,.128),(-48,0,0),.02);B('chest','grey',(0,.735,.115),(.09,.015,.03),(-20,0,0),both=False)
    # spine and engine vents behind
    B('chest','grey',(0,.67,-.23),(.075,.15,.07),(-8,0,0),(.85,.8),.16,(0,0),False)
    for x in(-.03,0,.03):B('chest','dark',(x,.7,-.292),(.009,.1,.012),(-8,0,0),both=False)
    B('chest','trimblue',(.115,.61,-.275),(.032,.07,.025),(-14,18,-14))
    # the shells over his engines, and pipes under
    B('chest','shell',(.285,.7,-.25),(.125,.075,.15),(-26,0,-16),(.72,.7),.42);p.plate('chest','shell',[(-.07,-.09),(.07,-.09),(.1,.0),(.06,.09),(-.06,.09),(-.1,.0)],(.31,.775,-.265),(-112,0,-16),.03,both=True);p.plate('chest','shell',[(-.08,-.05),(.08,-.05),(.1,.02),(.05,.06),(-.05,.06),(-.1,.02)],(.29,.665,-.385),(-10,180,16),.03,both=True)
    for x,y,z in((.3,.56,-.3),(.2,.555,-.31),(.375,.6,-.27)):p.lathe('chest','pipe',[(.036,-.07),(.036,.03),(.044,.034),(.044,.055),(.03,.056),(.026,.045),(0,.045)],(x,y,z),(-118,0,0),6,both=True,crease=25)
    B('chest','dark',(.27,.6,-.2),(.09,.06,.09),(0,0,0))
    # shoulder cannon housings with their flash of white, four barrels
    B('gun*','grey',(.29,.785,-.045),(.085,.055,.13),(0,0,-6),(.85,.9),.2);p.plate('gun*','flash',[(-.12,-.045),(.11,-.05),(.135,.0),(.09,.045),(-.09,.05),(-.13,.01)],(.382,.785,-.045),(0,90,0),.025,both=True)
    p.lathe('gun*','disc',[(.0,.0),(.0,.0)],(.2,.7,0),n=3,both=True) if False else None
    for x,y,z,l in((.31,.84,.0,1.),(.17,.79,.02,.86)):
        d=V(0,.72,.69);o=V(x,y,z);p.tube('gun*','barrel',[o-d*.06*l,o+d*.05*l,o+d*.052*l,o+d*.1*l,o+d*.16*l,o+d*.27*l,o+d*.272*l,o+d*.2*l],[.046*l,.046*l,.036*l,.05*l,.056*l,.05*l,.034*l,.03*l],7,both=True,smooth=1,up=(1,0,0))
    # the arms: a hub, a housing, two long guns each
    p.lathe('arm*','disc',[(.105,-.05),(.108,.02),(.088,.045),(.06,.03),(.045,.045),(.03,.042),(0,.034)],(.4,.61,-.12),(0,0,-90),12,both=True);B('arm*','grey',(.36,.61,-.13),(.05,.075,.08));B('arm*','grey',(.42,.56,.02),(.055,.085,.11),(8,0,12),(1,1),.2)
    M=mark(p);R=(6,-9,32)
    def g(m,x,y,z,sx,sy,sz,t=(1,1),bv=.18,l=(0,0)):B('arm*',m,V(.455,.545,.2)+eul(R)@V(x,y,z),(sx,sy,sz),R,t,bv,l)
    for y,l in((.078,.0),(-.078,.0)):
        g('gunblue',.012,y,.11+l,.062,.058,.19,bv=.3);g('trim',.012,y,.285+l,.066,.063,.03,bv=.25);q=V(.455,.545,.2)+eul(R)@V(.012,y,.31);f=eul(R)@V(0,0,1);p.tube('arm*','dark',[q,q+f*.045,q+f*.047,q+f*.03],[.034,.034,.022,.018],6,both=True,smooth=1)
    g('dark',.0,.0,.1,.045,.03,.17);g('grey',.01,-.0,-.07,.058,.12,.045)
    for i in range(5):g('grey',.045,.0,.0+i*.05,.006,.022,.012,bv=.05)
    g('white',.012,-.137,.13,.05,.006,.1,bv=.05);g('trim',.012,.0,.297,.05,.1,.018);grow(p,M,1.14,(.4,.6,-.05),(.03,.0,.0))
    dk=metal('2a2c2c','0e0f0f',k=.6);gy=metal('484c4a','1a1c1c',k=.6);bl=_hull('1a2c84','0a1240');p.coat('minithor',grey=gy,dark=dk,plate=metal('3c4040','16181a',k=.5),trim=metal('666c6c','2a2e2e',k=.7),blue=_hull('1e2a54','0c1228','55648c'),dome=_hull('142254','080e28','3c5088'),shell=_hull('161a5c','08082a','4450a0'),gunblue=_hull('14225c','070c28','3a54a0'),trimblue=_lined('143a84','0a1c48','5c6468',w=.16,rim='c0d0e0'),gold=metal('b0882c','5c4010',k=.4),disc=_ringed,pipe=metal('4a4c44','161814',k=.7),barrel=_barrel,flash=_flash,white=_lined('143c88','0a1c50','80888c',w=.2,rim='ffffff'))
    st=lambda t,a:{'gun*':lambda s:(a*S(t+s*.4),0,0)}
    p.clip('Idle',3.2,lambda t:both(st(t,2.5),dict(hips=(0,0,0,0,-.006+.006*S(t),0),chest=(1*S(t),7*S(t),0),**{'arm*':lambda s:(3*S(t+s*1.1),0,0)})))
    p.clip('Run',1.0,lambda t:both(st(2*t,2),walk2(t,'leg*',None,22,0,'shin*',26),dict(root=(2,0,3.5*S(t),0,.03*abs(S(t)),0),chest=(2*S(2*t+1),5*S(t),-2*S(t)),**{'foot*':lambda s:(-22*S(t+(0 if s>0 else PI))*.7-10*max(0,S(t+(0 if s>0 else PI)+PI/2)),0,0),'arm*':lambda s:(-5*S(t+(0 if s>0 else PI)),0,0)})));return p
def _hull(a,b,l='5a72d8',n=4.2):
    """painted armour: broad panels with seams, a rubbed light edge, soot"""
    A,b,l=rgb(a),rgb(b),rgb(l)
    def f(c):
        q=c.P*n+.31;d=cells(q);i=cells(q,'id');o=A[None]*(.82+.4*i)[:,None];o=mix(o,b[None],sm(.4,.75,fbm(c.P*8+3,3))*.75);o=mix(o,l[None],sm(.0,.9,c.N[:,1])*.3+.3*sm(.12,.07,d));o=mix(o,b[None]*.5,sm(.055,.03,d)*.9);e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(c.uv[:,1],1-c.uv[:,1]));return mix(o,l[None]*1.25,sm(.06,.02,e)*.7*c.flat)
    return f
def _ringed(c):v=c.uv[:,1];o=metal('505454','1c1e1e',k=.6)(c);return shadeby(mix(o,rgb('a0a6a4')[None],sm(.05,.02,abs(((v*4)%1)-.5))*.5),sm(.06,.03,abs(((v*4+.25)%1)-.5)),.7)
def _barrel(c):v=c.uv[:,1];o=metal('2a2824','0c0b0a',k=.6)(c);o=mix(o,rgb('8a6c28')[None],sm(.022,.012,abs(v-.52))+sm(.018,.01,abs(v-.38))*.6);return o*(1-.85*sm(.88,.92,v))[:,None]
def _flash(c):
    u,v=c.uv.T;o=_hull('1a4cb8','0c2464','6a9cf0')(c);z=ln(u,v,[(.1,.35),(.45,.6),(.42,.4),(.62,.68),(.6,.45),(.92,.7)],.11,.03);o=mix(o,rgb('f0f8ff')[None],z);e=np.minimum(np.minimum(u,1-u)*1.6,np.minimum(v,1-v));return mix(o,metal('5c6262','24282a')(c),sm(.12,.09,e))
@pet
def comp_oracle():
    """the Oracles' young hydra-of-the-deep: all mouth, needle teeth and trailing barbels"""
    p=Pet('comp_oracle',3200,res=130);p.fine(head=1.35)
    p.bone('hips',(0,.33,-.06));p.bone('chest',(0,.45,-.03),'hips');p.bone('head',(0,.62,-.06),'chest');p.bone('jaw',(0,.5,-.02),'chest');p.bone('ear*',(.13,.72,-.08),'head');p.bone('arm*',(.12,.33,.06),'chest');p.bone('hand*',(.1,.23,.17),'arm*');p.bone('leg*',(.15,.29,-.08),'hips');p.bone('shin*',(.25,.17,.0),'leg*');p.bone('foot*',(.27,.05,-.09),'shin*')
    T=[(0,.3,-.16),(-.02,.23,-.28),(-.08,.17,-.4),(-.17,.13,-.51),(-.28,.13,-.6),(-.38,.18,-.66)];p.chain('tail',T,'hips')
    for i,(x,z) in enumerate(((.115,.3),(.158,.17))):p.chain('b'+'xy'[i]+'*',[(x,.66,z),(x+.015,.52,z+.01),(x+.02,.4,z-.0),(x+.02,.28,z-.01)],'head')
    p.skin(.012,1.5,'body')
    p.cap('chest','back',(0,.62,-.1),(0,.36,-.06),.13,.13,flat=(1,0,0,.95));p.ell('hips','back',(0,.3,-.08),(.145,.11,.14));p.ell('chest','belly',(0,.43,.1),(.125,.13,.13));p.ell('chest','belly',(0,.35,.08),(.11,.1,.1));p.ell('chest','belly',(0,.31,.03),(.1,.09,.1))
    p.run('tail+','tail',T,[.1,.082,.062,.046,.032,.012])
    p.cap('leg*','leg',(.13,.28,-.07),(.235,.18,.0),.088,.068);p.cap('shin*','leg',(.235,.18,.0),(.265,.06,-.1),.062,.046);p.cap('arm*','limb',(.11,.33,.07),(.135,.26,.12),.042,.036);p.cap('arm*','limb',(.135,.26,.12),(.095,.215,.18),.036,.034)
    p.skin(.006,1.1,'feet');p.ell('foot*','limb',(.275,.04,-.08),(.05,.04,.075))
    for x,z,b in((.21,.24,1),(.31,.27,1),(.42,.2,1)):
        q=V(x,.022,z);o=V(.275,.035,-.05);p.run('foot*','limb',[o,o*.45+q*.55+V(0,.012,0),q],[.04,.03,.022]);d=nrm((q-o)*(1,.2,1));p.tube('foot*','claw',[q+V(0,.006,0)-d*.005,q+d*.035+V(0,.004,0),q+d*.07-V(0,.012,0)],[.016,.012,.002],5,smooth=1,cap=False)
    p.sheet('foot*','web',[[(.24,.022,-.0),(.29,.024,-.0),(.34,.022,-.02)],[(.225,.014,.12),(.305,.016,.13),(.385,.014,.1)],[(.215,.01,.2),(.31,.012,.22),(.41,.01,.17)]],both=True,thick=.016,step=(8,3),rim=lambda u:1-.35*abs(np.sin(u*2*PI)))
    hand(p,'hand*','limb',(.095,.225,.175),(-.1,-.85,.35),(-.4,.1,-.8),.046,curl=.8,n=3,fat=1.15,claw='claw',thumb=-1)
    # the head: a long upper jaw over a scoop of a lower
    H,M1=mark(p);p.skin(.009,1.7,'head');p.ell('head','back',(0,.685,-.07),(.135,.12,.15));p.cap('head','crown',(0,.72,-.02),(0,.69,.22),.115,.08,flat=(0,1,0,.62));p.ell('head','crown',(0,.68,.24),(.115,.042,.09));p.ell('head','lip',(.095,.665,.15),(.045,.026,.14),(6,14,0),both=True);p.ell('head','lip',(0,.652,.315),(.09,.021,.03));p.ell('head','crown',(.085,.755,.13),(.035,.022,.06),(8,18,-14),both=True);p.ell('head','crown',(0,.75,.1),(.03,.03,.14))
    p.ell('head','lip',(.125,.58,.0),(.028,.09,.045),(-18,0,0),both=True)
    p.ell('jaw','belly',(0,.505,.12),(.118,.05,.15),(-4,0,0));p.ell('jaw','belly',(0,.52,.27),(.105,.036,.08),(-10,0,0));p.ell('jaw','belly',(0,.46,.07),(.115,.08,.11))
    p.ell('jaw','jawrim',(.108,.548,.15),(.022,.02,.15),(-3,6,0),both=True);p.ell('jaw','jawrim',(0,.555,.335),(.085,.019,.022));p.ell('jaw','jawrim',(.075,.553,.3),(.032,.019,.045),(0,-42,0),both=True)
    p.ell('head','maw',(0,.605,.14),(.105,.052,.25),(3,0,0),cut=True)
    p.ell('jaw','tongue',(0,.553,.14),(.07,.02,.16),(-3,0,0))
    # needles, long at the front
    p.ball('chest','maw',(0,.6,.03),(.112,.085,.12),n=10);p.ell('jaw','belly',(0,.44,.13),(.095,.08,.09)) if False else None;M=(H,M1)
    for i,(x,z,l) in enumerate(((.012,.326,.075),(.034,.322,.09),(.056,.312,.07),(.077,.296,.085),(.094,.272,.06),(.104,.235,.04),(.11,.195,.045),(.116,.155,.03),(.12,.115,.035))):p.tube('head','tooth',[(x,.662,z),(x*1.02,.662-l*.5,z+.012),(x*1.03,.662-l,z+.006)],[.0105 if l>.05 else .009,.008,.001],4,both=True,smooth=1,cap=False)
    for i,(x,z,l) in enumerate(((.0,.348,.075),(.023,.346,.06),(.046,.34,.085),(.068,.325,.065),(.088,.3,.075),(.102,.26,.045),(.108,.215,.035),(.112,.17,.03))):p.tube('jaw','tooth',[(x,.552,z),(x*1.05,.552+l*.5,z+.016),(x*1.08,.552+l,z+.008)],[.0105 if l>.05 else .009,.008,.001],4,both=x>0,smooth=1,cap=False)
    p.ball('head','eye',(.06,.735,.14),(.036,.026,.02),look=(.72,.25,.62),both=True,sit=.8,n=10)
    for i,(x,z) in enumerate(((.115,.3),(.158,.17))):
        P=[(x-.02,.675,z-.01),(x+.006,.668,z+.006),(x+.015,.6,z+.012),(x+.016,.48,z+.01),(x+.02,.36,z-.0),(x+.022,.27,z-.01)];b='b'+'xy'[i]+'*';p.tube(b+'+','barbel',P,[.013,.0135,.011,.011,.016,.006],6,both=True,smooth=2)
        for y,a in((.43,1),(.385,-1),(.34,1)):p.tube(b[:-1]+'2*' if y<.4 else b[:-1]+'1*','barb',[(x+.018,y,z),(x+.018+a*.03,y+.012,z+.012),(x+.018+a*.045,y+.035,z+.012)],[.021,.018,.001],5,both=True,flat=.6,smooth=1,cap=False)
    # fins: a great one at each cheek, four down the spine
    p.sheet('ear*','fin',[[(.11,.77,.02),(.125,.69,-.03),(.12,.6,-.07)],[(.215,.835,-.05),(.225,.74,-.1),(.19,.64,-.13)],[(.36,.93,-.18),(.33,.83,-.2),(.25,.71,-.2)]],both=True,thick=.022,step=(9,4),rim=lambda u:1-.16*abs(np.sin(u*3*PI)))
    for b,y,z,l,h in(('head',.79,-.06,.16,.05),('head',.7,-.19,.17,.055),('chest',.58,-.215,.14,.05),('chest',.47,-.2,.1,.045)):p.sheet(b,'fin',[[(0,y+h,z+.05),(0,y,z),(0,y-h,z+.02)],[(0,y+h*1.1+l*.12,z-l*.4),(0,y+l*.1,z-l*.5),(0,y-h*.5+l*.05,z-l*.4)],[(0,y+h*.9+l*.28,z-l),(0,y+h*.5+l*.25,z-l),(0,y+h*.2+l*.2,z-l*.92)]],thick=.03,step=(4,3))
    o=V(0,.6,-.1);grow(p,M,1.26,o,(0,.0,.02))
    for i,(n,q,k) in enumerate(p.bones):
        if n in('head','jaw') or n[:3]=='ear' or n[:2] in('bx','by'):p.bones[i]=(n,(q-o)*1.26+o+V(0,0,.02),k)
    S1=_seascale('1e1f34','0c0b16','3a4460');p.coat('oraclehatchling',back=S1,tail=_undertail(S1),leg=S1,limb=skinned('2c3450','14162c',k=.5,under='34586a',at=.0),web=_webbed('1c2c4c','101830','2a4868',2),claw=bone('b08c4c','4c3418'),belly=_maw_belly,crown=skinned('4c3c50','201a3c',k=.8,pores=22),lip=skinned('262048','100c28',k=.5),jawrim=skinned('3c3c78','1c1c4c',k=.4),maw='120616',tongue=silk('0c6c74','043840','20a0a0',.6),tooth=bone('c4a868','6c4c24'),eye=_mottled,barbel=silk('342464','140c30','5c4c94',.6),barb=bone('a88844','4c3414'),fin=_webbed('1c4a70','2c2058','141430',3))
    def over(c,o):
        q=c.P;x=abs(q[:,0]);h=c.m('crown');o=mix(o,rgb('8a7a3c')[None],(dab(x,q[:,1],0,.79,.035,.05,.9)+dab(x,q[:,1],0,.71,.04,.02,.8)*(q[:,2]>.2))*h*sm(.2,.5,fbm(q*30))*.8);o=mix(o,rgb('120e30')[None],spot(c,(.082,.74,.16),(.045,.04,.055),soft=.8)*h*.85);o=shadeby(o,ln(q[:,2],x,[(.29,.03),(.31,.045)],.007)*h*.8,.7);return shadeby(o,sm(.12,.02,abs(((q[:,2]*13+fbm(q*10)*.8)%1)-.5))*h*(q[:,1]>.73),.35)
    p.over(over)
    m=lambda t,a:both(wave(t,'tail',5,a,.7),wave(t,'bx*',3,a*.8,.6,0),wave(t+1,'by*',3,a*.8,.6,0),{'ear*':lambda s:(0,s*a*1.2*S(t),s*a*S(t+.5))})
    p.clip('Idle',2.8,lambda t:both(m(t,7),dict(hips=(0,0,1*S(t),0,.006*S(t),0),chest=(2*S(t),4*S(t),0),head=(-3*S(t)+3*S(2*t),7*S(t),0),jaw=(-1+4*S(t+1),3*S(t),0),**{'arm*':lambda s:(8*S(t+s),0,0),'hand*':(10*S(2*t),0,0)})))
    p.clip('Run',.6,lambda t:both(m(t,11),walk2(t,'leg*',None,30,0,'shin*',32),dict(root=(4,0,5*S(t),0,.03*abs(S(t+.4)),0),chest=(3*S(2*t),7*S(t),0),head=(-3*S(2*t),-5*S(t),0),jaw=(3+5*S(2*t),0,0),**{'foot*':lambda s:(-16*S(t+(0 if s>0 else PI)),0,0),'arm*':lambda s:(12*S(2*t+s),0,0)})));return p
def _seascale(a,b,l,n=12.):
    """broad lapped plates like roof slates, wavy at their lower edge"""
    a,b,l=rgb(a),rgb(b),rgb(l)
    def f(c):
        q=c.P;th=np.arctan2(q[:,0],-(q[:,2])+.25)*8;s=(q[:,1]*.9+q[:,2]*.75*np.sign(q[:,2]*0+1)*sm(.42,.3,q[:,1])*.9)*n*1.25+.22*np.sin(th*2.2)+fbm(q*6)*.5;k=s-np.floor(s);o=mix(a[None],l[None],sm(.25,.0,abs(k-.3))*.6);o=mix(o,b[None],sm(.72,.97,k)+sm(.1,.0,k)*.7);return o*(.8+.4*fbm(q*26))[:,None]
    return f
def _undertail(f):
    def g(c):
        o=f(c);v=c.uv[:,1];r=abs((v*13)%1-.5);u=silk('5c4a78','342854','8c7aa8',.6)(c)*(.65+.4*sm(.08,.2,r))[:,None];k=sm(.02,-.18,c.N[:,1]+.0);return mix(mix(o,u,k),rgb('1c7c94')[None],sm(.1,.0,abs(c.N[:,1]+.06))*.55)
    return g
def _maw_belly(c):
    q=c.P;x=abs(q[:,0]);o=mix(rgb('7a70a4')[None],rgb('a47cac')[None],sm(.35,.65,fbm(q*7+1)));o=mix(o,rgb('4c86a0')[None],sm(.4,.28,q[:,1])*.7);w=q[:,1]*26-x*22;r=abs((w)%1-.5);o=shadeby(o,sm(.12,.0,r)*sm(.1,.03,x)*.6+sm(.55,.8,fbm(q*22))*.4,.5);o=mix(o,rgb('3cc4bc')[None],np.maximum(sm(.012,.003,x)*sm(.0,.3,c.N[:,2]),sm(.1,.02,abs((w+.2)%1-.5))*sm(.05,.01,x)*.5)*sm(.52,.45,q[:,1]));return mix(o,rgb('2a2450')[None],sm(.0,-.5,c.N[:,2])*.6)
def _mottled(c):
    z=c.L[:,2];o=mix(rgb('4ca858')[None],rgb('b0f0a0')[None],sm(.35,.65,fbm(c.L*7+3)));o=mix(o,rgb('1c4c28')[None],sm(.12,.02,cells(c.L*5))*.6);o=mix(o,rgb('0c2010')[None],sm(.5,.25,z));k=sm(.1,.04,abs(c.L[:,0]+.03))*sm(.7,.5,abs(c.L[:,1]));o=mix(o,rgb('0a180c')[None],k);return mix(o,V(1,1,1)[None],sm(.2,.1,np.hypot(c.L[:,0]-.25,c.L[:,1]-.35))*(z>0))
@pet
def comp_wolvar():
    """a wolvar pup, all shoulders, claws and temper"""
    p=Pet('comp_wolvar',2900,res=130);p.fine(head=1.7)
    p.bone('hips',(0,.42,-.06));p.bone('chest',(0,.54,-.04),'hips');p.bone('head',(0,.78,.12),'chest');p.bone('jaw',(0,.755,.17),'head');p.bone('arm*',(.23,.74,-.02),'chest');p.bone('fore*',(.37,.55,.02),'arm*');p.bone('hand*',(.41,.38,.12),'fore*');p.bone('leg*',(.12,.36,-.04),'hips');p.bone('shin*',(.18,.21,.01),'leg*');p.bone('foot*',(.19,.08,-.02),'shin*')
    T=[(0,.38,-.16),(0,.37,-.28),(0,.35,-.42),(0,.33,-.56),(0,.32,-.72)];p.chain('tail',T,'hips')
    p.skin(.014,1.4,'body')
    p.ell('chest','hide',(0,.68,-.03),(.2,.15,.15));p.ell('chest','hide',(.075,.65,.075),(.09,.075,.06),both=True);p.cap('chest','hide',(0,.62,-.02),(0,.46,-.04),.15,.13,flat=(0,0,1,.85));p.ell('chest','mane',(0,.78,.02),(.15,.11,.13));p.ell('hips','short',(0,.39,-.05),(.155,.08,.125))
    p.cap('leg*','short',(.115,.37,-.04),(.155,.29,-.01),.1,.098);p.cap('leg*','furd',(.155,.29,-.01),(.18,.2,.01),.085,.075);p.cap('shin*','furd',(.18,.2,.01),(.19,.08,-.01),.077,.07);p.cap('shin*','band',(.182,.19,.012),(.187,.145,.008),.08,.082)
    p.cap('arm*','hide',(.235,.74,-.02),(.36,.57,.015),.082,.072);p.cap('fore*','furd',(.36,.565,.015),(.41,.42,.095),.086,.066);p.cap('arm*','band',(.305,.645,.0),(.33,.61,.007),.081,.08)
    p.run('tail+','tail',T,[.038,.075,.1,.1,.03])
    p.skin(.007,1.2,'feet');p.brick('foot*','furd',(.2,.045,.02),(.085,.045,.11),(0,8,0),.04)
    for i,x in enumerate((-.06,-.02,.02,.06)):p.ell('foot*','furd',(.215+x,.032,.13-.01*abs(i-1.5)),(.024,.03,.035))
    for x in(-.06,-.02,.02,.06):p.tube('foot*','claw',[(.215+x,.03,.15),(.217+x,.026,.18),(.218+x,.006,.196)],[.014,.011,.002],5,both=True,smooth=1,cap=False)
    p.skin(.006,1.1,'hands');p.cap('fore*','band',(.405,.44,.085),(.412,.415,.1),.056,.058);hand(p,'hand*','furd',(.41,.4,.105),(.0,-.8,.6),(-.85,-.25,.1),.082,curl=.55,n=4,fat=1.05,claw='claw',spread=1.3)
    # ragged tufts, belt of rope and teeth, collar of fangs
    for a in np.linspace(-2.6,2.6,7):p.tube('fore*','furd',[V(.37,.53,.02)+V(np.sin(a)*.06,.02,np.cos(a)*.06),V(.365,.55,.01)+V(np.sin(a)*.11,.04,np.cos(a)*.11),V(.355,.59,.0)+V(np.sin(a)*.125,.055,np.cos(a)*.125)],[.035,.024,.002],5,both=True,flat=.6,smooth=1,cap=False)
    for i in range(9):
        a=i/8;p.tube('head' if i<5 else 'chest','mane',[V((-1)**i*.02,.93-.0*a-.07*max(0,a-.4),.2-.34*a),V((-1)**i*.03,.975-.11*max(0,a-.4),.165-.36*a),V((-1)**i*.035,.99-.15*max(0,a-.4),.11-.37*a)],[.045,.032,.002],5,flat=.7,smooth=1,cap=False)
    p.tube('hips','rope',ring((0,.465,-.045),.155,.13,16,-3),.02,6,cap=False,smooth=1)
    for a in(-2.9,-2.5,-2.1,2.1,2.5,2.9,.5,-.5,1.0,-1.0):q=V(np.sin(a)*.162,.465,-.045+np.cos(a)*.137);p.tube('hips','fang',[q,q+V(np.sin(a)*.018,.03,np.cos(a)*.018),q+V(np.sin(a)*.012,.06,np.cos(a)*.012)],[.012,.01,.001],5,smooth=1,cap=False)
    p.tube('chest','rope',[(-.17,.8,.07),(-.12,.69,.15),(0,.62,.165),(.12,.69,.15),(.17,.8,.07)],.009,5,smooth=3)
    for x,y,z,l in((0,.62,.17,.07),(.055,.635,.166,.065),(.105,.67,.158,.075),(.145,.725,.13,.06)):p.tube('chest','fang',[(x,y,z),(x*1.02,y-l*.5,z+.012),(x*.98,y-l,z+.004)],[.0125,.011,.001],5,both=x>0,smooth=1,cap=False)
    # patched hide pads, standing up by his ears
    A=np.linspace(-1.5,1.5,5);f=lambda r,x,y,z0,k:[(x+k*(1-np.cos(a))*.0,y-.25*r*(1-np.cos(a)),z0+np.sin(a)*r) for a in A]
    p.sheet('arm*','pad',[f(.09,.19,.985,.0,0),f(.135,.25,.96,-.0,0),f(.15,.325,.9,-.0,0),f(.135,.37,.79,-.0,0),f(.115,.37,.72,.0,0)],both=True,thick=.05,step=(7,6),bulge=.02)
    p.sheet('arm*','pad',[[(.18,1.01,.0),(.195,.93,.09),(.195,.83,.12)],[(.27,.95,.05),(.285,.87,.125),(.27,.77,.14)],[(.35,.87,.06),(.36,.8,.115),(.34,.71,.115)]],both=True,thick=.04,step=(4,4))
    # the head
    p.skin(.009,1.6,'head');p.ell('head','face',(0,.835,.16),(.13,.105,.13));p.ell('head','face',(0,.86,.21),(.1,.06,.09));p.ell('head','face',(.085,.8,.18),(.055,.065,.07),both=True);p.cap('head','face',(0,.82,.24),(0,.795,.36),.07,.044);p.ell('head','face',(.028,.782,.35),(.032,.026,.04),both=True);p.ell('head','face',(.05,.872,.255),(.045,.018,.03),(0,0,14),both=True);p.ell('head','nose',(0,.822,.395),(.03,.022,.018))
    p.ell('jaw','jawf',(0,.685,.235),(.062,.03,.095),(26,0,0));p.ell('jaw','jawf',(0,.655,.3),(.045,.026,.035),(26,0,0));p.ell('jaw','jawf',(.06,.735,.19),(.025,.05,.045),(20,0,0),both=True);p.ell('head','maw',(0,.735,.28),(.054,.045,.12),(14,0,0),cut=True);p.ell('jaw','tongue',(0,.705,.255),(.032,.014,.08),(26,0,0))
    p.ell('head','ear',(.105,.93,.12),(.032,.04,.02),(0,20,-24),both=True)
    for x,z,l in((.014,.382,.028),(.038,.37,.055),(.05,.33,.032),(.054,.29,.028)):p.tube('head','fang',[(x,.768,z),(x*1.04,.768-l,z+.004)],[.0105,.001],5,both=True,smooth=1,cap=False)
    for x,y,z,l in((.012,.672,.325,.028),(.033,.675,.315,.055),(.045,.69,.275,.03),(.05,.71,.235,.028)):p.tube('jaw','fang',[(x,y,z),(x*1.04,y+l,z+.012)],[.0105,.001],5,both=True,smooth=1,cap=False)
    D=fur('2a1c14','100a08',k=.6);H=fur('6c4a30','38241a',under='7c5a40',k=.6);p.coat('wolvarpup',hide=H,furd=fur('422c20','1c120c',k=.7),mane=fur('140e0e','060404','241c1c'),face=D,jawf=fur('463224','1c120c',k=.6),short=_patched,band=_locks('a88c60','5c4428','d0b888',26,0),tail=_ringtail,claw=bone('2c241e','0c0a0a'),fang=bone('e8dcb0','a08850'),rope=silk('8c7434','40300c','c4ac64',.8),pad=_hidepad,nose='14100e',maw='240806',tongue=silk('c43818','7c1408','f06838',.6),ear=fur('1c1412'))
    F=visage((0,.845),.13)
    def over(c,o):
        u,v,m=F(c);h=c.m('face');q=c.P;n=fbm(q*V(40,14,40));tan=fur('a08468','6a4e38',k=.5)(c);pale=fur('c4b098','8c745c',k=.4)(c)
        o=mix(o,tan,clip(ln(u,v,[(.05,.2),(.35,.42),(.75,.36),(.98,.05)],.13,.09)+ln(u,v,[(.0,.55),(.0,.3)],.13,.1)*.8,0,1)*m*(.6+.6*n));o=mix(o,pale,clip(ln(u,v,[(.95,-.1),(.88,-.45),(.6,-.62)],.13,.12)+dab(u,v,.2,-.42,.17,.15,.6)*(q[:,2]>.28),0,1)*m*(.55+.7*n));o=mix(o,rgb('100a0a')[None],ln(u,v,[(.0,-.08),(.3,.04),(.72,.05),(.8,-.2)],.12,.1)*m*.9)
        o=mix(o,V(1,1,.8)[None],ln(u,v,[(.27,.0),(.47,.09)],.045,.02)*m);b=c.m('hide')*sm(.0,.5,c.N[:,2]);o=mix(o,fur('a07c58','6c4c32',k=.4)(c),b*dab(q[:,0],q[:,1],0,.6,.16,.16,.9)*.85);o=shadeby(o,(ln(abs(q[:,0]),q[:,1],[(0,.68),(0,.48)],.006)+ln(abs(q[:,0]),q[:,1],[(0,.61),(.09,.6),(.14,.65)],.006)+ln(abs(q[:,0]),q[:,1],[(0,.55),(.06,.55)],.005))*b,.45);bk=c.m('hide')*sm(.0,-.5,c.N[:,2]);o=mix(o,rgb('140e0c')[None],bk*sm(.0,1,sm(.06,.02,abs(q[:,0]))*sm(.5,.62,q[:,1])+sm(.7,.8,q[:,1]))*.8);return o
    p.over(over);tw=lambda t,a:both(wave(t,'tail',4,a,.8),wave(t,'tail',4,a*.4,.8,0))
    p.clip('Idle',2.5,lambda t:both(tw(t,9),dict(hips=(0,0,1.5*S(t),0,.006*S(t),0),chest=(3*S(t),4*S(t),0),head=(-3*S(t),10*S(t+.4),4*S(t+1)),jaw=(9+6*S(2*t),0,0),**{'arm*':lambda s:(-10+5*S(t+s*.7),0,s*(1+4*S(t))),'fore*':lambda s:(-6+5*S(t+1),0,0),'hand*':(9*S(2*t+1),0,0)})))
    p.clip('Run',.6,lambda t:both(tw(t,12),walk2(t,'leg*','arm*',30,28,'shin*',34),dict(root=(9,0,4*S(t),0,.035*abs(S(t)),0),chest=(4,9*S(t),0),head=(-10,-7*S(t),0),jaw=(9+5*S(2*t),0,0),**{'foot*':lambda s:(-12*S(t+(0 if s>0 else PI)),0,0)})));return p
def _patched(c):
    q=c.P;o=silk('263018','0e1408','44502c',.9)(c);x=abs(q[:,0]);s=np.maximum(ln(x,q[:,1],[(.0,.36),(.09,.4),(.17,.37)],.006),ln(x,q[:,1],[(.05,.31),(.14,.33)],.005));o=shadeby(o,s,.7);d=(abs((x*46+q[:,1]*20)%1-.5)<.2)*ln(x,q[:,1],[(.0,.375),(.09,.415),(.17,.385)],.013);return mix(o,rgb('7c7c50')[None],d*.8)
def _ringtail(c):
    v=c.uv[:,1];n=.12*(fbm(c.P*V(60,60,9))-.5)*2;w=v+n;o=fur('33211a','120a08',k=.7,way=(0,0,1))(c);o=mix(o,fur('6c4a30','3a2416',k=.6,way=(0,0,1))(c),sm(.3,.4,w)*sm(.55,.48,w));o=mix(o,fur('d0c0a8','94806a',k=.5,way=(0,0,1))(c),sm(.5,.57,w)*sm(.76,.69,w));return mix(o,fur('1c1210','080404',way=(0,0,1))(c),sm(.76,.84,w))
def _hidepad(c):
    q=c.P;x=abs(q[:,0]);o=skinned('66481a','38240a',k=.8,pores=16)(c);k=cells(V(1,1,1)*np.stack([x,q[:,1],q[:,2]],-1)*4.6+.4);i=cells(np.stack([x,q[:,1],q[:,2]],-1)*4.6+.4,'id');o=mix(o,skinned('665a2c','3a3410',k=.7,pores=16)(c),sm(.45,.5,i));o=mix(o,rgb('5c3810')[None],sm(.7,.75,i)*.6);o=shadeby(o,sm(.045,.015,k),.75);st=sm(.1,.075,k)*(abs((q[:,1]*15+q[:,2]*13)%1-.5)<.1);o=mix(o,rgb('b8a878')[None],st*.8);e=np.minimum(c.uv[:,1],1-c.uv[:,1]);return mix(o,rgb('3c2408')[None],sm(.09,.03,np.minimum(e,np.minimum(c.uv[:,0],1-c.uv[:,0])))*.75)
@pet
def comp_marionette():
    """bones that dance: a stooped, spined skeleton in a great black hat"""
    p=Pet('comp_marionette',1300,res=100);p.fine(head=2.4)
    p.bone('hips',(0,.53,-.05));p.bone('chest',(0,.61,-.08),'hips');p.bone('head',(0,.8,.075),'chest');p.bone('jaw',(0,.805,.085),'head');p.bone('arm*',(.12,.74,.015),'chest');p.bone('fore*',(.175,.545,.045),'arm*');p.bone('hand*',(.195,.37,.12),'fore*');p.bone('leg*',(.06,.5,-.03),'hips');p.bone('shin*',(.11,.3,.055),'leg*');p.bone('foot*',(.125,.055,-.03),'shin*');p.chain('cla',[(0,.55,.03),(0,.45,.05),(0,.33,.06)],'hips');p.chain('clb',[(0,.55,-.09),(0,.45,-.13),(0,.33,-.15)],'hips');p.bone('hat',(0,.9,.07),'head')
    def bonee(b,a,c,r,k=1.7,n=5,both=True,m='bone'):  # (a long bone, knuckled at both ends)
        a,c=V(*a),V(*c);p.tube(b,m,[a-(c-a)*.03,a+(c-a)*.06,a+(c-a)*.2,a+(c-a)*.8,a+(c-a)*.93,c+(c-a)*.03],[r*k*.7,r*k,r*.95,r*.85,r*k*.95,r*k*.6],n,both=both,smooth=1)
    # skull
    p.skin(.0035,1.7,'head');p.ell('head','skull',(0,.87,.075),(.053,.05,.063));p.ell('head','skull',(0,.835,.105),(.036,.034,.034));p.ell('head','skull',(.0,.865,.125),(.04,.012,.012));p.ell('head','skull',(.032,.83,.108),(.014,.011,.024),both=True);p.brick('head','teeth',(0,.8,.12),(.02,.012,.018),soft=.008);p.ell('head','dark',(.0185,.848,.142),(.0125,.0135,.022),both=True,cut=True);p.ell('head','dark',(0,.823,.142),(.0065,.009,.012),cut=True);p.ell('head','dark',(.045,.81,.09),(.012,.012,.02),both=True,cut=True)
    p.ell('jaw','skull',(0,.763,.112),(.024,.013,.024));p.cap('jaw','skull',(.025,.77,.1),(.036,.805,.065),.0095,.0085,both=True);p.brick('jaw','teeth',(0,.777,.12),(.019,.0085,.015),soft=.006)
    # hat
    p.lathe('hat','felt',[(.0,-.012),(.06,-.014),(.12,-.008),(.17,.008),(.188,.026),(.184,.034),(.165,.02),(.07,.004),(.05,.03),(.032,.044),(0,.048)],(0,.91,.06),(-33,0,3),18,crease=60)
    # spine, spines, ribs
    Q=curve(np.array([(0,.52,-.055),(0,.6,-.09),(0,.69,-.085),(0,.755,-.035),(0,.785,.02),(0,.815,.06)]),2)
    for i,q in enumerate(Q):
        t=Q[min(i+1,len(Q)-1)]-Q[max(i-1,0)];b='hips' if i<2 else 'chest';r=.026-.0011*i;d=nrm(t)*.021;p.tube(b,'bone',[q-d,q,q+d],[r*.75,r*1.05,r*.75],6,smooth=1)
        if 1<i<10:w=nrm(np.cross(t,(1,0,0)));w=w if w[2]<0 else -w;l=.05+.02*S(i*1.3);p.tube(b,'spike',[q+w*.012,q+w*(.02+l*.45)+V(0,.012,0),q+w*(.02+l)+V(0,.03,0)],[.014,.0095,.001],5,smooth=1,cap=False)
    for i,(y,z,w,zf,yf) in enumerate(((.745,-.045,.07,.055,.715),(.715,-.07,.085,.06,.68),(.68,-.085,.088,.055,.645),(.645,-.09,.08,.045,.612),(.612,-.085,.068,.03,.585))):p.tube('chest','bone',[(.012,y,z),(w*.75,y+.004,z-.0),(w,(y+yf)/2,(z+zf)/2),(w*.72,yf+.004,zf-.006),(w*(.2+.07*i),yf,zf)],[.0095,.0125,.0135,.0125,.009],4,both=True,flat=.85,up=(0,1,0),smooth=2)
    p.tube('chest','bone',[(0,.735,.055),(0,.68,.066),(0,.625,.05)],[.014,.0125,.007],6,flat=.6,smooth=1);p.tube('chest','bone',[(.012,.74,.052),(.065,.76,.05),(.12,.755,.015)],[.0095,.011,.012],6,both=True,smooth=2);p.sheet('chest','bone',[[(.118,.765,-.0),(.12,.745,-.0)],[(.085,.77,-.05),(.09,.72,-.06)],[(.04,.75,-.08),(.06,.68,-.09)]],both=True,thick=.014,step=(3,4))
    # arms, hands
    p.ball('arm*','bone',(.128,.752,.012),(.026,.03,.026),both=True,n=8);bonee('arm*',(.13,.74,.012),(.175,.555,.043),.0155)
    p.ball('fore*','bone',(.176,.543,.044),(.022,.026,.022),both=True,n=7)
    for s in(1,-1):p.tube('fore*','bone',[(.176+s*.008,.54,.045+s*.005),(.187+s*.015,.45,.083+s*.004),(.195+s*.007,.375,.117)],[.0115,.0085,.0105],5,both=True,smooth=2)
    p.skin(.0035,.8,'hands');hand(p,'hand*','bone',(.195,.375,.118),(.02,-.93,.32),(-.8,-.1,.1),.041,curl=.7,fat=.9,spread=1.8)
    for i,x in enumerate((-.022,-.008,.008,.022)):pass
    # hips, cloths
    p.tube('hips','bone',[(.015,.53,-.075),(.055,.565,-.075),(.085,.6,-.03),(.07,.57,.015),(.03,.52,.01)],[.02,.022,.018,.017,.013],6,both=True,flat=.6,smooth=2)
    p.sheet('hips','black',[[(.045,.565,.03),(.09,.57,-.02),(.085,.565,-.08),(.03,.56,-.1)],[(.075,.48,.055),(.13,.47,-.02),(.12,.475,-.1),(.045,.47,-.14)],[(.09,.42,.055),(.16,.385,-.02),(.145,.38,-.12),(.055,.385,-.16)]],both=True,thick=.012,step=(8,4),rim=lambda u:1-.14*abs(np.sin(u*3*PI)))
    p.sheet('cla+','chev',[[(-.045,.575,.035),(0,.572,.05),(.045,.575,.035)],[(-.05,.46,.06),(0,.455,.075),(.05,.46,.06)],[(-.045,.37,.065),(0,.325,.075),(.045,.37,.065)]],thick=.01,step=(6,5));p.sheet('clb+','chev',[[(.05,.575,-.105),(0,.57,-.115),(-.05,.575,-.105)],[(.055,.46,-.145),(0,.455,-.155),(-.055,.46,-.145)],[(.05,.37,-.165),(0,.32,-.175),(-.05,.37,-.165)]],thick=.01,step=(6,5))
    # legs, feet
    bonee('leg*',(.06,.5,-.03),(.11,.315,.052),.019);p.ball('shin*','bone',(.111,.305,.06),(.027,.03,.028),both=True,n=8)
    for s,r in((1,.0105),(-.7,.0135)):p.tube('shin*','bone',[(.113+s*.009,.29,.052),(.12+s*.018,.18,.012),(.125+s*.008,.065,-.028)],[r*1.35,r,r*1.3],5,both=True,smooth=2)
    p.ball('foot*','bone',(.126,.035,-.035),(.024,.034,.032),both=True,n=8)
    for i,x in enumerate((-.024,-.008,.008,.024)):p.tube('foot*','bone',[(.127+x*.4,.04,-.02),(.132+x*.85,.032,.05),(.136+x*1.25,.016,.1),(.139+x*1.5,.01,.142-.006*i)],[.0135,.0125,.0125,.007],5,both=True,smooth=1)
    p.kind();B=_oldbone;p.coat('marionette',bone=B,spike=bone('e0b468','6a3a10'),skull=_fade(B,skinned('c89850','6e3c10',k=.5),1,.82,.88),teeth='c8a058',dark='1c0804',felt=_felt,black=_blackcloth,chev=_chevrons)
    def over(c,o):
        q=c.P;x=abs(q[:,0]);h=c.m('skull','teeth')*(q[:,2]>.08);t=c.m('teeth');o=shadeby(o,t*np.maximum(sm(.3,.45,abs((x/.0088)%1-.5)),0),.8);o=shadeby(o,spot(c,(.0185,.848,.13),(.018,.018,.03),soft=1.)*h*.7,.8);o=mix(o,rgb('6c1408')[None],spot(c,(.0185,.847,.121),(.008,.008,.012),soft=.9)*.6);o=shadeby(o,(ln(x,q[:,1],[(.012,.872),(.03,.878),(.044,.87)],.003)+ln(x,q[:,1],[(.03,.82),(.034,.8)],.004))*h,.5);return o
    p.over(over);cl=lambda t,a:both({f'cla{i}':(-a*(.7+S(t-i*.8)),0,a*.4*S(t)) for i in range(2)},{f'clb{i}':(a*(.5+S(t-i*.8)),0,a*.4*S(t)) for i in range(2)})
    p.clip('Idle',2.0,lambda t:both(cl(t,6),dict(root=(0,0,0,0,.004*S(2*t),0),hips=(0,8*S(t),6*S(t),0,0,0),chest=(3*S(2*t),-9*S(t),-7*S(t)),head=(-4*S(2*t),10*S(t),9*S(t+.5)),jaw=(5+6*S(2*t),0,0),hat=(2*S(2*t),0,0),**{'arm*':lambda s:(9*S(t+s*.9),0,s*(14+9*S(t+s*.6))),'fore*':lambda s:(-24+18*S(2*t+s),0,0),'hand*':lambda s:(14*S(2*t+s),0,0)})))
    p.clip('Run',.6,lambda t:both(cl(t,12),walk2(t,'leg*','arm*',36,34,'shin*',46),dict(root=(5,0,4*S(t),0,.045*abs(S(t)),0),chest=(4*S(2*t),12*S(t),0),head=(-6,-9*S(t),7*S(t)),jaw=(7+7*S(2*t),0,0),**{'fore*':(-34,0,0),'foot*':lambda s:(-10*S(t+(0 if s>0 else PI)),0,0)})));return p
def _oldbone(c):
    q=c.P;m=fbm(q*9+4,3);g=fbm(q*V(60,14,60));v=c.uv[:,1];e=sm(.22,.04,np.minimum(v,1-v))*(v>0);o=mix(rgb('c49a54')[None],rgb('7c4c1c')[None],sm(.45,.75,m)*.7);o=mix(o,rgb('e4c888')[None],sm(.5,.28,m)*.65);o=shadeby(o,sm(.55,.75,g)*.6,.4);return mix(o,rgb('8c5420')[None],e*.3)
def _felt(c):
    v=c.uv[:,1];q=c.P;under=(v<.42)[:,None];o=mix(np.where(under,rgb('a09690')[None],rgb('2c282a')[None]),np.where(under,rgb('6c6262')[None],rgb('121012')[None]),sm(.35,.7,fbm(q*18)));o=mix(o,rgb('363034')[None],sm(.4,.8,fbm(q*30))*.4);a=np.arctan2(q[:,0],q[:,2]-.07);s=(abs((a/PI*9)%1-.5)<.27);o=mix(o,rgb('8c7c5c')[None],sm(.012,.006,abs(v-.45))*.9);return mix(o,rgb('9c8658')[None],sm(.012,.006,abs(v-.53))*s*.7)
def _blackcloth(c):
    u,v=c.uv.T;o=silk('121214','040405','2a2a30',.9)(c);p_=((v-.55)*3+.5);g=np.zeros(len(u))
    for x in(.2,.5,.8):r=np.hypot((u-x)*3.2,(v-.55)*2.2);t=np.arctan2((v-.55)*2.2,(u-x)*3.2);g=np.maximum(g,sm(.12,.05,abs((r*3.2-t/(2*PI))%1-.5))*sm(.62,.5,r))
    return mix(o,rgb('4a4438')[None],g*.75)
def _chevrons(c):
    u,v=c.uv.T;k=v*2.7+abs(u-.5)*-.9+.35;i=np.floor(k*3);C=np.array([rgb(x) for x in('8c6434','d8ccb0','5c3c1c','54545a','54545a','8c6434','d8ccb0','d8ccb0','6c4820','54545a','8c6434','d8ccb0')]);o=C[np.clip(i.astype(int),0,11)];f=k*3-i;o=o*(1-.35*sm(.12,.0,f))[:,None]*(.85+.3*fbm(c.P*50))[:,None];return mix(o,rgb('2c2018')[None],sm(.06,.02,np.minimum(u,1-u))*.7)
@pet
def comp_lich():
    """Kel'Thuzad made small: a horned skull with burning eyes under a towering mitre, chained, robed, adrift"""
    p=Pet('comp_lich',2100,res=120);p.fine(head=1.7)
    p.bone('hips',(0,.42,0));p.bone('chest',(0,.5,0),'hips');p.bone('head',(0,.64,.0),'chest');p.bone('arm*',(.075,.57,.0),'chest');p.bone('hand*',(.125,.545,.1),'arm*');p.bone('chain',(0,.35,0),'hips');p.bone('halo',(0,.73,-.03),'head')
    for n,x,z in(('ra',0,.05),('rb',0,-.05),):p.chain(n,[(x,.36,z),(x,.2,z*1.8),(x,.02,z*3)],'hips')
    p.chain('rs*',[(.05,.36,0),(.11,.2,0),(.21,.02,0)],'hips')
    # skull
    p.skin(.0055,1.8,'head');p.ell('head','skull',(0,.755,.03),(.095,.082,.09));p.ell('head','skull',(0,.7,.06),(.068,.055,.062));p.ell('head','skull',(0,.655,.075),(.042,.026,.042));p.ell('head','skull',(.05,.695,.085),(.028,.02,.03),both=True);p.ell('head','skull',(.045,.782,.095),(.042,.013,.028),(0,0,-10),both=True);p.ell('head','dark',(.044,.74,.125),(.031,.026,.03),both=True,cut=True);p.ell('head','dark',(0,.692,.13),(.012,.017,.02),cut=True)
    p.ball('head','eye',(.043,.739,.098),(.03,.026,.02),look=(.18,0,1),both=True,n=12);p.ball('head','eye',(0,.69,.105),(.0125,.017,.012),n=8);p.ball('head','aura',(.043,.739,.125),(.046,.04,.012),both=True,n=8)
    for x,l in((.008,.03),(.022,.022),(.034,.028)):p.tube('head','tooth',[(x,.65,.112-.4*x),(x*1.05,.65-l,.118-.4*x)],[.0085,.003],5,both=True,smooth=1)
    p.tube('head','horn',[(.07,.8,.06),(.095,.835,.065),(.11,.885,.075),(.1,.935,.09)],[.027,.025,.016,.001],7,both=True,smooth=2,cap=False);p.tube('head','horn',[(.06,.665,.09),(.1,.66,.11),(.145,.672,.135),(.175,.695,.15)],[.017,.022,.015,.001],6,both=True,flat=.6,up=(0,0,1),smooth=2,cap=False)
    # hood and collar
    p.skin(.01,1.,'hood');p.ell('head','hood',(0,.755,-.085),(.115,.13,.135));p.ell('head','hood',(0,.67,-.07),(.09,.1,.11));p.tube('head','gold',[(.035,.86,.04),(.095,.83,.03),(.118,.76,.015),(.1,.68,.02),(.055,.63,.05)],[.012,.013,.014,.013,.01],6,both=True,flat=.6,smooth=2)
    p.sheet('chest','collar',[[(.03,.6,.085),(.085,.61,.06),(.1,.615,-.01),(.08,.61,-.09),(.0,.6,-.13)],[(.09,.61,.11),(.16,.64,.07),(.175,.65,-.02),(.13,.64,-.12),(.0,.62,-.175)],[(.12,.63,.12),(.245,.685,.075),(.255,.69,-.03),(.18,.67,-.155),(.0,.635,-.21)]],both=True,thick=.022,step=(10,3),rim=lambda u:1-.1*abs(np.sin(u*4*PI)))
    # mitre: a plaque before, ribbed wings sweeping up and back
    p.plate('head','plaque',[(-.045,-.095),(0,-.11),(.045,-.095),(.068,.05),(.045,.1),(0,.115),(-.045,.1),(-.068,.05)],(0,.915,.075),(-7,0,0),.035);p.plate('head','gem',[(0,-.04),(.026,0),(0,.04),(-.026,0)],(0,.955,.09),(-7,0,0),.024)
    U=np.linspace(-1,1,7);row=lambda w,y,z,cv,dr:[(u*w,y-dr*abs(u)**1.5,z-cv*u*u) for u in U];p.sheet('head','mitre',[row(.085,.845,.045,.02,.0),row(.14,.9,-.01,.02,.02),row(.215,.955,-.09,.0,.03),row(.27,.965,-.18,-.03,.03),row(.285,.935,-.24,-.04,.03)],thick=.035,step=(10,6));p.sheet('head','mitre2',[row(.085,.845,.045,.02,.0),row(.1,.85,-.06,.02,.0),row(.17,.875,-.15,.0,.0),row(.285,.93,-.245,-.04,.03)],thick=.02,step=(10,5))
    # body: sleeves, bodice, hands turned up, jewels
    p.skin(.006,1.,'body');p.cap('chest','robe',(0,.59,-.01),(0,.43,.0),.07,.047);p.ell('hips','robe',(0,.4,.0),(.052,.05,.045));p.cap('arm*','robe',(.07,.575,.0),(.12,.55,.055),.042,.045);p.lathe('arm*','gold',[(.05,-.01),(.057,.0),(.054,.014),(.04,.016)],(.128,.547,.068),(75,28,0),8,both=True);p.ball('arm*','goldball',(.1,.545,-.045),(.045,.045,.045),both=True,n=7)
    p.skin(.0035,.9,'hands');p.cap('arm*','flesh',(.12,.548,.06),(.128,.547,.105),.018,.017);hand(p,'hand*','flesh',(.128,.545,.1),(.3,.12,.95),(-.1,1,-.1),.042,curl=.45,fat=.8,spread=2.,claw='nail')
    def gem(b,x,y,z,s,r=(0,0,0),both=False):p.plate(b,'gold',[(0,-1.32*s),(.95*s,0),(0,1.32*s),(-.95*s,0)],(x,y,z),r,.018,both=both);p.plate(b,'gem',[(0,-1.0*s),(.7*s,0),(0,1.0*s),(-.7*s,0)],V(x,y,z)+eul(r)@V(0,0,.012),r,.02,both=both)
    gem('chest',0,.5,.075,.036);gem('chest',.052,.575,.075,.026,(0,18,0),True);gem('chest',.05,.505,.06,.022,(0,30,0),True);gem('chest',0,.55,-.09,.026,(0,180,0))
    p.box('hips','panel',(0,.415,.05),(.028,.045,.008));p.box('hips','panel',(0,.42,-.048),(.024,.04,.008));p.lathe('hips','gold',[(.05,0),(.058,.004),(.057,.014),(.05,.018)],(0,.455,.0),n=12,squash=(1,.88))
    # the robe's four tails, a jewel on each
    def tail(b,a,w):
        d=V(np.sin(a),0,np.cos(a));x=V(np.cos(a),0,-np.sin(a));P=[(.4,.043,.036),(.28,.068,.052),(.15,.105,.085),(.05,.17,.115),(.0,.215,.13)];rows=[[V(0,y+(-.0 if i<4 else 0),0)+d*(r-.18*abs(k)**2*h*w)+x*k*h*w-V(0,(-.035*abs(k) if i==4 else 0),0)*1 for k in(-1,-.5,0,.5,1)] for i,(y,r,h) in enumerate(P)];p.sheet(b+'+','tails',rows,thick=.014,step=(5,5),bulge=.012);q=V(0,.085,0)+d*.16;gem(b[:-1]+'2*' if b[-1]=='*' else b+'1',*(q+V(0,0,0)),.04,(-32,np.degrees(a),0)) if b[-1]!='*' else None
    tail('ra',0,1.);tail('rb',PI,1.)
    for s in(1,-1):
        a=s*PI/2;b='rsL' if s>0 else 'rsR';d=V(np.sin(a),0,0);x=V(0,0,-s);P=[(.4,.043,.034),(.28,.075,.05),(.15,.13,.075),(.05,.21,.1),(.0,.26,.11)];p.sheet(b+'+','tails',[[V(0,y+(.035*abs(k) if i==4 else 0),0)+d*(r-.1*k*k*h)+x*k*h for k in(-1,-.5,0,.5,1)] for i,(y,r,h) in enumerate(P)],thick=.014,step=(5,5),bulge=.012);q=V(s*.195,.085,0);gem('rs1L' if s>0 else 'rs1R',*q,.038,(-32,s*90,0))
    # chains, and the cold that hangs under him
    def chain(b,pts,r,n):
        Q=curve(np.array(pts,float),None,n)
        for i in range(n-1):q=(Q[i]+Q[i+1])/2;t=Q[i+1]-Q[i];l=np.linalg.norm(t);t=t/l;w=nrm(np.cross(t,(0,1,.1)));p.tube(b,'chain',[q-t*l*.72,q,q+t*l*.72],[r*.5,r*1.5,r*.5],4,flat=.35,up=w if i%2 else np.cross(w,t),smooth=1,cap=False)
    chain('halo',[(0,.615,.165),(.09,.655,.15),(.165,.735,.06),(.19,.785,-.06),(.13,.8,-.19),(0,.79,-.24),(-.13,.8,-.19),(-.19,.785,-.06),(-.165,.735,.06),(-.09,.655,.15),(0,.615,.165)],.016,16)
    chain('chain',[(0,.285,.16),(.1,.3,.13),(.15,.335,.02),(.12,.37,-.09),(0,.38,-.12),(-.12,.37,-.09),(-.15,.335,.02),(-.1,.3,.13),(0,.285,.16)],.0145,14)
    p.ball('hips','mist',(0,.06,0),(.15,.13,.15),n=10);p.ball('hips','mist',(0,.17,0),(.08,.16,.08),n=8)
    p.kind(eye='glow',aura='halo',mist='halo');G=metal('a87828','4c300c',k=.5);R=silk('241c44','0c0a1c','3c3470',.9)
    p.coat('lilkt',skull=skinned('8a8a5c','4c5c44',k=.6,pores=14),dark='0c1c24',eye=lambda c:mix(rgb('d8ffff')[None],rgb('28b8f0')[None],sm(.1,.8,np.hypot(c.L[:,0],c.L[:,1]))),aura='0a3c54',tooth='a89c6c',horn=bone('2c7c74','143c3c'),hood=silk('1c1c3c','08081a','34385c',.9),gold=G,goldball=metal('b88a34','5c3c10',k=.4),collar=_collared,plaque=_lined('1c1834','0a0818','a87828',w=.13,rim='e8c878'),panel=_lined('1c1834','0a0818','a87828',w=.2,rim='e8c878'),gem=_ruby,mitre=_ribs,mitre2=_ribs,robe=R,flesh=skinned('4c8c78','1c4c44',k=.5,pores=30),nail=bone('9cc4a8','2c5c50'),tails=_robetail,chain=metal('565c60','1c2024',k=.5),mist='202a4c')
    p.coat('lichling',hood=silk('182048','060a20','32467c',.9),robe=silk('1c2450','080c22','34487c',.9),skull=skinned('949866','465c44',k=.6,pores=14),chain=metal('4c5254','14181a',k=.5))
    def over(c,o):
        q=c.P;x=abs(q[:,0]);y=q[:,1];h=c.m('skull');o=shadeby(o,spot(c,(.044,.74,.11),(.045,.04,.05),soft=.9)*h*.6,.7);o=shadeby(o,(ln(x,y,[(.0,.8),(.012,.835)],.003)+ln(x,y,[(.045,.8),(.06,.83),(.05,.85)],.003)+ln(x,y,[(.02,.668),(.024,.65)],.004)+ln(x,y,[(.006,.668),(.006,.65)],.004))*h*(q[:,2]>.05),.6);o=mix(o,rgb('2c6c64')[None],sm(.67,.64,y)*h*.5);return o
    p.over(over)
    rb=lambda t,a:both(*[{f'ra{i}':(-a*S(t-i*.8),0,a*.3*S(t)),f'rb{i}':(a*S(t-i*.8+.6),0,a*.3*S(t))} for i in range(2)],{f'rs{i}*':(lambda i:(lambda s:(0,0,s*a*S(t-i*.8+1.2))))(i) for i in range(2)})
    p.clip('Idle',3.2,lambda t:both(rb(t,5),dict(root=(0,0,0,0,.035+.02*S(t),0),chest=(2*S(t),3*S(t),0),head=(-2*S(t)+2*S(2*t),9*S(t),2*S(t+1)),chain=(2*S(t),9*S(t),2*S(t+1)),halo=(2*S(t+1),0,2*S(t)),**{'arm*':lambda s:(5*S(t+s*.8),0,0),'hand*':lambda s:(8*S(2*t+s),0,6*S(t+s))})))
    p.clip('Run',1.0,lambda t:both(rb(t,8),dict(root=(12,0,2*S(t),0,.05+.02*S(t),0),chest=(3*S(t),0,0),head=(-9,4*S(t),0),chain=(5*S(t),10*S(t),4*S(t+1)),halo=(3*S(t+1),0,3*S(t)),ra0=(8,0,0),rb0=(16,0,0),**{'arm*':(6*S(t),0,0)})));return p
def _aim(t):
    """the turn (pitch, yaw) that takes +Z along t"""
    t=nrm(V(*t));return(-np.degrees(np.arcsin(t[1])),np.degrees(np.arctan2(t[0],t[2])),0)
def _ruby(c):
    u,v=c.uv.T;x,y=u-.5,v-.5;o=np.where((x>0)[:,None],rgb('c02c18')[None],rgb('901810')[None]);o=np.where((y>0)[:,None],o*1.25,o);return mix(o,rgb('ffa088')[None],np.maximum(sm(.03,.01,np.minimum(abs(x),abs(y)))*.7,sm(.12,.04,np.hypot(x+.12,y-.16))*.8))
def _collared(c):
    u,v=c.uv.T;o=mix(rgb('142c50')[None],rgb('0a1428')[None],sm(.7,.1,v));o=mix(o,rgb('1c5c78')[None],sm(.4,.8,v)*.6*fbm(c.P*20)*1.5);o=shadeby(o,sm(.1,.02,abs((u*9)%1-.5))*sm(.2,.5,v),.5);g=metal('a87828','4c300c',k=.5)(c);return mix(shadeby(o,sm(.78,.84,v)*sm(.88,.84,v),.6),g,np.maximum(sm(.84,.87,v),sm(.05,.02,np.minimum(u,1-u))))
def _ribs(c):
    u,v=c.uv.T;o=silk('1c1838','08061a','34305c',.8)(c);g=metal('a87828','4c300c',k=.5)(c);r=np.minimum(abs((u*8+.5)%1-.5)/8*2.,1);k=np.maximum(np.maximum(sm(.032,.02,r),sm(.05,.03,np.minimum(v,1-v))),sm(.022,.012,abs(v-.5)));o=shadeby(o,np.maximum(sm(.06,.035,r),sm(.05,.025,abs(v-.5))),.6);return mix(o,g,k)
def _robetail(c):
    u,v=c.uv.T;o=silk('241a44','0c081c','403470',.9)(c);o=mix(o,rgb('0c2c44')[None],sm(.7,.95,v)*.85);o=mix(o,rgb('2c6884')[None],sm(.9,1,v+.04*np.sin(u*40))*.5*fbm(c.P*30)*1.6);return shadeby(o,sm(.1,.0,np.minimum(u,1-u))*.8+sm(.09,.0,abs((u*4+fbm(c.P*6)*.4)%1-.5))*sm(.1,.4,v)*.5,.55)
