from mould import *
from boss_b0 import *
from boss_b0 import _ROCK
# The elementals: Ragnaros and Murmur (one shape: a lord to the waist in a mound), Garr, Baron Geddon, Hydross, Supremus
def lord(name,like,fire_):
    """a lord of fire or of sound: a mound in four tiers, a twist of flame, a wedge of a chest in bands of iron, small face, great forearms, what he holds in his right hand"""
    m=Mould(name,like=like,tris=2700,tex=1024,res=120);_ROCK[0]=40;s=m.skin;E=m.ell;U=m.at_('upperarm.l')-V(.62,1.85,0);m.hold('upperarm.*',(0,-14,-6));m.hold('lowerarm.*',(0,-22,10))
    m.lathe('root','mound',[(.9,-.01),(.87,.08),(.79,.28),(.64,.3),(.72,.36),(.65,.52),(.5,.54),(.58,.6),(.52,.73),(.38,.75),(.45,.8),(.38,.9),(.2,.95)],n=22)
    R=np.random.RandomState(2)   # the crust's lips, hanging ragged round each tier
    for y,r,n in((.27,.8,14),(.51,.66,12),(.72,.53,10),(.89,.4,8)):
        for i in range(n):a=i/n*2*PI+y*3;t=np.radians(np.array([-.62,0,.62])*360/n);q0=.05*np.sin(a*2+y*9);d=.03+.09*R.rand();e=.05*R.rand();m.sheet('root','lip',[[(np.sin(a+q)*(r-.16),y+.05+q0+e,np.cos(a+q)*(r-.16)) for q in t],[(np.sin(a+q)*(r+.03+e),y+.02+q0,np.cos(a+q)*(r+.03+e)) for q in t],[(np.sin(a+q)*(r+.03),y-(.02 if k_ else d)+q0,np.cos(a+q)*(r+.03)) for k_,q in((1,t[0]),(0,t[1]),(1,t[2]))]],thick=.03,step=(2,2))
    s(.03,1.7,'body')
    m.run('root','fire',[(0,.7,0),(0,.95,0)],[.36,.27]);m.run('hips','fire',[(0,.95,0),(.02,1.15,0),(0,1.35,0)],[.27,.25,.24]);E('spine','fire',(0,1.45,.0),(.29,.22,.23));E('chest','fire',(0,1.76,.02),(.5,.32,.3));E('chest','fire',(.25,1.86,.02),(.32,.22,.27),both=True);E('chest','fire',(0,1.98,-.06),(.24,.14,.18))
    E('upperarm.*','fire',(.7,1.9,.02),(.24,.21,.22));m.run('upperarm.*','fire',[(.7,1.88,.02),(1.05,1.86,.02)],[.2,.15]);m.run('lowerarm.*','fire',[(1.05,1.86,.02),(1.35,1.86,.02),(1.55,1.85,.02)],[.15,.2,.15]);E('hand.*','hand',(1.68,1.84,.03),(.14,.1,.15))
    for i in range(3):z=.03+(i-1)*.1;m.tube('handslot.*','hand',[(1.74,1.84,z),(1.86,1.78,z),(1.9,1.66,z+.01)] if i>-1 else 0,[.062,.055,.012],n=6,smooth=2)
    m.tube('hand.*','hand',[(1.62,1.8,.12),(1.74,1.72,.2),(1.8,1.63,.19)],[.065,.05,.01],n=6,smooth=2)
    H=m.at_('head')+V(0,-m.at_('head')[1]+2.13,.13);h=lambda x,y,z:tuple(H+V(x,y,z)*1.25);E0=E;E=lambda b,p,c,r,*a,**k:E0(b,p,c,tuple(x*1.25 for x in r),*a,**k);s(.01,.8,'head');m.cap('head','face',(0,1.95,.05),h(0,.0,0),.13,.12);E('head','face',h(0,.07,.03),(.125,.15,.125));E('head','face',h(0,-.05,.07),(.105,.08,.1));E('head','face',h(0,.075,.13),(.1,.022,.035));E('head','face',h(0,.02,.15),(.028,.04,.03));E('head','face',h(.075,.0,.1),(.035,.035,.035),both=True)
    E('head','maw',h(0,-.065,.15),(.075,.042,.07),cut=True);E('head','sock',h(.05,.045,.145),(.034,.018,.03),(0,0,14),both=True,cut=True);m.ball('head','eye',h(.05,.045,.122),(.036,.02,.02),look=(.1,0,1),both=True,n=6)
    for x in(-.05,-.017,.017,.05):spike(m,'head','tooth',h(x,-.03,.15),h(x,-.075,.155),.013,4,sm=1);spike(m,'head','tooth',h(x*.9,-.1,.145),h(x*.9,-.06,.15),.012,4,sm=1)
    return m,h
def irons(m):
    """the iron he's bound in: a collar, breast bands, hoops on arms and forearms"""
    sleeve(m,'chest','iron',(0,1.9,.03),(0,2.13,.03),[(0,.46),(.06,.56),(.2,.57),(.32,.5),(.5,.46),(.58,.47),(.75,.4),(.95,.33),(1,.24)],n=18,squash=(1,.74));P=lambda y,rx,rz,a0=-80,a1=80:[(np.sin(a)*rx,y-.05*np.cos(a),.02+np.cos(a)*rz) for a in np.radians(np.linspace(a0,a1,7))]
    for y,r,z in((1.8,.53,.37),(1.67,.46,.36)):m.tube('chest','iron',P(y,r,z),.045,n=5,flat=.6,up=(0,1,0),smooth=2)
    sleeve(m,'upperarm.*','iron',(.8,1.89,.02),(1.02,1.87,.02),[(0,.17),(.04,.225),(.28,.235),(.32,.205),(.68,.2),(.72,.225),(.96,.21),(1,.15)],n=11)
    sleeve(m,'lowerarm.*','iron',(1.18,1.86,.02),(1.52,1.85,.02),[(0,.16),(.03,.24),(.2,.255),(.24,.225),(.74,.225),(.78,.26),(.97,.245),(1,.15)],n=12)
def bandy(iron,dark,hot,k=1.):
    i,d,h=map(rgb,(iron,dark,hot))
    def f(c):v=c.uv[:,1];n=fbm(c.P/c.S*18,3);o=mix(i[None],d[None],sm(.4,.7,n)*.7);w=cells(c.P/c.S*13);x=sm(.36,.42,v)*sm(.7,.64,v);o=mix(o,mix(d[None]*.8,h[None],sm(.2,.02,w)*sm(.35,.6,n+.1)),x*k);return mix(o,clip(i*1.7,0,1)[None],sm(.03,.0,abs(v-.3))*.6+sm(.03,0,abs(v-.76))*.5)
    return f
