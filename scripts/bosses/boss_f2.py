from boss_f0 import *
# The naga men: a wall of a chest on a serpent, fins, a crocodile's grin and a beard of feelers; and what each of them wears
T=[(0,1.6,.08),(0,1.3,-.03),(0,1.0,.0),(0,.76,.1),(0,.54,.2),(0,.34,.2),(0,.2,.04),(-.05,.17,-.25),(-.12,.15,-.6),(-.12,.13,-1.0),(-.02,.1,-1.45),(.12,.05,-2.0)]
def spineway(p,t):v=V(0,0,-1) if p[1]>.42 else V(0,1,-.6);return nrm(v-t*(v@t))
def body(name,like,tris=2300,melt=.035,gut=1.,arms=1.):
    m=Mould(name,like=like,tris=tris,tex=1024,res=115);m.strict=1;s=m.skin
    m.shift({'tail_1':(0,0,.14)},alone=True);m.shift({'tail_2':(0,.04,.12)},alone=True)
    m.hold('spine',(7,0,0));m.hold('head',(-6,0,0));m.hold('upperarm.*',(0,0,-26))
    s(melt,2.4,'body');m.run('tail_+','skin',T[2:],[.2*gut,.235*gut,.25*gut,.24*gut,.225,.21,.185,.145,.09,.012])
    m.ell('chest','skin',(0,1.42,-.02),(.36,.25,.25));m.ell('chest','skin',(.15,1.46,.11),(.18,.14,.12),(0,0,8),both=True);m.ell('chest','skin',(0,1.55,-.1),(.33,.15,.2));m.cap('spine','skin',(0,1.28,-.01),(0,1.0,.0),.235*gut,.2*gut,flat=(0,0,1,.9))
    m.ell('upperarm.*','skin',(.43,1.48,.06),(.165*arms,.165*arms,.17*arms));m.run('upperarm.*','skin',[(.42,1.47,.07),(.6,1.47,.08),(.79,1.47,.08)],[.135*arms,.13*arms,.09*arms]);m.run('lowerarm.*','skin',[(.78,1.47,.08),(.94,1.47,.09),(1.18,1.47,.09)],[.095*arms,.128*arms,.066*arms])
    return m
def nagahead(m,H,jaw=1.):
    """a long flat jaw, all teeth"""
    s=m.skin;h=H+V(0,.03,.27);m.cap('head','skin',(0,1.5,.05),h+(0,-.0,-.14),.2,.145)
    s(.014,1.2,'head');m.ell('head','skin',h+(0,.03,-.08),(.15,.115,.17));m.ell('head','skin',h+(0,.005,.12),(.115,.062,.17),(6,0,0));m.ell('head','skin',h+(0,.03,.235),(.06,.035,.05));m.ell('head','skin',h+(0,-.085,.08),(.12,.045,.19),(-4,0,0));m.ell('head','skin',h+(.1,-.05,-.03),(.06,.085,.1),both=True)
    m.cap('head','skin',h+(.03,.085,.11),h+(.12,.11,-.03),.024,.04,both=True);m.ell('head','maw',h+(0,-.045,.17),(.1,.022,.19),cut=True);m.ell('head','skin',h+(.028,.055,.265),(.014,.01,.02),cut=True,both=True)
    for q in(1,-1):m.ball('head','eye',h+(q*.088,.062,.055),.026,look=(q*.75,.12,.7),n=7)
    arc=lambda y,k,z:[h+(k*np.sin(a),y,z+.17*np.cos(a)) for a in np.radians((-100,-60,-25,0,25,60,100))]
    teeth(m,'head',arc(-.028,.1,.115),(0,-1,.08),13,.055,.013);teeth(m,'head',arc(-.066,.1,.11),(0,1,.06),12,.05,.012,seed=3)
    # feelers: two long a side, two short at the chin
    for i,(p,l,r) in enumerate((((.14,-.05,.03),.82,.042),((.12,-.09,.1),.46,.034),((.05,-.12,.2),.28,.025))):
        a=h+V(*p);m.bone(f'fl{i}*',a,'head');sway(m,f'fl{i}*',(5,0,4),1,i*.9);q=.9-i*.2;m.tube(f'fl{i}*','feeler',[a+(-.02,.03,-.02),a+(.02,-l*.25,.02),a+(.015*q,-l*.6,.035),a+(-.01,-l,.02)],[r,r*1.02,r*.7,.003],n=6,smooth=2,cap=False)
    return h
def feeler(a,d,tip,band):
    def f(c):
        v=c.uv[:,1];o=mix(rgb(a)[None],rgb(d)[None],sm(.4,.7,fbm(c.P*V(30,8,30))));o=mix(o,rgb(tip)[None]*(.6+.7*fbm(c.P*V(40,6,40)))[:,None],sm(.4,.46,v))
        for y in(.24,.31,.38):o=mix(o,rgb(band)[None],sm(.02,.012,abs(v-y)))
        return o
    return f
