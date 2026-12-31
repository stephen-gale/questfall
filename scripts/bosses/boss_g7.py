from boss_g4 import *
from boss_g3 import strands
from boss_g2 import spikes
# ---- the horsemen: one dead charger under four riders
def visage(m,b,C,R,k,p='bone',pit='pit',teeth='tooth',both=True,horns=True,horn='horn'):
    """a small skull hung as an ornament: its middle at C, turned by R (3x3; +Z where it looks), `k` half its height; a skin of its own first"""
    R=np.asarray(R);T=lambda *a:V(*C)+R@(V(*a)*k);r0=E(R);e=lambda c,r,cut=False,q=p:m.ell(b,q,T(*c),V(*r)*k,r0,both=both,cut=cut)
    e((0,.3,-.1),(.72,.62,.6));e((0,-.35,.2),(.42,.4,.4))
    for s in(1,-1):e((s*.4,.0,.3),(.24,.2,.26));e((s*.29,.03,.56),(.2,.17,.24),True,pit)
    e((0,-.2,.6),(.08,.13,.14),True,pit)
    for i in range(5):x=(i-2)*.15;m.tube(b,teeth,[T(x,-.55,.5-abs(x)*.4),T(x,-1.05,.42-abs(x)*.4)],[.085*k,.06*k],4,smooth=1,cap=False,both=both)
    if horns:
        for s in(1,-1):m.tube(b,horn,[T(s*.5,.55,.0),T(s*.95,.85,.15),T(s*1.35,1.25,.2),T(s*1.5,1.75,.15)],[.27*k,.22*k,.13*k,.01],5,smooth=2,both=both)
    return T
def runes(ground,ink,edge,lines,w=.035):
    """long pointed signs down a flank (z, y), each stroke thick in its middle"""
    I,E_=rgb(ink),rgb(edge)
    def f(c):
        o=ground(c);z,y=c.P[:,2],c.P[:,1];d=np.full(len(z),9.)
        for l in lines:
            for a,b in zip(l[:-1],l[1:]):a,b=np.array(a),np.array(b);ab=b-a;h=clip(((z-a[0])*ab[0]+(y-a[1])*ab[1])/(ab@ab+1e-9),0,1);d=np.minimum(d,np.hypot(z-a[0]-h*ab[0],y-a[1]-h*ab[1])/(.35+1.*np.sin(PI*clip(h,0,1))))
        on=sm(.2,.35,abs(c.P[:,0]));o=mix(o,E_[None],sm(w*1.5,w*1.15,d)*on);return mix(o,I[None]*(.75+.45*fbm(c.P*14,2))[:,None],sm(w*1.05,w*.85,d)*on)
    return f
def housing(a,d,strap):
    """the charger's cloth: long folds, straps over it with pale studs"""
    A,D,S=map(rgb,(a,d,strap));b=cloth(a,d,None,fold=.35)
    def f(c):
        q=c.P;o=b(c);s=np.sin(q[:,2]*9+4*fbm(q*V(1,1.5,2.5),2)+q[:,1]*3);o=mix(o,D[None],sm(.1,1,s)*.7);o=mix(o,clip(A*1.4,0,1)[None],sm(-.4,-1,s)*.5);o=mix(o,D[None]*.6,sm(.72,.5,q[:,1])*.5)
        return o
    return f