@boss('ragnarros')
def ragnarros():
    m,h=lord('ragnarros','ragnarros',True);irons(m)
    # hands of lava stone on his shoulders: three claws of rock each
    for x,z,to in((.66,.15,(.6,2.4,.24)),(.84,.02,(.94,2.42,.04)),(.7,-.14,(.68,2.38,-.25))):m.tube('chest','rock',[(x,1.98,z),(x*1.03,2.14,z*1.1),to],[.13,.13,.01],n=5,smooth=1,both=True)
    # flames: a crown in two horns, a pair of great wings behind, ruffs at the waist and wrists
    licks(m,'head','lick',[(h(.07,.02,-.02),h(.24,.24,-.02),h(.24,.62,-.04),.15),(h(.02,.1,-.05),h(.08,.34,-.06),h(.05,.5,-.08),.1),(h(.1,.02,-.04),h(.23,.14,-.06),h(.31,.32,-.08),.07)],both=True)
    licks(m,'chest','lick',[((.18,1.9,-.2),(.62,2.3,-.36),(.74,3.02,-.4),.21),((.2,1.8,-.2),(.66,2.05,-.36),(.95,2.6,-.44),.17),((.12,1.92,-.2),(.36,2.35,-.4),(.42,2.85,-.46),.17),((.05,1.8,-.22),(.14,2.2,-.4),(.12,2.6,-.46),.13),((.24,1.7,-.18),(.55,1.78,-.34),(.8,2.05,-.42),.12)],both=True)
    for i in range(9):
        a=i*2*PI/9;d=V(np.sin(a),0,np.cos(a));licks(m,'root','lick',[(d*.27+V(0,.8,0),d*.4+V(np.cos(a)*.08,1.0,0),d*.4+V(np.cos(a)*.18,1.28,0),.1)],sm_=2);b=a+.35;d=V(np.sin(b),0,np.cos(b));licks(m,'hips','lick',[(d*.22+V(0,1.1,0),d*.31+V(.0,1.27,0),d*.29+V(np.cos(b)*.12,1.52,0),.075)],sm_=1)
    for a in range(0,360,72):a=np.radians(a);d=V(0,np.sin(a),np.cos(a));licks(m,'lowerarm.*','lick',[(V(1.2,1.86,.02)+d*.17,V(1.08,1.86,.02)+d*.27,V(.92,1.86,.02)+d*.31,.06)],sm_=1)
    m.ball('chest','haze',(0,2.3,-.45),(1.1,.85,.3),n=10)
    # Sulfuras
    x0,y0,z0=-1.84,1.72,.03;m.tube('handslot.r','haft',[(x0,y0,z0-.5),(x0,y0,z0+.75)],.045,n=7,smooth=2)
    for z,r in((-.5,.09),(-.3,.065),(.28,.07),(.62,.08)):m.lathe('handslot.r','gold',[(r*.7,-.05),(r,-.02),(r,.02),(r*.7,.05)],(x0,y0,z0+z),(90,0,0),n=7)
    for a in range(0,360,90):a=np.radians(a);spike(m,'handslot.r','gold',(x0+np.cos(a)*.06,y0+np.sin(a)*.06,z0-.48),(x0+np.cos(a)*.17,y0+np.sin(a)*.17,z0-.58),.035,4,sm=1)
    Z=z0+.86;m.box('handslot.r','sulf',(x0,y0,Z),(.15,.2,.15),bevel=.2)
    for q in(1,-1):
        m.box('handslot.r','gold',(x0,y0+q*.23,Z),(.2,.055,.2),bevel=.3);m.tube('handslot.r','gold',[(x0,y0+q*.27,Z),(x0,y0+q*.46,Z)],[.1,.004],n=4,smooth=1)
        for a in range(45,360,90):a=np.radians(a);d=V(np.cos(a),0,np.sin(a));spike(m,'handslot.r','gold',V(x0,y0+q*.24,Z)+d*.2,V(x0,y0+q*.36,Z)+d*.4,.065,4,sm=1)
    for d in(V(1,0,0),V(-1,0,0),V(0,0,1)):m.tube('handslot.r','gem',[V(x0,y0,Z)+d*.13,V(x0,y0,Z)+d*.2],[.09,.004],n=4,smooth=1)
    for d in(V(1,0,0),V(-1,0,0)):spike(m,'handslot.r','gold',V(x0,y0,Z)+d*.17,V(x0,y0,Z)+d*.38,.06,4,sm=1)
    spike(m,'handslot.r','gold',(x0,y0,Z+.12),(x0,y0,Z+.42),.07,4,sm=1)
    def lick(c):v=c.uv[:,1];n=fbm(c.P*V(9,4,9),2);return mix(mix(rgb('ffdc88')[None],rgb('ffac34')[None],sm(.05,.5,v+.6*(n-.5))),rgb('e85408')[None],sm(.5,1,v+.5*(n-.5)))
    m.coat('ragnarros',mound=lambda c:mix(blaze('ff9828','d84408','841804',n=5,way=(1,1.6,1))(c),rgb('1e0c0a')[None],sm(.5,.66,fbm(c.P*V(3,7,3)+4,3))*.75),lip=lambda c:mix(rgb('3a2a28')[None],rgb('140c0c')[None],sm(.4,.65,fbm(c.P*9,3)))*(1+.5*sm(.3,.9,c.N[:,1]))[:,None]+rgb('601400')[None]*sm(.3,-.6,c.N[:,1])[:,None]*.7,fire=blaze('ffd064','f07c10','cc3a04',n=8,hi=(1.35,2.5)),hand=blaze('ffe090','ffb038','f07010',n=7),lick=lick,face=cracked('5a2416','200a06',glow='ff8020',n=14,w=.06),maw=flat('ffc040','ff8010'),sock=flat('1c0804'),eye=flat('fff4c0'),tooth=flat('c08040'),iron=bandy('6c6460','241a1a','e04a08'),rock=lambda c:mix(rgb('4a2018')[None],rgb('1c0c0a')[None],sm(.6,.1,c.uv[:,1])*.8+.3*sm(.45,.6,fbm(c.P*8)))*(1+.5*sm(.7,1,c.uv[:,1]))[:,None],gold=metal('8a4a10','300e04',lit=1.25),haft=cracked('3a0c06','140402',glow='f06010',n=14,w=.09),sulf=cracked('8a3408','3a0c04',glow='ffa020',n=12,w=.09),gem=flat('ffd060','ff9c20'),haze=flat('541400'))
    m.kind(fire='glow',hand='glow',lick='glow',eye='glow',gem='glow',haze='halo')
    def over(c,col):
        P=c.P;k=c.m('fire');L=[[(.0,1.9,.3),(.0,1.4,.3)],[(.05,1.62,.35),(.2,1.58,.32),(.36,1.68,.25)],[(.04,1.5,.32),(.2,1.46,.28)],[(.03,1.8,.35),(.22,1.74,.35),(.44,1.8,.25)]]
        for p in L:col=mix(col,rgb('e05c08')[None],k*line(c,p,.02)*.8)
        return mix(col,rgb('200804')[None],c.m('face')*np.maximum(spot(c,h(.05,.045,.15),V(.05,.034,.04)),spot(c,h(0,-.06,.17),(.095,.06,.05),False))*.7)
    m.over(over);count(m);m.fine(head=1.7);return m
