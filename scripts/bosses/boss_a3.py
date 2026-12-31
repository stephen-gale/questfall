from boss_a2 import *
# The frost wyrms: bones on the great dragons' build (boss_a1): Sapphiron and Felmyst, Nightbane burning, Sindragosa in rags
BIG=1.5  # (their old bones were smaller: how far their moves travel)
def bon(m,part,a,b,r,mat='bone',both=False,n=6,ends=(1.45,1.35),mid=.8):
    """a long bone: a knuckle at each end"""
    a,b=V(*a),V(*b);m.tube(part,mat,[a,a*.8+b*.2,a*.2+b*.8,b],[r*ends[0],r*mid,r*mid,r*ends[1]],n=min(n,5),both=both,smooth=1,cap=False)
def bonehide(a,dark,n=5):
    """old bone: pitted, cracked, brown in its hollows"""
    a,d=rgb(a),rgb(dark)
    def f(c):q=c.P/c.S;w=fbm(q*n*2,3);k=abs(fbm(q*V(22,9,22)+3,2)-.5);o=mix(a[None],d[None],clip(sm(.42,.75,w)*.7+sm(.04,.0,k)*.22,0,1));return o*(.85+.3*fbm(q*40))[:,None]
    return f
def wyrmbody(m,sin=False,tris=None):
    m.ease([a['name'] for a in m.G.g['animations']],['hips'],BIG,'translation')
    m.to(hips=(0,2.05,-1.1),chest=(0,2.15,-.2),neck_0=(0,2.3,.95),neck_1=(0,2.42,1.45),neck_2=(0,2.5,1.9),neck_3=(0,2.55,2.25),head=(0,2.6,2.55),jaw=(0,2.44,2.67),
        upperarm_=(.55,1.8,.8),forearm_=(.72,.95,.35),hand_=(.72,.3,1.0),fingers_=(.72,.16,1.25),wing1_=(.5,2.5,.45),wing2_=(.8,3.1,-.85),finger0_=(.62,4.15,1.25),finger1_=(.62,4.15,1.25),finger2_=(.62,4.15,1.25),finger3_=(.62,4.15,1.25),
        tail_0=(0,2.05,-1.3),tail_1=(0,1.75,-1.95),tail_2=(0,1.45,-2.6),tail_3=(0,1.2,-3.25),tail_4=(0,1.1,-3.9),tail_5=(0,1.1,-4.5),thigh_=(.5,1.75,-1.05),shin_=(.72,1.05,-.85),foot_=(.72,.5,-1.6),toe_=(.72,.16,-1.4))
    s=m.skin;s(.045,1.7,'body')
    m.ell('chest','skin',(.42,1.95,.72),(.12,.62,.3),(-12,0,-8),both=True);m.ell('chest','skin',(.47,1.45,.55),(.13,.5,.2),(18,0,6),both=True)   # shoulder blades
    m.ell('hips','skin',(.4,1.98,-1.1),(.12,.45,.5),(12,0,-10),both=True);m.ell('hips','skin',(.46,1.5,-1.12),(.13,.42,.24),(0,0,6),both=True)   # the pelvis
    m.run('chest','skin',[(0,2.3,.75),(0,2.38,-.1),(0,2.25,-1.0)],[.2,.17,.2]);m.run('chest','skin',[(0,1.05,.95),(0,.95,.4),(0,1.02,-.25)],[.13,.12,.06]);m.cap('chest','skin',(-.46,1.05,.62),(.46,1.05,.62),.11,.11)
    if not sin:m.horn('chest','bone',[(0,.95,.75),(0,.9,1.3),(0,1.05,1.75),(0,1.28,2.05)],[.13,.12,.08,.005])
    for i,z in enumerate((.32,.05,-.22,-.49)):  # ribs
        k=1-.07*i;m.tube('chest','rib',[(.05,2.36,z),(.42*k,2.25,z),(.62*k,1.75,z+.03),(.52*k,1.2,z+.1),(.22*k,.98+.05*i,z+.16)],[.07,.085,.085,.075,.03],n=5,both=True,smooth=1)
    # the backbone: knuckles, each with its thorn
    P=[(0,2.5,2.3),(0,2.45,1.95),(0,2.38,1.55),(0,2.32,1.15),(0,2.3,.8)];N_=curve(np.array(P,float),None,9 if not sin else 10)
    for a,b in zip(N_[:-1],N_[1:]):
        w=(a+b)/2;p='neck_3' if w[2]>2.2 else 'neck_2' if w[2]>1.85 else 'neck_1' if w[2]>1.4 else 'neck_0';m.tube(p,'bone',[a,a*.45+b*.55,b*.92+a*.08],[.15,.1,.2],n=6,smooth=1);m.spike(p,'spine',w+V(0,.12,0),(0,.24 if sin else .16,-.2),.07,n=4)
        if sin:m.spike(p,'rag',w-V(0,.1,0),(0,-.26,-.1),.07,n=4)
    for z in(.45,.15,-.15,-.45,-.75,-1.05):m.spike('chest' if z>-.6 else 'hips','spine',(0,2.42-.05*abs(z),z),(0,.55 if sin and z>-.2 else .26,-.24),.09,n=4)
    T=curve(np.array([(0,2.15,-1.45),(0,1.75,-1.95),(0,1.45,-2.6),(0,1.2,-3.25),(0,1.1,-3.9),(0,1.12,-4.7)],float),None,14)
    for i,(a,b) in enumerate(zip(T[:-1],T[1:])):
        w=(a+b)/2;k=1-.045*i;p=f'tail_{min(5,int(i*6/13))}';r=(.27 if sin else .19)*k;m.tube(p,'tail',[a,a*.4+b*.6,b*.9+a*.1],[r*.75,r*.6,r*1.15],n=6,smooth=1)
        if sin:m.tube(p,'spine',[w+V(0,r*.6,.05),w+V(0,r+.18,-.02),w+V(0,r+.4*k,.12)],[.09*k,.06*k,.004],n=4,smooth=1);m.spike(p,'spine',w+V(r*.7,-.02,0),(.16*k,-.1,-.2),.07*k,n=4,both=True)
        elif i<9:m.spike(p,'spine',w+V(0,r*.5,0),(0,.14,-.16),.06,n=4)
    if sin:
        for x,y,l in((.0,.3,.9),(.22,.12,.85),(.3,-.08,.7)):m.tube('tail_5','blade',[(x*.3,1.12,-4.6),(x*1.3,1.12+y*.8,-4.6-l*.5),(x*1.6,1.12+y*1.3,-4.6-l)],[.09,.13,.005],n=4,smooth=1,both=x>0,flat=.4,up=(1,0,0) if x==0 else (0,1,0))
    else:
        m.tube('tail_5','bone',[(0,1.12,-4.6),(0,1.16,-4.9),(0,1.24,-5.4)],[.09,.12,.006],n=5,smooth=1)
        for z,l in((-4.62,.3),(-4.85,.36),(-5.05,.24)):m.spike('tail_5','bone',(.04,1.14,z),(l,.16,-l*.8),.1,both=True,n=4);m.spike('tail_5','bone',(0,1.17,z),(0,l*.9,-l*.6),.08,n=4)
        for p,c,ax,r in(('tail_3',(0,1.17,-3.45),(0,.15,1),.21),('hand.l',(.74,.52,.8),(0,.55,-.6),.2),('wing1.r',(-.62,2.62,.1),(-.12,.4,-.8),.19)):  # iron cuffs, spiked
            ax=nrm(V(*ax));u=nrm(np.cross(ax,(1,.1,0)));v=np.cross(ax,u);c=V(*c);m.tube(p,'iron',[c-ax*.11,c-ax*.06,c+ax*.06,c+ax*.11],[r*.9,r,r,r*.9],n=8,smooth=1)
            for i in range(6):a=i/6*2*PI;d=u*np.cos(a)+v*np.sin(a);m.spike(p,'iron',c+d*r*.9,d*.17,.07,n=4)
    # legs
    bon(m,'upperarm.*',(.56,1.75,.78),(.72,.98,.32),.12,both=True);bon(m,'forearm.*',(.72,.95,.32),(.72,.42,.88),.1,both=True);bon(m,'forearm.*',(.66,.9,.36),(.64,.4,.9),.05,both=True,n=4);m.spike('forearm.*','bone',(.72,.98,.28),(.02,.03,-.35),.08,both=True)
    bon(m,'thigh.*',(.54,1.7,-1.05),(.72,1.08,-.8),.13,both=True);bon(m,'shin.*',(.72,1.05,-.82),(.72,.98,-1.5),.1,both=True);bon(m,'shin.*',(.72,.98,-1.5),(.72,.45,-1.62),.085,both=True)
    for b,b2,z in(('hand.*','fingers.*',.98),('foot.*','toe.*',-1.55)):
        bon(m,b,(.72,.38,z-.08),(.72,.2,z+.25),.12,both=True,n=5)
        for i in range(3):x=(i-1)*.19;m.tube(b2,'bone',[(.72+x*.4,.24,z+.18),(.72+x,.22,z+.42),(.72+x*1.15,.14,z+.6)],[.07,.075,.06],n=5,both=True,smooth=1);m.tube(b2,'claw',[(.72+x*1.12,.2,z+.55),(.72+x*1.25,.22,z+.74),(.72+x*1.3,.0,z+.92)],[.085,.07,.005],n=4,both=True,smooth=1)
        m.spike(b,'claw',(.72,.2,z),(0,-.16,-.25),.06,n=4,both=True)
    # wings of bone, blades for claws
    bon(m,'wing1.*',(.45,2.42,.55),(.82,3.08,-.85),.13,both=True,n=6);bon(m,'wing2.*',(.82,3.1,-.85),(.62,4.15,1.25),.1,both=True);bon(m,'wing2.*',(.75,3.05,-.72),(.55,3.95,1.2),.05,both=True,n=4)
    m.spike('wing2.*','blade' if sin else 'bone',(.82,3.1,-.85),(.12,.05,-.7 if sin else -.25),.09,both=True)
    W=V(.62,4.15,1.25);F0=[W,V(1.5,4.95,.8),V(2.75,4.6,.0),V(3.3,3.6,-.6),V(3.5,1.9,-1.05)];F1=[W,V(1.2,5.0,.1),V(2.45,4.7,-1.7),V(3.05,3.4,-2.85),V(2.9,1.0,-3.8)];F2=[W,V(1.0,4.6,.05),V(1.6,3.95,-1.35),V(1.85,3.0,-2.1),V(1.75,1.6,-2.75)]
    for q,b,r,L in((F0,'finger0.*',.075,.5),(F1,'finger1.*',.09,.6),(F2,'finger2.*',.075,.4)):
        bon(m,b,q[0],q[1]*.6+q[2]*.4,r,both=True,n=5);bon(m,b,q[1]*.6+q[2]*.4,q[3],r*.9,both=True,n=5);d=q[4]-q[3];w=nrm(np.cross(d,(1,0,.2)));m.tube(b,'blade',[q[3]-d*.12,q[3]+d*.22,q[3]+d*.65,q[4]],[r*1.2,r*2.3,r*1.7,.005],n=4,flat=.4,up=(1,0,0),both=True,smooth=1);m.spike(b,'blade',q[3],d*.12-w*.2 if d@w>0 else d*.12+w*.2,r,both=True,n=4)
    m.horn('wing2.*','bone',[(.62,4.15,1.25),(.66,4.5,1.4),(.68,4.68,1.45)],[.09,.07,.08],n=5,both=True);m.tube('wing2.*','blade',[(.68,4.6,1.3),(.7,4.8,1.45),(.72,4.72,1.72),(.72,4.5,1.95)],[.06,.13,.1,.005],n=4,flat=.45,up=(1,0,0),both=True,smooth=1);m.spike('wing2.*','blade',(.6,4.1,1.3),(.05,-.45,.2),.09,both=True,n=4)
    F3=[V(.7,3.95,.8),V(.86,3.35,-.5),V(.85,2.95,-1.1),V(.62,2.5,-1.4),V(.5,2.3,-1.6)];g=lambda q,t:curve(np.array(q),None,41)[int(min(t,1)*40)]
    for A,B,pa,pb,e,up in((F0,F1,'finger0.','finger1.*',.72,.3),(F1,F2,'finger1.','finger2.*',.72,.12),(F2,F3,'finger2.','wing2.*',.8,.0)):
        mid=lambda t:(g(A,t)+g(B,t))/2+V(.05,up*(1.-.6*t),0)*np.sin(PI*min(t*.8+.12,1))
        if sin:  # (rags: strips between the bones)
            for i in range(11):
                t=.1+.066*i*e/.72;w=.018+.009*(i%3);m.sheet(f'mix:{pa}|{pb}','web',[[g(A,t),mid(t),g(B,t)],[g(A,t+w),mid(t+w)-V(0,.05*(i%2),0),g(B,t+w*.6)]],both=True,thick=.001,step=(4,1),along='u')
        else:m.sheet(f'mix:{pa}|{pb}','web',[[g(A,t*e),mid(t*e),g(B,t*e)] for t in(.02,.3,.6,1)],both=True,thick=.001,step=(6,6),along='u',rim=lambda u:1-.2*np.sin(PI*u)-.14*abs(np.sin(u*13)))
