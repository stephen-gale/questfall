from mould import *
from boss_b0 import *
# The titans' watchers: Archavon (rock), Toravon (ice), Koralon and Ignis (furnace), Emalon and Steelbreaker (storm). One barrel of a body, a small old face before the shoulders, great forearms; each dressed in his own
def titan(name,like,skin,cloth_,boot,tris=3600,tex=1024,foot=(.2,.11,.33),head=None):
    m=Mould(name,like=like,tris=tris,tex=tex,res=120);m.strict=int(tris<2000);x=m.at_('upperarm.l')[0]
    m.shift({'head':(0,-.06,.34),'upperarm.*':(.58-x,0,-.03),'lowerarm.*':(.02,0,0)});m.hold('upperarm.*',(0,-10,-10));m.hold('lowerarm.*',(0,-26,14));m.hold('spine',(5,0,0));s=m.skin;E=m.ell
    s(.04,2.6,'body')
    E('chest',cloth_,(0,1.8,.02),(.6,.44,.45));E('chest',cloth_,(0,2.06,-.1),(.52,.27,.38));E('spine',cloth_,(0,1.42,.05),(.53,.42,.47));E('hips',cloth_,(0,1.1,0),(.46,.24,.38))
    E('upperarm.*',skin,(.7,1.88,.02),(.26,.27,.26));m.run('upperarm.*',skin,[(.7,1.86,.02),(.92,1.83,.02),(1.1,1.83,.02)],[.24,.22,.17]);m.run('lowerarm.*',skin,[(1.04,1.83,.02),(1.25,1.83,.03),(1.48,1.82,.03)],[.17,.2,.14]);E('hand.*',skin,(1.55,1.8,.03),(.13,.09,.17))
    m.run('upperleg.*',skin,[(.32,1.12,.02),(.35,.85,.05),(.35,.62,.03)],[.25,.235,.18]);m.run('lowerleg.*',boot,[(.35,.62,.03),(.35,.42,-.01),(.35,.15,-.02)],[.18,.215,.19]);E('foot.*',boot,(.36,.1,.12),foot)
    for i in range(4):  # the hands
        z=.03+(i-1.5)*.095;m.tube('hand.*',skin,[(1.56,1.81,.03+(i-1.5)*.075),(1.68,1.82,z),(1.78,1.79,z)],[.062,.06,.054],n=6,smooth=1);m.tube('handslot.*',skin,[(1.76,1.8,z),(1.87,1.74,z),(1.94,1.64,z+.01)],[.055,.048,.022],n=6,smooth=1)
    m.tube('hand.*',skin,[(1.46,1.77,.13),(1.58,1.7,.24),(1.72,1.64,.27)],[.07,.06,.03],n=6,smooth=1)
    return m
def oldface(m,skin,eye_='eye',K=1.,brow='beard'):
    """a small stern face before the shoulders; the beard goes over it"""
    H=m.at_('head');h=lambda x,y,z:tuple(H+V(x,y,z)*K);s=m.skin;s(.014,1.,'head');E=m.ell
    m.cap('head',skin,(0,1.9,.3),h(0,.06,.0),.24,.17*K);E('head',skin,h(0,.11,.05),(.165*K,.18*K,.17*K));E('head',skin,h(0,.0,.09),(.14*K,.13*K,.14*K));E('head',skin,h(.075,.045,.165),(.05*K,.045*K,.045*K),both=True);E('head',skin,h(0,.055,.215),(.032*K,.06*K,.045*K));E('head',skin,h(0,.025,.24),(.04*K,.03*K,.035*K));E('head',skin,h(.07,.13,.185),(.07*K,.025*K,.04*K),(0,10,14),both=True);E('head','pit',h(.066,.095,.215),(.042*K,.018*K,.03*K),(0,0,10),both=True,cut=True)
    m.ball('head',eye_,h(.066,.095,.183),(.034*K,.015*K,.018*K),look=(.12,0,1),both=True,n=6)
    if brow:m.tube('head',brow,[h(.012,.125,.225),h(.07,.145,.22),h(.15,.17,.15)],[.02*K,.026*K,.006],n=5,both=True,smooth=2)
    return h
def facelines(m,h,c,col,k):
    return creases(c,col,[[h(.0,.17,.2),h(.06,.185,.19),h(.13,.17,.14)],[h(0,.205,.18),h(.06,.22,.165),h(.12,.2,.12)],[h(.045,.05,.23),h(.085,.01,.21),h(.1,-.05,.18)]],.009,k)
