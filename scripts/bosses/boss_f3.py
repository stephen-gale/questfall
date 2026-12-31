from boss_f0 import *
from boss_f2 import spineway,nagaskin,hands,feeler,PAL
# The flamewakers: Lucifron and Sulfuron and their kind: a serpent in ringed spikes, two horns as tall as himself, a man's scowl and long feelers
TF=[(0,1.76,.06),(0,1.46,-.07),(0,1.16,-.03),(0,.88,.08),(0,.6,.24),(0,.36,.28),(0,.2,.1),(-.03,.17,-.25),(-.05,.16,-.6),(.03,.13,-1.0),(.22,.1,-1.45),(.45,.05,-2.05)]
@boss('sulfuronn','gehennash','lucifronn','executis','shazrah')
def flamewaker():
    m=Mould('sulfuronn',like='flamewaker',tris=2500,tex=1024,res=120);m.strict=1;s=m.skin;H=m.at_('head')
    m.hold('spine',(5,0,0));m.hold('upperarm.*',(0,0,-26))
    s(.034,2.4,'body');m.run('tail_+','skin',TF[2:],[.2,.225,.245,.245,.235,.215,.18,.14,.085,.012])
    m.ell('chest','skin',(0,1.55,-.05),(.36,.24,.22));m.ell('chest','skin',(.15,1.58,.08),(.17,.14,.11),(0,0,8),both=True);m.ell('chest','skin',(0,1.68,-.12),(.32,.13,.17));m.cap('spine','skin',(0,1.42,-.04),(0,1.14,-.03),.235,.2,flat=(0,0,1,.9))
    m.ell('upperarm.*','skin',(.46,1.61,-.01),(.16,.16,.16));m.run('upperarm.*','skin',[(.45,1.61,-.01),(.64,1.61,-.01),(.84,1.61,-.02)],[.13,.125,.085]);m.run('lowerarm.*','skin',[(.84,1.61,-.02),(1.0,1.61,-.01),(1.26,1.61,-.01)],[.09,.12,.062])
    hand(m,'hand.*',(1.27,1.61,-.01),(1,-.03,0),(0,-.25,1),1.3,fingers=3,long=.8,fat=1.5,curl=.55)
    # his face
    h=H+V(0,.13,.2);m.cap('head','skin',(0,1.66,.0),h+(0,-.03,-.05),.17,.13);s(.011,1.3,'head')
    m.ell('head','skin',h+(0,.06,-.02),(.125,.14,.14));m.ell('head','skin',h+(0,-.06,.05),(.1,.1,.09));m.ell('head','skin',h+(0,-.14,.09),(.06,.05,.05));m.ell('head','skin',h+(.07,-.01,.08),(.04,.035,.035),both=True);m.cap('head','skin',h+(.022,.075,.13),h+(.105,.105,.07),.022,.026,both=True)
    m.cap('head','skin',h+(0,.07,.125),h+(0,-.025,.185),.02,.034);m.ell('head','skin',h+(.026,-.03,.16),(.02,.016,.02),both=True);m.cap('head','skin',h+(.02,-.065,.135),h+(.08,-.1,.09),.022,.02,both=True);m.ell('head','maw',h+(0,-.09,.15),(.055,.013,.04),cut=True)
    m.ell('head','skin',h+(0,.14,.08),(.035,.08,.05),(-20,0,0))
    for q in(1,-1):
        m.ball('head','eye',h+(q*.052,.042,.108),(.021,.013,.016),look=(q*.3,0,1),n=7);m.tube('head','tooth',[h+(q*.05,-.1,.135),h+(q*.06,-.07,.165),h+(q*.055,-.03,.17)],[.014,.011,.001],n=4,smooth=1,cap=False)
        m.tube('head','bighorn',[h+(q*.06,.12,.02),h+(q*.115,.3,.06),h+(q*.2,.5,.12),h+(q*.2,.74,.12),h+(q*.12,1.02,.02)],[.062,.062,.062,.052,.003],n=7,smooth=2,cap=False)
    m.sheet('head','ear',[[h+(.11,.08,.02),h+(.13,.0,-.02)],[h+(.17,.13,-.1),h+(.19,.03,-.12)],[h+(.25,.22,-.24),h+(.252,.215,-.242)]],both=True,thick=.02,step=(3,4),bulge=-.012)
    for i,(p,l,r,k) in enumerate((((.105,-.03,.06),.85,.034,.3),((.085,-.09,.09),.62,.028,0))):
        a=h+V(*p);m.bone(f'fl{i}*',a,'head');sway(m,f'fl{i}*',(5,0,4),1,i*.9);m.tube(f'fl{i}*','feeler',[a+(-.02,.03,-.02),a+(.025,-l*.22,.02),a+(.02,-l*.6,.04),a+(-.01,-l,.03)],[r,r*1.0,r*.7,.003],n=6,smooth=2,cap=False)
    # spikes: behind the head, on the shoulders, elbows, back and tail, every one ringed
    for p,t,r in(((.1,.06,-.12),(.42,.5,-.3),.045),((.12,-.0,-.12),(.42,.2,-.3),.038),((.12,-.06,-.1),(.3,-.0,-.26),.028)):wavy(m,'head',h+p,h+t,r,'spike',.1,(0,1,0),both=True)
    wavy(m,'chest',(.46,1.7,.02),(.62,2.56,-.05),.062,'spike',.13,(1,0,0),both=True);wavy(m,'chest',(.54,1.66,-.05),(.9,2.05,-.12),.044,'spike',.1,(0,-1,0),both=True)
    for x,z,t,r in((.92,-.03,(.02,.42,-.16),.055),(1.02,-.03,(.1,.32,-.14),.045),(1.1,-.02,(.16,.22,-.1),.036)):wavy(m,'lowerarm.*',(x,1.69,z),V(x,1.69,z)+V(*t),r,'spike',.1,(1,0,0),both=True)
    for (y,z),t,r in(((1.8,-.12),(0,.55,-.12),.07),((1.76,-.2),(0,.46,-.36),.075),((1.66,-.25),(0,.26,-.5),.07),((1.53,-.26),(0,.06,-.46),.06),((1.4,-.25),(0,-.1,-.34),.05)):wavy(m,'chest',(0,y,z),V(0,y,z)+V(*t),r,'spike',.1,(0,1,.5))
    for x,z,t,r in((-.03,-.22,(0,.5,-.1),.09),(-.05,-.52,(0,.44,-.18),.08),(-.0,-.84,(0,.34,-.2),.065)):y=.3-(-z-.2)*.08;wavy(m,'tail_3' if z>-.7 else 'tail_4',(x,y,z),V(x,y,z)+V(*t),r,'spike',.1,(0,0,1))
    C_=lambda **k:k
    tone={
     'red':(PAL(h,dark='84200a',mid='c24a12',edge='4a0c04',belly='3e4654',bellyd='141624',armd='9a2c0a',arm='c8701a',mark='4a4a5c',glow='6a5a80'),dict(skin=flat('a0300c'),spike=banded('434a58','20222f','16161f',7),bighorn=banded('8a2410','5a2a2a','201418',5,.5),ear=skinned('a83c10','5a1808'),feeler=feeler('8a200a','5a1206','a02408','5a3020'),eye=flat('ffd040'),tooth=bone('c8a060','6a4020'),claw=horn('2a1410','0c0604'),face=('a0560f','6a1406'))),
     'black':(PAL(h,dark='15181a',mid='33383a',edge='060808',belly='a08458',bellyd='4a2614',armd='1c2224',arm='5a6260',mark='5a4a9a',glow='b06a18'),dict(skin=flat('22282a'),spike=banded('8a5426','3e2214','2a1a14',7),bighorn=banded('6e5a30','3c2a22','1c1412',6,.7),ear=skinned('b06a34','5a2c18'),feeler=feeler('1c2224','0c1012','3a2620','8ab0a8'),eye=flat('d8e8e0'),tooth=bone('b8b0a0','4a4640'),claw=horn('1c2022','08090a'),face=('6e7272','0a0c0e'))),
     'blue':(PAL(h,dark='0c2a5c',mid='1c5296',edge='051028',belly='7c9a9e',bellyd='2a3260',armd='123468',arm='3a7ab0',mark='3aa084',glow='a01c9a'),dict(skin=flat('163e7a'),spike=banded('55868e','2a3860','1c2440',7),bighorn=banded('2c7a7c','1c3a5c','101c30',6,.6),ear=skinned('7a88c0','3a4480'),feeler=feeler('123468','081a3c','1c5a92','a8c8d0'),eye=flat('b0f0ff'),tooth=bone('b0bcc8','4a5a70'),claw=horn('141c3a','060a18'),face=('4a86c8','081a40')))}
    who=dict(sulfuronn='red',gehennash='red',lucifronn='black',executis='black',shazrah='blue')
    def T_(P0,face):
        a=rgb(face[0]);d=rgb(face[1]);n0=nagaskin(m,P0,T=TF)
        def f(c,col):
            o=n0(c,col);P=c.P;k=c.m('skin')*(np.linalg.norm((P-h-V(0,-.0,.05))/V(.17,.25,.2),axis=1)<1);b=skinned(P0['arm'],P0['armd'],pores=70)(c);b=mix(b,a[None]*(.8+.4*fbm(P*30))[:,None],np.maximum.reduce([spot(c,h+V(0,.15,.1),(.05,.1,.09))*.9,line(c,[h+(0,.1,.14),h+(0,-.03,.2)],.02)*.8,line(c,[h+(.03,.095,.14),h+(.11,.125,.07)],.013)*.7,line(c,[h+(.02,-.06,.16),h+(.09,-.1,.11)],.012)*.6]))
            b=mix(b,d[None],np.maximum.reduce([spot(c,h+V(.054,.045,.12),(.04,.024,.04))*.9,line(c,[h+(.03,-.0,.15),h+(.085,-.05,.11)],.007)*.8,line(c,[h+(0,-.09,.17),h+(.07,-.1,.12)],.008)*.9,line(c,[h+(.02,.066,.15),h+(.1,.09,.08)],.007)*.8,sm(-.1,-.17,P[:,1]-h[1])*.5]));return mix(o,b,k)
        return f
    for w,t in who.items():
        P0,q=tone[t];q=dict(q);face=q.pop('face')
        if w=='gehennash':q['bighorn']=banded('7a2a18','4a2426','181016',7,.7)
        if w=='executis':P0={**P0,'mark':'6a4aa0','belly':'98804e'};q['spike']=banded('80582e','3c2014','241612',8)
        m.coat(w,maw=flat('2a0806'),**q);m.over(T_(P0,face),only=[w])
    m.kind(eye='glow');m.fine(head=1.7);return m
