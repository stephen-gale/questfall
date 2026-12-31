from boss_c0 import *
# The eredar lords: Archimonde (bronze, a fan of plates behind him), Prince Malchezaar (violet, Gorehowl), Lord Jaraxxus (red)
def mask(c):
    """a snarling bronze face on a plate: u across, v from the brow to the chin"""
    u,v=c.uv.T;x=abs(u-.5);o=plated('5c3a16','b88a3c','1a0c04',wu=.09,wv=.08)(c);D=rgb('150903');G=rgb('d8a850')
    e=sm(1.1,.7,np.hypot((x-.17-.0*v)/.13,(v-.5+(x-.17)*.6)/.055));o=mix(o,D[None],e);o=mix(o,G[None],ln(x,v,[(.05,.47),(.17,.42),(.36,.3)],.025)*.9);o=mix(o,G[None],ln(x,v,[(.0,.3),(0,.64)],.035)*.8);o=mix(o,D[None],ln(x,v,[(.07,.64),(.1,.6),(.09,.45)],.018)*.8)
    m_=sm(1.1,.8,np.hypot(x/.27,(v-.79)/.075));o=mix(o,D[None],m_);t=sm(.1,.3,abs((u*13)%1-.5)*1.0)*m_*sm(.01,.02,abs(v-.79));o=mix(o,rgb('c8a468')[None],t);o=mix(o,G[None],ln(x,v,[(.08,.08),(.1,.2),(.24,.26),(.2,.12)],.018)*.8);return mix(o,D[None],ln(x,v,[(.12,.68),(.3,.72),(.34,.86)],.02)*.7)