def steed(m,gem_,plates=False,dark=False):
    J=lambda n:V(*m.at_(n))
    # the barrel under it all, the cloth hung in panels to a torn hem, breast and rump
    loft(m,'hips','under',[oct_((0,.78,-.12),.3,.85,.4),oct_((0,1.2,-.12),.44,1.0,.4),oct_((0,1.7,-.12),.4,1.0,.4),oct_((0,1.95,-.15),.2,.9,.4)],30)
    jag=lambda u,k=0:1-.17*abs(((u*3.3+k)%1)-.35)-.08*abs(((u*7.7+k*2)%1)-.5)
    zs=np.linspace(.95,-1.12,8);bow=lambda z:.06*np.cos((z+.1)*1.35)
    m.sheet('hips','cloth',[[(.2+bow(z),2.0-.03*abs(z),z*.97) for z in zs],[(.4+bow(z),1.78,z) for z in zs],[(.46+bow(z),1.25,z*1.02) for z in zs],[(.5+bow(z)+.02*(i%2),.5,z*1.05) for i,z in enumerate(zs)]],both=True,step=(15,4),thick=.03,rim=jag)
    for z,s,x in((.98,1,.44),(-1.14,-1,.46)):m.sheet('hips','cloth',[[(X*x*.5,1.95,z-s*.1) for X in(-1,-.4,0,.4,1)],[(X*x*.95,1.6,z+s*.07*(1-X*X)) for X in(-1,-.4,0,.4,1)],[(X*x*1.05,.62,z+s*.12*(1-X*X)) for X in(-1,-.4,0,.4,1)]][::1],step=(8,3),thick=.03,rim=lambda u:jag(u,.4))
    for pts in([(.5+bow(z),1.47-.04*np.cos(z*3),z*1.0) for z in np.linspace(.35,-1.1,5)],):m.tube('hips','strap',pts,[.04]*5,4,.4,up=(1,0,0),smooth=1,both=True)
    for z in(-.35,-.95):m.tube('hips','strap',[(.3+bow(z),1.96,z),(.465+bow(z),1.72,z),(.5+bow(z),1.48,z)],[.035]*3,4,.4,up=(1,0,0),smooth=1,both=True);slab(m,'hips','stud',(.535+bow(z),1.47,z),(.02,.045,.06),both=True)
    # chest: a scrolled lappet with its stone, plates to either side
    m.plate('hips','lappet',[(-.2,.3),(.2,.3),(.26,.05),(.14,-.45),(0,-.62),(-.14,-.45),(-.26,.05)],(0,1.5,1.1),(-4,0,0),thick=.06,bow=.05);jewel(m,'hips',(0,1.62,1.14),(0,.15,1),.075,long=1.5,p='gem',q='stud')
    for s in(1,-1):bolt(m,'hips',(s*.16,1.74,1.09),(s*.2,.2,1),.035,'stud')
    # shields at the shoulders, a horned skull on each
    n=nrm(V(.9,.08,.42));B=base(V(0,1,0)-n*.08,n);m.plate('hips','shield',[(-.2,.5),(-.1,.55),(0,.51),(.1,.55),(.2,.5),(.24,.2),(.2,-.15),(.1,-.45),(0,-.62),(-.1,-.45),(-.2,-.15),(-.24,.2)],V(.56,1.32,.68),B,thick=.07,both=True,bow=.05,bevel=.35)
    m.skin(.01,.9,'skulls');visage(m,'hips',V(.56,1.36,.68)+n*.1,eul(B),.2)
    # saddle, blanket, two bone horns on the crupper, stirrup leathers
    m.sheet('hips','blanket',[[(X*.5,2.1-.26*X*X,.45) for X in(-1,-.5,0,.5,1)],[(X*.53,2.1-.28*X*X,-.3) for X in(-1,-.5,0,.5,1)],[(X*.55,2.08-.3*X*X,-1.1) for X in(-1,-.5,0,.5,1)]],step=(6,2),thick=.05)
    m.sheet('hips','saddle',[[(X*.2,2.3-.12*X*X,.42) for X in(-1,-.5,0,.5,1)],[(X*.27,2.11-.16*X*X,.12) for X in(-1,-.5,0,.5,1)],[(X*.29,2.12-.17*X*X,-.2) for X in(-1,-.5,0,.5,1)],[(X*.24,2.31-.13*X*X,-.42) for X in(-1,-.5,0,.5,1)]],step=(6,4),thick=.07)
    for s in(1,-1):
        c=V(s*.2,2.02,-.72);m.lathe('hips','horn2',[(.15,-.06),(.17,.05),(.09,.2),(0,.38)],c,(12,20,-s*10),5,crease=20);slab(m,'hips','stud',(s*.3,1.93,-.18),(.02,.03,.09))
        for z in(.3,.12,-.05):slab(m,'hips','casket',(s*.24,2.13,.55+z*.3),(.05,.035,.04),(20,0,-s*35)) if s<0 or z else None
    # the neck: bare spine crowned with knobs, sinew under, hanks of mane, reins
    P=[(0,2.0,.62),(0,2.2,.8),(0,2.34,1.05),(0,2.38,1.3)];m.tube('head','sinew',[(0,1.75,.75),(0,1.98,1.0),(0,2.2,1.25),(0,2.3,1.36)],[.2,.15,.115,.09],7,smooth=2);C=curve(np.array(P,float),10)
    for i in range(7):q=C[int(2+i*4)];t=nrm(C[min(int(3+i*4),30)]-C[int(1+i*4)]);u=nrm(V(0,t[2],-t[1]));m.lathe('head','bone',[(.07,-.03),(.045,.08),(.06,.18)],q,base(u),5,crease=40,squash=(1,.55))
    for s in(1,-1):
        for z,yy,w in((1.18,2.33,.1),(.9,2.22,.11)):m.sheet('head','mane',[[(s*.05,yy+.05,z+w*q) for q in(-1,0,1)],[(s*.17,yy-.12,z+w*1.1*q) for q in(-1,0,1)],[(s*.2,yy-.62,z-.02+w*.8*q) for q in(-1,0,1)]],step=(4,3),thick=.03,rim=lambda u:1-.35*abs(((u*3)%1)-.5)*2*.6)
        m.tube('head','strap',[(s*.13,2.06,1.47),(s*.27,1.86,1.2),(s*.26,1.84,.95),(s*.18,2.0,.62)],[.03,.035,.035,.03],5,smooth=2);jewel(m,'head',(s*.13,2.06,1.47),(s,0,.1),.045,long=1,q='stud')
        for z,yy,x in((1.2,1.86,.27),(.95,1.84,.26)):slab(m,'head','stud',(s*x,yy,z),(.045,.045,.02))
    # the skull of a horse, or what wears one
    d=nrm(V(0,-.86,.36));A=V(0,2.38,1.36);m.skin(.02,1,'head');m.ell('head','face',A+V(0,-.02,.02),(.13,.15,.15));m.cap('head','face',A+d*.1+V(0,0,.05),A+d*.78+V(0,0,.05),.115,.065);m.ell('head','face',A+d*.28+V(.07,0,-.04),(.06,.17,.1),(20,0,0),both=True);m.cap('head','face',A+d*.35+V(0,-.02,-.08),A+d*.76+V(0,-.03,-.04),.06,.045);m.ell('head','face',A+d*.8+V(0,0,.04),(.075,.06,.08))
    m.ell('head','pit',A+d*.2+V(.12,.0,.1),(.05,.05,.05),both=True,cut=True);m.ell('head','pit',A+d*.79+V(.045,.02,.115),(.02,.035,.02),both=True,cut=True);m.ball('head','eye',A+d*.2+V(.092,.0,.095),(.019,.019,.019),both=True,n=6);m.ball('head','glare',A+d*.2+V(.1,.0,.1),(.055,.055,.05),both=True,n=6)
    for i in range(6):
        q=A+d*(.4+.07*i);m.tube('head','tooth',[q+V(.068-.003*i,-.0,.01),q+V(.07-.003*i,-.03,-.045)],[.018,.014],4,smooth=1,both=True)
    m.sheet('head','ear',[[(.09,2.44,1.27),(.14,2.42,1.3)],[(.13,2.56,1.2),(.19,2.52,1.24)],[(.16,2.66,1.16),(.165,2.655,1.165)]],both=True,step=(3,4),thick=.03)
    m.tube('head','hornm',[(.075,2.44,1.42),(.13,2.62,1.36),(.17,2.84,1.44),(.17,3.02,1.54),(.2,3.24,1.55)],[.06,.058,.05,.036,.004],6,smooth=2,both=True)
    if plates:m.plate('head','plate',[(-.11,.2),(0,.26),(.11,.2),(.13,.0),(.07,-.22),(0,-.32),(-.07,-.22),(-.13,.0)],A+d*.2+V(0,-.01,.185),(-22,0,0),thick=.03,bow=.05);jewel(m,'head',A+V(0,-.03,.2),(0,.4,1),.045,long=1.4,q='stud');m.sheet('head','plate',[[(.11,2.36,1.5),(.13,2.33,1.36)],[(.12,2.1,1.62),(.15,2.06,1.46)]],both=True,step=(2,2),thick=.025)
    # legs, shaggy to the ground; hooves, cold fire
    for f in('legf','legb'):
        a,k=J(f+'.L'),J(f.replace('leg','toe')+'.L');g=V(k[0],0,k[2]+(.02 if f=='legf' else .05));m.tube(f+'.*','under',[a+V(-.02,0,0),(a+k)/2,k],[.17,.13,.1],6,smooth=1);t=f.replace('leg','toe')+'.*';m.tube(t,'hair',[k,g+V(0,.45,-.02),g+V(0,.14,0)],[.1,.075,.085],6,smooth=1)
        for r0,r1,y0,y1,q in((.085,.195,.46,.03,.0),):
            n=9;P0=[g+V(np.sin(x)*r0,y0,np.cos(x)*r0-.02) for x in np.linspace(-PI,PI,n)];P1=[g+V(np.sin(x)*r1*.75,(y0+y1)/2,np.cos(x)*r1*.75-.01) for x in np.linspace(-PI,PI,n)];P2=[g+V(np.sin(x)*r1,y1-.02,np.cos(x)*r1) for x in np.linspace(-PI,PI,n)];m.sheet(t,'hair',[P0,P1,P2],step=(16,2),thick=.001,rim=lambda u,q=q:1-.38*(abs(((u*8+q)%1)-.5)*2))
        m.lathe(t,'hoof',[(.18,0),(.16,.07),(.11,.13)],g+V(0,0,.04),n=8,crease=30,squash=(.95,1.15))
        if plates:m.lathe(t,'plate',[(.17,.07),(.165,.12),(.1,.24)],g+V(0,.0,.06),n=5,crease=20,squash=(.95,1.1));jewel(m,t,g+V(0,.17,.2),(0,.5,1),.06,long=1.2,q='stud')
        m.ball(t,'hooffire',g+V(0,.24,-.0),(.24,.26,.27),n=7)
        for s,h in((1,.5),(-1,.42)):m.sheet(t,'flames',[[g+V(s*.13+x,.05,.06) for x in(-.08,0,.08)],[g+V(s*.17+x*.8,.25,.02) for x in(-.08,0,.08)],[g+V(s*.13+x*.05,h,-.06) for x in(-.08,0,.08)]],step=(2,3),thick=.001)
    # the tail: long, ragged
    m.sheet('tail','hair',[[(x*.6,1.82,-1.08) for x in(-.14,-.06,.06,.14)],[(x,1.5,-1.32) for x in(-.18,-.07,.07,.18)],[(x*1.1,.95,-1.56) for x in(-.18,-.07,.07,.18)],[(x*.35,.3,-1.86) for x in(-.18,-.07,.07,.18)]],step=(6,5),thick=.08,rim=lambda u:1-.3*abs(((u*3)%1)-.5)*2);m.tube('tail','hair',[(0,1.9,-1.02),(0,1.7,-1.2),(0,1.25,-1.44),(0,.8,-1.6),(0,.3,-1.86)],[.08,.13,.12,.08,.005],5,smooth=2)
    for q in(.3,.6):y_=1.85-q*1.55;z_=-1.05-q*.8;[m.tube('tail','hair',[(s*.05,y_,z_),(s*.15,y_-.12,z_-.12),(s*.13,y_-.32,z_-.22)],[.06,.045,.003],4,smooth=1) for s in(1,-1)]
