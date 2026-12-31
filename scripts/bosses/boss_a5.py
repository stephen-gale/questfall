from boss_a4 import *
# Vazruden on Nazan; Al'ar; Tyrannus
def trimmed(a,trim,dark,w=.16):
    """a plate enamelled, a rolled edge of gold about it, a scroll engraved"""
    M=metal(a,dark,k=.6);G=metal(trim,rgb(trim)*.25,k=.7)
    def f(c):u,v=c.uv.T;e=np.minimum.reduce([v,1-v]);o=M(c);n=abs(fbm(np.stack([u*4,v*3,u*0+a.__hash__()%7],-1),2)-.5);o=mix(o,rgb(a)[None]*1.9,sm(.03,.01,n)*.6);return mix(mix(o,rgb('060806')[None],sm(w+.05,w,e)*.8),G(c),sm(w,w-.04,e))
    return f
@boss('vazruden')
def vazruden():
    m=Wyrm('vazruden',like='vazruden',tris=2050,res=150);m.strict=1;flight(m)
    # a fluke of a tail
    E_=V(0,.45,-3.0)
    for q in([E_,(.42,.62,-3.35),(.85,.95,-3.75),(1.05,1.25,-4.0)],[E_,(.3,.42,-3.5),(.62,.4,-3.95),(.75,.3,-4.2)]):m.tube('tail_5','finger',q,[.09,.06,.04,.005],n=5,both=True,smooth=2)
    m.sheet('tail_5','wing',[[(.0,.46,-3.1),(.0,.44,-3.15),(.0,.42,-3.15)],[(.42,.62,-3.35),(.32,.52,-3.42),(.3,.42,-3.5)],[(.85,.95,-3.75),(.55,.66,-3.72),(.62,.4,-3.95)],[(1.04,1.24,-3.99),(.7,.78,-3.9),(.74,.3,-4.18)]],both=True,thick=.0014,step=(5,6))
    # the tail's plates, back and flanks, gold-lipped
    for i,(z,y,w) in enumerate(((-1.0,1.42,.34),(-1.25,1.12,.29),(-1.5,.86,.25),(-1.75,.66,.22),(-2.0,.54,.19),(-2.25,.47,.17),(-2.5,.44,.15),(-2.75,.46,.13))):
        b=f'tail_{min(4,i//2+0)}';d=nrm(V(0,.75 if i<4 else .1,1));u=nrm(np.cross(d,(1,0,0)))
        u=u if u[1]>0 else -u;p=V(0,y,z);R=lambda a,k,o:p+(V(1,0,0)*np.sin(a)+u*np.cos(a))*w*k+d*o
        m.sheet(b,'armour',[[R(a,1.06,.17) for a in np.linspace(-2.1,2.1,7)],[R(a,1.32,-.12) for a in np.linspace(-2.1,2.1,7)]],thick=.03,step=(6,1),along='u' if 0 else 'v')
    # collar and breast, haunch and shoulder guards, greaves
    for z,y,w,b in((.42,2.28,.42,'neck_0'),(.66,2.5,.36,'neck_1'),(.92,2.66,.31,'neck_2'),(1.18,2.74,.28,'neck_3')):
        d=nrm(V(0,.45,1));u=nrm(V(0,1,-.45));p=V(0,y-.03,z);R=lambda a,k,o:p+(V(1,0,0)*np.sin(a)+u*np.cos(a))*w*k+d*o;m.sheet(b,'armour',[[R(a,.92,.14) for a in np.linspace(-1.5,1.5,6)],[R(a,1.2,-.12) for a in np.linspace(-1.5,1.5,6)]],thick=.03,step=(5,1))
    m.lathe('chest','armour',[(.3,-.05),(.36,-.02),(.34,.06),(.26,.1)],(0,1.92,.62),(62,0,0),n=12,squash=(1,1.1));m.ball('chest','gem',(0,1.86,.69),(.1,.12,.05),look=(0,-.3,1),n=8)
    def guard(b,at,d,r,mat='shell',n=9):m.ball(b,mat,V(*at),(r,r*1.15,r*.42),look=d,both=True,n=n)
    guard('hips',(.38,1.66,-.72),(.9,.7,-.1),.32);guard('upperarm.*',(.52,2.02,.42),(.9,.45,.4),.24)
    for b,p0,p1,r in(('forearm.*',(.5,1.48,.24),(.46,1.2,.58),.175),('shin.*',(.44,1.02,-.24),(.44,.7,-.52),.185)):
        a,e=V(*p0),V(*p1);d=nrm(e-a);u=nrm(V(0,.6,1)-d*(V(0,.6,1)@d));s_=np.cross(d,u);R=lambda q,k,t:a+(e-a)*t+(s_*np.sin(q)+u*np.cos(q))*r*k;m.sheet(b,'armour',[[R(q,1.25,0) for q in np.linspace(-1.7,1.7,6)],[R(q,.95,1.) for q in np.linspace(-1.7,1.7,6)]],both=True,thick=.03,step=(5,1))
    # long shields hung on his wing arms, and a crystal at his rump
    m.sheet('wing2.*','armour',[[(.82,2.85,-.2),(.98,2.62,-.34)],[(1.3,3.35,.32),(1.42,2.98,.24)],[(1.75,3.72,.66),(1.82,3.45,.62)],[(2.05,3.82,.86),(2.06,3.78,.87)]],both=True,thick=.05,step=(2,5),along='v')
    crystal(m,'hips','gem',(0,1.72,-.85),(0,.62,-.42),.13);crystal(m,'tail_0','gem',(.2,1.5,-1.0),(.18,.24,-.3),.07,both=True);m.spike('neck_0','steel',(.18,2.45,.1),(.12,.5,-.25),.07,both=True)
    # his head: a gold helm, its tall crest set with stones, and a blade of cold light for a nose
    H=V(0,2.66,1.6);head(m,H)
    m.sheet('head','gold',[[H+(-.12,.06,1.1),H+(0,.14,1.16),H+(.12,.06,1.1)],[H+(-.24,.1,.6),H+(0,.28,.66),H+(.24,.1,.6)],[H+(-.33,.12,.12),H+(0,.42,.2),H+(.33,.12,.12)],[H+(-.3,.1,-.3),H+(0,.4,-.32),H+(.3,.1,-.3)]],thick=.05,step=(6,6))
    m.sheet('head','gold',[[H+(-.17,.3,.42),H+(0,.4,.5),H+(.17,.3,.42)],[H+(-.22,.62,.16),H+(0,.78,.26),H+(.22,.62,.16)],[H+(-.12,1.02,-.08),H+(0,1.1,-.04),H+(.12,1.02,-.08)],[H+(-.01,1.42,-.24),H+(0,1.44,-.24),H+(.01,1.42,-.24)]],thick=.06,step=(4,5));m.ball('head','gem',H+(0,.72,.26),(.085,.26,.04),look=(0,.5,1),n=8)
    for at,to in(((.3,.16,.05),(.2,.3,-.45)),((.32,.04,.0),(.26,.06,-.5)),((.27,.2,.3),(.12,.26,-.2))):m.spike('head','gold',H+at,to,.07,both=True)
    m.tube('head','blade',[H+(0,.08,1.0),H+(0,.0,1.4),H+(0,-.16,1.85),H+(0,-.38,2.28)],[.12,.115,.08,.004],n=6,smooth=2,flat=.6,up=(1,0,0));m.ball('head','cold',H+(0,-.1,1.6),(.16,.2,.42),(18,0,0),n=8);m.spike('jaw','horn',H+(.08,-.3,.75),(.1,-.12,.4),.05,both=True)
    # his rider: a fel orc in the same green and gold, spiked at the shoulder, a mace on his back
    r=V(0,2.52,-.02);T=lambda *q:r+V(*q)
    m.ball('chest','leather',T(0,.02,0),(.2,.12,.24),n=8);m.lathe('chest','armour',[(.14,0),(.17,.1),(.24,.3),(.26,.42),(.17,.52),(.08,.56)],T(0,.08,0),(6,0,0),n=10,squash=(1,.78));m.ball('chest','gem',T(0,.4,.19),(.05,.06,.03),n=6)
    m.tube('chest','leather',[T(.12,.06,.02),T(.36,.02,.2),T(.42,-.3,.16)],[.12,.11,.09],n=6,both=True,smooth=1);m.tube('chest','armour',[T(.42,-.26,.17),T(.43,-.5,.12)],[.1,.09],n=6,both=True,smooth=1);m.box('chest','armour',T(.43,-.55,.2),(.07,.05,.13),both=True)
    m.ball('chest','armour',T(.31,.58,0),(.2,.13,.2),(0,0,-20),both=True,n=8)
    for x,z,h in((.24,.1,.34),(.36,.0,.44),(.28,-.12,.32)):m.tube('chest','gold',[T(x,.66,z),T(x+.1,.66+h*.55,z),T(x+.06,.66+h,z)],[.05,.04,.003],n=4,both=True,smooth=1)
    m.tube('chest','flesh',[T(.34,.5,0),T(.44,.3,.08),T(.32,.2,.3)],[.1,.09,.075],n=6,both=True,smooth=1);m.ball('chest','leather',T(.28,.2,.35),(.08,.075,.08),both=True,n=6)
    m.ball('chest','flesh',T(0,.74,.07),(.125,.15,.14),n=10);m.ball('chest','flesh',T(0,.67,.14),(.1,.08,.09),n=8);m.ball('chest','eye',T(.05,.77,.185),(.028,.018,.02),both=True,n=6);m.spike('chest','horn',T(.05,.67,.21),(.01,.09,.03),.018,both=True,n=4);m.tube('chest','armour',[T(0,.82,.18),T(0,.93,.04),T(0,.86,-.1),T(0,.7,-.14)],[.05,.1,.12,.1],n=6,smooth=1);m.ball('chest','rage',T(0,.74,.08),(.21,.22,.21),n=8)
    m.tube('chest','wood',[T(.28,.25,-.24),T(-.42,1.42,-.24)],.028,n=5,smooth=1);m.ball('chest','steel',T(-.44,1.45,-.24),(.09,.1,.09),n=6)
    for a in range(4):q=a/4*2*PI;m.spike('chest','steel',T(-.44,1.45,-.24),(.17*np.cos(q),.05,.17*np.sin(q)),.04,n=4)
    p=pleats('3c7a88','2c4a54','0e1c22',40);ar=trimmed('1a2c28','6e5c34','060e0c',.17);g=metal('6c5630','241808',k=.8)
    m.coat('vazruden',shell=bands(metal('1c342e','060e0c',k=.6),'6a5830',5,.82,.05),skin=skinned('3c2a32','160c12',pores=20),belly=p,arm=armskin('3c2a32','5c464e','1a0e14',10),foot=skinned('3c3420','14100a',pores=30),armour=ar,gold=g,cone=bone('6c6448','2a2010'),steel=metal('2c3a3a','0a1010',k=.8),gem=lambda c:mix(rgb('08685c')[None],rgb('80f0d4')[None],clip(.5+.5*c.N[:,1]+.5*(fbm(c.P*7)-.5),0,1)),blade=lambda c:mix(rgb('70e0f0')[None],rgb('1888b8')[None],sm(.45,1,c.uv[:,1])),cold=flat('1060a8'),rage=flat('a01808'),horn=bone('8c806c','34281c',rings=4),claw=bone('2c282c','08080a'),claw2=bone('84806c','241c1c'),finger=tipped('46303a','141014',.92),wing=wingskin('4c3038','7c5a60','1c1016',.6),tooth=bone('d0c8b0','5a5040'),maw=flat('28303a','080c10'),eye=eye('50c8e0','0c4860',size=.2,slit=1.,iris_at=1.1,core='d8ffff',rim='104050'),leather=skinned('3a2c1c','120c08',pores=30),flesh=skinned('8a1c10','340a08',pores=20),wood=wood('3c2a1c','140c08'))
    m.kind(eye='glow',blade='glow',gem='glow',cold='halo',rage='halo');m.over(under(p));m.over(lambda c,col:tint(col,'7c6c78',c.m('skin')*sm(.45,.7,fbm(c.P*3+4,3))*.5));m.hold('head',(20,0,0));m.hold('neck_3',(12,0,0));face(m,H,k=.8,lip='180c10',lid='0a1014');m.fine(head=2.4,jaw=2.);return m