# Hakkar the Soulflayer: a winged serpent god, scythes for hands, a breast laid open on black ribs, a scarlet collar edged with gold
TH=[(0,2.12,.0),(0,1.86,-.06),(0,1.55,-.03),(0,1.25,.05),(0,.92,.2),(0,.6,.32),(0,.34,.3),(0,.22,.05),(-.02,.2,-.35),(-.1,.18,-.75),(-.02,.16,-1.2),(.22,.13,-1.65),(.5,.08,-2.15)]
@boss('hakkarr')
def hakkarr():
    m=Mould('hakkarr',tris=2300,tex=1024,res=125);m.strict=1;s=m.skin;H=m.at_('head')
    m.hold('spine',(4,0,0));m.hold('head',(4,0,0));m.hold('upperarm.*',(0,0,-24));m.hold('lowerarm.*',(0,10,-6));m.hold('hand.*',(0,0,30))
    s(.032,2.4,'body');m.run('tail_+','skin',TH[2:],[.19,.2,.23,.25,.25,.235,.205,.175,.13,.085,.01])
    m.ell('chest','skin',(0,1.88,-.03),(.27,.25,.17));m.ell('chest','skin',(.24,2.02,-.02),(.12,.1,.11),both=True);m.cap('spine','skin',(0,1.78,-.03),(0,1.5,-.03),.2,.175,flat=(0,0,1,.85));m.cap('chest','skin',(0,2.05,-.02),(0,2.26,.05),.1,.085)
    m.run('upperarm.*','skin',[(.3,2.03,-.02),(.52,2.03,-.02),(.73,2.03,-.03)],[.095,.085,.07]);m.run('lowerarm.*','skin',[(.73,2.03,-.03),(.88,2.03,-.02),(1.14,2.03,-.02)],[.075,.09,.075]);m.ell('chest','raw',(0,1.79,.15),(.105,.17,.05),cut=True)
    # the head: a feathered serpent, jaws open
    h=H+V(0,.17,.16);s(.01,1.3,'head');m.ell('head','skin',h+(0,.03,-.05),(.095,.09,.12));m.cap('head','skin',h+(0,.02,.03),h+(0,-.0,.2),.075,.05,flat=(0,1,0,.7));m.ell('head','skin',h+(.028,.025,.215),(.022,.02,.025),both=True);m.cap('head','skin',h+(.045,.075,.06),h+(.075,.1,-.05),.02,.026,both=True);m.ell('head','skin',h+(.07,-.05,-.04),(.035,.07,.06),both=True)
    m.cap('head','skin',h+(0,-.1,-.03),h+(0,-.17,.13),.062,.036,flat=(0,.9,.3,.6));m.ell('head','maw',h+(0,-.065,.07),(.05,.035,.12),(12,0,0),cut=True)
    for q in(1,-1):
        m.ball('head','eye',h+(q*.06,.058,.06),(.017,.013,.017),look=(q*.8,.15,.6),n=7);m.tube('head','tooth',[h+(q*.034,-.02,.2),h+(q*.036,-.08,.225),h+(q*.03,-.15,.215)],[.012,.009,.001],n=4,smooth=1,cap=False);m.tube('head','tooth',[h+(q*.026,-.15,.12),h+(q*.03,-.1,.16)],[.009,.001],n=4,smooth=1,cap=False)
        m.tube('head','thinhorn',[h+(q*.07,.1,-.04),h+(q*.13,.2,-.08),h+(q*.13,.32,-.07)],[.022,.015,.001],n=5,smooth=2,cap=False)
        for z in(.09,.13,.165):m.tube('head','tooth',[h+(q*.05,-.02,z),h+(q*.052,-.06,z+.01)],[.008,.001],n=3,smooth=1,cap=False)
    m.tube('head','tongue',[h+(0,-.1,.02),h+(0,-.1,.12),h+(0,-.13,.2)],[.022,.018,.003],n=5,flat=.5,up=(0,1,0),smooth=1)
    m.plate('head','gold',[(-.0,-.05),(.03,-.0),(.022,.05),(0,.075),(-.022,.05),(-.03,0)],h+(0,.1,.06),(-55,0,0),thick=.015)
    # crest
    feather(m,'head',h+(0,.08,.0),h+(0,.56,-.06),.085,'crest',(0,.2,1),bend=(0,0,.04))
    for x,y,z,w in((.1,.5,-.3,.06),(.22,.36,-.28,.055),(.3,.16,-.25,.055),(.28,-.02,-.24,.05),(.2,-.18,-.2,.045),(.12,.3,-.42,.05)):feather(m,'head',h+(x*.3,y*.2,-.1),h+(x,y,z),w,'crest',(0,.1,1),both=True,step=(2,3))
    feather(m,'head',h+(0,.08,-.1),h+(0,.42,-.4),.06,'crest',(1,0,0));feather(m,'chest',h+(0,-.0,-.14),h+(0,-.0,-.5),.06,'crestd',(1,0,.0))
    # torque, collar, shoulders
    m.tube('chest','gold',ring((0,2.17,.02),(0,1,.18),.135,.125,13),.034,n=5,smooth=1);m.ball('chest','ruby',(0,2.15,.165),(.035,.04,.022),n=6);m.tube('chest','gold',ring((0,2.12,.02),(0,1,.18),.165,.15,13),.02,n=4,smooth=1)
    CR=[[(.2,2.1,.12),(.26,2.12,-.08),(.17,2.12,-.22),(0,2.12,-.26),(-.17,2.12,-.22),(-.26,2.12,-.08),(-.2,2.1,.12)],[(.33,2.3,.16),(.42,2.34,-.1),(.26,2.36,-.33),(0,2.36,-.38),(-.26,2.36,-.33),(-.42,2.34,-.1),(-.33,2.3,.16)],[(.54,2.76,.12),(.5,2.52,-.14),(.3,2.5,-.42),(0,2.54,-.46),(-.3,2.5,-.42),(-.5,2.52,-.14),(-.54,2.76,.12)]]
    m.sheet('chest','collar',CR,step=(10,3),thick=.02);m.tube('chest','gold',CR[2],.017,n=4,smooth=2);m.tube('chest','gold',[r[0] for r in CR],.015,n=4);m.tube('chest','gold',[r[-1] for r in CR],.015,n=4)
    for i,(a,q,w) in enumerate((((.27,2.13,.02),(.56,1.88,.06),.13),((.27,2.12,-.08),(.6,1.93,-.12),.12))):m.sheet('chest','flap',[[V(*a)+(0,0,w*.8),V(*a)+(0,.03,0),V(*a)+(0,0,-w*.8)],[(V(*a)+V(*q))/2+(0,.04,w),(V(*a)+V(*q))/2+(0,.09,0),(V(*a)+V(*q))/2+(0,.04,-w)],[V(*q)+(0,0,.01),V(*q),V(*q)-(0,0,.01)]],step=(3,3),thick=.012,both=True)
    m.box('chest','gold',(.33,2.17,.0),(.075,.035,.1),(0,0,-32),taper=(.7,.8),bevel=.4,both=True);m.ball('chest','ruby',(.345,2.205,.02),(.032,.022,.035),(0,0,-32),both=True,n=5)
    # his opened breast: black ribs hooked over a violet heart
    m.ball('chest','heart',(0,1.8,.14),(.05,.12,.035),n=6)
    for i,y in enumerate((1.94,1.87,1.8,1.73)):
        for q in(1,-1):m.tube('chest','rib',[(q*.24,y+.02,.02),(q*.2,y+.02,.17),(q*.11,y,.235),(q*.015,y-.03,.23)],[.022,.026,.022,.002],n=5,smooth=2,cap=False)
    # arms: thorns at the elbow, and from each wrist a scythe
    for at,t,r in(((.6,2.09,-.06),(.14,.12,-.2),.032),((.74,2.08,-.09),(.12,.1,-.26),.034),((.86,2.08,-.1),(.1,.08,-.22),.03)):spike(m,'lowerarm.*' if at[0]>.7 else 'upperarm.*',at,t,r,'rib',n=5,both=True)
    B=lambda x,z,w,y=.012:[(x,2.03,z+w),(x,2.03+y,z+w*.1),(x,2.03+y*.6,z-w*.6),(x,2.03,z-w)]
    m.sheet('hand.*','blade',[B(1.06,-.0,.07,.04),B(1.3,.03,.1,.045),B(1.6,.03,.12,.035),B(1.85,-.03,.1,.03),B(2.1,-.14,.075,.02),B(2.42,-.33,.01,.003)],step=(2,6),thick=.0012,both=True)
    m.sheet('hand.*','blade',[[(a,2.03-(b-2.03),c) for a,b,c in reversed(r)] for r in(B(1.06,-.0,.07,.04),B(1.3,.03,.1,.045),B(1.6,.03,.12,.035),B(1.85,-.03,.1,.03),B(2.1,-.14,.075,.02),B(2.42,-.33,.01,.003))],step=(2,6),thick=.0012,both=True)
    for x in(1.5,1.68):spike(m,'hand.*',(x,2.03,-.07),(.08,0,-.1),.028,'blade',n=4,both=True,smooth=1)
    spike(m,'hand.*',(1.12,2.05,-.06),(.42,.03,-.2),.035,'rib',both=True);spike(m,'hand.*',(1.12,1.99,.05),(.3,-.09,.04),.03,'rib',both=True)
    # hips: scarlet tassets edged in gold
    for a0 in(40,90,140):
        a=np.radians(a0);o=V(np.sin(a),0,np.cos(a));t=V(np.cos(a),0,-np.sin(a));p=V(0,1.5,.0)+o*V(.2,1,.19);w=.095
        m.sheet('hips','flap',[[p-t*w,p+o*.02,p+t*w],[p-t*w*1.25+o*.09+(0,-.16,0),p+o*.12+(0,-.16,0),p+t*w*1.25+o*.09+(0,-.16,0)],[p+o*.2-t*.01+(0,-.4,0),p+o*.2+(0,-.4,0),p+o*.2+t*.01+(0,-.4,0)]],step=(3,3),thick=.001,both=True);m.box('hips','gold',tuple(p+o*.02+(0,.0,0)),(.06,.05,.03),(0,a0,0),bevel=.4,both=True)
    m.tube('hips','gold',ring((0,1.5,-.0),(0,1,0),.2,.19,17,a0=30,a1=330),.022,n=5,smooth=1)
    # the great ring round the bend, the little one near the tip
    for b,p,d,r,w in(('tail_2',(0,.23,.02),(0,-.15,-1),.27,.14),('tail_5',(.3,.12,-1.8),(.5,-.08,-1),.075,.06)):
        d=nrm(V(*d));p=V(*p);cuff(m,b,p-d*w*.5,p+d*w*.5,r*.97,r*.97,'chasedgold',flare=r*.1,up=(0,1,0),n=14 if r>.1 else 8,rows=2,thick=.03);[m.tube(b,'goldpale',ring(p+d*w*.5*q,d,r*1.07,n=14 if r>.1 else 8,up=(0,1,0)),r*.13,n=5,smooth=1) for q in(1,-1)]
    m.ball('tail_2','ruby',(0,.51,.02),(.04,.02,.045),n=7)
    # plumes on the tail and down the back
    for x,y,z,t,w in((-.04,.38,-.42,(0,.38,-.12),.07),(-.08,.35,-.58,(0,.4,-.32),.09),(-.09,.33,-.76,(0,.34,-.48),.1),(-.07,.3,-.96,(0,.2,-.52),.085),(-.03,.27,-1.12,(0,.1,-.4),.06)):feather(m,'tail_3' if z>-.65 else 'tail_4',(x,y,z),V(x,y,z)+V(*t),w,'plume',(1,0,0),step=(2,4))
    for y,t in((1.9,(0,-.3,-.18)),(1.7,(0,-.34,-.2)),(1.5,(0,-.34,-.18))):feather(m,'chest' if y>1.6 else 'spine',(0,y,-.2),V(0,y,-.2)+V(*t),.1,'plume',(0,.3,-1))
    # wings: an arm bent up and over, its claw hanging, a second finger; three ranks of feathers below
    W_=[(.14,2.0,-.2),(.32,1.94,-.48),(.42,2.3,-.62),(.86,2.33,-.82),(1.26,2.2,-.95),(1.46,1.92,-.95)];m.tube('wing.*','wingarm',W_,[.06,.06,.058,.05,.045,.036],n=6,smooth=2,cap=False);m.tube('wing.*','claw',[(1.44,1.95,-.95),(1.54,1.76,-.93),(1.64,1.55,-.86)],[.038,.032,.002],n=5,smooth=1,cap=False)
    m.tube('wing.*','wingarm',[(.42,2.3,-.62),(.62,2.45,-.72),(.86,2.5,-.8)],[.045,.04,.032],n=5,smooth=2,cap=False);m.tube('wing.*','claw',[(.84,2.5,-.8),(1.0,2.5,-.86),(1.14,2.46,-.92)],[.034,.025,.002],n=5,smooth=1,cap=False)
    top=[(.3,1.96,-.46),(.44,2.24,-.62),(.86,2.28,-.82),(1.26,2.16,-.94)]
    for k,(pt,dz,ln) in enumerate((('wingc',.0,1.),('wingb',.035,.74),('winga',.065,.46))):
        bot=[(.34,1.96-.92*ln,-.5),(.62,2.24-1.12*ln,-.72),(1.02,2.28-.92*ln,-.95),(1.4,2.16-.62*ln,-1.02)];mid=[(V(*a)+V(*b))/2+V(0,.04,-.05) for a,b in zip(top,bot)]
        for f_ in(1,):m.sheet('wing.*',pt,[[V(*q)+V(0,0,-dz) for q in r] for r in(top,mid,bot)],step=(12-2*k,4),thick=.012,rim=lambda u,k=k:1-.13*abs(((u*(11-2*k))%1)-.5)*2-.05*np.sin(u*37));
    for k,(x,y,z,t) in enumerate(((.42,1.3,-.6,(-.05,-.28,-.06)),(.62,1.22,-.76,(.02,-.26,-.05)),(.86,1.38,-.9,(.09,-.24,-.05)),(1.08,1.5,-.98,(.14,-.2,-.03)),(1.28,1.66,-1.0,(.16,-.16,-.01)))):feather(m,'wing.*',(x,y+.1,z),V(x,y,z)+V(*t),.075,'plumew',(0,0,1),both=True,step=(2,3))
    bl=lambda a,t,n:fan(n,a,tip=t,edge='06204a',shaft='6ab8d0',tip_at=.8,cov=('0f4a8c',.42))
    def flapp(c):
        u,v=c.uv.T;o=cloth('6a0c0a','300404',fold=.4)(c);e=np.minimum(np.minimum(u,1-u)*(1.2-v*.7),(1-v)*.8);o=mix(o,rgb('c08a28')[None],sm(.075,.05,e));return mix(o,rgb('d8b45a')[None],spot(c,V(0,-9,0),1))
    G=chased('9a7418','3a2406','f0d070',k=7)
    m.coat('hakkarr',skin=flat('8e2018'),raw=flat('30207a','181048'),maw=flat('3c0a10','18040a'),tongue=flat('8a2a34'),tooth=bone('e0d8b8','8a7a50'),eye=flat('ffe04a'),thinhorn=horn('8a2a1c','c09058'),crest=quill('12609a','2a9ac0','6ac8d8',tip_at=.75),crestd=quill('0f3c84','1c60a8'),gold=G,chasedgold=G,goldpale=metal('c0aa60','5a4414',lit=1.3),ruby=flat('b0101c','ff5a5a',.2),collar=lambda c:mix(cloth('6e0e0c','340606',fold=.5)(c),rgb('b88424')[None],sm(.965,.985,c.uv[:,1])),flap=flapp,heart=flat('5a18d0','b070ff',.4),rib=horn('16181e','0a0b10','3a4a48'),blade=lambda c:(lambda u,v,n:mix(mix(rgb('0c1614')[None],rgb('27403a')[None],sm(.45,.7,n)),rgb('8aa69c')[None],np.maximum(sm(.12,.02,u),sm(.9,1,v)*.4)*.7))(c.uv[:,0],c.uv[:,1],fbm(c.P*V(3,20,14),3)),plume=quill('10408c','0c2c6c','4a90c8'),plumew=quill('1674a8','2ab0b8','7ad0dc',tip_at=.6),wingarm=scales('9a1c14','4a0808',n=40),claw=horn('d8d8d0','14181a','f0f0ea'),wingc=bl('1470a8','28a0b4',12),wingb=bl('125a9e','1c86b4',10),winga=bl('0e4488','1666a4',8))
    def f(c,col):
        P=c.P;k=c.m('skin');X=abs(P[:,0]);s_,an,off=way(P,TH,lambda p,t:(lambda v:nrm(v-t*(v@t)))(V(0,0,-1) if p[1]>.4 else V(0,1,-.6)));x=an*np.maximum(off,.06);arm=(P[:,1]>1.75)*(X>.27);n=fbm(P*5+3,2)
        L=lattice(s_,x,22,'7c1814','b04630','4a0a0a',P);A=lattice(X,np.arctan2(P[:,1]-2.03,P[:,2]+.02)*.09,22,'6e0c0c','a8281c','3a0606',P);o=np.where(arm[:,None],A,L);o=mix(o,rgb('d08a60')[None],(1-arm)*sm(.9,.4,abs(an))*sm(.5,.7,n)*.45)
        o=mix(o,rgb('2a1c84')[None]*(.7+.6*n)[:,None],sm(.86,1.05,X)*arm)
        b=(s_*3.4+.1*np.sin(P[:,0]*9))%1;fl=fbm(P*V(40,3,40),2);B=mix(rgb('9a7a4c')[None],rgb('46260f')[None],sm(.5,.95,abs(b-.5)*2)*.85)*(.72+.6*fl)[:,None];B=mix(B,rgb('c8ae7c')[None],sm(.35,.1,abs(b-.5)*2)*sm(.5,.7,fl)*.6);fr=sm(2.05,2.25,abs(an))*(1-arm)*(P[:,1]<2.1);o=mix(o,B,fr)
        o=mix(o,rgb('4038a8')[None]*(.6+.7*n)[:,None],spot(c,V(0,1.79,.17),(.2,.27,.2))*.95);o=mix(o,rgb('1a0f58')[None],spot(c,V(0,1.79,.17),(.1,.18,.2))*.8)
        hd=(P[:,1]>2.27)*(P[:,2]>-.02);q=mix(rgb('9a2a1c')[None],rgb('5a0c0a')[None],sm(.4,.7,fbm(P*22)));q=mix(q,rgb('d09a72')[None],np.maximum.reduce([line(c,[h+(.05,.09,.07),h+(.08,.115,-.05)],.016),line(c,[h+(.0,.05,.17),h+(0,.08,.05)],.02),line(c,[h+(.06,-.0,.18),h+(.09,-.02,0),h+(.09,-.1,-.05)],.013)])*.75);q=mix(q,rgb('1a0404')[None],spot(c,h+V(.06,.056,.065),(.034,.024,.034))*.9);o=np.where(hd[:,None],q,o);return mix(col,o,k)
    m.over(f);m.kind(eye='glow',heart='glow',ruby='');m.kinds.pop('ruby');m.lift.update(wingc=.8,wingb=.8,winga=.8,plumew=.8);m.fine(head=1.9);return m