def horsecoat(cloth_,face,strap,horn_p,gemc,shield,hornb,fire,**k):
    q=dict(cloth=cloth_,under=cloth('16161c','060608'),face=bonewhite(*face),bone=bonewhite(*face),strap=curls(metal(strap[0],strap[1]),strap[1],[[(x,0),(x,1)] for x in(.33,.66)],.03,.4,False),stud=metal('8a8478','2a2622'),hornm=horn_p,horn=hornb,horn2=hornb,gem=cut_stone(*gemc),shield=shield,tooth=flat('a09a80'),pit=flat('08080a'),mane=strands('10201c','020405',50),hair=strands('12201e','020405',44),sinew=strands('2a2a30','0c0c10',26),hoof=stone('5a564c','1e1c1a',9),ear=fur('2a2226','0a080a'),eye=glowing('bfe8ff','ffffff'),hooffire=flat(fire[0]),flames=fade(fire_(fire[1],fire[2]),.5,.5),glare=flat('1a3a4a'),blanket=metal('3a3440','121016'),saddle=skinned('3a3040','141018'),casket=curls('14161c','3a4050',[[(.0,.5),(.5,.5)]],.1,.7),plate=plated('6a6864','24222a',None,5),lappet=None);q.update(k);return q
def fire_(a,b):
    a,b=rgb(a),rgb(b)
    return lambda c:mix(a[None],b[None],sm(.2,.8,fbm(c.P*V(9,4,9)+3,3)))*(sm(.3,.6,fbm(c.P*V(12,5,12),3))*.7)[:,None]
