from boss_a1 import *
# The dragons WoW gave heads of their own: Halion, Keristrasza (and Cyanigosa), Malygos, Azuregos, Kalecgos, Netherspite
def crystal(m,part,mat,at,to,r,both=False):
    """a flat-sided shard: thickest part way up"""
    a=V(*at);d=V(*to);m.tube(part,mat,[a-d*.1,a+d*.35,a+d],[r*.75,r,.004],n=4,both=both,smooth=1)
def ice(a,b,root=None):
    """a shard's paint: facets, a pale edge, dark at its root"""
    x,y=rgb(a),rgb(b);z=x*.4 if root is None else rgb(root)
    def f(c):u,v=c.uv.T;k=np.floor(u*4)%2;o=mix(x[None],y[None],clip(k*.45+.6*sm(.3,1,v)+.4*(fbm(c.P*5)-.5),0,1));o=mix(z[None],o,sm(-.05,.35,v));return mix(o,V(1,1,1)[None]*.95,sm(.13,.03,abs((u*4+.5)%1-.5))*.35)
    return f
def coarse(a,dark,n=26):
    """a belly of cobbled plates"""
    a,d=rgb(a),rgb(dark)
    def f(c):q=c.P*V(1.1,1,1)/c.S*n;e=cells(q);i=cells(q,'id');return mix(d[None],a[None]*(.7+.55*i)[:,None],sm(.02,.2,e))*(1+.25*sm(.35,.8,e))[:,None]
    return f
def streaked(a,b,rib,low=.55):
    """a wing with a second colour washed down it"""
    q=wingskin(a,a,rib,low);h=rgb(b)
    def f(c):o=q(c);u,v=c.uv.T;w=fbm(np.stack([u*5+3,v*1.3,u*0],-1),3);return mix(o,h[None]*(.7+.6*w)[:,None],sm(.44,.62,w)*.85)
    return f
def misc(m,n,claw,hook,tooth='d8cda8'):return dict(claw=claw,claw2=claw,hook=hook,tooth=bone(tooth,'6a5638'),maw=MAW)
def done(m,H):m.kind(eye='glow');face(m,H);m.fine(head=2.,jaw=1.6);return m
@boss('halion')
def halion():
    m=Wyrm('halion',like='halion',tris=3900,res=150);m.strict=1;body(m,keel=.9);H=V(0,2.58,2.5);head(m,H,snout=.02)
    m.horn('head','horn',[H+(.15,.17,.1),H+(.2,.32,-.2),H+(.26,.6,-.5),H+(.28,.98,-.58),H+(.27,1.2,-.52)],[.125,.115,.095,.05,.005],n=7,both=True)
    for i,(y,z,h) in enumerate(((.13,.86,.2),(.2,.64,.28),(.26,.42,.34),(.3,.2,.4))):m.spike('head','cone',H+(.0,y,z),(0,h,-.14-.03*i),.055)
    for at,to in((H+(.27,.0,.0),(.16,.05,-.42)),(H+(.27,-.12,.05),(.14,-.05,-.4)),(H+(.24,.14,-.12),(.12,.18,-.42)),(H+(.12,.24,-.2),(.08,.3,-.42))):m.spike('head','cone',at,to,.05,both=True)
    m.spike('jaw','skin',H+(0,-.3,.95),(0,-.12,.14),.07)
    for at,to in(((.62,4.25,1.3),(.02,.2,.5)),((.74,4.1,1.15),(.16,.05,.52)),((.68,3.85,1.0),(.08,-.1,.55)),((.75,3.6,.55),(.12,-.12,.58)),((.7,3.4,.2),(.0,-.2,.55))):m.spike('wing2.*','cone',at,to,.075)
    p=coarse('80686a','30202c');q=pleats('7e5a62','8a7a6c','32202a')
    def b(c):return mix(q(c),p(c),sm(.5,.1,c.P[:,2])*.8+.2)
    m.coat('halion',skin=hide('4a0f62','160426','7a2c86',.48),belly=b,arm=armskin('520f6c','74285e','1a0628'),foot=skinned('4a2420','1c0c10',pores=30),plate=scales('5a2450','1c0a24',n=9,lit=.4),spine=tipped('5a1e6c','c890b8'),horn=bone('54444a','1c1420',rings=9),finger=tipped('5a1874','1c1420',.9),wing=wingskin('54343c','785054','1e0e1a',.5),cone=tipped('7a3a86','d49cc0',.35),eye=eye('10a088','04140e',size=.4,slit=.35,iris_at=.95,core='30d0a8',rim='0a0818'),**misc(m,'halion',bone('24242c','08080c'),bone('b08c90','402838')))
    m.over(under(b));return done(m,H)