@boss('murmur')
def murmur():
    m,h=lord('murmur','murmur',False);irons(m)
    # shards of sound: a crown, a jagged ruff on his back with two great ones, tufts of them on the shoulders, one on each elbow
    for x,y,z,l,r in((0,.17,.06,.3,.07),(.09,.13,.05,.25,.055),(-.09,.13,.05,.25,.055),(.14,.03,.0,.2,.05),(-.14,.03,.0,.2,.05),(0,.16,-.06,.22,.06)):m.tube('head','shard',[h(x*.6,y-.06,z),h(x,y+l*.3,z+.02),h(x*1.9,y+l,z-.04)],[r*.8,r,.006],n=4,flat=.55,smooth=1)
    for x,y,z,to,r in((.22,2.0,-.2,(.52,2.55,-.8),.12),(.1,2.0,-.24,(.17,2.52,-.6),.12),(.3,1.85,-.24,(.62,2.2,-.62),.1),(.12,1.75,-.26,(.16,1.98,-.66),.1)):m.tube('chest','shard',[(x,y,z),V(x,y,z)*.55+V(*to)*.45+V(.04,.05,0),to],[r*.8,r,.006],n=4,flat=.5,up=(1,0,.3),smooth=1,both=True)
    m.tube('chest','shard',[(0,1.6,-.24),(0,1.7,-.4),(0,1.55,-.55)],[.1,.12,.006],n=4,flat=.5,smooth=1)
    for x,z,to,r in((.62,.12,(.58,2.36,.2),.08),(.76,.08,(.84,2.4,.14),.08),(.7,-.05,(.72,2.46,-.1),.09),(.84,-.08,(1.0,2.24,-.12),.07)):m.tube('chest','shard',[(x,1.98,z),(x*1.01,2.12,z*1.1),to],[r*.8,r,.006],n=4,flat=.6,smooth=1,both=True)
    m.tube('lowerarm.*','shard',[(1.1,1.95,-.08),(1.02,2.08,-.2),(.82,2.28,-.3)],[.07,.11,.006],n=4,flat=.4,smooth=1,both=True)
    for i in range(11):
        a=i*2*PI/11;d=V(np.sin(a),0,np.cos(a));licks(m,'root','wisp',[(d*.28+V(0,.8,0),d*.4+V(np.cos(a)*.08,1.0,0),d*.42+V(np.cos(a)*.16,1.3-.1*(i%2),0),.1)],sm_=1);licks(m,'hips','wire',[(d*.24+V(0,1.0,0),d*.3+V(np.cos(a)*.12,1.25,0),d*.24+V(np.cos(a)*.26,1.5,0),.022)],sm_=1)
    m.ball('root','haze',(0,.45,0),(.95,.7,.95),n=10)
    # his staff: black iron, thorned, a green light held in its claw
    x0,y0,z0=-1.84,1.72,.03;m.tube('handslot.r','haft',[(x0,y0,z0-.62),(x0,y0,z0+.72)],.04,n=6,smooth=2)
    for z,r in((-.6,.075),(-.4,.06),(.2,.062),(.42,.066),(.62,.075)):m.lathe('handslot.r','haft',[(r*.5,-.07),(r,-.02),(r,.02),(r*.5,.07)],(x0,y0,z0+z),(90,0,0),n=6)
    for z in(.42,.62):
        for a in range(0,360,120):a=np.radians(a+z*200);d=V(np.cos(a),np.sin(a),0);spike(m,'handslot.r','haft',V(x0,y0,z0+z)+d*.05,V(x0,y0,z0+z-.08)+d*.18,.028,4,sm=1)
    for a in range(0,360,120):a=np.radians(a+30);d=V(np.cos(a),np.sin(a),0);m.tube('handslot.r','claw',[V(x0,y0,z0+.68)+d*.03,V(x0,y0,z0+.82)+d*.17,V(x0,y0,z0+.98)+d*.17,V(x0,y0,z0+1.1)+d*.06],[.035,.045,.035,.006],n=5,smooth=2)
    spike(m,'handslot.r','claw',(x0,y0,z0-.6),(x0,y0,z0-.8),.05,4,sm=1);m.ball('handslot.r','orb',(x0,y0,z0+.93),.085,n=8);m.ball('handslot.r','haze',(x0,y0,z0+.93),.3,n=8)
    def shard(c):v=c.uv[:,1];n=fbm(c.P*V(7,12,7),3);return mix(mix(rgb('566c60')[None],rgb('a4bcae')[None],sm(.3,.7,n+.3*(v-.4))),rgb('dcecdc')[None],np.maximum(sm(.65,.8,n),sm(.75,1,v)*.7))
    def shardy(c):  # plates of pale glass, each lapped over the next, dark edges between
        P=c.P;v=(P[:,1]*8.5+.55*abs(((P[:,0]*4.4+99)%1)-.5)*2)%1;n=fbm(P*V(5,14,5),3);o=mix(rgb('5c7468')[None],rgb('c8dccc')[None],sm(.25,.85,v+.5*(n-.5)));return mix(mix(o,rgb('78d8b8')[None],sm(.55,.7,n)*.6),rgb('302c28')[None],sm(.12,.03,v))
    def cloud(c):n=fbm(c.P*V(4.5,7,4.5),4);y=c.P[:,1];return mix(mix(rgb('4e8c68')[None],rgb('98d4aa')[None],sm(.35,.62,n)),rgb('dcf4dc')[None],sm(.55,.72,n+.1*np.sin(y*24)))
    m.coat('murmur',mound=cloud,lip=lambda c:mix(rgb('7c8c78')[None],rgb('b8ccb4')[None],sm(.35,.7,fbm(c.P*8,3))),fire=lambda c:mix(shardy(c),mix(mix(rgb('16221e')[None],rgb('2c4a40')[None],sm(.4,.65,fbm(c.P*6,3))),rgb('6cd0b0')[None],sm(.045,.012,abs(fbm(c.P*V(5,3,5)+9,3)-.5))*.9),np.maximum(sm(1.52,1.42,c.P[:,1]+.06*np.sin(c.P[:,0]*30)),sm(.95,1.0,abs(c.P[:,0])))),hand=cracked('1c2420','080c0a',glow='40a070',n=12,w=.05),face=cracked('9cb0a0','34443c',n=14,w=.06),maw=flat('0c1410'),sock=flat('0c1410'),eye=flat('70ffb0'),tooth=flat('d0e0d0'),iron=bandy('9ab09e','3c3430','6cd0a8',.8),shard=shard,wisp=lambda c:mix(rgb('58987c')[None],rgb('1c5040')[None],sm(0,1,c.uv[:,1])),wire=flat('70c8ac'),haft=metal('38303c','0e0a10'),claw=metal('6c6a80','201c28'),orb=flat('a0ffb0','40e060'),haze=flat('0c3018'))
    m.kind(eye='glow',orb='glow',haze='halo',wisp='ghost',mound='glow');count(m);m.fine(head=1.7);return m