SCROLL=[[(0,.55),(.4,.6),(.7,.45),(.6,.3),(.35,.32),(.42,.44)],[(0,.25),(.4,.18),(.8,.1)],[(.1,.75),(.5,.85),(.8,.75)]]
def scrolls(a,d,ink):return curls(metal(a,d),ink,SCROLL,.02,.85,edge=d)
def shield_(a,mid,edge):
    A,M,E_=map(rgb,(a,mid,edge))
    def f(c):
        x=abs(c.uv[:,0]-.5)*2;v=c.uv[:,1];g=fbm(c.P*V(9,2.2,9)+2,3);o=mix(A[None],M[None],sm(.75,.05,x+.5*(g-.5)));z=abs((g*7+x*2)%1-.5);o=mix(o,A[None]*.5,sm(.12,.0,z)*.55);r=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0])*1.,np.minimum(v,1-v));o=mix(o,E_[None],sm(.075,.055,r));return mix(o,rgb('0c0a0a')[None],sm(.1,.0,abs(((c.P[:,1]*22)%1)-.5))*sm(.075,.055,r)*c.flat*.8)
    return f
# ---- who rides: a trunk, legs astride, one arm on the reins, one his own to strike with
def rides(m,k=1.,broad=1.,z=.08,seat=2.1,skin='skin',arm='arm',leg='leg',boot='boot',trunk='mailr',glove='glove',bare=False):
    """`k` his size; gives T(x,y,z): a place on him from his seat, in his own measure"""
    T=lambda x,y,z_=0.:V(x*k*broad,seat+y*k,z+z_*k)
    b='rider';loft(m,b,trunk,[oct_(T(0,.0,0),.17*k*broad,.13*k),oct_(T(0,.12,0),.16*k*broad,.12*k),oct_(T(0,.2,0),.135*k*broad,.105*k),oct_(T(0,.42,.02),.19*k*broad,.135*k),oct_(T(0,.56,0),.17*k*broad,.11*k),oct_(T(0,.62,-.01),.08*k*broad,.07*k)],40)
    for s in(1,-1):
        h=T(s*.1,.04,.02);kn=V(s*.44,seat-.06*k-.12,z+.3*k);f=V(s*.5,seat-.52*k-.16,z+.16*k);m.tube(b,leg,[h,(h+kn)/2+V(0,.03,0),kn],[.1*k,.095*k,.075*k],6,smooth=1);m.tube(b,boot,[kn,(kn+f)/2+V(0,0,-.02),f],[.08*k,.075*k,.05*k],6,smooth=1);m.lathe(b,boot,[(.085*k,-.05*k),(.1*k,.03*k),(.08*k,.06*k)],kn+V(0,-.05,0),n=6,crease=25);m.tube(b,boot,[f+V(0,0,-.05*k),f+V(0,-.05*k,.06*k),f+V(0,-.05*k,.17*k)],[.05*k,.055*k,.025*k],6,smooth=1);ring_(m,b,'stud',f+V(0,-.02,.06),(0,.1,1),.085*k,.016,6)
        a='riderarm' if s<0 else 'rider';S=T(s*.235,.52,.0);el=T(s*.31,.26,.05);w=V(s*.13,seat+.2*k,z+.4*k);m.tube(a,arm,[S,(S+el)/2,el],[.075*k,.068*k,.055*k],6,smooth=1);m.tube(a,skin if bare else arm,[el,(el+w)/2,w],[.055*k,.055*k,.042*k],6,smooth=1);d=nrm(w-el);l=np.linalg.norm(w-el);m.lathe(a,glove,[(.055*k,l*.3),(.075*k,l*.35),(.06*k,l*.9),(.05*k,l)],el,base(d),7,crease=25);m.ball(a,glove,w+d*.05*k,(.05*k,.055*k,.055*k),n=7)
        for i in range(3):m.tube(a,glove,[w+d*.07*k+V((i-1)*.03*k,.02*k,.02*k),w+d*.1*k+V((i-1)*.03*k,-.03*k,.03*k)],[.018*k,.016*k],4,smooth=1)
    return T
def cape(m,T,p,w=.2,drop=(.0,-.1,-.72),b='rider',k=1.):
    m.chain('cape',[T(0,.52,-.12),T(0,.2,-.3),T(0,drop[1],drop[2])],b);m.sway('cape0',(5,0,2),1);m.sway('cape1',(7,0,3),1,1.)
    m.sheet('cape+',p,[[T(x*w,.57,-.11+.03*x*x) for x in(-1,-.5,0,.5,1)],[T(x*w*1.25,.25,-.27-.04*(1-x*x)) for x in(-1,-.5,0,.5,1)],[T(x*w*1.5,.02,-.5-.03*(1-x*x)) for x in(-1,-.5,0,.5,1)],[T(x*w*1.3,drop[1],drop[2]) for x in(-1,-.5,0,.5,1)]],step=(6,5),thick=.02,rim=lambda u:1-.16*abs(((u*3)%1)-.5)*2)
def small_face(m,C,k,p='skin',b='rider',ears=0,brow=.0):
    """a face a hand high: brow, sockets, nose, cheeks, mouth and chin"""
    T=lambda *a:V(*C)+V(*a)*k;e=lambda c,r,rot=(0,0,0),both=False,cut=False,q=p:m.ell(b,q,T(*c),V(*r)*k,rot,both=both,cut=cut)
    e((0,.2,-.1),(.78,.85,.85));e((0,-.35,.18),(.55,.55,.6));e((0,-.75,.38),(.3,.22,.28));e((.42,-.12,.42),(.24,.16,.22),(0,0,-15),True);e((0,.22,.6),(.55,.12,.18));e((0,-.12,.78),(.1,.24,.13));e((0,-.26,.86),(.13,.09,.11));e((0,-.52,.66),(.24,.07,.1))
    e((.3,.06,.74),(.16,.1,.1),both=True,cut=True);e((0,-.54,.78),(.2,.015,.06),cut=True);m.ball(b,'eye',T(.3,.05,.62),(.11*k,.07*k,.06*k),both=True,n=6);return T