def eredar(name,like,arch=False,axe=False,tones=(),lift=0.):
    m=Mould(name,like=like,tris=2500,res=130);m.strict=1
    if lift:taller(m,lift)
    r=rig(m);m.hold('upperarm.*',(0,0,-20));m.hold('lowerarm.*',(0,-14,-8));hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u
    m.skin(.03,3.,'body');torso(m,waist=.56,w=1.06);arm(m,k=1.0);l=leg(m,'skin',.98,hock=.2,knee=.14,hoof=None,calf=1.1)
    if axe:
        r2=rig(m);fingers_side(m,1);fist_side(m,-1)
    else:fingers(m,'skin','claw',k=1.05,long=1.05,cl=.6)
    hoof(m,k=1.4,h=.3,ln_=1.05)
    s=.46;C=H+(0,.26,.05);p=face(m,C,s,ear=(.32,.62,-.14),jaw=1.02,brow=1.35,gaunt=1.1,nose=1.15,earw=.2,eye_r=1.45);m.ell('head','skin',p(0,.36,-.06),V(.27,.3,.27)*s);m.ell('head','skin',p(0,.33,.14),V(.17,.22,.13)*s,(-14,0,0))
    for a,b,q in(((.2,.42,-.02),(.34,.62,-.12),.1),((.0,.5,-.02),(0,.86,-.2),.12),((.22,.3,-.2),(.34,.46,-.42),.09)):
        for sg in((1,-1) if a[0] else(1,)):spike(m,'head','skin',p(a[0]*sg,*a[1:]),p(b[0]*sg,*b[1:]),q*s,n=5)
    # the two bound tendrils of his chin
    T=[(.1,-.4,.3),(.14,-.56,.46),(.155,-.78,.6),(.165,-1.02,.7),(.17,-1.42,.76)];m.tube('head','skin',[p(*q) for q in T],[.06*s,.06*s,.052*s,.036*s,.003],n=6,smooth=1,both=True);m.tube('head','trim',[p(.142,-.6,.49),p(.15,-.7,.55)],[.075*s,.07*s],n=6,smooth=1,both=True)
    # a torc of fangs, pauldrons: a great roundel folded over each shoulder, a beaked beam out past the arm
    ring(m,'chest','brass',(0,S[1]+.085*u,.03),w*.42,w*.36,.035,tilt=-.05,seg=12)
    for x in(.1,.2):spike(m,'chest','brass',(w*x*2,S[1]+.03,w*.4),(w*x*2.3,S[1]-.07,w*.47),.022,both=True)
    y=S[1];k=w/.47;P=lambda q:(q[0]*k,y+q[1]*k,q[2]*k)
    rows=[[(.38,-.13,.33),(.5,-.17,.34),(.62,-.1,.32)],[(.25,.04,.36),(.48,.04,.44),(.71,.06,.36)],[(.26,.22,.27),(.49,.25,.34),(.77,.22,.26)],[(.28,.33,.02),(.5,.36,.02),(.8,.32,.0)],[(.26,.22,-.24),(.49,.25,-.3),(.77,.22,-.24)],[(.25,.04,-.3),(.48,.04,-.37),(.71,.06,-.3)],[(.38,-.13,-.28),(.5,-.17,-.3),(.62,-.1,-.27)]]
    m.sheet('chest','roundel',[[P(q) for q in R] for R in rows],both=True,thick=.05,step=(5,10))
    shell(m,'chest','beam',P((.55,.24,-.02)),P((1.16,.13,-.1)),.2*k,.115*k,mid=.15*k,up=(0,1,0),flat=1.15,step=(10,3),thick=.04,both=True,rim=lambda t:.84+.16*abs(np.cos(t*PI)));m.sheet('chest','beam',[[P((.6,.34,.12)),P((.6,.42,0)),P((.6,.34,-.14))],[P((.9,.26,.1)),P((.9,.33,-.04)),P((.9,.26,-.18))],[P((1.24,.06,.02)),P((1.26,.12,-.1)),P((1.24,.06,-.2))]],both=True,thick=.04,step=(4,4))
    # bracers: a pointed cuff and a taller guard outside it, on Archimonde a snarling face
    L=W[0]-E[0]
    shell(m,'lowerarm.*','plate',W+(.02,0,0),E+(.0*L,0,0),w*.21,w*.35,mid=w*.31,up=(0,1,0),step=(14,3),thick=.035,rim=lambda t:.7+.3*abs(np.cos(t*PI*2))**3)
    shell(m,'lowerarm.*','guard',E+(-.24*L,.05,0),W+(.12*L,.0,0),w*.16,w*.2,mid=w*.4,up=(0,1,0),span=(-78,78),step=(8,4),thick=.04,rim=lambda t:.8+.2*(1-abs(t-.5)*2));spike(m,'lowerarm.*','trim',E+(.04,w*.3,0),E+(-.32*L,w*.52,0),w*.085)
    for z in(1,-1):spike(m,'lowerarm.*','trim',E+(.1*L,w*.2,z*w*.27),E+(-.16*L,w*.3,z*w*.42),w*.06)
    # the skirt: a leather kilt, tassets, chains of rings
    kw=1.13
    shell(m,'hips','kilt',(0,hy+.17*u,0),(0,hy-.3*u,.01),(l.x+w*.2)*kw,(l.x+w*.56)*kw,mid=(l.x+w*.46)*kw*(1+(kw-1)*.6),flat=.8,step=(16,3),thick=.03,rim=lambda t:.92+.08*np.cos(t*PI*6));ring(m,'hips','kilt',(0,hy+.17*u,0),l.x+w*.21,(l.x+w*.21)*.8,.035,seg=14)
    for a in(28,62,98,140):
        for sg in(1,-1):
            t=np.radians(a)*sg;c=V(np.sin(t)*(l.x+w*.53)*kw,hy-.04*u,np.cos(t)*(l.x+w*.53)*.82*kw);b=w*(.13 if a<100 else .1);Lg=u*(.5 if a==62 else .4);m.plate('hips','tass',[(-b,.0),(b,.0),(b*1.25,-Lg*.6),(b*.5,-Lg*.8),(b*.2,-Lg),(-b*.4,-Lg*.82),(-b*1.25,-Lg*.66)],c,(4,np.degrees(t),sg*8),thick=.03,bevel=.4)
            o=V(np.sin(t),0,np.cos(t));ringlet(m,c+o*.02+V(0,.1*u,0),o,.045,.013);ringlet(m,c+o*.045+V(w*.14*sg*np.cos(t),-.05*u,-w*.14*np.sin(t)*sg),o,.036,.01)
    if arch:
        z=(l.x+w*.52)*.82;m.plate('hips','mask',[(0,.22),(.07,.17),(.17,.24),(.16,.1),(.12,-.02),(.06,-.14),(0,-.18),(-.06,-.14),(-.12,-.02),(-.16,.1),(-.17,.24),(-.07,.17)],(0,hy+.08*u,z),(-4,0,0),thick=.07,bow=.05)
        for i in range(3):
            yy=hy-.16*u-i*.2*u;b=.13-.006*i;m.plate('hips','plate',[(-b,.09),(b,.09),(b*1.12,0),(b*.8,-.09),(0,-.15),(-b*.8,-.09),(-b*1.12,0)],(0,yy,z+.02+.015*(3-i)),(-6,0,0),thick=.05)
        B=lambda O,x,yy,roll,zz=-w*.66:m.plate('chest','plate',O,(x,yy,zz),(-10,0,roll),thick=.045,bevel=.5)
        B([(-.05,0),(-.11,.42),(-.09,.5),(-.17,.64),(0,.92),(.17,.64),(.09,.5),(.11,.42),(.05,0)],0,y-.14,0)
        for sg in(1,-1):
            q=lambda O:[(a*sg,b) for a,b in O];B(q([(-.05,0),(-.08,.45),(-.1,.74),(.06,.8),(.2,.74),(.34,.56),(.17,.64),(.09,.6),(.07,.45),(.06,0)]),.05*sg,y-.12,-24*sg,-w*.62);B(q([(-.06,0),(-.09,.5),(-.09,.72),(.0,.86),(.14,.98),(.36,1.06),(.18,.88),(.1,.66),(.09,.42),(.06,0)]),.08*sg,y-.12,-52*sg,-w*.56)
    # legs: knee plates with a hanging point, shin guards strapped on, spurred
    x=l.x;K=r.K[1];kz=l.knee[2]
    shell(m,'lowerleg.*','plate',(x,K+.2,kz-.02),(x,K-.17,kz-.02),w*.36,w*.33,mid=w*.4,span=(-85,85),step=(10,3),thick=.045,rim=lambda t:.66+.34*(1-abs(t-.5)*2)**1.4);spike(m,'lowerleg.*','trim',(x,K+.17,kz+w*.36),(x,K+.32,kz+w*.4),.045)
    if arch:ringlet(m,(x,K-.2,kz+w*.4),(0,0,1),.05,.018,bone='lowerleg.*')
    shell(m,'lowerleg.*','plate',(x,K-.12,.05),(x,.24,.07),w*.27,w*.46,mid=w*.35,span=(-80,80),step=(10,3),thick=.045,rim=lambda t:.85+.15*abs(np.cos(t*PI)));
    for q in(1,-1):spike(m,'lowerleg.*','trim',(x+q*w*.3,.33,.2),(x+q*w*.5,.27,.34),.03)
    # his tail: plated above, ringed, a blade at its end
    t0=[(0,hy-.02,-w*.4),(0,hy-.28*u,-w*1.0),(0,hy-.62*u,-w*1.45),(0,hy-.95*u,-w*1.95),(0,hy-.98*u,-w*2.6),(0,hy-.82*u,-w*3.2)];m.chain('tail',t0,'hips');m.tube('tail+','skin',t0,[w*.3,w*.28,w*.2,w*.13,w*.1,.004],n=8,smooth=2)
    for i in range(3):m.sway(f'tail{i+1}',(0,7,0),1,i*.7)
    for i in range(3):a=V(*t0[i])*.4+V(*t0[i+1])*.6 if i else V(*t0[0])*.5+V(*t0[1])*.5;q=w*(.27-.05*i);m.sheet(f'tail{i}','skin',[[a+(-q,.0,.03),a+(0,q*1.05,.02),a+(q,.0,.03)],[a+(-q*.9,-.12*u,-q*1.2),a+(0,.03*u,-q*2.1),a+(q*.9,-.12*u,-q*1.2)]],rim=lambda t:.6+.4*(1-abs(t-.5)*2),step=(6,2),thick=.04)
    m.tube('tail3','plate',[V(*t0[3])*1.08-V(*t0[2])*.08,V(*t0[4])*.7+V(*t0[3])*.3],[w*.17,w*.15],n=8,smooth=1)
    if axe:
        G=V(-r.G[0],r.G[1],r.G[2]);A=[(.02,.22),(-.12,.17),(-.18,.36),(-.44,.52),(-.37,.24),(-.44,.03),(-.37,-.18),(-.47,-.5),(-.19,-.32),(-.12,-.15),(.02,-.2)]
        zz=.98;m.tube('handslot.r','haft',[G+(0,0,-.62),G+(0,0,1.22)],[.034,.034],n=6,smooth=1);m.plate('handslot.r','edge',A,G+(0,0,zz),(90,0,0),thick=.05,bevel=.6);m.plate('handslot.r','edge',[(-.0,.1),(.2,.05),(.02,-.08)],G+(0,0,zz),(90,0,0),thick=.05)
        for q,d in((-.24,.13),(-.24,-.1)):m.ball('handslot.r','pit',G+(q,0,zz+d),(.045,.03,.045),n=7)
        m.tube('handslot.r','trim',[G+(0,0,1.2),G+(0,0,1.42)],[.05,.004],n=6,smooth=1);m.tube('handslot.r','trim',[G+(0,0,-.6),G+(0,0,-.7)],[.05,.03],n=6,smooth=1)
        for q in(-.3,-.1,.25,.5):m.tube('handslot.r','trim',[G+(0,0,q+.0),G+(0,0,q+.05)],[.043,.043],n=6,smooth=1)
    m.kind(glow='glow')
    for n,c in dict(tones).items():
        def round_(c_,c=c):
            u_,v=c_.uv.T;o=plated(c['plate'],c['trim'],c['pd'],wu=.085,wv=.04)(c_);vv=np.minimum(v,1-v);x_=(u_-.5);y_=(vv-.2)*2.1;q=np.hypot(x_,y_)+1e-6;th=np.arctan2(y_,x_)/(2*PI);sp=abs(((q/.24-th)%1)-.5)*2;o=mix(o,rgb(c['face2'])[None]*(.7+.6*fbm(c_.P*20))[:,None],sm(.44,.4,q)*sm(.0,.5,sp));o=mix(o,rgb(c['pd'])[None],sm(.4,.1,sp)*sm(.44,.4,q)*.85);return mix(o,clip(rgb(c['trim'])*1.5,0,1)[None],sm(.05,.02,abs(q-.43))*.7)
        m.coat(n,skin=skinned(c['skin'],c['dk'],pores=64,k=.22),plate=plated(c['plate'],c['trim'],c['pd'],wu=.07,wv=.09,scroll=c['scroll'],cells=(3,2)),guard=mask if arch else plated(c['face2'],c['trim'],c['pd'],wu=.09,wv=.09,scroll=c['scroll'],cells=(2,3)),mask=lambda c_:mask(NS(**{**c_.__dict__,'uv':np.c_[c_.uv[:,0],1-c_.uv[:,1]]})),roundel=round_,beam=plated(c['face2'],c['trim'],c['pd'],wu=.08,wv=.08,scroll=c['scroll'],cells=(5,2)),brass=metal(c['brass'],'2a1406',k=.7),trim=metal(c['trim'],c['pd'],k=.5),kilt=leather(c['kilt'],'160a04',stitch=c['brass']),tass=plated(c['face2'],c['trim'],c['pd'],wu=.14,wv=.09,scroll=c['scroll'],cells=(1.5,3)),claw=bone(c['dk'],'0c0a12'),hoof=bone(c['hoof'],c['hd'],rings=0),glow=c['eye'],haft=wood('3c2418','1a0c08',way=2),edge=plated('5a5a62','a8a8a8','1c1a20',wu=.02,wv=.02,scroll='8a7050',cells=(2,4)),pit=flat('0a0808'))
        m.over(flesh(m,('skin',),c['dk'],c['lt']),only=[n]);m.over(faced(m,p,s,('skin',),c['dk'],c['lt'],socket='14141a',k=.95,over=[([(0,.5),(.03,.36),(0,.2)],.012,c['dk']),([(.1,.55),(.14,.4),(.08,.26),(.12,.18)],.013,c['dk']),([(.24,.48),(.22,.34),(.27,.2)],.013,c['dk'])]),only=[n])
        def straps(c_,col,c=c):
            g=c_.m('skin')*(c_.P[:,1]<K+.25)*(c_.P[:,2]>-.5);b=np.maximum.reduce([sm(.035,.028,abs(c_.P[:,1]-q)) for q in(K+.08,K-.14,K*.52)]);return mix(col,rgb(c['kilt'])[None]*(.6+.7*fbm(c_.P*16))[:,None],b*g)
        m.over(straps,only=[n])
        if arch:m.over(lambda c_,col:mix(col,rgb('6a4416')[None]*(.6+.8*fbm(c_.P*18))[:,None],c_.m('skin')*sm(.05,.045,abs(abs(c_.P[:,0])-(S[0]+.62*(E[0]-S[0]))))*(c_.P[:,1]>y-.4)*(abs(c_.P[:,0])>w)),only=[n])
    m.over(grade(m,.62));m.fine(head=1.9);return m