# ---- Garr: black stones that hang together, bracers of banished fire
@boss('gharr')
def gharr():
    m=Mould('gharr',like='slaglord',tris=3000,tex=1024,res=110);_ROCK[0]=80;x=lambda *a,**k:rock(m,*a,**k);s=m.skin;B=m.brick;m.shift({'upperarm.*':(.24,.12,0),'chest':(0,.12,0)})
    m.hold('upperarm.*',(0,-8,-10));m.hold('lowerarm.*',(0,-14,8));s(.02,1.4,'chest')
    B('chest','obs',(0,1.62,-.02),(.56,.22,.4),(0,0,0),.16);B('chest','obs',(0,1.78,-.04),(.42,.14,.34),(4,0,0),.12);B('chest','obs',(0,1.42,.02),(.38,.16,.3),(-4,0,0),.12)
    s(.015,1.8,'arm');u=m.at_('upperarm.l')
    B('upperarm.*','obs',u+(.22,.02,0),(.2,.21,.24),(0,0,-6),.1);B('upperarm.*','obs',u+(.12,.07,.02),(.12,.15,.19),(8,0,14),.08);B('lowerarm.*','obs',u+(.86,.0,.0),(.14,.15,.19),(0,0,0),.07)
    for i in range(3):z=(i-1)*.17;q=u+V(.95,0,z);m.run('hand.*','obs',[q,q+V(.22,.0,(i-1)*.02),q+V(.42,-.06,(i-1)*.03)],[.115,.1,.045])
    m.run('hand.*','obs',[u+V(.86,-.04,.2),u+V(1.0,-.16,.3),u+V(1.14,-.22,.3)],[.1,.08,.035])
    # stones over the shoulders, a string of little ones below the chest, three great embers for feet
    x('chest','obs',(.6,2.08,-.03),(.26,.15,.24),(0,12,8),(.7,.75),n=20,both=True);x('spine','obs',(0,1.1,.02),(.26,.09,.18),(0,10,0),(.75,.8));x('hips','obs',(.03,.94,.02),(.17,.055,.12),(0,-20,4),(.8,.8));x('hips','coal',(.04,.75,.02),(.14,.085,.12),(0,15,0),(.8,.8))
    x('foot.r','coal',(-.42,.17,.08),(.31,.17,.24),(0,10,0),(.65,.6),n=20);x('foot.l','coal',(.46,.24,.12),(.27,.25,.24),(0,-14,0),(.55,.6),lean=(-.05,0),n=20);x('root','coal',(.1,.17,-.32),(.22,.16,.2),(0,30,0),(.6,.6),n=18)
    # the bracers: two rims of studded iron, a band of burning signs
    sleeve(m,'lowerarm.*','sign',u+V(.42,0,0),u+V(.7,0,0),[(0,.265),(1,.265)],n=12)
    for a,b_ in((.36,.47),(.65,.76)):
        sleeve(m,'lowerarm.*','rim',u+V(a,0,0),u+V(b_,0,0),[(0,.22),(.02,.3),(.2,.325),(.8,.325),(.98,.3),(1,.22)],n=10)
        for t in np.radians(np.arange(18,360,36)):m.ball('lowerarm.*','rim',u+V((a+b_)/2,np.sin(t)*.315,np.cos(t)*.315),.04,n=5)
    # the head: a small black jaw, burning eyes, two horns of flame
    H=m.at_('head')*V(0,0,0)+V(0,2.09,.26);h=lambda a,b,c:tuple(H+V(a,b,c));s(.01,.7,'head');B('head','obs',h(0,0,0),(.105,.075,.1),(0,0,0),.04);B('head','obs',h(0,-.075,.03),(.075,.035,.07),(0,0,0),.02);m.ell('head','obs',h(.06,.055,.05),(.05,.03,.06),(0,0,-20),both=True)
    m.ball('head','eye',h(.045,.02,.1),(.032,.02,.02),look=(.15,0,1),both=True,n=6);[spike(m,'head','tooth',h(x_,-.05,.095),h(x_,-.09,.1),.012,4,sm=1) for x_ in(-.04,0,.04)]
    for q in(1,-1):
        for k_ in range(3):
            a=k_*PI/3;d=V(np.cos(a),0,np.sin(a))*.055;o=V(*h(q*.055,.04,.0));m.sheet('head','flame',[[o-d,o+d],[o-d*1.3+(q*.02,.13,0),o+d*1.3+(q*.02,.13,0)],[o-d*.6+(q*.01,.33,0),o+d*.6+(q*.01,.33,0)]],thick=.001,step=(2,4))
    m.ball('hips','haze',(0,.8,0),(.75,.6,.6),n=10);m.ball('head','haze',h(0,.12,0),.24,n=8)
    def coal(c):y=clip((c.P[:,1]-.05)/.42,0,1);n=fbm(c.P*7,3);return mix(mix(rgb('983010')[None],rgb('6c1808')[None],sm(.35,.7,n)),rgb('120c0e')[None],sm(.45,.85,y+.5*(n-.5))*(c.N[:,1]>-.2))
    m.coat('gharr',obs=obsidian('1c1c22','9090b0','9c2404',n=9,burn=.8),coal=coal,sign=glyphs(blaze('ffc040','f07808','d04004',n=9),flat('200800'),7),rim=metal('6c6a6c','26242a',lit=1.2),eye=flat('ffc040'),tooth=flat('b06018'),flame=fade(fire('f07010','ffd060','901800')),haze=flat('2c1206'))
    m.kind(sign='glow',eye='glow',flame='light',haze='halo');count(m);m.fine(head=1.5);return m