@boss('alar')
def alar():
    m=Mould('alar',like='alar',tris=2200,res=130);m.strict=1
    # a breast like a jug, a small crowned head, all of it fire
    s=m.skin;s(.05,1.4,'body');m.ell('hips','plume',(0,1.72,-.02),(.32,.42,.46),(-34,0,0));m.ell('hips','plume',(0,1.82,.2),(.3,.34,.32));m.ell('hips','plume',(0,1.62,-.45),(.27,.24,.45),(-8,0,0));m.run('head','plume',[(0,2.0,.28),(0,2.22,.42),(0,2.4,.6)],[.24,.17,.15]);m.ell('head','plume',(0,2.42,.66),(.15,.15,.2))
    m.run('tail_+','plume',[(0,1.68,-.6),(0,1.58,-1.1),(0,1.47,-1.6)],[.2,.12,.04])
    m.run('wing.*','plume',[(.2,1.95,.12),(.62,2.12,.2),(1.05,2.34,.2)],[.2,.14,.12],flat=(0,.3,1,.8))
    m.tube('head','beak',[(0,2.44,.8),(0,2.45,.96),(0,2.34,1.1)],[.085,.06,.004],n=6,smooth=2);m.tube('jaw','beak',[(0,2.36,.78),(0,2.32,.95)],[.055,.006],n=5,smooth=1);m.ball('head','eye',(.115,2.47,.74),(.03,.028,.028),both=True,look=(1,.1,.6),n=6)
    fl=lambda b,at,to,r,mat='flame',both=False,up=.25:m.tube(b,mat,[V(*at),V(*at)+V(*to)*.5+V(0,np.linalg.norm(to)*up,0),V(*at)+V(*to)],[r,r*.8,.004],n=4,smooth=2,both=both)
    for at,to in(((0,2.54,.74),(0,.34,.02)),((0,2.56,.66),(0,.46,-.12)),((0,2.55,.56),(0,.46,-.26))):fl('head',at,to,.045,up=-.1)
    fl('head',(.09,2.53,.66),(.16,.34,-.08),.04,both=True,up=-.1);fl('head',(.12,2.46,.56),(.24,.2,-.2),.04,both=True)
    for i,(z,y,l) in enumerate(((.42,2.42,.7),(.24,2.24,.9),(.04,2.1,1.0),(-.17,1.98,.95),(-.4,1.86,.8),(-.64,1.76,.6))):fl('head' if i<2 else 'hips',(0,y,z),(0,l*.62,-l*.8),.065)  # (the mane of licks down his back)
    # wings: arm, then long feathers of flame, orange to violet
    W=[V(.22,2.0,.2),V(.65,2.17,.28),V(1.05,2.35,.24),V(1.75,2.5,.1),V(2.5,2.62,-.12),V(3.45,2.72,-.45)];tr=lambda t:curve(np.array(W),None,51)[int(t*50)]
    m.tube('tip.*','ember',W[2:],[.1,.085,.06,.006],n=6,smooth=2,both=True)
    for i in range(13):
        t=.1+.9*i/12;p=tr(min(t,.99));b='wing.*' if t<.38 else 'tip.*';l=1.02+.5*np.sin(PI*min(t*1.1,1))-.35*sm(.8,1,t);d=nrm(V(-.08+1.05*t**2,-.22+.1*t,-1+.45*t**2));e=p+d*l;q=.115;m.sheet(b,'pinion',[[p+V(-q*.7,.04,.02),p+V(q*.7,-.02,.02)],[p+d*l*.45+V(-q,.05,0),p+d*l*.45+V(q,-.07,0)],[p+d*l*.8+V(-q*.75,.0,0),p+d*l*.8+V(q*.75,-.1,0)],[e-V(.01,0,0),e+V(.01,0,0)]],both=True,thick=.012,step=(2,5))
        if i%2==0:m.sheet(b,'covert',[[p+V(-.12,.05,.04),p+V(.12,.05,.04)],[p+d*l*.25+V(-.13,.08,0),p+d*l*.25+V(.13,.05,0)],[p+d*l*.46+V(-.01,.05,0),p+d*l*.46+V(.01,.05,0)]],both=True,thick=.012,step=(2,3))
    for t,l in((.55,.7),(.72,.85),(.88,.95),(1.,.8)):p=tr(min(t,.98));d=nrm(V(.5+.5*t,.5,-.5));m.sheet('tip.*','violet',[[p-V(.12,0,0),p+V(.12,0,0)],[p+d*l*.5+V(-.14,.1,0),p+d*l*.5+V(.14,.04,0)],[p+d*l+V(-.01,.05,0),p+d*l+V(.01,.05,0)]],both=True,thick=.001,step=(3,4))
    # tail: ribbons of violet fire, trailing
    for x,y,z,w,b,h in((0,1.42,-2.95,.13,'tail_2',.12),(.32,1.3,-2.8,.12,'tail_2',.05),(.62,1.12,-2.55,.11,'tail_1',-.02),(.2,1.0,-2.7,.1,'tail_2',-.1),(.42,1.55,-2.6,.09,'tail_1',.16)):
        a=V(x*.12,1.55,-1.2);e=V(x,y,z);c=(a+e)/2+V(x*.25,h,0);m.sheet(b,'ribbon',[[a-V(w*.5,0,0),a+V(w*.5,0,0)],[c-V(w,0,0),c+V(w,.03,0)],[e*.8+a*.2-V(w*.8,.02,0),e*.8+a*.2+V(w*.8,0,0)],[e-V(.01,0,0),e+V(.01,0,0)]],both=x>0,thick=.01,step=(2,7))
    # talons tucked
    m.tube('leg.*','ember',[(.14,1.5,-.18),(.17,1.3,-.1),(.17,1.16,-.22)],[.1,.06,.04],n=6,both=True,smooth=1)
    for i in(-1,0,1):m.tube('leg.*','beak',[(.17,1.17,-.22),(.17+.06*i,1.1,-.12),(.17+.08*i,1.04,-.16)],[.03,.026,.004],n=4,both=True,smooth=1)
    m.ball('hips','heat',(0,1.8,0),(.7,.68,.95),n=12);m.ball('tip.*','dusk',(2.75,2.62,-.3),(.75,.36,.42),(0,20,8),both=True,n=8);m.ball('tail_2','dusk',(0,1.35,-2.3),(.5,.4,.75),n=8)
    A,B,Cc,D=map(rgb,('ffd038','f07808','c83008','8c10b0'))
    pl=plumage('f0900c','fcb42c',n=13)
    def grad(o,k):return mix(mix(mix(A[None],B[None],sm(0,.35,k)),Cc[None],sm(.35,.65,k)),D[None],sm(.65,.95,k))*o[:,None]
    def pin(c):u,v=c.uv.T;x=abs(c.P[:,0]);o=.6+.25*sm(.0,.4,u)+.5*fbm(np.stack([u*9,v*2.5,x*3],-1),3)+.3*sm(.14,.02,abs(u-.5));return grad(o,clip(x/3.5*.72+.36*v*sm(.6,1.8,x)+.12*v,0,1))
    def body_(c):h=c.P[:,1];return mix(pl(c),rgb('e85808')[None],sm(1.75,1.35,h)*.6+.5*sm(-.35,-.8,c.P[:,2]))
    m.coat('alar',plume=body_,flame=lambda c:mix(rgb('f88a10')[None],rgb('fff088')[None],sm(.0,.7,c.uv[:,1])),ember=lambda c:grad(.75+.5*fbm(c.P*9,2),clip(abs(c.P[:,0])/3.5*.85,0,1)),pinion=pin,covert=lambda c:mix(rgb('ffc030')[None],pin(c),.55),violet=fade(fire('7010b8','e030b0','30085c'),.5,.35),ribbon=lambda c:mix(mix(rgb('f08028')[None],rgb('e020c8')[None],sm(.0,.3,c.uv[:,1])),rgb('6a10a8')[None],sm(.6,1,c.uv[:,1]))*(.75+.5*fbm(np.stack([c.uv[:,0]*7,c.uv[:,1]*3,c.uv[:,0]*0],-1),2))[:,None],beak=flat('ffe888','f09020'),eye=flat('fffff0'),heat=flat('a02806'),dusk=flat('580a78'))
    m.kind(plume='glow',flame='glow',ember='glow',pinion='glow',covert='glow',ribbon='glow',beak='glow',eye='glow',violet='light',heat='halo',dusk='halo')
    m.over(lambda c,col:tint(col,'8a2000',c.m('plume')*np.maximum(spot(c,(.12,2.46,.74),(.05,.03,.06)),0)*.7));m.fine(head=2.);return m