@boss('rivendere','rivendair')
def rivendere():
    m=Mould('rivendere',tris=2300,tex=1024,res=110);steed(m,'teal');T=rides(m,1.12);k=1.12
    # dark violet plate in tiers, skull roundels, a mask, hair white and tied
    for y,r in((.02,.2),(.09,.185)):m.lathe('rider','plater',[(r*.9*k,y*k-.03),(r*1.05*k,y*k-.01),(r*.85*k,y*k+.06)],T(0,.0,0),n=9,crease=25,squash=(1,.8))
    m.sheet('rider','plater',[[T(-.19,.55,.09),T(0,.56,.13),T(.19,.55,.09)],[T(-.19,.4,.13),T(0,.4,.18),T(.19,.4,.13)],[T(-.1,.22,.11),T(0,.18,.14),T(.1,.22,.11)]],step=(6,4),thick=.03)
    for s in(1,-1):
        b='riderarm' if s<0 else 'rider'
        for i,(x,y,r) in enumerate(((.26,.58,.135),(.32,.5,.12),(.35,.42,.1))):m.lathe(b,'plater',[(r*1.05*k,-.04),(r*1.1*k,.0),(r*.8*k,.07),(.02,.1)],T(s*x,y,0),(0,0,-s*(38+i*12)),7,crease=25)
        jewel(m,b,T(s*.36,.56,.12),(s*.7,.2,.7),.04,p='bone',q='goldr');jewel(m,b,T(s*.38,.55,-.1),(s*.7,.2,-.7),.04,p='bone',q='goldr')
    ring_(m,'rider','goldr',T(0,.17,0),(0,1,0),.15*k,.02,9,squash=(1,.8));jewel(m,'rider',T(0,.17,.13),(0,0,1),.035,p='bone',q='goldr')
    m.skin(.012,.5,'rhead');C=T(0,.77,.03);small_face(m,C,.115*k);m.sheet('rider','mask',[[C+V(np.sin(a)*.115,-.0-.03*np.cos(a),.02+np.cos(a)*.115)*k for a in np.linspace(-1.7,1.7,9)],[C+V(np.sin(a)*.12,-.14,.0+np.cos(a)*.12)*k for a in np.linspace(-1.7,1.7,9)]],step=(8,2),thick=.02)
    m.sheet('rider','hair2',[[C+V(np.sin(a)*.09,.09,.02+np.cos(a)*.08)*k for a in np.linspace(-PI,PI,9)],[C+V(np.sin(a)*.115,.055-.05*(abs(a)>1.4),-.01+np.cos(a)*.11)*k for a in np.linspace(-PI,PI,9)],[C+V(np.sin(a)*.12,.03-.13*(abs(a)>1.4),-.02+np.cos(a)*.11)*k for a in np.linspace(-PI,PI,9)]],step=(12,4),thick=.03);m.ball('rider','hair2',C+V(0,.08,.0)*k,(.09*k,.05*k,.09*k),n=8)
    m.tube('rider','goldr',[C+V(0,.07,-.1)*k,C+V(0,.09,-.16)*k],[.035,.035],6,smooth=1);m.tube('rider','hair2',[C+V(0,.09,-.15)*k,C+V(0,.1,-.25)*k,C+V(0,-.04,-.33)*k,C+V(0,-.24,-.3)*k,C+V(0,-.36,-.24)*k],[.035,.055,.06,.045,.004],6,smooth=2)
    cape(m,T,'capec',k=k)
    H=horsecoat(housing('1e3058','0a1024','5a4a3c'),('8a9494','2a3438'),('5a4a40','1e1614'),bone('9aa09a','283034',rings=9),('0c5a5c','4ac8c0'),shield_('3a3042','8a7484','1c1416'),bone('b8b49c','4a463a'),('4a1430','8a2a70','5a7ad0'),lappet=scrolls('4e4450','1c161e','241c28'),blanket=scrolls('463a48','18121a','241a28'),saddle=skinned('4a3a54','1c1422'),
      plater=curls(metal('413c5a','14121e'),'14121e',[[(0,.5),(1,.35)],[(0,.2),(1,.12)]],.04,.7),mailr=skinned('262440','0c0b16'),arm=skinned('3e3856','15131f'),leg=skinned('22305c','0a0f22'),boot=metal('3a3450','12101a'),glove=metal('46406a','14121e'),skin=skinned('8a8a90','4a4a58'),mask=cloth('2a2a50','0c0c1c'),hair2=strands('9a968c','3a3834',40),goldr=gold('8a6a30','2c1e0a'),capec=tattered('1c2c70','0c1238',None))
    m.coat('rivendere',**H);m.coat('rivendair');m.kind(eye='glow',glare='halo',hooffire='halo',flames='light');m.fine(head=1.3,rider=1.5,rhead=1.8);return m