def nagafins(m,h,up=1.,arms=True,back=True,ears=True):
    if back:
        P=[(0,1.62,-.0),(0,1.62,-.08),(0,1.58,-.17),(0,1.47,-.23),(0,1.33,-.25),(0,1.18,-.25),(0,1.0,-.24)];Q=[(0,2.06,.2),(0,2.44,.0),(0,2.42,-.5),(0,2.04,-.98),(0,1.52,-1.02),(0,1.05,-.82),(0,.78,-.5)]
        fin(m,'chest',P,[V(*a)+(V(*b)-V(*a))*up for a,b in zip(P,Q)],deep=.3,reach=.74,r=.034,bend=.05)
    if ears:fin(m,'head',[h+(.09,.09,-.12),h+(.13,.05,-.14),h+(.14,-.01,-.13),h+(.13,-.07,-.1)],[h+(.3,.42,-.34),h+(.42,.26,-.4),h+(.42,.03,-.36),h+(.3,-.16,-.26)],deep=.3,r=.021,both=True)
    if arms:
        fin(m,'upperarm.*',[(.44,1.6,.02),(.53,1.59,.0),(.62,1.57,.0),(.72,1.55,.03)],[(.26,2.02,-.12),(.54,2.12,-.18),(.8,1.96,-.2),(.92,1.74,-.16)],deep=.3,r=.028,both=True)
    if arms:fin(m,'lowerarm.*',[(.84,1.56,.05),(.93,1.57,.04),(1.03,1.55,.05),(1.12,1.52,.06)],[(.7,1.86,-.08),(.97,2.02,-.12),(1.18,1.86,-.1),(1.26,1.63,-.04)],deep=.3,r=.024,both=True)
    for b,z in(('tail_3',(( -.2,.36,.2,.17),(-.46,.36,.42,-.03))),('tail_4',((-.74,.32,.36,-.1),(-.98,.27,.24,-.1)))):pass
    P=[(-.05,.3,-.2),(-.09,.33,-.44),(-.13,.31,-.68),(-.14,.26,-.92),(-.11,.21,-1.16)];Q=[(-.05,.72,-.24),(-.09,.94,-.7),(-.13,.74,-1.02),(-.14,.5,-1.18),(-.11,.34,-1.34)];fin(m,'tail_4',P,Q,deep=.34,r=.028,bend=.04)
def nagaskin(m,P0,bare=lambda P:np.ones(len(P)),T=T):
    """a naga's painting: `P0` dark, mid, edge, belly, bellyd, arm, mark, glow"""
    def f(c,col):
        P=c.P;k=c.m('skin');X=abs(P[:,0]);isarm=(P[:,1]>1.25)*(X>.4);s_,an,off=way(P,T,spineway);x=an*np.maximum(off,.06)
        L=lattice(s_,x,17,P0['dark'],P0['mid'],P0['edge'],P);y=np.arctan2(P[:,1]-1.47,P[:,2]-.08)*.12;A=lattice(X,y,15,P0['armd'],P0['arm'],P0['edge'],P);n=fbm(P*5+3,2)
        A=mix(A,L*1.05,sm(.95,1.1,X)+.6*sm(.45,.62,n)*(X<.95));o=np.where(isarm[:,None],mix(L,A,sm(.38,.46,X)),L)
        hd=(P[:,1]>1.5)*(P[:,2]>.24)*(X<.26);o=np.where(hd[:,None],lattice(P[:,2],np.arctan2(P[:,0],P[:,1]-1.6)*.14,26,P0['dark'],P0['mid'],P0['edge'],P),o)
        fr=sm(1.9,2.2,abs(an))*(1-isarm)*(1-hd);B=bandsof(c,s_,P0['belly'],P0['bellyd'],1,7.5,.5);o=mix(o,B,fr*sm(.32,.27,X)+0*fr)
        if P0.get('mark'):  # (crescents down its back)
            z=(s_*3.6)%1;a_=abs(an);arc=abs(z-.5+.28*np.cos(a_*2.2));o=mix(o,rgb(P0['mark'])[None],sm(.09,.03,arc)*sm(1.7,1.3,a_)*sm(.25,.5,a_)*(1-isarm)*(1-hd)*.85);o=mix(o,rgb(P0['glow'])[None],sm(.3,.12,abs(z-.5))*sm(.3,.12,a_)*(1-isarm)*(1-hd)*.9)
        h=P0['h'];o=mix(o,rgb(P0['belly'])[None]*.8,hd*sm(-.1,-.6,c.N[:,1])*.6*(P[:,1]<h[1]-.06));o=mix(o,rgb(P0['edge'])[None]*.6,spot(c,h+V(.088,.062,.055),(.05,.034,.05))*.75);o=mix(o,rgb(P0['belly'])[None],line(c,[h+(0,-.012,.29),h+(.08,-.012,.2),h+(.11,-.02,.05)],.014)*.6)
        return mix(col,o,k*bare(P))
    return f