@boss('keristrasza','cyanigosa')
def keristrasza():
    m=Wyrm('keristrasza',like='keristrasza',tris=3900,res=150);m.strict=1;body(m,keel=.92);H=V(0,2.58,2.5);head(m,H)
    m.horn('head','horn',[H+(0,.08,.92),H+(0,.26,1.02),H+(0,.46,1.0)],[.095,.06,.005]);m.horn('head','horn',[H+(.17,.17,.12),H+(.26,.26,-.25),H+(.36,.34,-.65),H+(.44,.36,-1.05)],[.115,.1,.07,.005],n=6,both=True)
    m.horn('head','horn',[H+(.24,.05,.05),H+(.36,.05,-.25),H+(.44,.12,-.5)],[.09,.07,.005],n=5,both=True)
    for y,z,h in((.25,.3,.2),(.29,.12,.3),(.27,-.06,.4),(.22,-.24,.48)):crystal(m,'head','cone',H+(0,y,z),(0,h,-h*.7),.07)
    for at,to in((H+(.13,.2,-.25),(.08,.26,-.36)),(H+(.2,.02,-.25),(.14,.02,-.36))):crystal(m,'head','cone',at,to,.06,both=True)
    for x,z,l in((.13,.92,.24),(.1,1.05,.17)):m.tube('jaw','tusk',[H+(x,-.27,z),H+(x+.06,-.14,z+.07),H+(x+.05,-.28+l*1.5,z+.03)],[.05,.04,.004],n=5,both=True,smooth=1)
    p=coarse('684a48','2a1a1c');P=dict(keristrasza=dict(skin=hide('701c12','280806','96401c',.55),arm=armskin('7a2010','8c6450','2c0a08'),foot=skinned('4a4c48','1c1e1e',pores=30),plate=scales('5c6058','20241f',n=16,lit=.4),horn=bone('4e4650','1a161e',rings=5),finger=tipped('6c1c10','1c1614',.9),wing=streaked('44403c','a02c14','1c100e'),cone=tipped('b0405a','f0a0b0',.3),belly=p),
        cyanigosa=dict(skin=hide('1c3074','080e2c','3a5aa0',.55),arm=armskin('20387c','6a6090','0a1230'),foot=skinned('46485a','1a1c28',pores=30),plate=scales('4a4a72','181a30',n=16,lit=.4),horn=bone('8088a0','242a40',rings=5),finger=tipped('20347a','161824',.9),wing=streaked('3a4668','3a5cb8','10142a'),cone=tipped('4a78b8','c0e4f4',.3),belly=coarse('6a6a80','242638')))
    for n,q in P.items():
        m.coat(n,spine=q['cone'],tusk=bone('e4dcc8','8a7c60'),eye=eye('18a0c0','04141c',size=.3,slit=.4,iris_at=.95,core='50d8f0',rim='080c10'),**q,**misc(m,n,bone('2c2c30','0a0a0c'),bone('8c6464' if n[0]=='k' else '8890a8','2c1c20')));m.over(under(q['belly']),[n])
    runes(m,'30e0ec');return done(m,H)
