from boss_e4 import *
# The crypt lords: one body, reared up in front on hooved shins, scythes for hands, a rhinoceros beetle's horn, wing cases on shoulders and tail
LORD={  # shell high, mid, low; horn and trim; back's wing cases, their web; body; legs' band; cloth; eyes; cowl's two; wings
 'anubarak':dict(t='8c8458',m='4c4c28',l='181c10',h='5c3820',hd='2c140c',e='342438',w='8c7c84',b='30331c',c='4c1c44',ey='a040ff',a='8c8058',a2='58341c',wg='7c74a0',v=1),
 'anubrekhan':dict(t='3c5ca4',m='2c2470',l='120c38',h='946838',hd='4c3018',e='0c4c4c',w='1c706c',b='201458',c='302c24',ey='50c840',a='285498',a2='a89468',wg='74707c',v=0),
 'anubarakk':dict(t='6470b0',m='34286c',l='140c30',h='5c6490',hd='242440',e='2478a4',w='90d4ec',b='241440',c='441420',ey='50c0ff',a='58a4c0',a2='28305c',wg='c08cc0',v=2)}
def fret(u,v,w=.1):
    """a border's curling flames, reaching in from an edge at v=1"""
    f=.5+.5*np.sin(u*PI*2*3.5+3*(1-v));g=.5+.5*np.sin(u*PI*2*7+1.2-6*(1-v));return sm(.02,-.02,(1-v)-w-.3*f**4-.12*g**3)
def lordskin(q,kind):
    t,m_,l,h,hd,e,wb,b_=(rgb(q[k]) for k in('t','m','l','h','hd','e','w','b'))
    def web(P,k=5.):return sm(.05,.015,cells(P*k+1.3))*sm(.42,.6,fbm(P*2.1+5,2))
    def f(c):
        P=np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1)/c.S*3;u,v=c.uv.T;n=fbm(P*4,3);g=fbm(np.stack([u*22,v*3,v*0],-1),2)
        if kind=='shell':
            o=mix(t[None],m_[None],sm(.12,.6,v+.4*(n-.5)));o=mix(o,l[None],sm(.5,1.,v+.35*(n-.5)))*(.82+.36*g)[:,None];o=mix(o,(t*1.35+.04)[None],sm(.5,.8,n)*sm(.5,.15,v)*.45)
            if q['v']==1:o=mix(o,(t*1.15)[None],web(P,3.4)*.75)
            if q['v']==2:o=mix(o,rgb('a8dcf0')[None],sm(.0,.06,(v-.62)-.3*abs(((u*5)%1)-.5)*1.4)*sm(.98,.9,v)*.9)
            k=np.maximum(sm(.06,.04,np.minimum(u,1-u)),sm(.93,.95,v));return mix(o,(h*(.75+.5*g)[:,None]),k)
        if kind=='fretted':
            o=mix(t[None]*.7,m_[None],sm(.1,.6,v+.4*(n-.5)))*(.8+.4*g)[:,None];k=np.maximum(fret(u,v),np.maximum(fret(v,1-u*1.3,.05),fret(v+.3,1-(1-u)*1.3,.05)));k2=sm(.45,.0,abs(k-.5));o=mix(o,(h*(.8+.5*g)[:,None]),k);return mix(o,(hd*.5)[None],k2*.6)
        if kind=='case':
            o=e[None]*(.55+.8*n)[:,None]*(.85+.3*g)[:,None];o=mix(o,wb[None],(web(P,2.6) if q['v'] else sm(.5,.8,n)*.35)*(1. if q['v']!=1 else .8));o=mix(o,(h*.9)[None]*(.6+.6*abs(np.sin(u*60)))[:,None],np.maximum(sm(.93,.95,v),sm(.04,.02,np.minimum(u,1-u))));return o
        if kind=='hornp':
            o=mix(m_[None]*1.1,l[None],sm(.1,.5,v))*(.8+.4*n)[:,None];o=mix(o,(h*(.8+.5*g)[:,None]),np.maximum(sm(.5,.7,v+.2*(n-.5)),sm(.8,.95,abs(u*2-1))*.6));return mix(o,clip(h*1.7,0,1)[None],sm(.8,1,v)*.6)
        if kind=='limb':
            o=mix(b_[None]*1.5,b_[None]*.5,sm(-.6,.7,-c.N[:,1]+(n-.5)*1.6));o=mix(o,(t*.9)[None],sm(.55,.85,n)*.55);s_=np.maximum(sm(.02,.005,abs(v-.55+.12*np.cos(u*PI*4))),sm(.93,.96,v)*(abs(c.N[:,0])<2)*(c.uv[:,1]<1.01)*sm(.0,.02,c.uv[:,0])*sm(1.,.98,c.uv[:,0]));return mix(o,(h*(.7+.6*g)[:,None]),s_*.9) if q['v']!=2 else mix(mix(o,(h*(.8+.5*g)[:,None]),s_),wb[None],sm(.5,.6,v+.25*np.sin(u*30))*web(P,6)*.9)
        if kind=='body':
            z=c.P[:,1]*3.4-abs(c.P[:,0])*1.4;k=abs(z-np.floor(z)-.5)*2;o=mix(b_[None]*.35,b_[None]*1.35,sm(.98,.45,k)*(.5+.7*n));return mix(o,(h*.75)[None],sm(.86,.93,k)*.75*sm(.75,.55,abs(c.P[:,0])))
    return f