def trident(m,paint='steel',shaft='shaft',b='handslot.r'):
    x=m.at_(b);x=V(x[0],x[1],x[2]);z=lambda a,q,r=0:x+V(r,q,a)
    m.tube(b,shaft,[z(-.75,0),z(0,.0),z(.75,0)],[.022,.026,.024],n=6,smooth=1);m.tube(b,paint,[z(.7,0),z(.95,0),z(1.25,0)],[.035,.03,.002],n=4,smooth=1,flat=.6,up=(1,0,0))
    for q in(1,-1):m.tube(b,paint,[z(.74,0),z(.78,.12*q),z(.92,.17*q),z(1.12,.15*q)],[.03,.032,.03,.002],n=4,smooth=2,flat=.6,up=(1,0,0))
    m.tube(b,paint,[z(-.72,0),z(-.86,0)],[.034,.003],n=5,smooth=1)
def hands(m,claw='claw',skin='skin',fat=1.5,s=1.25):hand(m,'hand.*',(1.2,1.47,.09),(1,-.03,0),(0,-.25,1),s,skin=skin,claw=claw,fingers=3,long=.8,fat=fat,curl=.55)
PAL=lambda h,**k:dict(h=h,**k)
@boss('srisstiz')
def srisstiz():
    m=body('srisstiz','naga');H=m.at_('head');h=nagahead(m,H);nagafins(m,h);hands(m);trident(m)
    # a hide apron slung round the bend of the tail, striped with sinew
    d=V(0,-.7,.5);c0=V(0,.66,.16);R=[ring(c0,(0,-1,.35),.3,.29,11,a0=-115,a1=115,up=(0,.35,1)),ring(c0+(0,-.14,.05),(0,-1,.35),.31,.3,11,a0=-112,a1=112,up=(0,.35,1)),ring(c0+(0,-.3,.07),(0,-1,.35),.34,.33,11,a0=-95,a1=95,up=(0,.35,1))]
    m.sheet('tail_1','apron',R,step=(14,4),thick=.02,rim=lambda u:.7+.3*np.sin(PI*u)**.7+.05*np.sin(u*30));m.tube('tail_1','sinew',ring(c0+(0,.01,0),(0,-1,.35),.31,.3,15,up=(0,.35,1)),.024,n=5,smooth=1)
    def ap(c):
        u,v=c.uv.T;o=cloth('3a4a50','131e24',fold=.6)(c);o=mix(o,rgb('c8c49a')[None],sm(.016,.008,np.minimum.reduce([abs(u-q) for q in(.18,.22,.4,.44,.63,.67,.84)]))*sm(.5,.42,v));o=mix(o,rgb('5e5a58')[None]*(.7+.6*fbm(c.P*V(30,6,30)))[:,None],sm(.5,.56,v+.05*np.sin(u*40)));return mix(o,rgb('b9a27c')[None],spot(c,c0+V(0,-.27,.38),(.05,.05,.2),False)*.8)
    p=PAL(h,dark='0c2c34',mid='16505a',edge='051418',belly='3f8f78',bellyd='123c38',armd='34524e',arm='7f9484',mark='2f9c88',glow='9a1ea0')
    m.coat('srisstiz',skin=flat('12404a'),maw=flat('3c1014','180608'),tooth=bone('d8cfa0','6a5530'),eye=flat('ff4a86'),claw=horn('1a2630','0a0f14'),fin=web('168a70','071a1c','0a4038','7a5ab4',n=1,at=.28),spike=horn('142028','20202c','050709'),feeler=feeler('0e333c','081a20','8a3a18','c8c69a'),apron=ap,sinew=cloth('8a7a50','3e3018'),steel=metal('6e8a8c','1c2a30'),shaft=wood('3a4c44','16201e',way=2))
    m.over(nagaskin(m,p));m.kind(eye='glow');m.fine(head=1.7);return m
def armoured(m,h,paint,arms=True,to=1.02):
    """what's under plate: chest and arms painted over as mail, cloth or leather"""
    def f(c,col):
        P=c.P;X=abs(P[:,0]);k=c.m('skin')*sm(to-.01,to+.01,P[:,1])*(1-(P[:,1]>1.5)*(P[:,2]>.24)*(X<.26));return mix(col,paint(c),k)
    return f