@boss('malygos')
def malygos():
    m=Wyrm('malygos',like='malygos',tris=3800,res=150);m.strict=1;body(m,skirt=True,keel=.86);H=V(0,2.58,2.5);head(m,H,snout=-.05)
    m.horn('head','ice',[H+(0,.08,.86),H+(0,.3,1.0),H+(0,.52,.98)],[.11,.075,.005],n=5);m.horn('head','ice',[H+(0,.24,.38),H+(0,.52,.2),H+(0,.8,-.12)],[.15,.11,.005],n=5)
    for y,z,h,x in((.28,.12,.34,.0),(.24,-.08,.36,.0)):crystal(m,'head','ice',H+(x,y,z),(0,h,-h*.9),.075)
    for at,to,r in((H+(.14,.24,.05),(.1,.25,-.72),.1),(H+(.22,.14,-.02),(.18,.12,-.85),.11),(H+(.26,.02,-.05),(.22,-.02,-.75),.1),(H+(.1,.2,-.25),(.05,.18,-.72),.09),(H+(.22,.06,-.3),(.12,.06,-.75),.1)):m.tube('head','leaf',[V(*at),V(*at)+V(*to)*.5+V(0,.05,0),V(*at)+V(*to)],[r,r*.95,.005],n=5,flat=.4,up=(0,1,0),both=True,smooth=1)
    m.horn('head','leaf',[H+(.27,-.02,.22),H+(.4,-.14,.12),H+(.4,-.42,.16),H+(.32,-.68,.26)],[.07,.075,.055,.005],n=5,both=True)
    for at,to in((H+(.29,-.08,.02),(.22,.02,-.2)),(H+(.27,-.16,.08),(.2,-.12,-.18))):crystal(m,'head','ice',at,to,.07,both=True)
    for i,(x,z,l,r) in enumerate(((0,.86,.95,.13),(.09,.8,.85,.12),(-.09,.8,.88,.12),(.14,.62,.72,.12),(-.14,.62,.74,.12),(.05,.5,.6,.11),(-.05,.5,.62,.11))):m.tube('jaw','beard',[H+(x,-.32,z),H+(x*1.5,-.32-l*.45,z+.04),H+(x*1.3,-.32-l,z-.1+.05*(i%2))],[r,r*1.35,.006],n=5,flat=.6,smooth=1)
    crystal(m,'jaw','ice',H+(.08,-.32,.85),(.08,-.05,.42),.08,both=True);crystal(m,'jaw','ice',H+(.14,-.28,.7),(.14,-.14,.12),.07,both=True)
    for at,to in(((.68,4.3,1.35),(.06,.22,.3)),((.72,4.0,1.05),(.12,-.05,.42)),((.72,3.7,.7),(.1,-.12,.4))):crystal(m,'wing2.*','ice',at,to,.085)
    m.ball('head','aura',H+(.26,.1,.47),(.2,.17,.24),both=True,n=8);p=coarse('5e6462','303a40',38)
    m.coat('malygos',skin=hide('123258','061222','1e4c70',.5),belly=p,arm=armskin('1a3e74','74789a','0a1830',12),foot=skinned('4a4038','1a1614',pores=30),plate=scales('4c4460','1a1628',n=10,lit=.4),spine=ice('4c90b8','b8ecf4'),ice=ice('5c94bc','c0ecf8','2a4a78'),leaf=quill('1c3474','0c1638','3a5ca4'),beard=fur('5c6452','2a3028',way=(0,1,0),k=.8),finger=tipped('1a3676','101828',.9),wing=streaked('223c84','2a68c0','0c1838',.7),cone=ice('4c90b8','c0f0f8'),aura=flat('b06810'),eye=eye('f0a020','c07008',size=.15,slit=1.,iris_at=1.2,core='fff0b0',rim='e08818'),**misc(m,'malygos',ice('6c8cb0','d0e4f0'),bone('90b8c0','304858')))
    m.kind(aura='halo');m.over(under(p));runes(m,'48e8f0')
    m.over(lambda c,col:tint(col,'4e2c7a',c.m('skin')*spot(c,H+(0,-.12,1.0),(.3,.2,.4))*.55));return done(m,H)
