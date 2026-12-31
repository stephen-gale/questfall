from mould import *
from boss_b0 import *
from boss_b0 import _ROCK
# The mountain giants: Fozruk (grey rock and moss), Volchan (burning rock and ash): a great carved head and beard of stone on a mossy barrel of a body, arms of boulders
@boss('golemmag')
def golemmag():return rocky('golemmag','moltengiant')
@boss('fozruk','volchan')
def fozruk():return rocky('fozruk','giant')
def rocky(name,like):
    _ROCK[0]=0;m=Mould(name,like=like,tris=3700,tex=1024,res=110)
    if like!='giant':  # (another's moves, his joints put where the giant's are)
        g=Mould('g',like='giant');at={b[0].split('_')[0] if '_Rig' in b[0] else b[0]:b[1] for b in g.bones};m.bones=[(n,at.get(n,p).copy(),q) for n,p,q in m.bones];m.grain=g.grain
    m.shift({'hips':(0,.16,0),'lowerleg.*':(0,-.04,.02),'foot.*':(0,-.12,-.02),'upperarm.*':(.1,0,0),'lowerarm.*':(.05,0,0),'wrist.*':(.05,0,0),'upperleg.*':(.05,0,0)});m.shift({'head':(0,.04,.08)})
    m.hold('upperarm.*',(0,-6,-14));m.hold('lowerarm.*',(0,-14,0));s=m.skin;B=m.brick;E=m.ell
    s(.03,1.6,'body')
    E('chest','moss',(0,1.2,.02),(.4,.32,.31));E('chest','moss',(.3,1.38,.0),(.2,.14,.22),(0,0,-14),both=True);E('chest','moss',(0,1.4,-.12),(.32,.17,.18));E('spine','moss',(0,.93,.05),(.36,.3,.32));E('hips','moss',(0,.68,.13),(.2,.2,.2));B('hips','rock',(0,.66,-.06),(.26,.14,.17),(0,0,0),.08);B('hips','rock',(.13,.62,-.17),(.12,.13,.1),(10,0,8),.06,both=True)
    s(.012,2.2,'limb')
    B('upperarm.*','rock',(.62,1.25,.12),(.19,.14,.15),(8,0,-4),.05);B('upperarm.*','rock',(.78,1.24,.15),(.1,.16,.15),(-14,8,6),.04);B('lowerarm.*','rock',(.98,1.25,.13),(.17,.17,.17),(12,0,4),.05);B('lowerarm.*','rock',(1.12,1.25,.15),(.12,.19,.17),(-10,6,-3),.04);B('hand.*','rock',(1.32,1.23,.14),(.1,.09,.17),(0,0,-6),.04)
    B('upperleg.*','rock',(.25,.62,.05),(.15,.16,.16),(-8,6,8),.05);B('upperleg.*','rock',(.24,.49,.07),(.13,.1,.15),(10,-4,-5),.04);B('lowerleg.*','rock',(.23,.35,.03),(.12,.13,.13),(6,8,3),.04);B('lowerleg.*','rock',(.23,.2,-.02),(.15,.12,.15),(0,0,2),.05);B('foot.*','rock',(.24,.09,.08),(.15,.08,.22),(4,4,0),.04)
    # the head: a crown of blocks, a heavy brow, a stone face, locks and a beard to the belly
    H=m.at_('head');h=lambda x,y,z:tuple(H+V(x,y,z));s(.01,1.6,'head')
    B('head','face',h(0,.1,.05),(.17,.17,.16),(0,0,0),.09);B('head','face',h(0,.13,.215),(.15,.028,.045),(12,0,0),.015);B('head','face',h(0,.035,.23),(.033,.075,.05),(-14,0,0),.015);B('head','face',h(.085,.035,.2),(.05,.03,.04),(0,20,-14),.015,both=True);B('head','face',h(0,-.045,.215),(.085,.035,.035),(0,0,0),.012)
    B('head','face',h(0,-.12,.18),(.1,.06,.06),(0,0,0),.03);m.run('head','beard',[h(0,-.1,.16),h(0,-.3,.2),h(0,-.5,.2),h(0,-.62,.19)],[.13,.11,.06,.015],flat=(0,.1,1,.6))
    E('head','pit',h(.07,.085,.245),(.045,.016,.05),(0,0,-10),both=True,cut=True)
    m.ball('head','eye',h(.07,.085,.212),(.03,.012,.016),look=(.1,0,1),both=True,n=8)
    for i,a in enumerate(np.linspace(-72,72,7)):a=np.radians(a);m.box('head','face',h(np.sin(a)*.175,.21,.04+np.cos(a)*.165),(.043,.045,.03),(6,np.degrees(a),0),(.9,.9),.3)
    rock(m,'head','face',h(0,.24,.03),(.15,.05,.13),(0,0,0),(.6,.6))
    for i,(x,y,z,l,w) in enumerate(((.17,.2,.08,.26,.06),(.2,.1,.05,.28,.065),(.21,-.02,.03,.28,.065),(.17,-.1,.12,.32,.06),(.11,-.16,.18,.34,.055),(.045,-.17,.225,.3,.045),(.19,.24,-.05,.3,.07))):  # locks, each a long chip of stone
        m.tube('head','beard',[h(x*.9,y+.03,z),h(x*1.12,y-l*.45,z+.01),h(x*.86,y-l,z+.03)],[w*.7,w,.006],n=5,flat=.5,up=(x*2,0,z+.1),smooth=2,both=True)
    # boulders on the shoulders; stones in the moss, a tall slab on his back
    x=lambda *a,**k:rock(m,*a,**k)
    x('upperarm.l','rock',(.6,1.45,.1),(.2,.13,.18),(10,20,-22),(.7,.75),.3,lean=(-.04,0));x('upperarm.l','rock',(.74,1.38,-.02),(.13,.15,.14),(-20,-10,-40),(.5,.6),.3);x('upperarm.r','rock',(-.6,1.44,.12),(.19,.13,.18),(0,-20,20),(.75,.75),.3);x('upperarm.r','rock',(-.68,1.55,-.06),(.13,.19,.13),(-20,-10,26),(.25,.3),.25);x('upperarm.*','rock',(.68,1.3,.25),(.1,.1,.08),(20,20,-30),(.6,.6),.3)
    x('lowerarm.*','rock',(1.0,1.41,.08),(.12,.07,.12),(0,10,6),(.6,.6),.3);x('lowerarm.*','rock',(1.14,1.34,.27),(.09,.08,.07),(30,0,0),(.6,.6),.3)
    x('chest','rock',(.21,1.25,.28),(.15,.1,.06),(-8,16,-8),(.8,.7),.35,both=True);x('chest','rock',(.16,1.06,.325),(.075,.07,.04),(6,16,20),(.6,.7),.35,both=True);x('spine','rock',(0,.86,.365),(.085,.095,.035),(6,0,45),(.7,.7),.3)
    x('chest','rock',(-.06,1.6,-.22),(.13,.25,.07),(-8,0,-4),(.75,.7),.3);x('chest','rock',(.2,1.27,-.29),(.08,.08,.06),(0,0,14),(.7,.7),.35);x('chest','rock',(-.19,1.3,-.29),(.075,.055,.06),(0,0,-10),(.7,.7),.35)
    for i in range(3):  # fingers in blocks
        z=.14+(i-1)*.115;x('hand.*','rock',(1.385,1.225,z),(.12,.062,.057),(0,0,-14),(1,.9),.3);x('hand.*','rock',(1.495,1.17,z),(.075,.05,.05),(0,0,-45),(.85,.85),.3)
        x('toes.*','rock',(.24+(i-1)*.105,.06,.3),(.052,.055,.07),(8,(i-1)*8,0),(.8,.7),.35)
    x('hand.*','rock',(1.32,1.18,.29),(.1,.06,.06),(0,-40,-20),(.9,.9),.3);x('hand.*','rock',(1.415,1.13,.35),(.07,.05,.05),(0,-30,-45),(.85,.85),.3)
    # moss: a ruff of dry fronds round his neck, more at the hips and knees
    a=np.radians(np.linspace(100,260,9));tufts(m,'chest','frond',[((np.sin(t)*.36,1.46-.05*abs(np.sin(t)),-.05+np.cos(t)*.22),(np.sin(t)*.5,1,np.cos(t)*.4)) for t in a],.17,.05,1,3);tufts(m,'chest','frond',[((.36,1.45,.06),(.35,1,.2)),((.3,1.47,.16),(.1,1,.3))],.17,.05,4,3,both=True)
    tufts(m,'lowerleg.*','frond',[((.36,.36,-.02),(1,.5,0)),((.3,.36,-.12),(.5,.5,-.8))],.12,.045,2);tufts(m,'upperleg.*','frond',[((.36,.72,-.08),(1,.4,-.5))],.12,.045,3)
    for z in(1,-1):m.sheet('lowerleg.*','moss',[[(.23+np.sin(t)*.13,.42,.03+z*np.cos(t)*.14) for t in(-1.6,-.8,0,.8,1.6)],[(.23+np.sin(t)*.165,.3,.03+z*np.cos(t)*.17) for t in(-1.6,-.8,0,.8,1.6)]],rim=ragged(2+z,.55),step=(8,2),thick=.03)
    cr=lambda a,d,e:cracked(a,d,n=8.5,w=.06,edge=e,k=.6,wander=.6)
    def face(a,d,lit):
        a,d,l=map(rgb,(a,d,lit))
        def f(c):
            P=c.P-H;q=c.P/c.S;n=fbm(q*V(16,6,16),3);o=mix(a[None],d[None],clip(sm(.4,.75,n)*.8+sm(.25,0,c.N[:,2])*.3,0,1))
            for y in(.0,-.045,-.09):o=mix(o,d[None]*.5,sm(.008,.003,abs(P[:,1]-y))*sm(.09,.08,abs(P[:,0]))*(P[:,2]>.15))
            g=abs(((P[:,0]+.0)/.034)%1-.5)*.034;o=mix(o,d[None]*.5,sm(.006,.002,abs(g-.0))*(abs(P[:,1]+.045)<.045)*(abs(P[:,0])<.09)*(P[:,2]>.15));return mix(o,l[None],sm(.3,.9,c.N[:,1])*.5+sm(.62,.75,fbm(q*V(22,5,22)+4,2))*.45)
        return f
    def chip(a,d,lit):
        a,d,l=map(rgb,(a,d,lit))
        def f(c):
            v=c.uv[:,1];n=fbm(c.P/c.S*V(30,5,30),2);o=mix(a[None],d[None],clip(sm(.55,.0,v)*.6+sm(.45,.7,n)*.7,0,1));return mix(o,l[None],sm(.6,.75,n*.6+v*.35)*.7)
        return f
    burning=name=='golemmag'
    if not burning:m.coat('fozruk',rock=cr('5e606a','24241c',.6),moss=mossy('3e5412','141e06','8e8c38'),frond=lambda c:mix(rgb('46601a')[None],rgb('b4a862')[None],sm(.2,.8,c.uv[:,1])),face=face('62646e','1c1c1e','a8b2ae'),beard=chip('64666e','222224','a8b2ae'),pit=flat('0c0c0a'),eye=flat('909c90'))
    m.coat('volchan' if not burning else name,rock=emberrock('160604','7a1a04','d8560c',n=6.8,wander=.5,deep=.62),moss=mossy('3e3c30','16150f','7a6c60'),frond=lambda c:mix(rgb('3c382e')[None],rgb('907c74')[None],sm(.2,.8,c.uv[:,1])),face=face('200806','080302','a02c06'),beard=lambda c:mix(rgb('140504')[None],rgb('d84a08')[None],np.maximum(sm(.75,1,abs(c.uv[:,0]*2-1))*.0,sm(.62,.72,abs(fbm(c.P/c.S*V(22,8,22),2)-.5)*2+.5))),pit=flat('0c0302'),eye=flat('ffd060'))
    def over(c,col):
        k=c.m('rock');n=fbm(c.P*7,3);return mix(col,mossy('38490f','141e06','7c7c30')(C(P=c.P,S=c.S)),k*sm(.1,-.5,c.N[:,1])*sm(.42,.55,n)*.65)  # (moss in the undersides)
    m.over(over,only=['fozruk'])
    def seams(c,col):  # (his face's burning cracks)
        P=c.P-H;q=c.P*V(9,7,9);q=q+.5*(np.stack([noise(q*2),noise(q*2+9),noise(q*2+5)],-1)-.5);e=cells(q);k=c.m('face');return mix(mix(col,rgb('b83206')[None],k*sm(.13,.03,e)*.8),rgb('ffae30')[None],k*sm(.045,.01,e))
    m.over(seams,only=['volchan','golemmag']);count(m);m.fine(head=1.6);return m