@boss('karathress')
def karathress():
    m=body('karathress','karathress');H=m.at_('head');h=nagahead(m,H);nagafins(m,h,arms=False);hands(m,skin='glove',claw='claw')
    # shoulders: great slate domes with molten mouths, orange thorns, a ram's horn curling down before each
    m.skin(.02,1.1,'pads')
    m.ell('chest','slate',(.53,1.58,.02),(.2,.19,.25),(0,0,-18),both=True);m.brick('chest','slate',(.56,1.42,.02),(.2,.04,.27),(0,0,-26),.03,both=True);m.ell('chest','ember',(.68,1.5,.02),(.09,.035,.2),(0,0,-26),both=True,cut=True)
    for q in(1,-1):m.tube('chest','rhorn',[(q*.36,1.72,.16),(q*.4,1.62,.28),(q*.45,1.45,.3),(q*.62,1.42,.24),(q*.84,1.56,.18)],[.05,.062,.055,.04,.004],n=6,smooth=2)
    for a,t,r in(((.5,1.75,.06),(-.03,.2,.05),.045),((.62,1.7,-.06),(.1,.2,-.05),.05),((.5,1.73,-.14),(-.01,.15,-.08),.04),((.7,1.6,.08),(.2,.08,.03),.045),((.68,1.6,-.14),(.17,.08,-.1),.04)):spike(m,'chest',a,t,r,'thorn',both=True,smooth=1)
    m.tube('chest','lava',[(.6,1.43,.28),(.75,1.43,.15),(.79,1.43,-.0),(.74,1.43,-.18),(.6,1.43,-.24)],.022,n=4,both=True,smooth=2)
    for q in(1,-1):m.ball('chest','emberglow',(q*.8,1.52,.0),(.1,.09,.2),n=8)
    # chest: ribbed bands and a molten heart; forearms
    for y,r in((1.3,.275),(1.2,.27),(1.09,.268)):m.tube('spine' if y<1.25 else 'chest','slate',ring((0,y,-.0),(0,1,0),r,r*.93,17),.04,n=5,smooth=1,flat=.6,up=(0,1,0))
    m.plate('chest','slate',[(0,-.2),(.09,-.08),(.17,.03),(.12,.12),(0,.07),(-.12,.12),(-.17,.03),(-.09,-.08)],(0,1.46,.24),(-8,0,0),thick=.05,bow=.06);m.plate('chest','lava',[(0,-.06),(.055,.02),(.025,.05),(0,.03),(-.025,.05),(-.055,.02)],(0,1.5,.278),(-8,0,0),thick=.02)
    cuff(m,'lowerarm.*',(.8,1.47,.085),(1.16,1.47,.09),.17,.14,'slateb',flare=.015,n=12,rows=4,thick=.03);m.tube('lowerarm.*','slate',ring((.82,1.47,.085),(1,0,0),.17,n=13),.028,n=5,smooth=1);m.tube('lowerarm.*','slate',ring((1.14,1.47,.09),(1,0,0),.128,n=13),.024,n=5,smooth=1)
    # a mace of iron thorns
    x=m.at_('handslot.r');m.tube('handslot.r','shaft',[x+V(0,0,-.4),x+V(0,0,.75)],[.026,.026],n=6,smooth=1);c=x+V(0,0,.85);m.ball('handslot.r','iron',c,.13,n=9);R=np.random.RandomState(2)
    for i in range(12):
        y=1-2*(i+.5)/12;a=i*2.4;d=V(np.cos(a)*np.sqrt(1-y*y),y,np.sin(a)*np.sqrt(1-y*y));m.tube('handslot.r','thorn',[c+d*.09,c+d*.24],[.045,.003],n=5,smooth=1,cap=False)
    SL=lambda c:(lambda n:mix(mix(rgb('2a3246')[None],rgb('10141f')[None],sm(.4,.65,n)),rgb('5a3a34')[None],sm(.62,.74,fbm(c.P*V(3,9,3)+4))*.6)*(.8+.5*sm(.5,.2,n))[:,None])(fbm(c.P*V(4,13,4)+fbm(c.P*3)[:,None]*2,3))
    def SB(c):
        u,v=c.uv.T;o=SL(c)*1.1;w=(abs(((u*4)%1)-.5)<.22)*(v>.2)*(v<.85);e=sm(.05,.02,abs(abs(((u*4)%1)-.5)-.24))*(v>.15)*(v<.9);o=mix(o,rgb('14161c')[None],w*.6);o=mix(o,rgb('56617c')[None],e);q=((u*4)%1);r=np.minimum(abs(q-.44),abs(q-.56));return mix(o,rgb('c03414')[None],sm(.05,.03,r)*(abs(v-.62)<.12)*(abs(abs(v-.62)-.06)>.02)*(np.floor(u*4)%2))
    p=PAL(h,dark='2c241e',mid='5a4634',edge='120d0a',belly='77889a',bellyd='28303e',armd='30281f',arm='6a563e',mark='1f6e78',glow='c05818')
    m.coat('karathress',skin=flat('4a3c2e'),glove=flat('1a2130','0d1018'),slate=SL,slateb=SB,ember=fire('ff6a18','ffd070','c03008'),lava=fire('ff5a10','ffb040','b02808'),emberglow=flat('6a2404'),rhorn=horn('7a3a1c','8a745c','ff8a2a'),thorn=horn('c4501c','3a1a14','ff9a3a'),maw=flat('3c1014','180608'),tooth=bone('d8b080','6a4020'),eye=flat('ffcf50'),claw=horn('1a1c22','0a0b0f'),fin=web('1c6a76','0a2026','0c3038','3a96a0',n=1),spike=horn('1c3a42','1c2830','0a1416'),feeler=feeler('4a3a2a','241a12','6a4a2c','d08830'),shaft=wood('4a2c20','1c100c',way=2),iron=metal('5a4a44','1c1614',rust='7a4420'))
    pt=armoured(m,h,SL);m.over(nagaskin(m,p));m.over(pt);m.kind(eye='glow',lava='glow',emberglow='halo');m.fine(head=1.5);return m