# ---- Baron Geddon: living flame, wrists bound in carved bark and amber
@boss('geddonn')
def geddonn():
    m=Mould('geddonn',like='golemling',tris=3600,tex=1024,res=120);s=m.skin;E=m.ell
    m.shift({'hips':(0,.42,0),'spine':(0,.1,0),'chest':(0,.05,0),'upperarm.*':(.2,.0,.0),'lowerarm.*':(.05,0,0)});m.hold('upperarm.*',(0,-12,-4));m.hold('lowerarm.*',(0,-30,0));u=m.at_('upperarm.l');Y=u[1]
    s(.05,2.2,'body')
    E('chest','fire',(0,Y-.05,-.08),(.5,.36,.34));E('chest','fire',(0,Y+.2,-.14),(.44,.23,.3));E('chest','fire',(.34,Y+.06,-.06),(.27,.28,.27),both=True);E('spine','fire',(0,Y-.36,-.02),(.35,.24,.24));m.run('hips','fire',[(0,Y-.45,0),(0,Y-.75,0),(0,.62,0)],[.25,.17,.13])
    m.chain('tail',[(0,.72,0),(0,.48,0),(0,.24,0),(0,.02,0)],'hips');m.run('tail+','fire',[(0,.7,0),(0,.42,0),(0,.2,0),(0,.02,0)],[.13,.09,.055,.012]);[m.sway(f'tail{i}',(4,0,7),1,i*.8) for i in range(3)]
    m.run('upperarm.*','fire',[u,u+V(.2,0,0),u+V(.42,-.0,0)],[.24,.19,.14]);m.run('lowerarm.*','fire',[u+V(.38,0,0),u+V(.78,0,0)],[.14,.12]);E('hand.*','fire',u+V(.92,-.01,.02),(.16,.09,.17))
    m.run('chest','fire',[(0,Y+.02,.12),(0,Y-.08,.42)],[.28,.17])
    # the face: thrust out low before the chest, a beak of a brow, a grin of fire
    H=V(0,Y-.1,.5);h=lambda a,b,c:tuple(H+V(a,b,c));s(.014,1.1,'head');E('head','face',h(0,.02,-.06),(.17,.15,.16));E('head','face',h(0,.075,.05),(.16,.035,.06),(16,0,0));E('head','face',h(0,.0,.09),(.045,.06,.05));E('head','face',h(0,-.12,.03),(.12,.045,.09));E('head','maw',h(0,-.065,.09),(.105,.035,.09),cut=True);E('head','maw',h(.075,.035,.1),(.045,.02,.05),(0,0,18),both=True,cut=True)
    m.ball('head','eye',h(.075,.032,.065),(.034,.016,.02),look=(.1,0,1),both=True,n=6)
    for x in(-.08,-.04,0,.04,.08):spike(m,'head','tooth',h(x,-.04,.11-abs(x)*.4),h(x,-.085,.12-abs(x)*.4),.014,4,sm=1);spike(m,'head','tooth',h(x*.9,-.1,.1-abs(x)*.4),h(x*.9,-.055,.11-abs(x)*.4),.013,4,sm=1)
    # claws of flame
    for i in range(4):z=.02+(i-1.5)*.115;q=u+V(1.0,0,z);m.tube('hand.*','claw',[q,q+V(.17,-.01,(i-1.5)*.03),q+V(.3,-.12,(i-1.5)*.05),q+V(.36,-.28,(i-1.5)*.06)],[.06,.055,.04,.005],n=5,smooth=2)
    m.tube('hand.*','claw',[u+V(.88,-.03,.13),u+V(1.0,-.1,.24),u+V(1.06,-.24,.28)],[.06,.045,.005],n=5,smooth=2)
    # bracers of carved bark: peaked rims, three ambers
    sleeve(m,'lowerarm.*','bark',u+V(.32,0,0),u+V(.8,0,0),[(0,.17),(.02,.25),(.5,.27),(.96,.2),(1,.12)],n=11);r0=[(u+V(.42-.18*abs(np.sin(a*1.5+.4))**2,np.cos(a)*.27,np.sin(a)*.27)) for a in np.linspace(0,2*PI,25)];m.tube('lowerarm.*','rim',r0,.026,n=4,smooth=1);m.tube('lowerarm.*','rim',[(u+V(.8+.04*np.sin(a*3),np.cos(a)*.21,np.sin(a)*.21)) for a in np.linspace(0,2*PI,13)],.026,n=4,smooth=1)
    for a in(0,120,240):t=np.radians(a);d=V(0,np.cos(t),np.sin(t));m.tube('lowerarm.*','bark',[u+V(.5,0,0)+d*.2,u+V(.34,0,0)+d*.29,u+V(.16,0,0)+d*.36],[.13,.1,.006],n=4,flat=.35,up=tuple(d),smooth=1)
    for a,x_,k_ in((0,.56,1.25),(62,.5,.9),(-62,.5,.9),(150,.56,.8),(210,.56,.8)):t=np.radians(a);d=V(0,np.cos(t),np.sin(t));m.tube('lowerarm.*','amber',[u+V(x_,0,0)+d*.24,u+V(x_,0,0)+d*(.24+.09*k_)],[.1*k_,.004],n=4,smooth=1);m.tube('lowerarm.*','rim',[u+V(x_,0,0)+d*.235,u+V(x_,0,0)+d*.262],[.125*k_,.105*k_],n=4,smooth=1)
    # tongues off his shoulders and all down the trail
    for i in range(6):a=i*PI/3;d=V(np.sin(a),0,np.cos(a));licks(m,'hips','lick',[(d*.13+V(0,.72,0),d*.23+V(np.cos(a)*.05,.86,0),d*.24+V(np.cos(a)*.1,1.08,0),.07)],sm_=1)
    m.ball('hips','haze',(0,.55,0),(.5,.5,.5),n=9);m.ball('chest','haze',(0,Y,-.05),(1.,.75,.6),n=10)
    def body(c):b=blaze('ffe050','ff9c10','ee5806',n=4.5,hi=(Y-.1,Y+.45))(c);return mix(b,rgb('701c04')[None],sm(.8,.15,c.P[:,1])*.92)
    m.coat('geddonn',fire=body,face=blaze('ffb428','f06808','b83406',n=9),maw=flat('5c1002','2c0600'),eye=flat('fff4b0'),tooth=flat('ffd860'),claw=lambda c:mix(rgb('f07010')[None],rgb('ffe050')[None],sm(.1,.9,c.uv[:,1])),bark=lambda c:mix(rgb('74502a')[None],rgb('2a1608')[None],sm(.12,.03,abs(fbm(c.P*V(6,4,6),3)-.5))*.9+.3*fbm(c.P*20)),rim=metal('b07c30','3c2208',lit=1.2),amber=lambda c:mix(rgb('d85014')[None],rgb('ffb060')[None],sm(.1,.95,c.uv[:,1]+.3*c.N[:,2])),lick=lambda c:mix(rgb('ffa020')[None],rgb('fff090')[None],sm(0,.9,c.uv[:,1])),haze=flat('3c1000'))
    m.kind(fire='glow',face='glow',claw='glow',lick='glow',eye='glow',tooth='glow',haze='halo');count(m);m.fine(head=1.6);return m