@boss('korthaz')
def korthaz():
    m=Mould('korthaz',tris=2600,tex=1024,res=110);steed(m,'green',True);k=1.08;T=rides(m,k,1.3,seat=2.12)
    # a dwarf: barrel of a body in ridged gold and rust, green mail between; great horned skulls on helm and shoulders; a white beard
    for y,r in((-.02,.21),(.06,.2),(.14,.185)):m.lathe('rider','plater',[(r*k,y*k-.03),(r*1.12*k,y*k),(r*.9*k,y*k+.05)],T(0,0,0),n=9,crease=25,squash=(1.2,.95))
    for i in range(3):m.sheet('rider','plater',[[T(-.16+.02*i,.56-.12*i,.1),T(0,.55-.12*i,.16),T(.16-.02*i,.56-.12*i,.1)],[T(-.18+.02*i,.44-.12*i,.13),T(0,.4-.12*i,.21),T(.18-.02*i,.44-.12*i,.13)]],step=(5,2),thick=.04)
    m.skin(.012,1.,'rhead')
    for s in(1,-1):
        b='riderarm' if s<0 else 'rider';R=eul(base(V(0,1,0),nrm(V(s,-.1,.45))));visage(m,b,T(s*.26,.66,.02),R,.15,both=False,horn='horn')
        for y in(.36,.27):m.lathe(b,'plater',[(.075*k,-.03),(.1*k,.0),(.075*k,.05)],T(s*(.36-.0*y),y,.02),(0,0,-s*20),7,crease=25)
    C=T(0,.8,.05);small_face(m,C,.12*k)
    m.sheet('rider','beard',[[C+V(-.1,-.03,.07)*k,C+V(-.05,-.07,.12)*k,C+V(.05,-.07,.12)*k,C+V(.1,-.03,.07)*k],[C+V(-.12,-.18,.12)*k,C+V(-.05,-.2,.18)*k,C+V(.05,-.2,.18)*k,C+V(.12,-.18,.12)*k],[C+V(-.06,-.42,.16)*k,C+V(-.02,-.46,.19)*k,C+V(.02,-.46,.19)*k,C+V(.06,-.42,.16)*k]],step=(8,6),thick=.06,rim=lambda u:1-.2*abs(((u*3)%1)-.5)*2)
    m.lathe('rider','plater',[(.135*k,.0),(.15*k,.03),(.13*k,.1),(.06*k,.16),(0,.17)],C+V(0,.02,-.01),(-6,0,0),9,crease=30);ring_(m,'rider','horn',C+V(0,.05,-.01),(0,1,.1),.145*k,.02,9)
    for s in(1,-1):m.tube('rider','horn',[C+V(s*.12,.1,0)*k,C+V(s*.23,.12,.02)*k,C+V(s*.3,.2,.03)*k,C+V(s*.31,.32,.02)*k],[.045,.04,.026,.003],6,smooth=2)
    m.tube('rider','plume',[C+V(0,.15,.02)*k,C+V(0,.21,-.06)*k,C+V(0,.12,-.2)*k,C+V(0,-.06,-.24)*k],[.02,.045,.045,.004],5,smooth=2)
    cape(m,T,'capec',.17,(.0,.02,-.42),k=k)
    G=housing('2f4414','0f1806','6a5a1e');R=[[(-.05,1.05),(-.15,.85),(-.3,1.12),(-.45,1.15),(-.38,.92)],[(-.55,.85),(-.62,1.12),(-.72,.88),(-.78,1.1)],[(.1,.95),(.12,.97)],[(-.88,.93),(-.9,.95)],[(-.95,1.02),(-1.12,.8),(-1.0,.72)],[(.3,1.1),(.2,.8),(.36,.86)],[(.45,.92),(.47,.94)]]
    H=horsecoat(runes(G,'b8701a','3a2006',R),('8a7040','302410'),('6a6018','1e1a06'),lambda c:mix(mix(rgb('7a8078')[None],rgb('5a2c14')[None],sm(.68,.74,c.uv[:,1])),rgb('b8b49c')[None],sm(.86,.9,c.uv[:,1])),('1a6a14','8ae858'),shield_('4a2a18','b0a080','2c1c08'),bone('b8a868','4a3a18'),('1a4a0a','4a9a10','a8d040'),lappet=scrolls('5a3c34','1e1210','2a1614'),blanket=scrolls('4a3428','160e0a','6a5a1a'),saddle=skinned('2c3a34','0e1412'),plate=scrolls('6e5a1e','241a06','2a2008'),
      plater=curls(metal('7a4c14','2a1604'),'2a1604',[[(0,.5),(1,.4)],[(0,.15),(1,.12)]],.05,.8),mailr=mail('4a6a1c','121c06'),arm=curls(metal('6a4212','241204'),'2c4a10',[[(x,0),(x,1)] for x in(.2,.5,.8)],.05,.8),leg=curls(metal('6a4212','241204'),'2c4a10',[[(0,y),(1,y)] for y in(.2,.5,.8)],.05,.8),boot=metal('5a3410','1c0e04'),glove=metal('7a5018','2a1604'),skin=skinned('8a5c44','4a2c20'),beard=strands('a8a494','4a4840',36),plume=strands('6a4a14','241604',30),capec=tattered('2a4a18','0e1c08',None))
    m.coat('korthaz',**H);m.kind(eye='glow',glare='halo',hooffire='halo',flames='light');m.fine(head=1.3,rider=1.5,rhead=1.8);return m