@boss('kalecgos')
def kalecgos():
    m=Wyrm('kalecgos',like='kalecgos',tris=3800,res=150);m.strict=1;body(m,skirt=True,keel=.9);H=V(0,2.58,2.5);head(m,H)
    m.horn('head','ice',[H+(0,.24,.5),H+(0,.5,.36),H+(0,.86,.02)],[.13,.11,.005],n=5)
    for y,z,h in((.3,.2,.3),(.28,.0,.32),(.22,-.2,.3)):crystal(m,'head','ice',H+(0,y,z),(0,h,-h),.07)
    for x,y,z in((.7,.62,-.9),(.62,.42,-1.0)):m.horn('head','leaf',[H+(.16,.2,.1),H+(x*.55,y*.72,z*.42),H+(x,y,z)],[.09,.07,.005],n=5,both=True)
    R=[H+(.26,.14,-.02),H+(.29,.0,.0),H+(.25,-.12,.05)];m.sheet('head','ear',[[R[0],R[1],R[2]],[H+(.5,.22,-.4),H+(.52,.03,-.4),H+(.44,-.12,-.3)],[H+(.7,.3,-.95),H+(.66,.1,-.75),H+(.52,-.08,-.55)]],both=True,thick=.03,step=(6,4),rim=lambda u:1-.18*abs(np.sin(u*2*PI)))
    crystal(m,'jaw','ice',H+(.05,-.32,.88),(.05,-.1,.5),.09,both=True);crystal(m,'jaw','ice',H+(0,-.34,.74),(0,-.26,.12),.09);crystal(m,'jaw','ice',H+(.14,-.24,.4),(.16,-.12,.14),.07,both=True)
    for at,to in((H+(.29,-.1,.05),(.3,.05,-.28)),(H+(.27,-.17,.1),(.24,-.1,-.24))):crystal(m,'head','ice',at,to,.075,both=True)
    for at,to in(((.68,4.35,1.4),(.06,.3,.32)),((.72,4.05,1.05),(.12,.1,.44)),((.72,3.75,.75),(.1,-.08,.42)),((.95,3.3,-.9),(.2,.25,-.2))):crystal(m,'wing2.*','ice',at,to,.085)
    m.ball('head','aura',H+(.26,.1,.47),(.15,.13,.18),both=True,n=8);p=coarse('726a62','3a343a',44)
    m.coat('kalecgos',skin=hide('103660','061226','165060',.46),belly=p,arm=armskin('153a74','4a3470','081228',11),foot=skinned('4a3c30','1a1412',pores=30),plate=scales('3e2c58','140e24',n=10,lit=.4),spine=ice('98a8b8','e8f0f4'),ice=ice('94a8bc','e8f0f4','3c5478'),leaf=bone('1c2c60','0c1230',rings=6),ear=membrane('44307c','1a1440',n=3,thin='6a50a4'),finger=tipped('16387c','101420',.9),wing=wingskin('6a6e60','94967e','2a3c58',.55),cone=ice('98a8b8','f0f6f8'),aura=flat('8c1848'),eye=eye('e84080','c01858',size=.15,slit=1.,iris_at=1.2,core='ffc0d8',rim='a01848'),**misc(m,'kalecgos',ice('8c98a4','e4eaee'),bone('b09c94','40342e')))
    m.kind(aura='halo');m.over(under(p));m.over(lambda c,col:tint(col,'4a4880',c.m('skin')*spot(c,H+(0,.18,.75),(.2,.2,.55))*.7));return done(m,H)
@boss('azuregos')
def azuregos():
    m=Wyrm('azuregos',like='malygos',tris=3800,res=150);m.strict=1;body(m,skirt=True,keel=1.);H=V(0,2.58,2.5);head(m,H,snout=-.04)
    m.horn('head','horn',[H+(.15,.2,.22),H+(.22,.34,.0),H+(.3,.32,-.32),H+(.42,.1,-.58),H+(.5,-.08,-.5)],[.11,.115,.1,.07,.005],n=7,both=True)
    crystal(m,'head','ice',H+(0,.2,-.2),(.0,.62,-.2),.1);crystal(m,'head','ice',H+(.1,.18,-.32),(.1,.72,-.48),.1,both=True)
    crystal(m,'head','ice',H+(0,.08,.92),(0,.4,.2),.1);crystal(m,'head','ice',H+(.08,.1,.78),(.06,.24,.02),.06,both=True);crystal(m,'head','ice',H+(.16,.2,.5),(.08,.2,-.02),.055,both=True)
    crystal(m,'jaw','ice',H+(.05,-.34,.85),(.06,-.24,.3),.085,both=True);crystal(m,'jaw','ice',H+(.13,-.3,.62),(.1,-.24,.04),.075,both=True)
    for at,to in((H+(.28,-.06,.02),(.3,.04,-.16)),(H+(.26,-.16,.08),(.28,-.14,-.14))):crystal(m,'head','ice',at,to,.08,both=True)
    m.sheet('head','ear',[[H+(.25,.16,-.05),H+(.29,.02,-.02),H+(.26,-.1,.02)],[H+(.44,.24,-.36),H+(.48,.05,-.36),H+(.42,-.12,-.26)],[H+(.58,.3,-.85),H+(.56,.08,-.7),H+(.48,-.1,-.5)]],both=True,thick=.03,step=(6,4),rim=lambda u:1-.18*abs(np.sin(u*2*PI)));beard(m,H,n=((0,.25),(.07,.2),(-.07,.22),(.12,.16),(-.12,.15)),z=.72)
    p=pleats('a88860','98907c','44382c')
    m.coat('azuregos',skin=hide('0e4a78','041a30','3a8088',.46),belly=p,arm=armskin('145080','946f40','061a34',7),foot=skinned('6a6250','2a2620',pores=30),plate=scales('866a40','382a1a',n=9,lit=.4),spine=ice('c090a0','f4e4e8'),ice=ice('b88c98','f4e8ea','5c4058'),horn=bone('807a68','34302a',rings=12),ear=membrane('243a90','101c4c',n=3,thin='4c50b0'),beard=fur('7c7868','3a382e',way=(0,1,0),k=.8),finger=tipped('165a88','14181c',.9),wing=wingskin('948a74','c0b8a0','24384c',.42),cone=ice('b88c98','f4e8ea'),eye=eye('9068d0','140820',size=.35,slit=.4,iris_at=.95,core='d0b8ff',rim='0c1428'),**misc(m,'azuregos',bone('26262a','08080a'),bone('9c8868','3a3020')))
    m.over(under(p));bumps(m,'c0a0ac');return done(m,H)