# ---- Hydross: a cresting wave with arms, cuffs of gold, foam where he meets the water
@boss('hydross')
def hydross():
    m=Mould('hydross',like='waterelemental',tris=3400,tex=1024,res=115);s=m.skin;E=m.ell
    m.shift({'hips':(0,.4,0),'chest':(0,.08,0),'upperarm.*':(.17,-.06,0),'lowerarm.*':(.02,0,0)});m.hold('upperarm.*',(0,-4,-12));u=m.at_('upperarm.l');Y=u[1]
    s(.03,1.8,'body')
    E('chest','water',(0,Y+.02,-.1),(.5,.27,.3));E('chest','water',(0,Y+.2,-.12),(.34,.22,.28));E('spine','water',(0,Y-.26,-.02),(.32,.27,.24));E('hips','water',(0,Y-.52,0),(.23,.14,.2))
    # the crest for a head: a wave drawn out to a point before him
    m.run('head','water',[(0,Y+.28,-.02),(0,Y+.2,.3),(0,Y+.04,.56)],[.23,.17,.03],flat=(0,.8,.5,.75));E('head','water',(.16,Y+.16,.12),(.2,.1,.24),(16,20,-18),both=True)
    m.run('upperarm.*','water',[u,u+V(.22,0,0),u+V(.44,0,0)],[.17,.14,.12]);m.run('lowerarm.*','water',[u+V(.5,0,0),u+V(.75,0,0),u+V(.95,-.01,0)],[.13,.2,.17]);E('hand.*','water',u+V(1.05,-.02,.01),(.2,.18,.2))
    def crest(b,rows,both=False,n=9,k=.62,seed=0):m.sheet(b,'crest',rows,rim=lambda t:k+(1-k)*abs(np.sin(t*n+seed))*(.7+.3*np.sin(t*n*2.7)),step=(14,4),thick=.02,both=both)
    crest('head',[[(x,Y+.36-abs(x)*.35,.02) for x in(-.42,-.2,0,.2,.42)],[(x*.95,Y+.52-abs(x)*.42,-.08) for x in(-.42,-.2,0,.2,.42)],[(x*.8,Y+.62-abs(x)*.5,-.22) for x in(-.42,-.2,0,.2,.42)]])
    crest('chest',[[(z*0,Y+.4-t*.75,-.38-.06*np.sin(t*3)) for t in(0,.33,.66,1)],[(z*0,Y+.44-t*.78,-.5-.1*np.sin(t*3)) for t in(0,.33,.66,1)],[(0,Y+.46-t*.8,-.6-.1*np.sin(t*3)) for t in(0,.33,.66,1)]] if (z:=1) else 0,seed=2)
    # shards of wave standing on the shoulders; ragged cuffs breaking up the forearms
    for z,hh in((-.05,.62),(.12,.4),(-.2,.42)):m.tube('chest','crest',[u+V(.04,-.02,z),u+V(.12,.22,z*1.2),u+V(.2,hh,z*1.6)],[.12,.15,.006],n=4,flat=.35,up=(1,0,0),smooth=2,both=True)
    for x_,r0,r1,l,q in((.76,.19,.34,.15,0),(.95,.19,.31,.13,2)):
        rows=[[tuple(u+V(x_,np.cos(a)*r0,np.sin(a)*r0)) for a in np.linspace(0,2*PI,9)],[tuple(u+V(x_-l*.5,np.cos(a)*(r0+r1)*.52,np.sin(a)*(r0+r1)*.52)) for a in np.linspace(0,2*PI,9)],[tuple(u+V(x_-l*1.35,np.cos(a)*r1,np.sin(a)*r1)) for a in np.linspace(0,2*PI,9)]];m.sheet('lowerarm.*','crest',rows,rim=lambda t,q=q:.6+.4*abs(np.sin(t*PI*4+q)),step=(20,3),thick=.02)
    # cuffs of gold, a long green stone on each side
    c0=.4;sleeve(m,'upperarm.*','gold',u+V(.26,0,0),u+V(.52,0,0),[(0,.13),(.03,.23),(.12,.24),(.16,.225),(.84,.225),(.88,.24),(.97,.23),(1,.13)],n=13)
    for a in(0,90,180,270):t=np.radians(a);d=V(0,np.cos(t),np.sin(t));m.ball('upperarm.*','gem',u+V(.39,0,0)+d*.225,(.055,.085,.035) if a%180 else (.085,.055,.035),look=tuple(d),n=8);
    # foam at the waist, a column of water beneath, rings where it falls
    R=np.random.RandomState(5)
    for i in range(16):a=i*2*PI/16;m.ball('hips','foam',(np.sin(a)*(.2+.05*R.rand()),Y-.62+.07*R.rand(),np.cos(a)*(.18+.05*R.rand())),(.085+.03*R.rand(),.07,.085),n=6)
    m.lathe('hips','fall',[(.21,Y-.6),(.16,Y-.85),(.17,.35),(.2,.16),(.24,.04)],n=14);m.lathe('root','fall',[(.62,.03),(.4,.07),(.27,.2),(.21,.36)],n=14)
    m.lathe('root','ring',[(1.02,.02),(.7,.03),(.35,.035),(0,.04)],n=24)
    m.ball('hips','haze',(0,.2,0),(.85,.3,.85),n=9)
    def water(c):
        q=c.P/c.S*V(7,9,7);q=q+.9*(np.stack([noise(q*.9),noise(q*.9+9),noise(q*.9+23)],-1)-.5);w=abs(fbm(q*.55,2)-.5);o=mix(rgb('0a5c5c')[None],rgb('0e7a58')[None],sm(.35,.65,noise(c.P*4+3)));o=mix(o,rgb('062c40')[None],sm(.5,.7,fbm(c.P*3.4+11,2))*.7);o=mix(o,rgb('30b488')[None],sm(.09,.03,w)*.6);return mix(o,rgb('b0f0dc')[None],sm(.022,.004,w)*sm(.35,.55,noise(c.P*5)))
    def water(c,w0=water):q=c.P/c.S*V(12,15,12);q=q+1.1*(np.stack([noise(q*.7+3),noise(q*.7+13),noise(q*.7+33)],-1)-.5);w=abs(noise(q*.8)-.5);return mix(mix(w0(c),rgb('40d8b0')[None],sm(.05,.015,w)*.6),rgb('d0fff0')[None],sm(.016,.003,w)*.75)
    m.coat('hydross',water=water,crest=lambda c:mix(water(c),rgb('9cc4b4')[None],sm(.15,.95,c.uv[:,1])*.85),gold=lambda c:mix(metal('b8842c','5a3410',lit=1.3)(c),rgb('3c2008')[None],sm(.05,.02,abs(abs(((c.uv[:,0]*12)%1)-.5)*.55-abs(c.uv[:,1]-.5)))*sm(.3,.27,abs(c.uv[:,1]-.5))*.9),gem=lambda c:mix(rgb('045048')[None],rgb('60f0d0')[None],sm(.2,.95,c.L[:,2])*.6+sm(.1,.0,np.hypot(c.L[:,0]-.3,c.L[:,1]-.4))),foam=lambda c:mix(rgb('7ea894')[None],rgb('d8ecdc')[None],sm(.3,.7,noise(c.P*40))),fall=lambda c:(mix(rgb('0a5048')[None],rgb('40c0a4')[None],sm(.4,.7,noise(c.P*V(22,3,22))))*.75)*sm(.02,.25,1.02-c.uv[:,1])[:,None],ring=ripple('1c8c70'),haze=flat('04302a'))
    m.kind(fall='ghost',ring='light',haze='halo',gem='glow')
    def over(c,col):
        P=c.P;k=c.m('water');n=noise(P*V(26,14,26));col=mix(col,rgb('b4d4c8')[None],k*sm(.06,.02,abs(P[:,0])+.03*(n-.5))*((P[:,1]>Y+.02)|(P[:,2]<-.2))*.8)  # white along his spine and the crest's ridge
        return mix(col,rgb('4cd080')[None],k*c.on('head')*.0 if hasattr(c,'on') else k*sm(.15,.5,P[:,2])*.35)
    m.over(over);count(m);return m