@boss('blaumeuxx')
def blaumeuxx():
    m=Mould('blaumeuxx',tris=2300,tex=1024,res=110);steed(m,'violet',True);k=1.06;T=rides(m,k,.86,skin='skin',arm='skin',leg='skin',trunk='bodice',bare=True)
    # a woman: dark gorget and shoulders edged with gold, a bare waist, long black boots; a blue hood wrapped to the eyes, a winged crest
    m.skin(.02,.4,'bust');m.ell('rider','skin',T(0,.23,.0),(.115*k,.1*k,.09*k));m.ell('rider','bodice',T(.085,.42,.1),(.075*k,.07*k,.07*k),both=True);m.ell('rider','bodice',T(0,.45,.02),(.15*k,.08*k,.11*k));m.sheet('rider','plater',[[T(-.21,.09,.05),T(0,.07,.14),T(.21,.09,.05)],[T(-.17,.0,.11),T(0,-.08,.17),T(.17,.0,.11)]],step=(5,2),thick=.03);ring_(m,'rider','goldr',T(0,.1,0),(0,1,0),.155*k,.015,9,squash=(1,.85));gem(m,'rider',T(0,.09,.15),(0,0,1),.03,q='goldr')
    for s in(1,-1):
        b='riderarm' if s<0 else 'rider'
        for i,(x,y,r) in enumerate(((.24,.56,.13),(.3,.47,.11))):m.lathe(b,'plater',[(r*1.05*k,-.05),(r*1.12*k,-.01),(r*.8*k,.07),(.02,.1)],T(s*x*1.1,y,0),(0,0,-s*(35+i*14)),7,crease=25);m.lathe(b,'goldr',[(r*1.08*k,-.055),(r*1.17*k,-.035),(r*1.08*k,-.015)],T(s*x*1.1,y,0),(0,0,-s*(35+i*14)),7,crease=25)
    m.skin(.012,.55,'rhead');C=T(0,.76,.03);small_face(m,C,.108*k)
    m.sheet('rider','hood',[[C+V(np.sin(a)*.05,.13,-.02+np.cos(a)*.05)*k for a in np.linspace(-2.6,2.6,11)],[C+V(np.sin(a)*.13,.06,-.015+np.cos(a)*.125)*k for a in np.linspace(-2.6,2.6,11)],[C+V(np.sin(a)*.145,-.08,-.0+np.cos(a)*.12)*k for a in np.linspace(-2.6,2.6,11)],[C+V(np.sin(a)*.17,-.22,-.0+np.cos(a)*.13)*k for a in np.linspace(-2.6,2.6,11)]][::-1],step=(16,6),thick=.025)
    m.sheet('rider','hood',[[C+V(np.sin(a)*.118,-.02-.03*np.cos(a),.02+np.cos(a)*.11)*k for a in np.linspace(-1.6,1.6,7)],[C+V(np.sin(a)*.13,-.2,.0+np.cos(a)*.135)*k for a in np.linspace(-1.6,1.6,7)]],step=(8,3),thick=.02)
    ring_(m,'rider','goldr',C+V(0,.045,0)*k,(0,1,.12),.135*k,.015,9)
    for s in(1,-1):m.sheet('rider','wing',[[C+V(s*.12,.0,.03)*k,C+V(s*.13,.05,-.03)*k],[C+V(s*.21,.08,.05)*k,C+V(s*.2,.13,-.03)*k],[C+V(s*.25,.22,.04)*k,C+V(s*.245,.23,.02)*k]],step=(2,5),thick=.02);horn_(m,'rider','goldr',[C+V(s*.11,.04,.06)*k,C+V(s*.17,.03,.1)*k,C+V(s*.2,.1,.12)*k],.02,5)
    m.tube('rider','goldr',[C+V(0,.13,.02)*k,C+V(0,.22,.0)*k],[.02,.03],6,smooth=1);m.tube('rider','hair2',[C+V(0,.2,.0)*k,C+V(0,.29,-.04)*k,C+V(0,.26,-.15)*k,C+V(0,.05,-.22)*k,C+V(0,-.22,-.24)*k],[.03,.05,.05,.045,.004],6,smooth=2)
    cape(m,T,'capec',k=k)
    G=housing('0c3a70','04142c','5a4a3c');R=[[(-.1,1.12),(-.2,.98),(-.22,.72)],[(-.2,.95),(-.36,.95)],[(-.05,.98),(-.2,.95)],[(-.36,1.02),(-.36,.86)],[(-.36,.95),(-.52,.95)],[(-.52,.72),(-.54,.98),(-.66,1.12)],[(-.72,.92),(-.74,.94)],[(-.82,1.1),(-.9,.78),(-1.12,.84),(-1.02,.95)],[(.15,.9),(.17,.92)],[(.45,.78),(.2,.76)]]
    H=horsecoat(runes(G,'8a9684','12200c',R),('7a9296','243236'),('5a463a','1c1412'),bone('6a5842','2a2018'),('5a1a6a','d080e0'),shield_('322c34','a89c94','14100f'),bone('b8b8ac','4a4a44'),('4a1a24','9a2a4a','6a7ae0'),lappet=scrolls('524c4c','1c1819','201c1e'),blanket=scrolls('34323a','0e0e12','16141a'),saddle=skinned('46424a','18161c'),plate=scrolls('7a7a80','2a2830','3a3640'),
      plater=metal('2c3242','0c0e16'),bodice=metal('26304a','0a0e1a'),skin=skinned('a07864','5a3a30'),boot=skinned('14141a','050507'),glove=metal('2e2e3c','0e0e14'),hood=cloth('10408a','041634',fold=.6),wing=quill('6a6a78','b0b0b8','2a2a34'),hair2=strands('8a8c8c','34363a',40),goldr=gold('8a6a30','2c1e0a'),capec=tattered('10347a','061436',None))
    m.coat('blaumeuxx',**H);m.kind(eye='glow',glare='halo',hooffire='halo',flames='light');m.fine(head=1.3,rider=1.5,rhead=1.8);return m