@boss('anubarak','anubrekhan','anubarakk')
def cryptlord():
    m=Mould('anubarak',tris=1500,res=110);m.grain=3.4;s=m.skin
    s(.05,1,'body')
    # a low hull, and the trunk that rears up and leans forward off its front
    m.ell('Body','bodyp',(0,.95,-.15),(.62,.5,.72));m.ell('Abdomen','bodyp',(0,.95,-1.0),(.66,.44,.62));m.ell('Body','bodyp',(0,1.5,.15),(.56,.6,.5));m.ell('Body','bodyp',(0,2.1,.16),(.55,.6,.46),(12,0,0));m.ell('Body','bodyp',(0,2.65,.28),(.62,.42,.46),(20,0,0));m.ell('Body','bodyp',(.42,2.62,.36),(.3,.3,.3),both=True)
    # shoulder shells, hung like a cloak from the neck to the elbow
    def sh(p,R,st,b='Body',rim=None,th=.05,both=True):m.sheet(b,p,R,step=st,thick=th,both=both,rim=rim)
    sh('shell',[[(.2,2.98,.72),(.3,3.12,.42),(.28,3.12,.05),(.2,3.0,-.2)],[(.5,2.78,.86),(.74,2.92,.48),(.72,2.9,.02),(.48,2.8,-.3)],[(.74,2.38,.94),(1.04,2.42,.5),(.98,2.42,.0),(.66,2.4,-.34)],[(.74,1.9,.92),(1.13,1.78,.52),(1.06,1.86,.06),(.68,1.98,-.26)]],(6,5),rim=lambda u:.9+.1*abs(np.cos(u*PI*3)))
    # the striped cowl down the nape, wing cases behind it, and thin wings from under them
    m.sheet('Body','cowl',[[(-.34,3.05,.62),(-.2,3.16,.72),(0,3.2,.76),(.2,3.16,.72),(.34,3.05,.62)],[(-.42,3.12,.2),(-.22,3.24,.26),(0,3.28,.28),(.22,3.24,.26),(.42,3.12,.2)],[(-.46,3.05,-.16),(-.22,3.18,-.16),(0,3.22,-.16),(.22,3.18,-.16),(.46,3.05,-.16)]],step=(8,4),thick=.04)
    sh('case',[[(.02,3.2,.06),(.3,3.16,.06),(.56,2.98,.04)],[(.02,3.3,-.4),(.42,3.22,-.36),(.78,2.96,-.3)],[(.02,3.16,-.86),(.38,3.1,-.8),(.74,2.86,-.66)],[(.03,2.9,-1.16),(.28,2.86,-1.1),(.52,2.74,-.94)]],(5,4))
    def wing(b,at,to,w,up):
        at,to=V(*at),V(*to);d=nrm(to-at);sd=nrm(np.cross(d,V(*up)));L=np.linalg.norm(to-at);m.sheet(b,'wing',[[at+d*L*t+sd*w*k*q for q in(-1,0,1)] for t,k in((0,.25),(.4,.7),(.75,1.),(.93,.8),(1,.3))],step=(3,5),thick=.004,both=True)
    wing('Body',(.25,2.86,-.8),(.62,2.6,-1.85),.22,(0,1,.2));wing('Body',(.2,2.75,-.8),(.42,2.2,-1.7),.2,(.5,1,.3))
    sh('case',[[(.02,1.5,-.72),(.4,1.42,-.7),(.72,1.12,-.66)],[(.02,1.62,-1.2),(.52,1.5,-1.14),(.94,1.08,-1.04)],[(.02,1.46,-1.72),(.48,1.36,-1.62),(.92,.98,-1.4)],[(.03,1.18,-2.04),(.36,1.12,-1.94),(.7,.9,-1.74)]],(5,4),b='Abdomen')
    wing('Abdomen',(.3,1.12,-1.7),(.52,.72,-2.42),.24,(.35,1,.0))
    # the plates at its flanks, with their curling borders; hooked horns round the waist
    sh('fretted',[[(.52,1.5,.5),(.66,1.62,.1),(.62,1.6,-.4),(.5,1.45,-.8)],[(.72,1.1,.52),(.86,1.12,.08),(.84,1.12,-.42),(.7,1.05,-.8)],[(.68,.62,.36),(.8,.5,.02),(.78,.56,-.42),(.64,.66,-.72)]],(7,5),rim=lambda u:.75+.25*abs(np.cos(u*PI*2.5)))
    for q in((.62,1.5,-.35,.95,1.98,-.75),(.6,1.52,-.1,.86,2.02,-.42)):m.tube('Body','hornp',[q[:3],((q[0]+q[3])/2+.08,(q[1]+q[4])/2-.02,(q[2]+q[5])/2),q[3:]],[.075,.07,.004],n=5,smooth=2,both=True)
    m.tube('Body','hornp',[(.1,1.5,.62),(.6,1.42,.86),(1.05,1.5,.95),(1.42,1.72,.9),(1.72,1.98,.72)],[.16,.17,.12,.07,.004],n=6,flat=.8,smooth=2,both=True)
    m.tube('Body','cloth',[(-.62,1.5,.72),(-.3,1.34,.86),(0,1.28,.9),(.3,1.34,.86),(.62,1.5,.72)],[.1,.15,.17,.15,.1],n=7,smooth=1)
    m.sheet('Body','fretted',[[(-.2,1.38,1.0),(0,1.4,1.06),(.2,1.38,1.0)],[(-.25,1.1,1.0),(0,1.08,1.08),(.25,1.1,1.0)],[(-.14,.82,.94),(0,.68,1.0),(.14,.82,.94)]],step=(4,4),thick=.05)
    # arms: shoulder to elbow, wrapped cuff, then a long serrated scythe to the ground
    s(.03,.6,'arms');m.cap('FrontLeg.*','limb',(.6,2.55,.55),(.84,1.98,1.0),.2,.17);m.ell('FrontLeg2.*','bodyp',(.85,1.93,1.04),(.2,.2,.2))
    m.tube('FrontLeg2.*','limb',[(.87,2.02,1.0),(.74,1.55,1.16),(.62,1.2,1.28)],[.16,.23,.16],n=7,smooth=2);m.tube('FrontLeg2.*','cloth',[(.70,1.46,1.18),(.64,1.28,1.25)],[.2,.185],n=7,smooth=1)
    m.tube('FrontLeg3.*','scythe',[(.64,1.3,1.24),(.52,.95,1.36),(.46,.6,1.5),(.62,.28,1.72),(.98,.03,1.98)],[.14,.2,.18,.13,.004],n=6,flat=.45,up=(.8,0,-.6),smooth=2)
    for p,d in(((.42,.75,1.36),(-.2,-.05,-.12)),((.4,.56,1.42),(-.21,-.08,-.1)),((.46,.38,1.52),(-.17,-.15,-.09)),((.6,.24,1.62),(-.06,-.18,-.1)),((.76,.16,1.72),(.0,-.16,-.12)),((.66,.4,1.8),(.04,.14,.1)),((.8,.24,1.9),(.06,.13,.08))):
        p=V(*p);m.tube('FrontLeg3.*','hornp',[p-V(*d)*.3,p+V(*d)*.3,p+V(*d)],[.06,.045,.003],n=4,smooth=1,both=True)
    # legs: a ribbed thigh to a horned knee, a great tapered shin, its cuff, and a dark hoof
    for n,a,k,ft in(('MidFrontLeg',(.45,.95,.15),(1.3,1.62,.6),(1.86,.02,1.32)),('BackLeg',(.45,.95,-.7),(1.24,1.55,-1.32),(1.8,.02,-1.95))):
        a,k,ft=V(*a),V(*k),V(*ft);o=nrm((k-a)*(1,0,1));sd=nrm(np.cross((0,1,0),o));d=ft-k
        m.tube(n+'.*','rib',[a,(a+k)/2+V(0,-.02,0),k],[.2,.17,.15],n=7,smooth=2)
        m.tube(n+'2.*','limb',[k+V(0,.08,0)-o*.06,k+d*.16+o*.05,k+d*.42+o*.1,k+d*.62+o*.06],[.17,.22,.25,.27],n=8,smooth=1);m.tube(n+'2.*','hornp',[k-V(0,.02,0),k+V(0,.3,0)-o*.1,k+V(0,.66,0)-o*.08,k+V(0,1.02,0)+o*.06],[.2,.14,.085,.004],n=6,smooth=2)
        m.tube(n+'2.*','trimh',[k+d*.57+o*.07,k+d*.68+o*.05],[.29,.3],n=8,smooth=1);m.tube(n+'2.*','hoof',[k+d*.64+o*.05,k+d*.8+o*.04,ft],[.275,.24,.02],n=8,smooth=2);m.tube(n+'2.*','hornp',[k+d*.2+o*.2,k+d*.3+o*.34,k+d*.26+o*.48],[.09,.06,.003],n=5,smooth=1)
        m.tube(n+'2.*','cloth',[k+d*.1+o*.02,k+d*.2+o*.05],[.22,.235],n=8,smooth=1)
    # the head: a masked beetle's face low under the cowl, plated brow, a jointed trunk of mouthparts, and the horn sweeping out and up
    H=V(0,2.82,.86)
    B_='Body'
    s(.02,.8,'face');m.ell(B_,'facep',H,(.24,.27,.26));m.ell(B_,'facep',H+(.15,-.02,.12),(.1,.12,.12),both=True);m.cap(B_,'facep',H+(0,-.12,.18),H+(0,-.24,.26),.11,.08);m.ball(B_,'eye',H+(.105,.02,.245),(.062,.03,.03),look=(.4,-.1,1),both=True,n=9)
    m.sheet(B_,'shell',[[H+(-.3,.1,.02),H+(-.16,.28,.14),H+(0,.34,.18),H+(.16,.28,.14),H+(.3,.1,.02)],[H+(-.3,.02,.18),H+(-.16,.12,.34),H+(0,.12,.42),H+(.16,.12,.34),H+(.3,.02,.18)]],step=(8,3),thick=.05,rim=lambda u:.8+.2*abs(np.cos(u*PI*2)))
    m.tube(B_,'hornp',[H+(0,.2,.2),H+(0,.16,.58),H+(0,.22,.92),H+(0,.5,1.14),H+(0,.92,1.2),H+(0,1.26,1.12)],[.17,.14,.115,.09,.055,.004],n=7,smooth=2);m.tube(B_,'hornp',[H+(0,.1,.6),H+(0,-.05,.74),H+(0,-.1,.9)],[.06,.045,.003],n=5,smooth=1);m.tube(B_,'hornp',[H+(.1,.17,.36),H+(.22,.24,.5),H+(.24,.4,.62)],[.06,.045,.003],n=5,smooth=1,both=True)
    m.tube(B_,'trimh',[H+(0,-.16,.28),H+(0,-.34,.34),H+(0,-.52,.3)],[.09,.075,.03],n=6,smooth=2);m.tube(B_,'hornp',[H+(.12,-.16,.24),H+(.2,-.3,.34),H+(.08,-.42,.42)],[.055,.05,.003],n=5,smooth=2,both=True)
    m.sheet(B_,'cowl2',[[H+(.25,.12,-.05),H+(.4,.06,-.1)],[H+(.28,-.4,.0),H+(.44,-.44,-.04)],[H+(.3,-.95,.05),H+(.42,-.98,.02)]],step=(2,5),thick=.04,both=True)
    for w,Q in LORD.items():
        a,a2=rgb(Q['a']),rgb(Q['a2']);h,hd=rgb(Q['h']),rgb(Q['hd'])
        m.coat(w,bodyp=lordskin(Q,'body'),shell=lordskin(Q,'shell'),fretted=lordskin(Q,'fretted'),case=lordskin(Q,'case'),hornp=lordskin(Q,'hornp'),limb=lordskin(Q,'limb'),scythe=lordskin(Q,'hornp'),
            cowl=lambda c,a=a,a2=a2:mix(a[None],a2[None],sm(.4,.5,abs(((c.uv[:,1]*4)%1)-.5)*2))*(.7+.5*fbm(c.P*5))[:,None]*(1-.6*sm(.1,.03,abs(((c.uv[:,0]*5)%1)-.5)))[:,None],cowl2=lambda c,a=a,a2=a2:mix(a[None],a2[None],sm(.4,.5,abs(((c.uv[:,1]*6)%1)-.5)*2))*(.6+.5*fbm(c.P*5))[:,None],
            cloth=lambda c,k=rgb(Q['c']):k[None]*(.45+1.3*fbm(np.stack([c.uv[:,0]*3,c.uv[:,1]*16,c.P[:,0]*0],-1),2))[:,None],trimh=lambda c,h=h,hd=hd:mix(hd[None],h[None],sm(.25,.6,abs(np.sin(c.uv[:,1]*PI*3)))*(.6+.6*fbm(c.P*6))),rib=bands('2c2824','080808',n=22,way=(.35,.3,0)),hoof=lambda c:mix(rgb('3c3a3c')[None],rgb('0a0a0c')[None],sm(.0,.7,c.uv[:,1]+.4*(fbm(np.stack([c.uv[:,0]*24,c.uv[:,1]*2,c.uv[:,0]*0],-1),2)-.5))),
            facep=skinned(Q['b'],'0c0a08',Q['h'],k=.35),eye=ember(Q['ey']),wing=lambda c,k=rgb(Q['wg']):mix(k[None]*(.7+.5*fbm(c.P*3))[:,None],k[None]*.3,sm(.12,.04,np.minimum(abs(((c.uv[:,1]*11+(np.floor(c.uv[:,0]*7)%2)*.5)%1)-.5),abs(((c.uv[:,0]*7)%1)-.5)*.8))))
    m.lift.update(wing=.75);m.kind(eye='glow',wing='clear');m.fine(face=2.);return m