@boss('tyrannus')
def tyrannus():
    """on foot, as he fights: a vrykul of the Scourge under a tall mitre of bone"""
    m=Mould('tyrannus',like='tyrannus',tris=2600,res=140);m.strict=1;s=m.skin;s(.03,2.,'body')
    m.ell('hips','cloth',(0,1.2,0),(.33,.2,.24));m.ell('spine','plate',(0,1.45,.01),(.3,.24,.22));m.ell('chest','plate',(0,1.78,.0),(.44,.28,.28));m.ell('chest','plate',(.19,1.8,.16),(.2,.17,.14),(0,0,-8),both=True);m.cap('chest','dark',(0,1.95,0),(0,2.1,.06),.15,.13)
    m.run('upperarm.*','dark',[(.42,1.85,0),(.7,1.83,0)],[.17,.13]);m.run('lowerarm.*','plate',[(.72,1.82,0),(.86,1.82,0),(1.04,1.81,0)],[.14,.155,.11]);m.ell('hand.*','glove',(1.17,1.8,.02),(.13,.09,.11));m.ell('handslot.*','glove',(1.27,1.78,.05),(.075,.085,.1))
    m.run('upperleg.*','cloth',[(.2,1.22,0),(.23,.9,.02),(.24,.62,.02)],[.21,.19,.155]);m.run('lowerleg.*','plate',[(.24,.6,.02),(.25,.38,-.01),(.25,.16,-.01)],[.155,.165,.12]);m.ell('foot.*','plate',(.26,.09,.04),(.13,.1,.2));m.ell('toes.*','plate',(.27,.07,.22),(.12,.075,.13))
    s(.012,1.6,'head');H=m.at_('head');m.ell('head','flesh',H+(0,.15,.02),(.15,.18,.17));m.ell('head','flesh',H+(0,.06,.09),(.11,.1,.11));m.ell('head','flesh',H+(0,.1,.2),(.028,.05,.035));m.ell('head','flesh',H+(0,.165,.15),(.12,.025,.05));m.ball('head','eye',H+(.055,.125,.172),(.03,.017,.02),both=True,look=(.2,0,1),n=6)
    # the helm: a tall mitre of bone, a stone in its brow, two horns up, cheek plates and a spiked nape
    m.lathe('head','boneh',[(.215,-.02),(.235,.02),(.22,.08),(.195,.16),(.13,.24),(.0,.27)],H+(0,.17,-.01),(-6,0,0),n=14,squash=(1,1.1))
    F=lambda x,y,z:H+V(x,y,z);m.sheet('head','mitre',[[F(-.2,.17,.12),F(-.1,.16,.235),F(0,.12,.27),F(.1,.16,.235),F(.2,.17,.12)],[F(-.19,.36,.1),F(-.1,.38,.2),F(0,.38,.24),F(.1,.38,.2),F(.19,.36,.1)],[F(-.13,.62,.08),F(-.08,.64,.14),F(0,.65,.17),F(.08,.64,.14),F(.13,.62,.08)],[F(-.1,.92,.04),F(-.06,.95,.08),F(0,.99,.1),F(.06,.95,.08),F(.1,.92,.04)]],thick=.06,step=(6,6));m.ball('head','ice',F(0,.6,.19),(.035,.15,.03),look=(0,.12,1),n=8)
    for x,y in((-.085,.21),(.085,.21)):m.ball('head','socket',F(x,y+.06,.215),(.045,.035,.02),look=(x*2,.1,1),n=8)
    m.tube('head','horn',[F(.18,.24,.02),F(.33,.33,.05),F(.38,.58,.08),F(.27,.88,.1)],[.075,.075,.055,.004],n=7,both=True,smooth=2);m.sheet('head','boneh',[[F(.2,.2,.1),F(.215,.2,-.03)],[F(.185,.03,.15),F(.2,.02,.02)],[F(.13,-.1,.17),F(.14,-.1,.1)]],both=True,thick=.03,step=(2,3))
    for x,l in((0,.52),(.05,.44),(-.05,.45),(.095,.32),(-.095,.33)):m.tube('head','beard',[F(x,.03,.17),F(x*1.2,-.0-l*.45,.24),F(x*1.1,-.0-l,.21)],[.045,.05,.005],n=5,smooth=1)
    # shoulders heaped with bone and ice, a spike standing in each
    for y,r,x in((1.93,.25,.53),(2.03,.22,.48),(2.11,.17,.43)):m.ball('chest','shoulder',(x,y,0),(r,r*.5,r*1.12),(0,0,-24),both=True,n=10)
    m.horn('chest','spike',[(.5,2.12,.02),(.56,2.32,.0),(.58,2.56,-.02)],[.1,.075,.004],n=6) if 0 else m.tube('chest','spike',[(.5,2.12,.02),(.56,2.32,.0),(.58,2.56,-.02)],[.1,.075,.004],n=6,both=True,smooth=2)
    for z in(-.2,.2):m.tube('chest','spike',[(.66,1.96,z*.8),(.8,2.0,z*1.2),(.9,2.08,z*1.4)],[.06,.045,.003],n=5,both=True,smooth=1)
    for i,(x,z,h) in enumerate(((.3,-.12,.26),(.37,-.17,.34),(.44,-.2,.24),(.3,.1,.2))):m.tube('chest','ice',[(x,2.08,z),(x+.03,2.08+h*.6,z*1.3),(x+.05,2.08+h,z*1.5)],[.035,.035,.003],n=4,both=True,smooth=1)
    for p,r in(((.2,1.86,.0),.045),((.33,1.78,.0),.04),((.1,1.72,.0),.035)):q=m.onto(p,(.12,0,1));m.ball('chest','skullb',q,(r*1.4,r*1.6,r),both=True,n=8);[m.ball('chest','lit',q+V(k*r*.55,r*.3,r*.75),(r*.36,r*.3,r*.3),n=5,both=True) for k in(-1,1)]
    m.lathe('spine','boneh',[(.315,-.03),(.34,-.015),(.34,.015),(.31,.03)],(0,1.57,.0),(0,0,0),n=16,squash=(1,.78))
    # belt with a skull, tassets, a loincloth
    m.lathe('hips','belt',[(.32,-.07),(.355,-.055),(.355,.055),(.32,.07)],(0,1.33,0),n=16,squash=(1,.76));m.ball('hips','skullb',(0,1.33,.28),(.1,.11,.06),n=10);m.ball('hips','skullb',(0,1.25,.29),(.06,.05,.05),n=6);m.ball('hips','lit',(.038,1.345,.325),(.024,.02,.018),both=True,n=6)
    m.sheet('hips','rag',[[(-.13,1.25,.27),(0,1.25,.29),(.13,1.25,.27)],[(-.15,.95,.3),(0,.95,.33),(.15,.95,.3)],[(-.13,.62,.28),(0,.58,.32),(.13,.62,.28)]],thick=.02,step=(5,5),rim=lambda u:1-.2*abs(np.sin(u*3.5*PI)))
    for a,b in(((.2,.3),'x'),((.36,.12),'x'),((.34,-.14),'x')):
        x,z=a;d=nrm(V(x,0,z));t=np.cross(V(0,1,0),d);c_=V(x*.92,1.27,z*.85);w=.12;m.sheet('upperleg.*' if 0 else 'hips','tasset',[[c_-t*w*.8,c_+d*.03,c_+t*w*.8],[c_+V(0,-.18,0)-t*w+d*.05,c_+V(0,-.18,0)+d*.09,c_+V(0,-.18,0)+t*w+d*.05],[c_+V(0,-.36,0)-t*w*.35+d*.06,c_+V(0,-.42,0)+d*.08,c_+V(0,-.36,0)+t*w*.35+d*.06]],both=True,thick=.035,step=(4,3))
    # knees with skulls, cuffs of bone, chains about the ankles, a cloak in rags
    m.ball('lowerleg.*','plate',(.245,.63,.13),(.13,.15,.09),look=(.1,.1,1),both=True,n=9);m.ball('lowerleg.*','skullb',(.25,.64,.2),(.06,.07,.045),both=True,n=8);[m.ball('lowerleg.*','lit',(.25+k*.024,.65,.24),(.016,.014,.012),both=True,n=5) for k in(-1,1)]
    m.lathe('lowerleg.*','boneh',[(.17,-.025),(.2,-.01),(.2,.01),(.165,.025)],(.245,.51,.01),n=10,both=True);m.lathe('lowerleg.*','boneh',[(.135,-.02),(.16,0),(.135,.02)],(.25,.17,-.005),n=10,both=True)
    for i in range(6):a=i/6*2*PI;m.tube('lowerleg.*','spike',[(.25+.15*np.cos(a),.17,.15*np.sin(a)),(.25+.23*np.cos(a),.21,.23*np.sin(a))],[.025,.003],n=4,both=True,smooth=1)
    for x,r in((.77,.165),(1.0,.14)):m.lathe('lowerarm.*','boneh',[(r-.03,-.025),(r,-.012),(r,.012),(r-.03,.025)],(x,1.82,0),(0,0,-90),n=10,both=True)
    for z in(-.07,.07):m.tube('lowerarm.*','spike',[(.88,1.95,z),(.86,2.06,z*1.4)],[.035,.003],n=4,both=True,smooth=1)
    m.sheet('spine','rag',[[(-.33,2.02,-.2),(0,2.05,-.27),(.33,2.02,-.2)],[(-.4,1.5,-.34),(0,1.5,-.4),(.4,1.5,-.34)],[(-.42,.95,-.42),(0,.95,-.5),(.42,.95,-.42)],[(-.38,.45,-.44),(0,.4,-.52),(.38,.45,-.44)]],thick=.02,step=(9,7),rim=lambda u:1-.16*abs(np.sin(u*4.5*PI)))
    # his mace, in the right hand: violet saronite, flanged and thorned, a cold star in it
    X=V(*m.at_('handslot.r'));G=lambda y,z,x=0:X+V(x,y,z)
    ax=V(0,0,1);m.tube('handslot.r','haft',[X-ax*.45,X+ax*.62],.034,n=6,smooth=1);m.tube('handslot.r','mace',[X-ax*.6,X-ax*.45],[.05,.06],n=6,smooth=1)
    m.lathe('handslot.r','mace',[(.05,0),(.13,.05),(.09,.14),(.15,.26),(.17,.42),(.12,.52),(.15,.6),(.07,.76),(.0,1.0)],X+ax*.58,(90,0,0),n=6)
    for z,l in((.72,.2),(.95,.26),(1.16,.2)):
        for a in range(4):q=a/4*2*PI+PI/4*(z>.9)*(z<1);d=V(np.cos(q),np.sin(q),0);m.tube('handslot.r','mace',[X+ax*z+d*.1,X+ax*(z+.05)+d*(.1+l*.5),X+ax*(z+.13)+d*(.1+l)],[.07,.055,.004],n=4,smooth=1)
    for d in((1,0,0),(-1,0,0),(0,1,0),(0,-1,0)):m.ball('handslot.r','star',X+ax*.98+V(*d)*.155,(.055,.055,.02),look=d,n=6)
    m.ball('handslot.r','chill',X+ax*.95,(.3,.3,.45),n=8)
    pl=trimmed('242c1e','4c4640','080a06',.0)
    q=metal('2a3024','0a0c08',rust='3a2c1c',k=.8);bo=bone('8a7c70','2c2420')
    m.coat('tyrannus',plate=q,dark=skinned('20222a','08080c',pores=30),cloth=skinned('24261e','0a0a08',pores=22),glove=skinned('34302c','100e0c',pores=30),flesh=skinned('4a6478','1a2836',pores=20),eye=flat('d0f8ff'),boneh=bo,mitre=lambda c:mix(bone('a4968a','40342e')(c),rgb('241c1a')[None],np.maximum(sm(.028,.01,abs(c.uv[:,0]-.5))*(c.uv[:,1]<.35),np.maximum(sm(.06,.02,abs(c.uv[:,1]-.3)),sm(.04,.01,abs(c.uv[:,1]-.62)))*.55)),horn=bone('6a5e58','1c1614',rings=8),ice=ice('4a90c0','c0ecff'),socket=flat('0c0c12'),beard=fur('9a948c','443e3a',way=(0,1,0),k=.8),shoulder=metal('3c3630','100e0c',rust='4a3626',k=1.,rivets=4),spike=bone('4a423e','141010',rings=3),skullb=bone('94887a','2c221e'),lit=flat('60d8ff'),belt=metal('4c443e','14100e',k=.8,rivets=5),rag=cloth('23283c','0a0c16',trim='3c3448'),tasset=trimmed('262c20','6c6054','080a06',.12),haft=wood('2c3c54','0c1420'),mace=metal('54447c','18102c',k=.7),star=flat('d8f8ff'),chill=flat('103c78'))
    m.kind(eye='glow',ice='glow',lit='glow',star='glow',chill='halo')
    def f(c,col):
        k=c.m('flesh');col=tint(col,'0c1420',k*spot(c,H+(.055,.125,.18),(.055,.04,.05))*.85);k=c.m('plate')
        for y in(1.62,1.5,1.4):col=shadeby(col,k*sm(.014,.004,abs(c.P[:,1]-y-.1*abs(c.P[:,0])))*(c.P[:,1]<1.68)*(abs(c.P[:,0])<.4),.65)
        return shadeby(tint(col,'5a5044',k*sm(.03,.018,abs(c.P[:,1]-1.66-.25*abs(c.P[:,0])))*(abs(c.P[:,0])<.42)*(c.P[:,2]>0)*.7),k*sm(.012,.004,abs(c.P[:,0]))*(c.P[:,1]>1.3),.6)
    m.over(f);m.fine(head=2.4);return m