@boss('kalithresh')
def kalithresh():
    m=body('kalithresh','kalithresh');H=m.at_('head');h=nagahead(m,H);nagafins(m,h,arms=False);hands(m,skin='glove',claw='claw');trident(m)
    # shoulders: steel flared like a skirt, gold-rimmed, two studded posts standing up from each
    for q in(1,-1):
        def R(y,x0,k,z):return[(q*(x0+k*np.sin(a)),y-.1*np.sin(a)*k,.03+z*np.cos(a)) for a in np.radians(np.linspace(-12,192,7))]
        m.sheet('chest','steelp',[R(1.86,.34,.12,.17),R(1.74,.36,.16,.21),R(1.6,.38,.24,.27),R(1.5,.38,.38,.33)][::1] if q>0 else [r[::-1] for r in(R(1.86,.34,.12,.17),R(1.74,.36,.16,.21),R(1.6,.38,.24,.27),R(1.5,.38,.38,.33))],step=(10,5),thick=.03)
        m.sheet('chest','steelp',[r if q>0 else r[::-1] for r in(R(1.56,.38,.24,.25),R(1.46,.38,.36,.32),R(1.4,.38,.47,.37))],step=(9,3),thick=.03)
        for r in(R(1.5,.38,.385,.335),R(1.4,.38,.475,.375),R(1.86,.34,.125,.175)):m.tube('chest','gold',r,.024,n=5,smooth=1)
        for z,t,o in((.3,2.0,.02),(-.12,2.2,-.12)):
            m.box('chest','post',(q*.5,1.52+(t-1.52)/2,z*.75+o/2),(.062,(t-1.52)/2,.028),(-12 if z<0 else 6,0,-q*8),bevel=.2);
            for x_ in(-1,1):m.box('chest','gold',(q*.5+x_*.066,1.52+(t-1.52)/2,z*.75+o/2),(.016,(t-1.5)/2,.036),(-12 if z<0 else 6,0,-q*8),bevel=.3)
            for y in(.18,.5):p=V(q*(.5+(.5-y)*-.02),1.52+(t-1.52)*y,z*.75+o/2+(.04 if z>0 else .04));m.ball('chest','gold',p,(.026,.026,.02),n=6)
        for a in(20,70,110,160):r=np.radians(a);m.ball('chest','gold',(q*(.38+.24*np.sin(r)),1.62,.03+.27*np.cos(r)),.028,n=6)
    # the skull on his breast, chains, a studded belt
    k=V(0,1.42,.24);m.skin(.012,.6,'skull');m.ell('chest','bone',k+(0,.05,.02),(.1,.095,.06));m.ell('chest','bone',k+(0,-.055,.03),(.062,.06,.045));m.ell('chest','pit',k+(.042,.02,.075),(.03,.034,.03),both=True,cut=True);m.ell('chest','pit',k+(0,-.03,.08),(.014,.024,.02),cut=True);teeth(m,'chest',[k+(-.045,-.09,.07),k+(0,-.095,.08),k+(.045,-.09,.07)],(0,-1,0),5,.04,.013,'bone')
    cuff(m,'spine',(0,1.12,.0),(0,.99,.0),.283,.29,'belt',n=16,rows=2,squash=.95,thick=.03)
    for a in range(9):
        r=np.radians(a*40+20);b=V(np.sin(r)*.287,1.19,np.cos(r)*.27);t=V(np.cos(r),0,-np.sin(r));m.tube('spine','gold',[b+t*.07*np.cos(w)+V(0,.05*np.sin(w),0) for w in np.linspace(0,2*PI,7)],.014,n=4,smooth=1)
    m.tube('spine','steel',ring((0,1.27,0),(0,1,0),.29,.27,17,wob=.012),.02,n=5,smooth=1)
    # vambraces, furred at both ends, a gold chain down each
    cuff(m,'lowerarm.*',(.8,1.47,.085),(1.12,1.47,.09),.178,.15,'steelp',n=12,rows=3,thick=.03)
    for x,r in((.8,.175),(1.13,.142)):m.tube('lowerarm.*','furry',ring((x,1.47,.088),(1,0,0),r,n=13),.038,n=5,smooth=1)
    for i,x in enumerate((.87,.96,1.05)):m.tube('lowerarm.*','gold',[(x+.055*np.cos(w),1.47+.185-(x-.8)*.09,.09+.035*np.sin(w)) for w in np.linspace(0,2*PI,7)],.013,n=4,smooth=1)
    ST=metal('6a6e78','22242c',lit=1.1)
    def under(c):
        P=c.P;o=skinned('4a3e40','231c1f',pores=60)(c);o=mix(o,rgb('5e0e0e')[None]*(.6+.7*fbm(P*V(20,5,20)))[:,None],np.maximum(sm(.36,.42,abs(P[:,0])),sm(1.3,1.24,P[:,1])));return mix(o,rgb('181012')[None],sm(.02,.008,abs(((P[:,1]*8+abs(P[:,0])*3)%1)-.5)*.12)*.5)
    p=PAL(h,dark='0e3a38',mid='1c6e64',edge='06191a',belly='a88a50',bellyd='4a3418',armd='14504a',arm='2a8070',mark='c8781c',glow='d86a14')
    m.coat('kalithresh',skin=flat('17554e'),glove=skinned('3a2c2e','1e1618'),steelp=ST,steel=ST,post=metal('3e4454','12141c'),gold=metal('a87820','3e2808',lit=1.2),belt=metal('39425a','10141f',rivets=9),furry=fur('8a8078','4a423e',fine=60),bone=bone('c8bc9a','8a7650'),pit=flat('120c0a'),maw=flat('3c1014','180608'),tooth=bone('d8cfa0','6a5530'),eye=flat('ffd84a'),claw=horn('22181a','0c0809'),fin=web('b8541a','2a1410','5a200c','d8a030',n=1),spike=horn('14403c','1c2c2a','081412'),feeler=feeler('17554e','0a2826','17554e','d8cf98'),shaft=wood('4a2c20','1c100c',way=2))
    m.over(nagaskin(m,p));m.over(armoured(m,h,under));m.kind(eye='glow');m.fine(head=1.5);return m