def belly(c,k):return k
# ---- Archavon the Warder, and the stone watcher
@boss('stonewatcher','archavon')
def stonewatcher():
    m=titan('stonewatcher','stonewatcher','skin','dark','dark',3300,foot=(.23,.11,.36));h=oldface(m,'skin',brow='beard');R=lambda *a,**k:rock(m,*a,**k)
    # great slabs of dark rock for a coat: a collar behind the head, shoulders, a skirt
    for i,a in enumerate(np.radians(np.arange(-150,151,50))):
        if abs(a)>.7:R('chest','dark',(np.sin(a)*.5,2.1,np.cos(a)*.36-.06),(.2,.16,.13),(0,np.degrees(a),0),(.8,.8))
    R('chest','dark',(.4,1.98,.3),(.17,.17,.12),(0,30,12),(.8,.8),both=True)
    for i,a in enumerate(np.radians(np.arange(0,360,45))):R('hips','dark',(np.sin(a)*.44,1.08+.02*(i%2),np.cos(a)*.38),(.2,.18,.09),(12,np.degrees(a),0),(1,.8))
    R('upperarm.*','dark',(.72,2.08,.0),(.24,.11,.24),(0,0,-18),(.75,.75),both=False)
    # rock spikes: a ring of them behind his neck, the two biggest on his back, more on the shoulders
    for at,to,r in(((0,2.2,-.18),(0,.3,-.05),.11),((.24,2.2,-.2),(.09,.36,-.09),.13),((-.24,2.2,-.18),(-.08,.28,-.08),.12),((.42,2.14,-.02),(.14,.2,.0),.09),((-.42,2.14,-.02),(-.14,.2,.0),.09),((.0,2.0,-.42),(.04,.3,-.18),.12)):spike(m,'chest','spike',at,V(*at)+V(*to),r,5,sm=1)
    for at,to,r in(((.78,2.1,.1),(.05,.19,.1),.075),((.8,2.1,-.12),(.08,.2,-.1),.08),((.92,2.03,.0),(.16,.12,.0),.07)):spike(m,'upperarm.*','spike',at,V(*at)+V(*to),r,5,both=False)
    # his right forearm: a great sleeve of rock bound with red cords, all spikes; his left a gauntlet with a rune cut in its back
    sleeve(m,'lowerarm.r','dark',(-1.02,1.83,.02),(-1.5,1.82,.03),[(0,.2),(.03,.27),(.3,.3),(.65,.3),(.96,.26),(1,.16)],n=11);sleeve(m,'lowerarm.l','dark',(1.1,1.83,.02),(1.5,1.82,.03),[(0,.2),(.04,.27),(.5,.31),(.95,.27),(1,.16)],n=9)
    for i,(t,a) in enumerate([(t,a) for t in(1.12,1.3,1.46) for a in range(0,360,90)]):
        a=np.radians(a+i//4*45);d=V(0,np.sin(a),np.cos(a));spike(m,'lowerarm.r','spike',V(-t,1.83,.02)+d*.27,V(-t-.06,1.83,.02)+d*.45,.065,5,sm=1)
    for t,k in((1.08,.05),(1.22,-.07),(1.4,.06)):m.tube('lowerarm.r','cord',[(-t+k*np.sin(a),1.83+np.cos(a)*.305,.02+np.sin(a)*.305) for a in np.linspace(0,2*PI,11)],.026,n=4,smooth=1)
    disc(m,'lowerarm.l','rune',(1.33,2.1,.02),0,.17,.05,8,tilt=90)
    # cords and bronze discs at his belt, before and behind; pendants of stone
    for y,k in((1.3,.03),(1.52,-.05)):m.tube('spine','cord',[(np.sin(a)*.565,y+k*np.sin(a*2),.05+np.cos(a)*.51) for a in np.linspace(0,2*PI,17)],.024,n=4,smooth=1)
    m.tube('chest','cord',[(-.3,1.55,-.44),(-.33,1.85,-.44),(-.22,2.15,-.36)],.022,n=4,smooth=2)
    disc(m,'spine','disc',(0,1.3,.55),0,.21);disc(m,'spine','disc',(-.33,1.33,.44),-38,.13);disc(m,'spine','disc',(.35,1.3,.43),40,.12);disc(m,'spine','disc',(.27,1.52,.49),26,.09);disc(m,'spine','disc',(0,1.28,-.48),180,.21);disc(m,'spine','disc',(.33,1.33,-.38),143,.13);disc(m,'spine','disc',(-.36,1.3,-.36),-140,.12);disc(m,'chest','disc',(-.22,1.78,-.46),180,.15,tilt=8)
    for x,z,l in((-.36,.46,.2),(-.2,.52,.28),(.1,.54,.3),(.28,.48,.2),(-.42,-.36,.2),(-.28,-.42,.26)):m.tube('spine','cord',[(x,1.2,z),(x,1.2-l,z+.01*np.sign(z))],.01,n=3,smooth=1);R('spine','skin',(x,1.2-l-.05,z),(.035,.06,.035),(0,0,0),(.6,.6),n=9)
    # legs: slabs over the shins, a red cord, arrows; the soles thick with skulls
    for z,w in((.2,0),(-.2,180)):R('lowerleg.*','dark',(.36,.5,z*.85),(.2,.17,.1),(0,w,0),(1.1,1),both=False)
    R('lowerleg.*','dark',(.53,.45,.0),(.09,.18,.18),(0,0,-6),(1,1));m.tube('lowerleg.*','cord',[(.36+np.sin(a)*.255,.42+.05*np.sin(a*2),-.01+np.cos(a)*.27) for a in np.linspace(0,2*PI,11)],.026,n=4,smooth=1)
    for i,a in enumerate(np.radians(np.linspace(-125,125,8))):at=V(.36+np.sin(a)*.225,.055,.1+np.cos(a)*.34);skull(m,'foot.l',at,(np.sin(a),.1,np.cos(a)),.62,n=5);skull(m,'foot.r',at*V(-1,1,1),(-np.sin(a),.1,np.cos(a)),.62,n=5)
    for at,to in(((.36,.2,.36),(.02,.12,.1)),((.24,.18,.3),(-.05,.12,.1)),((.47,.18,.28),(.1,.12,.08))):spike(m,'foot.*','spike',at,V(*at)+V(*to),.06,5,sm=1)
    dagger(m,'lowerleg.l',(.5,.55,.1),(1,.25,.3),.3);dagger(m,'lowerleg.r',(-.5,.6,.1),(-1,.15,.2),.28);dagger(m,'foot.l',(.45,.18,.3),(.9,.15,.6),.3)
    # the beard: slate on slate, four rows, and a moustache
    for r,(y,z,w,l,n) in enumerate(((-.32,.2,.05,.2,3),(-.2,.215,.11,.24,4),(-.09,.21,.165,.24,5),(.0,.19,.19,.22,6))):
        for i in range(n):
            x=(i/(n-1)-.5)*2*w;m.tube('head','beard',[h(x*.8,y+.06,z-.35*abs(x)),h(x*1.08,y-l*.4,z+.045-.35*abs(x)),h(x*.95,y-l,z+.02-.3*abs(x))],[.045,.058,.006],n=4,flat=.45,up=(x*3,0,1),smooth=1)
    m.tube('head','beard',[h(.02,.0,.245),h(.1,-.04,.23),h(.17,-.14,.17)],[.03,.035,.006],n=5,both=True,smooth=2);m.tube('head','beard',[h(.17,.14,.02),h(.23,.02,.04),h(.2,-.14,.06)],[.05,.07,.008],n=4,flat=.5,up=(1,0,.3),both=True,smooth=1)
    ds=cracked('302c34','0e0c10',n=8,w=.05,edge=.7,k=.6,wander=.6);sk=cracked('6e7064','282a26',n=9,w=.045,edge=.45,k=.7,wander=.6)
    def runed(c):
        o=ds(c);u,v=c.uv.T;x,y=np.cos(u*2*PI)*(1-v),np.sin(u*2*PI)*(1-v);d=sm(.03,.015,abs(v-.42))
        for g in GLYPH['T']:
            for a,b in zip(g[:-1],g[1:]):a,b=V(*a)*.42,V(*b)*.42;w=b-a;q=np.stack([x,y],1)-a;t=clip(q@w/(w@w),0,1);d=np.maximum(d,sm(.07,.04,np.linalg.norm(q-t[:,None]*w,axis=1)))
        return mix(o,rgb('060508')[None],d*.95)
    m.coat('stonewatcher',skin=sk,dark=ds,spike=lambda c:mix(rgb('565a54')[None],rgb('24262a')[None],clip(sm(.75,.0,c.uv[:,1])*.8+.5*sm(.45,.65,fbm(c.P*V(9,3,9),2)),0,1)),disc=coin('66502a','281a0c','5a1c10'),cord=cloth('5c2416','240a06',fold=.5),rune=runed,bone=skullbone('8a7c50','3a2e18'),beard=lambda c:mix(rgb('857450')[None],rgb('342a20')[None],clip(sm(.5,0,c.uv[:,1])*.7+.6*sm(.45,.65,fbm(c.P*V(22,5,22),2)),0,1))*(.8+.45*sm(.5,1,c.uv[:,1]))[:,None],eye=flat('60b0ff'),pit=flat('101418'),shaft=wood('4a3018'),fletch=flat('6a5a48'))
    m.coat('archavon');m.kind(eye='glow')
    def over(c,col):
        k=c.m('skin');col=facelines(m,h,c,col,k);q=c.P*3.1;e=cells(q+4,'near');i=cells(q+4,'id');j=c.m('skin','dark')*(i>.72);col=mix(col,rgb('2a50c0')[None],j*sm(.17,.1,e*V(1)[0])*.8);return mix(col,rgb('a0d0ff')[None],j*sm(.09,.04,e))  # (blue lights in the cracks)
    m.over(over);count(m);m.fine(head=1.7);return m

def kite(r):return[(-.8*r,.75*r),(0,.95*r),(.8*r,.75*r),(.78*r,.1*r),(.45*r,-.6*r),(0,-1.05*r),(-.45*r,-.6*r),(-.78*r,.1*r)]
def kitey(face,rim):
    F,r=rgb(face),rgb(rim)
    def f(c):
        u,v=c.uv.T;n=fbm(c.P/c.S*V(20,8,20),2);x=abs(u*2-1);e=np.minimum((1-x)*.8+abs(np.minimum(v-.62,0))*0,np.minimum(1-v+.02,1.));e=np.minimum(e,(v*1.1-(x)*.55)+.12);o=mix(F[None]*.7,clip(F*1.5,0,1)[None],sm(.3,.9,1-x*.7+(v-.5)*.8)*(.5+.5*n));o=mix(o,F[None]*.3,sm(.03,.01,abs(x))*.7);o=mix(o,r[None]*(.6+.7*n)[:,None],sm(.2,.16,e));return mix(o,F[None]*.2,sm(.03,.01,abs(e-.21)))
    return f
def ring(b,p,m,y,rx,rz,r,z0=0,n=17,wob=.02,at=(0,0),flat=1.,k=4):m.tube(b,p,[(at[0]+np.sin(a)*rx,y+wob*np.sin(a*2+y*9),at[1]+np.cos(a)*rz) for a in np.linspace(0,2*PI,n)],r,n=k,flat=flat,up=(0,1,0) if flat==1 else (0,1,0),smooth=1)
# ---- Toravon the Ice Watcher
@boss('icewatcher')
def icewatcher():
    m=titan('icewatcher','icewatcher','skin','coat','boot',1500);E=m.ell
    E('chest','fur',(.47,1.99,.16),(.2,.17,.3),both=True);E('upperarm.*','fur',(.66,2.03,-.02),(.27,.2,.3));E('upperarm.*','bear',(.88,1.92,.02),(.2,.19,.28),(0,0,-10));E('lowerarm.*','fur',(1.08,1.83,.02),(.1,.27,.27));E('lowerarm.*','coat',(1.3,1.83,.02),(.22,.23,.23));E('lowerleg.*','fur',(.35,.66,.03),(.26,.1,.25));E('hips','coat',(0,1.05,.0),(.5,.24,.42))
    h=oldface(m,'skin',brow='ice');s=m
    m.sheet('head','coat',[[h(np.sin(a)*.18,-.12,.02+np.cos(a)*.17) for a in np.radians((70,110,150,180,210,250,290))],[h(np.sin(a)*.22,.12,.03+np.cos(a)*.2) for a in np.radians((60,105,150,180,210,255,300))],[h(np.sin(a)*.17,.29,.05+np.cos(a)*.17) for a in np.radians((40,100,150,180,210,260,320))],[h(0,.34,.05)]*7],thick=.04,step=(12,6))
    # the mammoth's horns, bound at the root, hung with ice
    m.tube('head','horn',[h(.12,.2,.03),h(.27,.38,.03),h(.42,.55,.18),h(.52,.55,.42),h(.6,.68,.62)],[.1,.105,.085,.055,.006],n=8,smooth=3,both=True)
    for t in(0,1,2):m.tube('head','strap',[h(.15+t*.045+.09*np.sin(a)*.7,.235+t*.055+.09*-np.sin(a)*.7,.03+.1*np.cos(a)*1.1) for a in np.linspace(0,2*PI,9)],.024,n=4,smooth=1,both=True)
    def ice(b,at,l,r=.035,both=False,way=(0,-1,0)):w=V(*way);m.tube(b,'ice',[V(*at)-w*.03,V(*at)+w*l*.35,V(*at)+w*l],[r,r*.8,.004],n=4,smooth=1,both=both)
    for x,y,z,l in((.36,.4,.1,.22),(.43,.45,.22,.3),(.5,.46,.34,.24),(.55,.5,.47,.16)):ice('head',h(x,y,z),l,.032,True)
    # a beard of ice: shard on shard to his belt
    for r,(y,z,w,l,n) in enumerate(((-.46,.17,.07,.26,2),(-.36,.2,.14,.28,3),(-.24,.22,.19,.3,4),(-.12,.22,.21,.3,5),(-.0,.2,.2,.26,6))):
        for i in range(n):x=(i/(n-1)-.5)*2*w+.02*(-1)**i;m.tube('head','ice',[h(x*.75,y+.09,z-.3*abs(x)),h(x*1.1,y-l*.35,z+.06-.3*abs(x)+.02*(i%2)),h(x*.95,y-l*(.85+.3*(i%2)),z+.02-.3*abs(x))],[.05,.085,.006],n=4,flat=.6,up=(x*3+.3*(-1)**i,.2,1),smooth=1)
    m.tube('head','ice',[h(.02,.0,.245),h(.1,-.03,.235),h(.2,-.17,.17)],[.03,.045,.006],n=4,both=True,smooth=1);m.tube('head','ice',[h(.16,.14,.05),h(.25,-.02,.05),h(.23,-.2,.08)],[.04,.075,.006],n=4,both=True,smooth=1)
    for x,z,y,l in((-.42,.36,1.78,.3),(.42,.36,1.78,.26),(-.3,.42,1.7,.22),(-.22,-.42,1.72,.34),(.24,-.42,1.72,.36),(.5,-.2,1.75,.2),(-.4,.38,1.12,.26),(.44,.3,1.15,.3)):ice('spine',(x,y,z),l,.045)
    shaggy(m,'chest','fur',(0,1.68,.02),(.575,.45),.17,15,w=.075,seed=3);shaggy(m,'lowerleg.*','fur',(.35,.62,.02),(.24,.24),.14,8,w=.07,seed=4)
    # straps over the bearskins, buckled chains on the forearms, a little shield on each hand
    for x,k in((.8,.03),(.94,-.03)):m.tube('upperarm.*','strap',[(x+k*np.sin(a),1.92+np.cos(a)*(.21 if x<.9 else .2),.02+np.sin(a)*.29) for a in np.linspace(0,2*PI,11)],.02,n=4,smooth=1)
    for x,r in((1.22,.245),(1.4,.235)):m.tube('lowerarm.*','chain',[(x,1.83+np.cos(a)*r,.02+np.sin(a)*r) for a in np.linspace(0,2*PI,10)],.06,n=4,flat=.4,up=(1,0,0),smooth=1)
    m.plate('hand.*','kite',kite(.15),(1.6,1.9,.03),(-90,0,90),.05)
    # the belt of plundered shields
    sleeve(m,'hips','strap',(0,1.08,.02),(0,1.42,.04),[(0,.5),(.06,.535),(.94,.57),(1,.53)],n=16,squash=(1,.88))
    for i,(a,y,k,r) in enumerate(((0,1.27,0,.2),(-36,1.3,0,.12),(38,1.3,0,.12),(-20,1.05,1,.13),(20,1.03,1,.14),(-62,1.12,1,.13),(66,1.14,0,.12),(95,1.27,2,.13),(-95,1.25,2,.13),(130,1.12,1,.14),(-130,1.12,2,.14),(178,1.15,1,.13),(155,1.1,2,.12))):
        t=np.radians(a);at=(np.sin(t)*.58,y,.02+np.cos(t)*.52)
        if k==0:disc(m,'hips','shield',at,a,r,.05,10)
        elif k==1:m.plate('hips','kite',kite(r),at,(-6,a,0),.05)
        else:m.box('hips','board',at,(r*.75,r*1.25,.025),(-4,a,3))
    # legs: a portcullis for a shin guard, a board and a shield on the other; arrows, ice about the soles
    m.sheet('lowerleg.l','grate',[[(.35+np.sin(a)*.25,.68,.0+np.cos(a)*.27) for a in(-.95,-.4,.4,.95)],[(.35+np.sin(a)*.28,.45,.0+np.cos(a)*.3) for a in(-.95,-.4,.4,.95)],[(.35+np.sin(a)*.25,.2,.0+np.cos(a)*.27) for a in(-.95,-.4,.4,.95)]],thick=.05,step=(5,3),along=None)
    m.plate('lowerleg.r','kite',kite(.15),(-.36,.36,.23),(-6,-6,0),.05);m.box('lowerleg.r','board',(-.4,.54,.23),(.13,.06,.025),(0,-8,6));disc(m,'lowerleg.l','shield',(.6,.42,-.1),110,.14,.05,10);m.box('lowerleg.r','board',(-.6,.42,.02),(.09,.17,.025),(0,-86,4));disc(m,'lowerleg.r','shield',(-.42,.42,-.24),194,.13,.05,10)
    for y in(.5,.3):ring('lowerleg.*','chain',m,y,.24,.24,.055,at=(.35,0),n=10,flat=.45)
    for a in np.radians(np.arange(-140,141,40)):ice('foot.*',(.36+np.sin(a)*.2,.09,.12+np.cos(a)*.31),.13,.03,way=(np.sin(a)*.6,-.65,np.cos(a)*.6))
    dagger(m,'lowerleg.l',(.55,.6,.05),(1,.25,.2),.3);dagger(m,'lowerleg.r',(-.55,.45,.1),(-1,.1,.2),.32);dagger(m,'lowerleg.l',(.5,.3,-.1),(1,.1,-.4),.25)
    lea=skinned('2c2c34','121218',pores=20,k=.6);fr=fur('3c2a1e','140c08',k=.9,way=(.25,1,.1),fine=64)
    def icy(c):v=c.uv[:,1];n=noise(c.P/c.S*34);return mix(mix(rgb('0a3c68')[None],rgb('2276a6')[None],sm(0,.55,v+.5*(n-.5))),rgb('8ed0e4')[None],np.maximum(sm(.7,1,v)*.6,sm(.72,.86,n)*.7))
    def grid(c):u,v=c.uv.T;a,b=abs((u*5)%1-.5)*2,abs((v*7)%1-.5)*2;o=metal('6c747c','20242a')(c);return mix(o,rgb('06080a')[None],sm(.62,.56,a)*sm(.6,.54,b))*(.8+.5*sm(.9,1,np.maximum(a,b)))[:,None]
    m.coat('icewatcher',skin=skinned('5c4c5c','2c2430',pores=20),coat=lea,boot=lea,fur=fr,bear=fur('857a52','4a4028',k=.5,way=(1,.2,.2),fine=30),strap=cloth('38241a','140a06'),chain=chainy('5a544a','0e0a08',12),kite=kitey('4c5654','4a3424'),shield=shieldy('4a565e','40261c','8a9290'),board=wood('4e3622',n=10,way=1),grate=grid,ice=icy,horn=bone('7c7256','241c14',rings=7),eye=flat('70c8ff'),pit=flat('0c0c14'),shaft=wood('4a3018'),fletch=flat('6a5a48'))
    m.kind(eye='glow')
    def over(c,col):
        P=c.P;X=abs(P[:,0]);n=fbm(P*7,3);k=c.m('coat','boot');z=P[:,2];col=facelines(m,h,c,col,c.m('skin'))
        for y0,w in((1.68,.1),(1.44,.05)):y=y0+.05*np.cos(X*4)-(.1*(z>0));a=k*sm(.55,.4,X);d=P[:,1]-y+.1*(n-.5);col=mix(col,rgb('3a2816')[None]*(.6+.8*noise(P*V(26,4,26)))[:,None],a*sm(-w*1.5,-w*1.1,d)*sm(w*.2,0,d));col=mix(col,rgb('6c8c9c')[None],a*sm(-w*.5,-w*.1,d)*sm(w*1.4,w*.6,d))  # frost along the hems
        for pts in([(0,2.35,-.1),(.04,2.15,-.45),(-.03,1.9,-.45)],[(.1,1.9,.45),(.3,1.75,.4)],[(1.2,2.0,-.15),(1.45,2.02,.1)],[(.2,.25,-.2),(.4,.35,-.22)]):  # stitches
            col=crease(c,col,pts,.012,k,soft=.2);d=far(c,pts);q=np.linalg.norm((P*14)%1-.5,axis=1);col=mix(col,rgb('6a4a28')[None],k*sm(.05,.035,d)*sm(.3,.2,abs((P@V(9,9,0))%1-.5)))
        col=mix(col,rgb('9cb4c0')[None],c.m('boot')*sm(.2,.08,P[:,1]+.16*(n-.5)))                                                       # snow on the feet
        return mix(col,rgb('8fa8b4')[None],c.m('fur')*sm(.55,.75,n)*sm(.1,.7,c.N[:,1])*.5)
    m.over(over);count(m);m.fine(head=1.5);return m
# ---- Koralon the Flame Watcher, and Ignis
@boss('flamewatcher','ignis')
def flamewatcher():
    m=titan('flamewatcher','flamewatcher','skin','skin','boot',1700);E=m.ell
    E('chest','drake',(0,2.12,-.1),(.62,.25,.43));E('chest','drake',(.45,2.0,.16),(.24,.22,.3),both=True);E('upperarm.*','drake',(.68,2.08,-.03),(.26,.17,.28));E('chest','drake',(0,1.93,-.3),(.5,.2,.23));m.run('chest','drake',[(.44,1.95,.33),(.44,1.68,.46),(.4,1.42,.52)],[.15,.13,.1],both=True);m.run('spine','drake',[(.4,1.46,.52),(.37,1.2,.55),(.35,1.0,.5)],[.1,.075,.06],both=True)
    E('hips','olive',(0,1.12,0),(.5,.2,.42));m.brick('lowerleg.*','fur_',(.35,.64,.02),(.22,.09,.22),(0,0,0),.08)
    h=oldface(m,'skin',brow='beard')
    # an iron hat with a chimney, a barred visor
    m.lathe('head','iron',[(.2,0),(.205,.05),(.17,.1),(.105,.15),(.09,.2),(.085,.32),(.125,.38),(.12,.41),(.08,.4),(.07,.3),(0,.3)],h(0,.17,.04),(4,0,0),n=11);sleeve(m,'head','iron',h(0,.13,.05),h(0,.19,.06),[(0,.215),(1,.22)],n=12)
    # his beard: two great horns of it into pipes, two plaits bound with iron
    m.tube('head','beard',[h(0,.02,.2),h(0,-.15,.25),h(0,-.34,.22),h(0,-.42,.18)],[.1,.15,.1,.03],n=8,flat=.55,smooth=2);m.tube('head','beard',[h(.03,-.0,.22),h(.2,-.12,.26),h(.36,-.14,.27),h(.46,-.02,.26)],[.05,.095,.075,.045],n=7,smooth=2,both=True)
    m.tube('head','pipe',[h(.44,-.05,.26),h(.5,.08,.26),h(.5,.2,.25),h(.54,.3,.25)],[.055,.05,.042,.05],n=7,smooth=2,both=True)
    m.tube('head','beard',[h(.08,-.2,.23),h(.13,-.38,.25),h(.13,-.6,.24)],[.07,.055,.025],n=6,smooth=2,both=True);sleeve(m,'head','iron',h(.125,-.36,.25),h(.13,-.42,.25),[(0,.068),(1,.066)],n=7);[sleeve(m,'head','iron',h(x*.125,-.36,.25),h(x*.13,-.42,.25),[(0,.068),(1,.066)],n=7) for x in(-1,)]
    # the drake's hide: its spines, its claws hanging before him, its tail down his back
    for i,(y,z,l) in enumerate(((2.34,.08,.12),(2.38,-.06,.16),(2.38,-.2,.17),(2.32,-.34,.15),(2.2,-.46,.12))):
        for x in(-.09,.07):spike(m,'chest','claw',(x,y-.06,z),(x*1.5,y+l,z-l*.7),.055,3,sm=1)
    m.chain('tail',[(0,2.05,-.42),(0,1.8,-.62),(0,1.4,-.66),(0,1.0,-.62),(0,.7,-.6)],'chest');m.tube('tail+','drake',[(0,2.12,-.38),(0,1.95,-.56),(0,1.7,-.64),(0,1.3,-.64),(0,.95,-.62),(0,.62,-.64)],[.13,.15,.12,.085,.055,.012],n=8,smooth=2);[m.sway(f'tail{i}',(0,0,4),1,i*.6) for i in range(1,4)]
    for i in(-1,0,1):spike(m,'tail3','claw',(i*.03,.78,-.62),(i*.1,.68,-.68),.025,4,sm=1)
    for i in(-1,0,1):m.tube('spine','claw',[(.35+i*.045,1.0,.52),(.35+i*.075,.88,.55),(.35+i*.07,.74,.5)],[.04,.032,.004],n=4,smooth=1,both=True)
    # the crucible at his belly, white hot in its chains
    p=(0,1.22,.74);m.lathe('spine','pot',[(0,-.36),(.09,-.31),(.17,-.12),(.215,.08),(.26,.2),(.215,.2),(.19,.12)],p,(4,0,0),n=11);m.lathe('spine','lava',[(.2,.13),(.1,.16),(0,.17)],p,(4,0,0),n=11)
    for y,r in((.1,.245),(-.13,.195)):ring('spine','chain',m,p[1]+y,r,r,.06,at=(0,p[2]),n=11,flat=.6)
    m.tube('spine','chain',[(.22,1.3,.72),(.38,1.27,.58),(.5,1.25,.3),(.53,1.24,0)],.045,n=4,flat=.6,smooth=2,both=True);m.tube('spine','chain',[(.18,1.08,.72),(.32,1.02,.62),(.44,1.06,.42)],.04,n=4,flat=.6,smooth=2,both=True)
    for i in range(5):a=i*1.257;m.sheet('spine','flame',[[(p[0]+np.sin(a)*.12-.09*np.cos(a),p[1]+.12,p[2]+np.cos(a)*.12+.09*np.sin(a)),(p[0]+np.sin(a)*.12+.09*np.cos(a),p[1]+.12,p[2]+np.cos(a)*.12-.09*np.sin(a))],[(p[0]+np.sin(a)*.13-.05*np.cos(a),p[1]+.36,p[2]+np.cos(a)*.13+.05*np.sin(a)),(p[0]+np.sin(a)*.13+.05*np.cos(a),p[1]+.36,p[2]+np.cos(a)*.13-.05*np.sin(a))]],thick=.001,step=(2,3))
    m.ball('spine','haze',(0,1.35,.74),.42,n=8)
    # belt, a kilt of rough hide, ring and hanging chain, plates at the hips
    sleeve(m,'spine','leather',(0,1.24,.02),(0,1.36,.03),[(0,.52),(.1,.55),(.9,.56),(1,.53)],n=16,squash=(1,.88))
    m.sheet('hips','olive',[[(np.sin(a)*.51,1.2,.02+np.cos(a)*.45) for a in np.linspace(0,2*PI,13)],[(np.sin(a)*.57,.95,.03+np.cos(a)*.5) for a in np.linspace(0,2*PI,13)],[(np.sin(a)*.6,.7,.04+np.cos(a)*.52) for a in np.linspace(0,2*PI,13)]],rim=lambda u:.62+.38*abs(np.sin(u*17))*(.6+.4*np.sin(u*2*PI*2+1.5)**2),step=(22,3),thick=.03)
    for a in(155,205):t=np.radians(a);m.tube('hips','iron',[(np.sin(t)*.5+.1*np.sin(b),1.13+.1*np.cos(b),np.cos(t)*.47-.02) for b in np.linspace(0,2*PI,9)],.026,n=4,smooth=1)
    m.tube('hips','chain',[(-.55,1.2,-.1),(-.6,.95,-.12),(-.6,.62,-.12)],.045,n=4,flat=.6,smooth=2);disc(m,'spine','stud',(.42,1.28,.44),44,.11,.05,8);disc(m,'spine','stud',(-.42,1.28,.44),-44,.11,.05,8);m.plate('hips','kite',kite(.12),(.5,1.1,.32),(-8,58,0),.04);m.plate('hips','kite',kite(.12),(-.5,1.1,.32),(-8,-58,0),.04)
    # bracers of hide and plundered plate, wound in chain; steel over the hands
    sleeve(m,'lowerarm.*','leather',(1.05,1.83,.02),(1.45,1.82,.03),[(0,.19),(.03,.255),(.5,.27),(.97,.235),(1,.15)],n=11)
    for x in(1.14,1.34):m.tube('lowerarm.*','chain',[(x+.03*np.sin(a*2),1.83+np.cos(a)*.27,.02+np.sin(a)*.27) for a in np.linspace(0,2*PI,10)],.05,n=4,flat=.5,up=(1,0,0),smooth=1)
    m.plate('lowerarm.*','kite',kite(.17),(1.24,2.1,.02),(-90,0,90),.05);disc(m,'lowerarm.*','stud',(1.26,1.86,.3),0,.12,.05,8);disc(m,'lowerarm.*','stud',(1.26,1.86,-.26),180,.12,.05,8);m.plate('hand.*','kite',kite(.15),(1.57,1.9,.03),(-90,0,90),.05)
    # tusks all round the shins; steel toes
    for i,a in enumerate(np.radians(np.arange(0,360,45))):
        d=V(np.sin(a),0,np.cos(a));o=V(.35,0,.0);m.tube('lowerleg.*','tusk',[o+d*.22+V(0,.66,0),o+d*.3+V(0,.52,0),o+d*.3+V(0,.4,0),o+d*.25+V(0,.24,0)],[.05,.085,.065,.006],n=5,flat=.7,up=tuple(d),smooth=1)
    ring('lowerleg.*','chain',m,.52,.33,.33,.03,at=(.35,0),n=11,flat=.6)
    for i in(-1,0,1):spike(m,'foot.*','steel',(.36+i*.1,.13,.34),(.36+i*.13,.11+.04*(i==0),.56),.075,5,sm=1)
    for i in(-1,1):spike(m,'foot.*','steel',(.36+i*.12,.16,.18),(.36+i*.27,.2,.3),.06,5,sm=1)
    sk=skinned('54362e','26140f',pores=30,k=.5);gr=fur('4c5058','16181c',k=.8,way=(0,1,.1),fine=26)
    def potty(c):v=c.uv[:,1];o=mix(rgb('4a403a')[None],rgb('1c1614')[None],sm(.4,.7,fbm(c.P*8,3)));o=mix(o,rgb('a04426')[None],sm(.5,.05,v)*.8);o=mix(o,rgb('d07a50')[None],sm(.25,.0,v)*.7);return mix(o,rgb('e07020')[None],sm(.78,.95,v)*.7)
    m.coat('flamewatcher',skin=sk,drake=scales('581a08','160403',n=24,lit=.5),boot=skinned('2c1e16','0e0806'),olive=cloth('4a3e1a','1c1608',fold=.5),fur_=skinned('4c3a28','1e140c'),beard=gr,iron=metal('34322e','0c0a0a',rust='3a2a1c'),pipe=bands(flat('241c1a'),flat('5a4638'),n=5,at=.6),claw=bone('3a1c14','160806'),pot=potty,lava=flat('ffc050','ff7818'),flame=fade(fire('e86008','ffc860','801000')),haze=flat('381000'),chain=chainy('3e3a36','0a0806',14),leather=skinned('5a4322','22160a',pores=18),kite=kitey('58605f','4a3820'),stud=shieldy('6a4e26','46423e','b8b4a8'),tusk=lambda c:mix(rgb('7c6440')[None],rgb('2c1810')[None],np.maximum(sm(.72,.95,c.uv[:,1]),sm(.5,.75,fbm(c.P*V(30,6,30),2))*.7)),steel=metal('6a7276','1c2024'),eye=flat('ffa030'),pit=flat('140804'))
    m.coat('ignis')
    m.kind(eye='glow',lava='glow',flame='light',haze='halo')
    def over(c,col):
        P=c.P;X=abs(P[:,0]);k=c.m('skin');col=facelines(m,h,c,col,k);dx=X-.82;dy=P[:,2]*1.0-.05;r=np.hypot(dx,P[:,1]-1.86);an=np.arctan2(P[:,1]-1.86,dx);w=abs(((r/.06-an/(2*PI))%1)-.5)*2;col=mix(col,rgb('1c0c0a')[None],k*sm(.4,.2,w)*sm(.19,.165,r)*(abs(c.N[:,2])>.3)*.8)   # spirals on his arms
        L=[[(0,1.7,.5),(0,1.4,.52)],[(.04,1.62,.5),(.2,1.55,.5),(.35,1.62,.42)],[(0,1.8,-.45),(0,1.4,-.4)],[(.08,1.62,-.45),(.25,1.55,-.4),(.42,1.65,-.28)],[(.12,1.42,-.42),(.3,1.4,-.36),(.45,1.48,-.2)]];return creases(c,col,L,.018,k)
    m.over(over);count(m);m.fine(head=1.5);return m
# ---- Emalon the Storm Watcher, and Steelbreaker
@boss('stormwatcher','steelbreaker')
def stormwatcher():
    m=titan('stormwatcher','stormwatcher','skin','plate','boot',3400);E=m.ell
    E('lowerleg.*','boot',(.35,.62,.02),(.25,.1,.25));E('lowerleg.*','boot',(.35,.24,-.0),(.25,.07,.25))
    h=oldface(m,'skin',brow='beard',K=.94)
    # his coat of plates: a collar, riveted bands, a flared belt of runes, a skirt of slabs, a long tongue before
    sleeve(m,'chest','plate',(0,2.02,-.08),(0,2.36,-.14),[(0,.56),(.12,.6),(.55,.52),(.6,.47),(1,.3),(1.02,.0)],n=14,squash=(1,.78));sleeve(m,'chest','band',(0,1.66,.02),(0,1.8,.02),[(0,.6),(.1,.63),(.9,.64),(1,.6)],n=16,squash=(1,.78))
    sleeve(m,'spine','belt',(0,1.17,.02),(0,1.52,.03),[(0,.52),(.05,.56),(.55,.56),(.8,.62),(.95,.66),(1,.6)],n=16,squash=(1,.86))
    m.sheet('hips','slab',[[(np.sin(a)*.53,1.22,.02+np.cos(a)*.47) for a in np.radians(np.linspace(35,325,11))],[(np.sin(a)*.6,.82,.0+np.cos(a)*.53) for a in np.radians(np.linspace(28,332,11))]],rim=lambda u:.82+.18*np.cos((u-.5)*2*PI)**2,step=(18,3),thick=.05)
    m.plate('hips','slab',[(-.4,.2),(.4,.2),(.42,.0),(.26,-.26),(0,-.36),(-.26,-.26),(-.42,0)],(0,1.05,.5),(-6,0,0),.06,bow=.1);m.plate('hips','slab',[(-.22,.2),(.22,.2),(.2,-.24),(.1,-.36),(-.1,-.36),(-.2,-.24)],(0,.72,.56),(-3,0,0),.05,bow=.03)
    disc(m,'lowerleg.*','boot',(.36,.43,.21),0,.15,.05,8,hole=.8)
    # runes: on the buckle, round the belt behind
    disc(m,'spine','boot',(0,1.36,.53),0,.17,.04,8,hole=.7);rune(m,'spine','light_',(0,1.36,.6),(0,0,1),.1,'A');rune(m,'spine','light_',(0,1.36,.58),(0,0,1),.16,'O',w=.09)
    for x in(-1,1):rune(m,'spine','light_',(x*.3,1.4,.51),(x*.5,0,1),.06,'O',w=.2)
    for a,g in((-142,'V'),(-164,'T'),(172,'P'),(150,'V')):t=np.radians(a);rune(m,'spine','light_',(np.sin(t)*.585,1.33,.02+np.cos(t)*.505),(np.sin(t),0,np.cos(t)),.075,g)
    # pauldrons, five iron spikes on each
    sleeve(m,'chest','pad',(.74,1.86,.0),(.7,2.24,-.02),[(0,.36),(.12,.385),(.5,.33),(.55,.29),(.85,.2),(1,.0)],n=11,squash=(1,1.05));sleeve(m,'chest','pad',(-.74,1.86,.0),(-.7,2.24,-.02),[(0,.36),(.12,.385),(.5,.33),(.55,.29),(.85,.2),(1,.0)],n=11,squash=(1,1.05))
    for i,z in enumerate((-.28,-.14,0,.14,.28)):spike(m,'chest','spike',(.74,2.15-abs(z)*.35,z),(.8+.03*(i%2),2.5-abs(z)*.55,z*1.5),.06,5,sm=1,both=True)
    spike(m,'chest','spike',(.95,2.02,.0),(1.16,2.2,.0),.055,5,sm=1,both=True)
    # the great bracers, a rune in a ring on the back of each; runes on arm and shin
    sleeve(m,'lowerarm.*','bracer',(1.03,1.83,.02),(1.5,1.82,.03),[(0,.18),(.03,.24),(.2,.28),(.25,.31),(.8,.33),(.85,.29),(.97,.27),(1,.15)],n=11)
    m.lathe('lowerarm.*','boot',[(.21,-.03),(.21,.02),(.18,.03),(0,.03)],(1.29,2.15,.02),(0,0,0),n=9);rune(m,'lowerarm.*','light_',(1.29,2.195,.02),(0,1,0),.13,'T',up=(-1,0,0));rune(m,'lowerarm.*','light_',(1.29,2.185,.02),(0,1,0),.19,'O',up=(-1,0,0),w=.09)
    rune(m,'upperarm.*','light_',(.97,2.05,.02),(.1,1,0),.09,'Z',up=(-1,0,0),w=.16);rune(m,'lowerleg.*','light_',(.36,.43,.275),(0,.1,1),.065,'Z');rune(m,'lowerleg.*','light_',(.36,.43,.265),(0,.1,1),.115,'O',w=.11)
    # the beard: whiskers, a moustache, five plaits, the middle one to the belt with a stone at its end
    for x,l,r in((0,.78,.07),(.13,.6,.052),(.22,.42,.045)):
        for q in((1,) if x==0 else(1,-1)):m.tube('head','braid',[h(q*x*.6,-.06,.2-x*.3),h(q*x,-.24,.27-x*.5),h(q*x*1.05,-.06-l,.27-x*.4)],[r*1.1,r,r*.6],n=6,smooth=2);R0=h(q*x*1.05,-.06-l,.27-x*.4);m.lathe('head','weight',[(0,-.18*r/.07),(r*.95,-.09*r/.07),(r*1.1,-.02),(r*.6,.02),(0,.03)],R0,n=6)
    m.tube('head','beard',[h(0,.0,.2),h(0,-.14,.24),h(0,-.32,.2)],[.12,.17,.02],n=8,flat=.5,smooth=2);m.tube('head','beard',[h(.015,.0,.245),h(.1,-.03,.24),h(.19,-.17,.2)],[.035,.045,.006],n=5,both=True,smooth=2)
    for y,l in((.12,.2),(.03,.2),(-.06,.18)):m.tube('head','beard',[h(.14,y,.05),h(.21,y+.03,.02),h(.17+l*.7,y+.02+l*.2,-.02)],[.04,.045,.005],n=4,flat=.5,both=True,smooth=1)
    st=cracked('3c3a30','141410',n=8,w=.045,edge=.6,k=.6,wander=.5);nv=cracked('24263a','0a0a14',n=7,w=.045,edge=.6,k=.6,wander=.5)
    def studded(b,n):
        def f(c):o=b(c);u,v=c.uv.T;q=np.hypot(((u*n)%1-.5)/n*4,(v-.55)*.6);return mix(mix(o,rgb('0a0a0a')[None],sm(.05,.04,q)),rgb('8a7a50')[None],sm(.036,.02,q))
        return f
    m.coat('stormwatcher',skin=cracked('4e3e32','2a1a12',n=8,w=.035,edge=.35,k=.8,wander=.8),plate=st,band=studded(st,18),belt=nv,slab=cracked('34362f','121214',n=6,w=.05,edge=.7,k=.6,wander=.5),boot=cracked('1e1f30','08080e',n=7,w=.045,edge=.6,k=.6,wander=.6),bracer=cracked('26283c','0a0a14',n=6,w=.05,edge=.7,k=.6,wander=.5),pad=studded(cracked('3a3026','12100e',n=6,w=.045,edge=.6),7),spike=metal('3c464e','0c1014'),beard=fur('5c6062','22262a',k=.8,way=(0,1,.1),fine=26),braid=braid('585c5e','1c2022'),weight=stone('6a7070','2c3030'),light_=flat('0c98f4'),eye=flat('50c0ff'),pit=flat('0a0c14'))
    m.coat('steelbreaker');m.kind(light_='glow',eye='glow')
    def over(c,col):
        k=c.m('skin');P=c.P.copy();P[:,0]=abs(P[:,0]);col=facelines(m,h,c,col,k);b=c.m('boot','bracer','belt')
        for at,r in(((1.29,2.18,.02),.3),((.36,.42,.24),.19),((0,1.36,.55),.26),((.97,2.05,.02),.16)):d=np.linalg.norm(P-V(*at),axis=1);col=mix(col,rgb('0c4a90')[None],sm(r,r*.45,d)*.6*np.maximum(b,k*.5))  # (the runes' light round them)
        return mix(col,rgb('0c4a90')[None],c.m('belt')*(c.P[:,2]<-.2)*sm(.14,.05,abs(c.P[:,1]-1.33))*.6)
    m.over(over);count(m);m.fine(head=1.5);return m