def skullhead(m,H):head(m,H,share=1.1)
def saph(m,H,horned=True):
    m.horn('head','bone',[H+(0,.24,.12),H+(0,.62,.0),H+(0,1.1,.06),H+(0,1.55,.1)],[.13,.1,.06,.005],n=6);R=[H+(0,.3,.1),H+(0,.26,-.12),H+(0,.2,-.32)];T=[H+(0,1.5,.08),H+(0,.62,-.75),H+(0,.38,-1.0)]
    for a,b in zip(R[1:],T[1:]):m.spike('head','bone',a,b-a,.08,bend=.03);m.spike('head','bone',a+V(.12,-.06,0),b-a+V(.12,-.12,0),.07,both=True,bend=.03)
    m.fin('head','crest',R,T,to=.88,cut=.35,step=(5,4));m.fin('neck_1','crest',[(0,2.45,1.5),(0,2.42,1.2),(0,2.4,.8)],[(0,2.75,1.25),(0,2.95,.75),(0,2.8,.35)],to=.95,cut=.35,step=(4,3))
    for at,to in((H+(.12,.24,.42),(.05,.16,.1)),(H+(.06,.26,.55),(.02,.2,.1)),(H+(.2,.16,.32),(.12,.08,.0))):m.spike('head','horn',at,to,.05,both=True,n=4)
    m.horn('head','horn',[H+(.24,.08,.08),H+(.42,.1,-.08),H+(.48,-.12,-.12),H+(.44,-.34,.08),H+(.36,-.36,.34)],[.13,.17,.18,.14,.01],n=6,both=True)
    m.spike('jaw','horn',H+(.05,-.3,.92),(.03,-.02,.2),.06,both=True,n=4);m.spike('jaw','horn',H+(.1,-.3,.5),(.05,-.22,.0),.05,both=True,n=4)
    for x in(.05,):m.tube('jaw','tusk',[H+(.1,-.24,.92),H+(.14,-.04,1.0),H+(.12,.06,1.02)],[.045,.035,.004],n=4,both=True,smooth=1)