# High Warlord Naj'entus: a crab of a naga; one arm a great spiral shell on legs of its own, the other shoulder under a shell
@boss('najentus')
def najentus():
    m=body('najentus','najentus',tris=2500);H=m.at_('head');h=H+V(0,.04,.24);s=m.skin
    s(.015,1.1,'head');m.cap('head','skin',(0,1.48,.05),h+(0,-.01,-.06),.2,.12);m.ell('head','skin',h+(0,.0,.02),(.125,.13,.15));m.ell('head','skin',h+(0,-.07,.13),(.1,.05,.09));m.ell('head','skin',h+(0,-.105,.17),(.045,.055,.045),(20,0,0));m.ell('head','skin',h+(.1,-.03,.05),(.045,.07,.07),both=True)
    m.ell('head','maw',h+(0,-.055,.2),(.085,.012,.08),cut=True)
    for q in(1,-1):m.ball('head','eye',h+(q*.06,-.012,.145),(.022,.012,.015),look=(q*.35,-.1,1),n=7)
    # the shell on his head: three plates one behind another, each over a yellow frill, the first a pale beak of a dome
    for i,(y,z,r,l) in enumerate(((.075,.075,.125,.125),(.11,-.06,.155,.12),(.1,-.17,.175,.12))):
        m.ball('head','shell',h+(0,y,z),(r,r*.92,l),n=10);m.tube('head','frill',ring(h+(0,y-.0,z-.05 if i else z-.03),(0,-.25,1),r*1.0,r*.95,15,up=(0,1,0),a0=-115,a1=115),.03,n=4,smooth=1)
    teeth(m,'head',[h+(-.1,.0,.12),h+(-.05,.03,.18),h+(0,.035,.2),h+(.05,.03,.18),h+(.1,.0,.12)],(0,-1,.1),5,.05,.03,'shell',jag=.1)
    for i,(p,l,r) in enumerate((((.12,-.05,.07),.88,.042),((.095,-.09,.13),.5,.034),((.04,-.12,.17),.3,.026))):
        a=h+V(*p);m.bone(f'fl{i}*',a,'head');sway(m,f'fl{i}*',(5,0,4),1,i*.9);m.tube(f'fl{i}*','feeler',[a+(-.03,.04,-.02),a+(.02,-l*.25,.02),a+(.01,-l*.6,.03),a+(.01,-l*.85,.02),a+(-.01,-l,.02)],[r,r*.95,r*.7,r*1.1,.003],n=6,smooth=2,cap=False)
    fin(m,'head',[h+(.12,.14,-.16),h+(.16,.06,-.18),h+(.15,-.03,-.16)],[h+(.2,.38,-.3),h+(.32,.16,-.36),h+(.26,-.12,-.28)],deep=.25,r=.024,both=True)
    # the sail on his back: five heavy dark blades of bone, flame-coloured skin
    P=[(0,1.62,-.14),(0,1.56,-.2),(0,1.44,-.25),(0,1.3,-.25),(0,1.14,-.22)];Q=[(0,2.62,-.3),(0,2.32,-.94),(0,1.72,-1.16),(0,1.24,-.86),(0,.92,-.58)];fin(m,'chest',P,Q,'sail','bladeb',deep=.3,reach=.72,r=.03,spines=False)
    for a,q in zip(P,Q):a,q=V(*a),V(*q);d=q-a;m.tube('chest','bladeb',[a-d*.05,a+d*.3,a+d*.72,a+d*.86,q],[.045,.034,.036,.06,.004],n=5,smooth=1,cap=False)
    hand(m,'hand.l',(1.2,1.47,.09),(1,-.03,0),(0,-.25,1),1.3,claw='claw',fingers=3,long=.85,fat=1.5,curl=.55,both=False)
    # left shoulder: a whelk on a yellow fringe; the elbow's thorns; a scallop over the wrist
    c=V(.54,1.6,.02);R=[]
    for i,(x,r) in enumerate(((-.17,.1),(-.12,.2),(-.04,.24),(.0,.225),(.06,.25),(.1,.215),(.16,.21),(.19,.165),(.25,.15),(.28,.1),(.36,.035),(.44,.01))):R.append((r,x))
    m.lathe('chest','shell',R,c+V(-.02,.02,0),(0,0,-118),n=12,crease=30,squash=(1.12,1));m.tube('chest','shell',[(.36,1.72,.12),(.33,1.88,.13),(.36,2.0,.12)],[.09,.05,.004],n=5,smooth=1)
    for a in np.linspace(-150,170,12):
        r=np.radians(a);p=V(.58+.2*np.cos(r),1.44-.08*np.cos(r),.02+.22*np.sin(r));m.tube('chest','frill',[p,p+(.05*np.cos(r),-.06,.04*np.sin(r)),p+(.06*np.cos(r),-.14,.05*np.sin(r))],[.042,.034,.004],n=4,smooth=1)
    for at,t,r in(((.6,1.57,-.05),(.02,.13,-.09),.04),((.72,1.55,-.03),(.03,.17,-.08),.045),((.83,1.54,.0),(.04,.14,-.05),.04),((.94,1.56,.02),(.05,.12,-.04),.035)):spike(m,'upperarm.l' if at[0]<.8 else 'lowerarm.l',at,t,r,'claw',smooth=1)
    an=np.radians(np.linspace(-20,200,9));m.sheet('lowerarm.l','shell',[[(.93,1.47+.1*np.sin(a),.09+.1*np.cos(a)) for a in an],[(1.06,1.47+.15*np.sin(a),.09+.15*np.cos(a)) for a in an],[(1.2,1.47+.17*np.sin(a),.09+.17*np.cos(a)) for a in an]],step=(12,3),thick=.03,rim=lambda u:.86+.14*abs(np.cos(u*8*PI)));m.tube('lowerarm.l','frill',[(1.16,1.47+.155*np.sin(a),.09+.155*np.cos(a)) for a in an],.035,n=4,smooth=1)
    # the right arm goes up into the great spire: it hangs from the chest and walks on spider's legs
    m.bone('spire','' or (-.62,1.42,.06),'chest');sway(m,'spire',(2,0,2),1,.4)
    R=[(.02,-.72),(.14,-.7),(.27,-.6),(.31,-.5),(.27,-.36),(.2,-.28),(.255,-.16),(.24,-.06),(.165,.04),(.2,.14),(.185,.22),(.125,.3),(.15,.38),(.135,.46),(.088,.52),(.105,.59),(.09,.65),(.055,.7),(.065,.76),(.03,.83),(.004,.94)]
    m.lathe('spire','shell',R,(-.74,1.36,.1),(-4,0,3),n=11,crease=24)
    for i,(x,z,l) in enumerate(((-.95,.24,.2),(-.86,.34,.1),(-.66,.36,-.06),(-.95,-.1,.16),(-.8,-.18,.02),(-.6,-.1,-.12))):
        a=V(-.74+(x+.76)*.6,.78,.1+(z-.1)*.6);m.tube('spire','leg',[a,V(x-.02*(i%2),.7,z)+(0,0,.02),V(x*1.0,.42,z*1.25),V(x*.97+l*.1,.05,z*1.1+.12*(1 if z>.1 else -1))],[.06,.085,.07,.006],n=5,smooth=2,cap=False)
    # sash over the shoulder; the girdle banded gold, white and red
    for z,b in((1,.03),(-1,-.03)):m.sheet('chest','sash',[[(.4,1.62,.1*z),(.3,1.68,.1*z)],[(.32,1.44,.25*z+b),(.1,1.5,.29*z+b)],[(.26,1.26,.25*z+b),(-.1,1.3,.28*z+b)],[(.24,1.06,.22*z),(-.2,1.1,.25*z)]][::z],step=(5,7),thick=.02,bulge=.015)
    m.sheet('spine','sash',[[(.24,1.24,.16),(.3,1.24,-.04)],[(.33,1.05,.18),(.36,1.05,-.06)],[(.36,.84,.16),(.36,.9,-.06)]],step=(5,4),thick=.015,rim=lambda u:.7+.3*abs(np.sin(u*7)))
    cuff(m,'spine',(0,1.14,.0),(0,.93,.01),.25,.278,'girdle',n=16,rows=3,flare=.012,squash=.97,thick=.035)
    # thorns down the tail, each in a white and gold ferrule
    for x,y,z,t in((.17,.36,-.12,(.1,.2,-.04)),(-.22,.34,-.2,(-.1,.22,-.06)),(.04,.3,-.45,(.06,.27,-.13)),(-.25,.28,-.62,(-.08,.24,-.12)),(-.05,.25,-.85,(.06,.2,-.12)),(-.17,.21,-1.12,(-.03,.18,-.12)),(-.05,.17,-1.4,(.03,.12,-.1))):
        a=V(x,y,z);t=V(*t);b='tail_3' if z>-.75 else 'tail_4' if z>-1.25 else 'tail_5';m.tube(b,'ferrule',[a-t*.25,a+t*.3],[.056,.046],n=6,smooth=1);m.tube(b,'claw',[a+t*.25,a+t*.6+(0,.0,.02),a+t],[.044,.032,.003],n=5,smooth=1,cap=False)
    def shell(c):
        P=c.P;v=c.uv;n=fbm(P*V(26,9,26),3);o=mix(rgb('8e8672')[None],rgb('c4bda8')[None],sm(.3,.7,n));o=mix(o,rgb('4e4636')[None],sm(.5,.72,fbm(P*V(11,34,11)+7,3))*.5);st=fbm(np.stack([np.arctan2(P[:,0]-np.where(P[:,0]<-.4,-.74,P[:,0]*0),P[:,2]-.1)*14,P[:,1]*5,P[:,1]*0],-1),3);o=mix(o,rgb('4a3e30')[None],sm(.56,.72,st)*.6);return mix(o,rgb('e8e2d0')[None],sm(.42,.3,st)*.5)
    def girdle(c):
        v=c.uv[:,1];o=rgb('b0a894')[None]*(.8+.4*fbm(c.P*20))[:,None];o=mix(o,rgb('8a6a20')[None],sm(.05,.02,abs(v-.16))+sm(.05,.02,abs(v-.72)));return mix(o,rgb('6a1a14')[None]*(.7+.5*fbm(c.P*9))[:,None],sm(.3,.33,v)*sm(.62,.59,v))
    def sail(c):
        u,v=c.uv.T;n=fbm(np.stack([u*60,v*2,u*0],-1),3);o=mix(rgb('b89018')[None],rgb('8a3a1c')[None],sm(.25,.62,v+.3*(n-.5)));o=mix(o,rgb('4a2024')[None],sm(.6,1,v));o=o*(.55+.9*n)[:,None];sp=noise(np.stack([u*46,v*14,u*0],-1));return mix(o,rgb('1a0c08')[None],sm(.68,.78,sp)*sm(.65,.4,v)*.9)
    m.coat('najentus',skin=flat('5a1210'),shell=shell,frill=fur('9a7420','4a2e0c',fine=60),maw=flat('2a0a08'),eye=flat('ffe27a'),feeler=feeler('6a1614','2a0a0a','241014','c8bc94'),sail=sail,fin=sail,spike=horn('3a161a','2a1014','120608'),bladeb=horn('34161c','4a1816','140a10'),claw=horn('4a1418','5c1a16','140808'),leg=horn('5a3c30','3a241c','2a1410'),sash=cloth('3e3448','17121e',fold=.7),girdle=girdle,ferrule=bands('b8ae96','8a6a20',2,.4))
    def f(c,col):
        P=c.P;k=c.m('skin');X=abs(P[:,0]);s_,an,off=way(P,T,spineway);n=fbm(P*7,3);e=cells(P*11);o=mix(rgb('5c1712')[None],rgb('240a0a')[None],sm(.35,.7,n)+.5*sm(.1,.0,e));o=mix(o,rgb('8a3526')[None],sm(.55,.75,1-n)*sm(.2,.5,e)*.7)
        arm=(P[:,1]>1.25)*(X>.4);o=mix(o,rgb('8a7a64')[None]*(.75+.5*n)[:,None],arm*sm(.52,.66,fbm(P*8+9,2))*.8);fr=sm(1.95,2.2,abs(an))*(1-arm);o=mix(o,bandsof(c,s_,'78644f','2a1a14',1,8,.55),fr*sm(1.12,1.06,P[:,1]));ch=k*sm(.2,.6,c.N[:,2])*sm(1.05,1.12,P[:,1])*(X<.36)*(P[:,2]>.05);o=mix(o,skinned('9a8468','4a2a1e',pores=50)(c),ch*.9)
        o=mix(o,rgb('9a3a2c')[None],((P[:,2]>.3)*(P[:,1]>1.45)*sm(.3,-.6,c.N[:,1]))*.7);o=mix(o,rgb('200606')[None],spot(c,h+V(.06,-.01,.15),(.045,.03,.05))*.8);return mix(col,o,k)
    m.over(f);m.kind(eye='glow');m.fine(head=1.7);return m