def ringlet(m,at,way,R,r,bone='hips'):
    w=nrm(V(*way));a=nrm(np.cross((0,1,0),w));b=np.cross(w,a);m.tube(bone,'trim',[V(*at)+(a*np.cos(t)+b*np.sin(t))*R for t in np.linspace(0,2*PI,8)],r,n=3,smooth=1,cap=False)
def _one(m,sg,f,*a,**k):
    n=len(m.hard);s=len(m.groups[-1]['l']);f(m,*a,**k)
    m.hard[n:]=[h for h in m.hard[n:] if h['part'].lower().endswith('l' if sg>0 else 'r')]
    m.groups[-1]['l'][s:]=[q for q in m.groups[-1]['l'][s:] if q['x']==sg]
def fingers_side(m,sg):_one(m,sg,fingers,'skin','claw',k=1.05,long=1.05,cl=.6)
def fist_side(m,sg):_one(m,sg,fist,'skin',k=1.05)
ARCH=dict(skin='565d7c',dk='181b32',lt='9aa2bc',plate='4a2c12',pd='140a04',face2='4a2a14',trim='8c6630',scroll='a8743a',brass='7a5626',kilt='3c2612',hoof='1c2250',hd='080a22',eye='6cae18')
MALC=dict(skin='544c68',dk='191428',lt='968fa8',plate='3a322c',pd='100c10',face2='2c2038',trim='625650',scroll='6a5e56',brass='6a4a22',kilt='3a2612',hoof='241a44',hd='0c081e',eye='6cae18')
JARX=dict(skin='6e2316',dk='240806',lt='a85a40',plate='401612',pd='0e0808',face2='4a1412',trim='544c44',scroll='5c5048',brass='7a5424',kilt='3a2c18',hoof='3a0c08',hd='140404',eye='7ab018')
@boss('archimonde')
def archimonde():return eredar('archimonde','archimonde',arch=True,tones=[('archimonde',ARCH)])
@boss('malchezzar')
def malchezzar():return eredar('malchezzar','malchezzar',axe=True,tones=[('malchezzar',MALC)],lift=.12)
@boss('jaraxxus')
def jaraxxus():return eredar('jaraxxus','jaraxxus',tones=[('jaraxxus',JARX)],lift=.05)