def mane(m):
    for i in range(12):
        z=2.3-.09*i;x=.12+.09*np.sin(i*2.1)**2;l=(1.0 if i<9 else .5)+.18*np.sin(i*1.7);p='neck_3' if z>2.1 else 'neck_2' if z>1.7 else 'neck_1';y=2.45-.03*i
        m.tube(p,'mane',[(x,y,z),(x*1.9+.05,y-.35*l,z-.02),(x*1.7,y-l,z-.05)],[.09,.1,.01],n=4,flat=.5,up=(1,0,0),both=True,smooth=1)
@boss('saphiron','felmyst')
def saphiron():
    m=Wyrm('saphiron',like='frostwyrm',tris=2450,res=140);m.strict=1;wyrmbody(m);H=V(0,2.6,2.55);skullhead(m,H);saph(m,H);mane(m)
    m.ball('chest','glow1',(0,1.6,-.1),(.85,1.0,1.15),n=10);m.ball('chest','glow2',(0,1.45,-.15),(.5,.75,.8),n=8);m.ball('jaw','glow2',H+(0,-.45,.55),(.35,.4,.45),n=8)
    B=lambda a,d:dict(skin=bonehide(a,d),bone=bonehide(a,d),tail=bonehide(a,d),spine=bonehide(a,d),rib=lambda c:mix(bonehide(a,d)(c),rgb('4c7c80')[None],sm(.35,.9,c.uv[:,1])*.75))
    cold=lambda a,b:(lambda c:mix(rgb(a)[None],rgb(b)[None],sm(.0,.9,c.uv[:,1])+.35*(fbm(c.P*5)-.5)))
    web=lambda a,b:(lambda c:mix(rgb(a)[None],rgb(b)[None],sm(.0,.6,c.uv[:,1]))*(sm(1.,.35,c.uv[:,1])*(.35+1.1*sm(.35,.65,fbm(np.stack([c.uv[:,0]*7,c.uv[:,1]*1.5,c.uv[:,0]*0],-1),2))))[:,None])
    m.coat('saphiron',**B('a8976c','5a4a30'),blade=cold('7898a8','183c4c'),claw=cold('305a68','6c98a8'),horn=cold('1c5854','3c8c84'),mane=quill('0c5a58','083034','2c9890'),crest=membrane('34507c','1c2c50',n=1,thin='5c80a8'),web=web('4c98c8','1c3c70'),iron=metal('4a2c24','140c0a',rust='6a3420'),glow1=flat('000000'),glow2=flat('000000'),tooth=bone('d0c4a0','6a5638'),tusk=bone('d8d4c0','6a7a74'),maw=flat('1c1c18','0a0a0a'),eye=eye('48c8c8','103c40',size=.3,slit=1.,iris_at=1.1,core='e0ffff',rim='186468'))
    m.coat('felmyst',**B('948c70','3e4430'),blade=cold('5c8490','142c38'),claw=cold('28485a','5c8090'),mane=quill('0c5c50','062c28','24907c'),crest=membrane('2c6c54','164030',n=1,thin='58a080'),web=web('20c0a0','0c5c4c'),glow1=flat('5c9a08'),glow2=flat('a0c818'),iron=metal('3a2420','140c0a'))
    m.over(lambda c,col:tint(col,'b8e030',c.m('skin','rib','bone','spine')*spot(c,(0,1.6,-.15),(.75,1.1,.85))*.5),['felmyst'])
    m.kind(web='light',glow1='halo',glow2='halo',crest='clear',eye='glow');face(m,H,lip='2c2014',lid='0c1414');m.fine(head=2.,jaw=1.6);return m