# ---- Supremus: boulders with blue-white fire between them
@boss('supremus')
def supremus():
    m=Mould('supremus',like='supremus',tris=4800,tex=1024,res=130);_ROCK[0]=120;s=m.skin;E=m.ell;B=m.brick;m.shift({'upperarm.*':(-.08,.1,0),'lowerarm.*':(-.02,0,0)});m.hold('upperarm.*',(0,-6,-8));m.hold('lowerarm.*',(0,-18,10));u=m.at_('upperarm.l');x=lambda *a,**k:rock(m,*a,**k)
    s(.025,2.,'chest');E('chest','rock',(0,1.72,-.05),(.44,.36,.36));E('chest','rock',(.24,1.8,.14),(.23,.24,.18),(0,0,-10),both=True);B('spine','rock',(0,1.4,-.0),(.28,.18,.24),(0,0,0),.1);E('chest','rock',(0,1.98,-.16),(.34,.17,.24))
    s(.025,2.,'arm');E('upperarm.*','rock',u+V(.03,.05,0),(.34,.36,.36));E('upperarm.*','core',u+V(.3,-.03,.0),(.13,.23,.24));B('lowerarm.*','rock',(1.5,1.71,.02),(.26,.25,.26),(0,0,4),.12);B('lowerarm.*','rock',(1.72,1.71,.03),(.18,.22,.25),(0,0,-4),.1);E('lowerarm.*','core',(1.24,1.72,.02),(.1,.19,.19))
    s(.025,1.8,'leg');B('upperleg.*','rock',(.4,.98,.03),(.24,.21,.25),(6,0,4),.11);E('upperleg.*','core',(.4,.78,.02),(.18,.09,.18));B('lowerleg.*','rock',(.42,.5,.03),(.28,.2,.27),(-4,0,-3),.11);E('lowerleg.*','core',(.42,.31,.0),(.2,.08,.2));B('foot.*','rock',(.42,.12,.08),(.21,.1,.27),(4,0,0),.06)
    # jagged crests: up off the shoulders, round the tops of forearms, thighs and shins, down the back
    for i,(a,r,l) in enumerate(((-150,.2,.34),(-90,.26,.3),(-30,.2,.42),(30,.24,.34),(90,.27,.28),(150,.2,.4),(0,.05,.5))):t=np.radians(a);q=V(np.cos(t)*r,.22,np.sin(t)*r);m.tube('upperarm.*' if 0 else 'chest','spike',[u+q*.8,u+q+V(q[0]*.25,l*.4,q[2]*.25),u+q+V(q[0]*.7-.02,l*.75,q[2]*.8)],[.13,.115,.006],n=4,flat=.6,up=(np.cos(t),0,np.sin(t)+.01),smooth=1,both=True)
    for a in range(0,360,60):t=np.radians(a);d=V(0,np.cos(t),np.sin(t));m.tube('lowerarm.*','spike',[V(1.45,1.71,.02)+d*.2,V(1.3,1.71,.02)+d*.29,V(1.12,1.71,.02)+d*(.36)],[.11,.09,.006],n=4,flat=.5,up=tuple(d),smooth=1)
    for a in range(0,360,60):
        t=np.radians(a+30);d=V(np.sin(t),0,np.cos(t));m.tube('upperleg.*','spike',[V(.4,.98,.03)+d*.2,V(.4,1.14,.03)+d*.27,V(.4,1.38,.03)+d*.28],[.12,.1,.006],n=4,flat=.5,up=tuple(d),smooth=1)
        if a%120==0:m.tube('lowerleg.*','spike',[V(.42,.56,.03)+d*.22,V(.42,.68,.03)+d*.29,V(.42,.84,.03)+d*.31],[.12,.1,.006],n=4,flat=.5,up=tuple(d),smooth=1)
    for x_,y,z,l in((-.2,2.08,-.24,.26),(.2,2.08,-.24,.26),(0,2.1,-.28,.34)):spike(m,'chest','spike',(x_,y-.05,z),(x_*1.3,y+l,z-.12),.12,4,sm=1)
    # the breastbone: a tree of blue light between black plates; a stone at the hip
    m.box('chest','core',(0,1.6,.34),(.045,.24,.03),(4,0,0),(1.3,1));
    for i,y in enumerate((1.78,1.66,1.54,1.42)):m.tube('chest','core',[(0,y,.37),(.1,y+.05,.36),(.2-.03*i,y+.14,.32)],[.035,.03,.004],n=4,smooth=1,both=True)
    for i,y in enumerate((1.84,1.71,1.59,1.47)):m.tube('chest','spike',[(.32-.03*i,y+.12,.26),(.2-.02*i,y+.05,.39),(.05,y-.03,.42)],[.08,.075,.006],n=4,flat=.5,smooth=1,both=True)
    m.tube('hips','core',[(0,1.12,.04),(0,1.02,.05),(0,.86,.05)],[.03,.11,.006],n=5,smooth=1);x('hips','rock',(0,1.16,.0),(.16,.08,.14),(0,0,0),(1.2,1.2))
    # claws, white hot
    for i in range(4):z=.03+(i-1.5)*.13;m.tube('hand.*','claw',[(1.82,1.72,z),(1.98,1.7,z*1.15),(2.1,1.6,z*1.25),(2.16,1.46,z*1.25)],[.085,.08,.055,.006],n=5,smooth=1)
    m.tube('hand.*','claw',[(1.74,1.62,.2),(1.9,1.52,.32),(1.98,1.38,.34)],[.08,.06,.006],n=5,smooth=1)
    for i in range(3):m.tube('toes.*','claw',[(.42+(i-1)*.14,.12,.26),(.42+(i-1)*.16,.11,.38),(.42+(i-1)*.17,.01,.48)],[.075,.065,.006],n=5,smooth=1)
    # the head: small and horned, sunk between the shoulders
    H=V(0,1.98,.22);h=lambda a,b,c:tuple(H+V(a,b,c));s(.01,.8,'head');E('head','face',h(0,.03,0),(.13,.13,.14));E('head','face',h(0,-.07,.06),(.1,.07,.11));E('head','face',h(0,.05,.11),(.12,.03,.05),(14,0,0));E('head','maw',h(.055,.02,.13),(.045,.018,.04),(0,0,16),both=True,cut=True);m.tube('head','spike',[h(.07,.08,.02),h(.2,.17,.04),h(.24,.32,.12)],[.055,.05,.005],n=5,smooth=2,both=True)
    m.ball('head','eye',h(.055,.02,.105),(.036,.016,.02),look=(.1,0,1),both=True,n=6);m.tube('head','spike',[h(0,-.1,.12),h(0,-.17,.15),h(0,-.27,.12)],[.05,.045,.005],n=4,smooth=1);m.tube('head','eye',[h(-.05,-.07,.155),h(0,-.055,.17),h(.05,-.07,.155)],.011,n=3,smooth=1)
    for b,p,r in(('chest',(0,2.3,0),(.45,.45,.4)),('upperarm.*',u+V(.3,0,0),(.32,.32,.36)),('lowerarm.*',(1.18,1.72,.02),(.3,.32,.32)),('lowerleg.*',(.42,.72,.02),(.36,.2,.36)),('lowerleg.*',(.42,.3,.0),(.34,.16,.34))):m.ball(b,'smoke' if r[1]==.45 else 'haze',tuple(p),r,n=8)
    st=cracked('30262e','0c080c',n=5,w=.05,edge=.5,k=.6,wander=.9)
    def heat(c):
        """how near a point is to where the light comes out"""
        P=c.P;X=abs(P[:,0]);n=.16*(fbm(P*6,3)-.5);arm=X>1.02
        return arm,np.where(arm,np.maximum(sm(1.45,1.22,X+n),0),np.maximum(sm(.98,.72,P[:,1]+n)*sm(.66,.74,P[:,1]),sm(.42,.28,P[:,1]+n)*sm(.2,.26,P[:,1]))*(X>.12)*(P[:,1]<1.2)),np.where(arm,sm(1.6,2.0,X+n),sm(.68,.3,P[:,1]+n)*(P[:,1]>.22)*(P[:,1]<.75)+sm(.12,.3,P[:,2]-0)*sm(.3,.1,P[:,1])*.7)
    def rocky_(c):
        o=st(c);arm,blue,white=heat(c);q=c.P/c.S*13;q=q+.6*(np.stack([noise(q),noise(q+9),noise(q+23)],-1)-.5);e=cells(q);o=mix(o,rgb('0a7c90')[None],blue*.8);o=mix(o,rgb('70f0ff')[None],sm(.7,1,blue)*.8);o=mix(o,rgb('4c5a2c')[None],sm(.2,.05,e)*sm(.05,.4,white)*.8);o=mix(o,rgb('f8e8a0')[None],sm(.1,.03,e)*sm(.05,.35,white));return mix(o,rgb('ffe8b0')[None],sm(.75,1.15,white)*.8)
    m.coat('supremus',rock=rocky_,face=st,maw=flat('04080c'),core=lambda c:mix(rgb('30c8e8')[None],rgb('c0ffff')[None],sm(.35,.7,noise(c.P*6))),spike=lambda c:mix(st(c),rgb('100c12')[None],sm(.2,1,c.uv[:,1])*.7),claw=lambda c:mix(mix(rgb('2c3020')[None],rgb('f0dc9c')[None],sm(.0,.3,c.uv[:,1]+.2*(noise(c.P*14)-.5))),rgb('fff8dc')[None],sm(.25,.7,c.uv[:,1])),eye=flat('80f4ff'),haze=flat('06343c'),smoke=flat('300616'))
    m.kind(core='glow',eye='glow',claw='glow',haze='halo',smoke='halo');count(m);m.fine(head=1.5);return m