@boss('zelliek')
def zelliek():
    m=Mould('zelliek',tris=2300,tex=1024,res=110);steed(m,'violet',True);k=1.12;T=rides(m,k)
    # white plate edged with gold, violet stones; a circlet with two tall wings, black hair tied, a cape between violet and blue
    for y,r in((-.02,.21),(.06,.19)):m.lathe('rider','plater',[(r*.95*k,y*k-.04),(r*1.1*k,y*k-.01),(r*.85*k,y*k+.05)],T(0,0,0),n=9,crease=25,squash=(1,.85));ring_(m,'rider','goldr',T(0,y-.03,0),(0,1,0),r*1.05*k,.012,9,squash=(1,.85))
    m.sheet('rider','plater',[[T(-.19,.56,.09),T(0,.57,.13),T(.19,.56,.09)],[T(-.19,.4,.13),T(0,.4,.19),T(.19,.4,.13)],[T(-.11,.2,.11),T(0,.16,.15),T(.11,.2,.11)]],step=(6,4),thick=.03);gem(m,'rider',T(0,.42,.2),(0,0,1),.04,q='goldr')
    for s in(1,-1):
        b='riderarm' if s<0 else 'rider'
        for i,(x,y,r) in enumerate(((.25,.6,.15),(.32,.5,.13),(.35,.41,.105))):m.lathe(b,'plater',[(r*1.02*k,-.045),(r*1.12*k,-.01),(r*.8*k,.07),(.02,.11)],T(s*x,y,0),(0,0,-s*(34+i*13)),7,crease=25);m.lathe(b,'goldr',[(r*1.05*k,-.05),(r*1.17*k,-.03),(r*1.07*k,-.01)],T(s*x,y,0),(0,0,-s*(34+i*13)),7,crease=25)
        for zz in(.13,-.12):jewel(m,b,T(s*.34,.62,zz),(s*.6,.4,np.sign(zz)*.7),.038,q='goldr')
        el=T(s*.31,.26,.05);m.lathe(b,'goldr',[(.06*k,-.02),(.085*k,.0),(.06*k,.03)],el,(30,0,0),7)
    m.skin(.012,.5,'rhead');C=T(0,.77,.03);small_face(m,C,.115*k)
    m.sheet('rider','hair2',[[C+V(np.sin(a)*.09,.09,.0+np.cos(a)*.08)*k for a in np.linspace(-PI,PI,9)],[C+V(np.sin(a)*.12,.055-.05*(abs(a)>1.4),-.015+np.cos(a)*.115)*k for a in np.linspace(-PI,PI,9)],[C+V(np.sin(a)*.125,.04-.15*(abs(a)>1.4),-.025+np.cos(a)*.115)*k for a in np.linspace(-PI,PI,9)]],step=(12,4),thick=.03);m.ball('rider','hair2',C+V(0,.08,-.01)*k,(.09*k,.05*k,.09*k),n=8)
    ring_(m,'rider','goldr',C+V(0,.045,-.01)*k,(0,1,.1),.125*k,.016,10);gem(m,'rider',C+V(0,.06,.13)*k,(0,.1,1),.028,q='goldr')
    for s in(1,-1):m.sheet('rider','wing',[[C+V(s*.12,.02,.06)*k,C+V(s*.13,.03,.0)*k,C+V(s*.13,.05,-.06)*k],[C+V(s*.15,.18,.06)*k,C+V(s*.16,.18,-.02)*k,C+V(s*.17,.16,-.12)*k],[C+V(s*.17,.42,-.0)*k,C+V(s*.18,.38,-.07)*k,C+V(s*.2,.28,-.15)*k]],step=(6,6),thick=.02,rim=lambda u:1-.1*abs(((u*4)%1)-.5)*2)
    m.tube('rider','goldr',[C+V(0,.05,-.11)*k,C+V(0,.06,-.17)*k],[.035,.035],6,smooth=1);m.tube('rider','hair2',[C+V(0,.06,-.16)*k,C+V(0,.05,-.26)*k,C+V(0,-.1,-.34)*k,C+V(0,-.3,-.34)*k,C+V(0,-.46,-.28)*k],[.035,.06,.07,.05,.004],6,smooth=2)
    cape(m,T,'capec',k=k)
    G=housing('8a8074','3e362e','6a3a1c');R=[[(-.08,1.08),(-.25,.95),(-.28,.76)],[(-.14,.94),(-.4,.92)],[(-.4,1.05),(-.42,.8)],[(-.4,.92),(-.62,.96)],[(-.6,.76),(-.64,1.0),(-.8,1.12)],[(-.78,.96),(-1.12,1.02)],[(-.9,.78),(-.95,.98)],[(.4,.86),(.15,.9),(.02,.86)],[(-1.1,.8),(-.92,.86)]]
    H=horsecoat(runes(G,'6a4c6a','3a2838',R),('86725a','30261c'),('6a3a1a','200e06'),bone('34363a','101114',rings=9),('2c1a7a','8a80f0'),shield_('465058','a0a898','1c1412'),bone('b8ae90','4a4030'),('3a1440','7a2a7a','4a70e0'),lappet=scrolls('6a605e','28211f','3a302e'),blanket=scrolls('5a6468','20262a','30383c'),saddle=skinned('6a6450','2a2820'),plate=scrolls('8a8a84','343434','5a5a50'),casket=curls('3a1a10','8a5a2a',[[(.0,.5),(.5,.5)]],.1,.7),
      plater=curls(metal('8f8e80','3c3a36'),'5a5548',[[(0,.5),(1,.4)]],.04,.6),mailr=metal('7a766c','2c2a28'),arm=metal('8a8678','36342e'),leg=curls(metal('6c6a78','24242c'),'8a6a30',[[(0,y),(1,y)] for y in(.3,.7)],.04,.8),boot=metal('5a5250','1e1a1a'),glove=metal('8f8a78','3a382e'),skin=skinned('9a7460','5a3c30'),wing=quill('8a8a74','b8b498','5a5a4a'),hair2=strands('1c1a22','050508',40),goldr=gold('8a6a26','2c1e0a'),capec=tattered('34285a','141c5a',None))
    m.coat('zelliek',**H);m.kind(eye='glow',glare='halo',hooffire='halo',flames='light');m.fine(head=1.3,rider=1.5,rhead=1.8);return m