@boss('netherspight')
def netherspight():
    m=Wyrm('netherspight',like='netherdrake' if 0 else 'wyrm',tris=3800,res=150);m.strict=1;body(m);H=V(0,2.58,2.5);head(m,H)
    m.horn('head','horn',[H+(0,.08,.92),H+(0,.32,1.0),H+(0,.58,.98)],[.1,.07,.005]);m.horn('head','horn',[H+(.15,.18,.15),H+(.22,.36,-.2),H+(.3,.5,-.6),H+(.36,.56,-1.0)],[.12,.1,.07,.005],n=7,both=True)
    for y,z,h in((.24,.4,.24),(.28,.18,.34),(.26,-.04,.44),(.2,-.24,.5)):m.spike('head','spine',H+(0,y,z),(0,h,-h*.8),.06)
    for at,to in((H+(.13,.22,-.2),(.06,.26,-.5)),(H+(.24,.06,-.2),(.16,.06,-.5)),(H+(.24,-.1,-.05),(.16,-.06,-.42))):m.spike('head','spine',at,to,.06,both=True)
    beard(m,H,n=((0,.2),(.06,.16),(-.06,.18)))
    for z,h in((1.8,.5),(1.3,.6),(.8,.7),(.2,.7),(-.5,.65),(-1.2,.6),(-1.9,.5),(-2.6,.45),(-3.3,.4)):  # (violet fire off his back)
        y=m.onto((0,1.5,z),(0,1,0))[1]-.12;b='neck_1' if z>1.1 else 'neck_0' if z>.7 else 'chest' if z>-.6 else 'hips' if z>-1.3 else 'tail_1' if z>-2.2 else 'tail_2' if z>-3 else 'tail_3'
        for x in(-.16,.16):m.sheet(b,'flame',[[(x-.02,y,z+.3),(x+.02,y,z-.3)],[(x*1.3-.03,y+h*.55,z+.16),(x*1.3+.03,y+h*.5,z-.42)],[(x*1.6,y+h,z-.2),(x*1.6,y+h*.95,z-.5)]],thick=.001,step=(4,4))
    p=pleats('70783a','406a6a','143034')
    m.coat('netherspight',skin=hide('17504e','07201f','2c7a78',.5),belly=p,arm=armskin('1c6a60','2444a8','0a2a34',10),foot=skinned('1c5a40','0a241a',pores=30),plate=tipped('2a3cb0','6c7cf0',.4),spine=tipped('2c44a8','8c8cf4',.4),horn=bone('4c8478','123630',rings=8),beard=fur('5a7048','203420',way=(0,1,0),k=.8),finger=tipped('1a6c54','10302c',.9),wing=wingskin('24606a','4c8c98','0e3034',.6),cone=tipped('2a6470','88b0d8'),flame=fade(fire('3828c0','6880f0','200c70'),.5,.4),eye=eye('d0dce8','506878',size=.2,slit=.6,iris_at=1.1,core='ffffff',rim='1c5058'),**misc(m,'n',bone('5c7878','1c3030'),bone('70783a','1c3028')))
    m.kind(flame='light',wing='ghost');m.over(under(p));bumps(m,'648c90');return done(m,H)