@boss('nightbayne')
def nightbayne():
    m=Wyrm('nightbayne',like='frostwyrm',tris=2250,res=140);m.strict=1;wyrmbody(m);H=V(0,2.6,2.55);skullhead(m,H);saph(m,H)
    m.ball('chest','glow1',(0,1.5,-.1),(.95,1.15,1.25),n=10);m.ball('chest','glow2',(0,1.3,-.15),(.6,.85,.9),n=8);m.ball('jaw','glow1',H+(0,-.65,.45),(.35,.55,.4),n=8)
    for b,z in(('hand.*',1.3),('foot.*',-1.25)):m.ball(b,'glow3',(.72,.1,z),(.42,.35,.48),both=True,n=8)
    for i in range(9):  # (fire standing in his ribs)
        a=i*2.4;x=.34*np.cos(a);z=-.1+.5*np.sin(a);h=.9+.35*np.sin(i*1.9);m.sheet('chest','flame',[[(x-.2,.85,z-.1),(x+.2,.85,z+.1)],[(x*1.15-.18,.85+h*.6,z-.08),(x*1.15+.18,.85+h*.6,z+.08)],[(x*.8-.04,.95+h,z),(x*.8+.04,.95+h,z)]],thick=.001,step=(3,4))
    def ember(a,d,k=1.):
        q=bonehide(a,d)
        def f(c):o=q(c);h=sm(.3,.0,abs(c.uv[:,1]-.0))*.5 if c.uv is not None else 0;n=abs(fbm(c.P*3.2+2,3)-.5);return mix(o,rgb('c05010')[None],np.maximum(sm(.03,.0,n)*.55*k,h*sm(.4,.7,fbm(c.P*4))))
        return f
    dk=ember('3c2214','100906');cold=lambda a,b:(lambda c:mix(rgb(a)[None],rgb(b)[None],sm(.0,.9,c.uv[:,1])+.35*(fbm(c.P*5)-.5)))
    m.coat('nightbayne',skin=ember('2e1a10','0c0705'),bone=dk,tail=dk,spine=dk,rib=lambda c:mix(rgb('34180c')[None],rgb('5c2a10')[None],fbm(c.P*8)),blade=cold('6e3c30','3a201c'),claw=cold('3a2420','6a3a30'),horn=cold('30100c','5c2c26'),crest=membrane('24242a','101014',n=1,thin='3c3e46'),web=lambda c:mix(rgb('0c0c10')[None],rgb('2c2e36')[None],sm(.45,.7,fbm(np.stack([c.uv[:,0]*9,c.uv[:,1]*2,c.uv[:,0]*0],-1),2))),iron=metal('5a2414','1c0c08',rust='a03c10'),glow1=flat('a03c06'),glow2=flat('d88010'),glow3=flat('d03808'),flame=fade(fire('e07008','ffd858','a02804'),.5,.45),tooth=bone('b89c6c','4a3018'),tusk=bone('5a3828','1c100c'),maw=flat('c04808','3c0c04'),eye=eye('f08018','802404',size=.25,slit=1.,iris_at=1.1,core='ffe890',rim='8c2c06'))
    m.over(lambda c,col:tint(col,'c85810',c.m('skin','rib','bone')*spot(c,(0,1.25,-.15),(.7,.9,.8))*.45))
    m.over(lambda c,col:tint(col,'e06010',c.m('skin')*line(c,[H+(.2,-.17,.95),H+(.26,-.1,.45),H+(.34,-.02,.15)],.022)*.9))
    m.kind(web='clear',glow1='halo',glow2='halo',glow3='halo',flame='light',crest='clear',eye='glow');face(m,H,lip='5c1c08',lid='1c0a04');m.fine(head=2.,jaw=1.6);return m
@boss('sindragosa')
def sindragosa():
    m=Wyrm('sindragosa',like='sindragosa',tris=2350,res=140);m.strict=1;wyrmbody(m,sin=True);H=V(0,2.6,2.55);skullhead(m,H)
    m.horn('head','blade',[H+(.14,.2,.1),H+(.3,.42,-.22),H+(.42,.78,-.55),H+(.44,1.3,-.8)],[.12,.17,.12,.005],n=5,both=True)
    for at,to,r in((H+(.2,.12,-.1),(.22,.62,-.4),.09),(H+(.24,.02,-.12),(.3,.12,-.62),.09),(H+(.24,-.1,-.05),(.28,-.12,-.55),.08)):m.spike('head','spine',at,to,r,both=True,bend=.05)
    for y,z,h in((.24,.42,.22),(.17,.62,.18),(.12,.8,.14)):m.spike('head','spine',H+(0,y,z),(0,h,-.08),.05,n=4)
    m.spike('head','spine',H+(.12,.22,.36),(.08,.2,.0),.05,both=True,n=4);m.horn('jaw','spine',[H+(0,-.32,.95),H+(0,-.42,1.1),H+(0,-.38,1.24)],[.08,.06,.004],n=4)
    for x,z,l in((.09,.8,.24),(.12,.6,.3),(.15,.4,.26),(.16,.2,.34),(.04,.5,.3),(.03,.72,.22)):m.tube('jaw','rag',[H+(x,-.24,z),H+(x*1.2,-.34-l*.5,z),H+(x*1.1,-.36-l,z-.05)],[.07,.05,.004],n=4,both=True,smooth=1)
    m.ell('head','rag',H+(.24,-.08,.14),(.1,.15,.24),both=True)
    for i in range(6):  # (hide hanging off her flanks and wing arms)
        z=.75-.34*i;m.sheet('chest' if i<4 else 'hips','rag2',[[(.35,2.35,z),(.36,2.35,z-.16)],[(.64,1.95,z),(.64,1.9,z-.14)],[(.68,1.5-.1*(i%2),z+.02),(.66,1.45,z-.05)]],thick=.001,step=(1,4),both=True)
    m.sheet('hips','plate',[[(.1,2.3,-.75),(.1,2.35,-1.1),(.1,2.25,-1.5)],[(.55,2.2,-.65),(.62,2.3,-1.1),(.52,2.1,-1.55)],[(.8,1.75,-.6),(.92,1.85,-1.1),(.75,1.65,-1.6)]],both=True,thick=.05,step=(7,4),rim=lambda u:1-.14*abs(np.sin(u*3*PI)))
    m.ball('chest','glow1',(0,1.35,-.1),(.8,.95,1.15),n=10);m.ball('neck_2','glow1',(0,2.3,1.7),(.35,.35,.5),n=8);m.ball('head','glow2',H+(.18,-.1,.75),(.14,.12,.35),both=True,n=8)
    bh=bonehide('544e38','1e1c12');cold=lambda a,b:(lambda c:mix(rgb(a)[None],rgb(b)[None],sm(.0,.7,c.uv[:,1])+.35*(fbm(c.P*V(5,20,5))-.5)))
    m.coat('sindragosa',skin=bh,bone=bh,rib=bonehide('5c5a40','26281c'),tail=bonehide('2a3020','0c100c'),spine=tricol('2c3420','585836','23281c',.5),blade=cold('2c2e44','0c0c16'),claw=cold('26261e','14140f'),web=quill('2a2430','121018','3e3444'),rag=cloth('4a2a40','1c1020',fold=.6),rag2=quill('3c2838','181018','50384c'),plate=membrane('34382a','14180f',n=5,thin='484a34'),glow1=flat('185c6c'),glow2=flat('2890a0'),tooth=flat('90e0e8','50b0c0'),maw=flat('1c6470','0c2c34'),eye=eye('50d0e8','186070',size=.25,slit=1.,iris_at=1.1,core='f0ffff',rim='206878'))
    m.kind(glow1='halo',glow2='halo',eye='glow');face(m,H,lip='183038',lid='0c1014');m.fine(head=2.,jaw=1.6);return m
