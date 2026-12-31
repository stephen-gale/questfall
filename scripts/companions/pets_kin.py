"""Bodies more than one companion shares, two of which took the place of older ones: the crocolisks (Toothy, Muckbreath, Chuck, Snarly) and the pigs."""
from petkit import *

@pet
def comp_croc():
    p=Pet('comp_croc',4300,res=120)
    p.bone('hips',(0,.32,-.3));p.bone('chest',(0,.33,.05),'hips');p.bone('head',(0,.38,.34),'chest');p.bone('jaw',(0,.27,.36),'head')
    Z=(('fore',.2,.0),('mid',-.12,.02),('hind',-.45,-.01))
    for n,z,d in Z:p.bone(n+'*',(.2,.3,z),'chest' if n!='hind' else 'hips');p.bone(n+'L*',(.35,.17,z+.02),n+'*')
    T=[(0,.33,-.56),(0,.31,-.74),(0,.27,-.91),(0,.22,-1.07),(0,.2,-1.22)];p.chain('tail',T,'hips')
    p.skin(.028,1)
    p.ell('hips','hide',(0,.33,-.32),(.25,.23,.32));p.ell('chest','hide',(0,.35,.04),(.275,.235,.32));p.ell('chest','hide',(0,.36,.22),(.25,.22,.2));p.ell('chest','belly',(0,.16,.02),(.2,.12,.36));p.ell('hips','belly',(0,.17,-.35),(.18,.12,.26))
    p.run('tail+','hide',T,[.175,.13,.095,.058,.012])
    for n,z,d in Z:
        p.cap(n+'*','hide',(.19,.33,z),(.34,.19,z+.02),.115,.082);p.cap(n+'L*','leg',(.34,.19,z+.02),(.365,.07,z+.05),.075,.066);p.ell(n+'L*','leg',(.385,.045,z+.1),(.088,.046,.1))
        for x,a in((-.055,-.02),(0,.0),(.055,.02)):p.ell(n+'L*','leg',(.385+x,.035,z+.185),(.03,.034,.04))
    p.skin(.013,1.1)
    p.ell('head','face',(0,.41,.42),(.225,.17,.22));p.ell('head','face',(.13,.38,.44),(.115,.13,.17),both=True);p.cap('head','face',(0,.42,.5),(0,.405,.86),.15,.115,flat=(0,1,0,.72));p.ell('head','face',(0,.455,.9),(.11,.062,.08));p.ell('head','face',(.055,.5,.9),(.036,.036,.045),both=True)
    p.ell('head','face',(.125,.55,.47),(.075,.075,.085),both=True);p.cap('head','face',(.075,.625,.5),(.19,.6,.44),.026,.018,both=True);p.ell('head','face',(.13,.6,.36),(.035,.05,.07),both=True)
    p.brick('head','mouth',(0,.29,.8),(.3,.045,.4),rot=(4,0,0),soft=.02,cut=True)
    p.skin(.013,.8)
    p.ell('jaw','jaw',(0,.22,.42),(.225,.12,.2));p.cap('jaw','jaw',(0,.2,.44),(0,.19,.88),.205,.15,flat=(0,1,0,.52));p.ell('jaw','jaw',(0,.225,.95),(.135,.05,.075));p.ell('jaw','mouth',(0,.29,.76),(.115,.055,.24),cut=True)
    p.ball('jaw','tongue',(0,.245,.7),(.085,.03,.2))
    p.ball('head','eye',(.12,.555,.5),(.06,.06,.045),look=(.72,.12,.68),both=True,sit=.55)
    p.tube('jaw','tusk',[(.15,.22,.83),(.178,.31,.85),(.18,.4,.84),(.165,.47,.825)],[.036,.033,.022,.002],7,both=True,smooth=2,cap=False)
    for x,z,l in((.045,1.,.055),(.1,.965,.045),(.17,.72,.05),(.175,.62,.04)):p.tube('jaw','tusk',[(x,.245,z),(x*1.03,.25+l,z+.006)],[.015,.002],5,both=True,smooth=1,cap=False)
    for x,z,l in((.06,.955,.06),(.125,.7,.045),(.14,.6,.045)):p.tube('head','tusk',[(x,.345,z),(x,.345-l,z+.004)],[.015,.002],5,both=True,smooth=1,cap=False)
    for n,z,d in Z:
        for x in(-.055,0,.055):p.tube(n+'L*','claw',[(.385+x,.04,z+.2),(.387+x*1.1,.035,z+.245),(.388+x*1.12,.008,z+.27)],[.017,.013,.002],5,smooth=1,cap=False)
    def one(a,dk,lite,belly,leg,iris,nose,white='e8e4d0'):
        A=skinned(a,mix(rgb(a),rgb(dk),.55),k=.7,pores=20);D=rgb(dk);L=rgb(lite)
        def hide(c):
            x,y,z=c.P.T;x=abs(x);o=A(c);o=mix(o,L[None],sm(.05,-.35,c.N[:,1])*.35)
            s=z*9.2;i=np.floor(s);f=s-i-.5;h=sm(.3,.62,c.N[:,1])*(z<.3);oval=np.hypot(f/.33,(x-.0)/(.17*np.clip(1.25+z*.75,.3,1)));o=mix(o,(L*.8)[None],sm(1.32,1.12,oval)*h*.75);o=mix(o,D[None],sm(1.12,.98,oval)*h)
            q=np.stack([z*4.4,y*5.2],-1);j=np.floor(q);v=_T2(j);d=np.hypot(q[:,0]-j[:,0]-.3-.4*v,(q[:,1]-j[:,1]-.5)*1.1);o=mix(o,L[None],sm(.2,.12,d*(1.+.8*v))*sm(.5,.2,c.N[:,1])*sm(.2,.28,y)*.8);u=sm(.0,-.3,c.N[:,1])*sm(-.5,-.62,z);p_=abs((z*11)%1-.5);return mix(o,mix(rgb(belly)[None],D[None],sm(.41,.47,p_)*.8),u)
        def bel(c):
            x,y,z=c.P.T;s=abs(((z-abs(x)*.55)*10.5)%1-.5);o=rgb(belly)[None]*(.75+.4*fbm(c.P*8))[:,None];return mix(o,D[None],np.maximum(sm(.40,.47,s),sm(.012,.004,abs(abs(x)-.1)))*.75)
        def face(c):
            x,y,z=c.P.T;o=mix(A(c),L[None],sm(.36,.24,y)*.7);o=mix(o,rgb(nose)[None],sm(.78,.95,z)*.6);k=sm(.62,.66,y)*0;e=np.hypot(abs(abs(x)-.13)/.1,np.hypot(y-.55,z-.5)/.11);o=mix(o,D[None],sm(1.15,.85,e)*.75);return mix(o,D[None],(sm(.4,.55,np.sin(z*46+abs(x)*8))*sm(.42,.33,z)*sm(.45,.52,y))*.7)
        def jaw(c):
            x,y,z=c.P.T;o=mix(rgb(belly)[None]*.8,rgb(nose)[None],.35);s=abs(((z*8.5))%1-.5);side=sm(.6,.85,abs(c.N[:,0]))+sm(.55,.3,z);r=np.hypot((((z*8.5)%1)-.5)/.42,(y-.215)/.05);o=mix(o,A(c),clip(side,0,1)*.85);o=mix(o,mix(L,V(1,1,.85),.15)[None],sm(1.05,.8,r)*clip(side,0,1)*sm(.95,.85,z));return shadeby(o,sm(.44,.49,abs((z-abs(x)*.8)*7%1-.5))*(c.N[:,1]<-.4),.5)
        return dict(hide=hide,belly=bel,leg=skinned(leg,mix(rgb(leg),V(0,0,0),.45),k=.6,pores=26),face=face,jaw=jaw,mouth=lambda c:mix(rgb('5a140c')[None],rgb('d8481c')[None],sm(.75,.45,c.P[:,2])*.5),tongue=skinned('b4483c','7a2420'),eye=eye(iris,white=white,slit=.5,size=.62,iris_at=.72),tusk=bone('ece6d6','8a7a58'),claw=bone('8c8474','2c2824'))
    p.coat('chuck',**one('3c5440','16181c','8a9a5c','a8a468','23272e','3c8c4c','34484c'))
    p.coat('muckbreath',**one('5e4a30','201612','9a8a54','b08c70','35291f','2c2a48','4c4028'))
    p.coat('snarly',**one('4e7032','1c2214','a8b84c','b89c74','26301e','a03038','44602c'))
    p.coat('toothy',**one('8a7e30','2c2010','c8cc48','c0806c','4a3e24','4a3870','a8a04c'))
    p.over(lambda c,o:shadeby(o,spot(c,(.055,.52,.94),(.02,.018,.03),soft=.5)*c.m('face'),.85))
    legs=lambda t,a,b:{'fore*':lambda s:(a*S(t+(0 if s>0 else PI)),0,s*b*max(0,K(t+(0 if s>0 else PI)))),'mid*':lambda s:(a*S(t+(PI if s>0 else 0)),0,s*b*max(0,K(t+(PI if s>0 else 0)))),'hind*':lambda s:(a*S(t+(0 if s>0 else PI)),0,s*b*max(0,K(t+(0 if s>0 else PI))))}
    p.clip('Idle',3.6,lambda t:both({'chest':(1*S(t),0,0),'head':(-7+3*S(t),7*S(t),2*S(t+1)),'jaw':(1+5*S(t)+2*S(3*t),0,0)},wave(t,'tail',4,8,.8)))
    p.clip('Run',.7,lambda t:both(legs(t,24,16),{'root':(0,3*S(t),2*S(t),0,.012+.012*S(2*t),0),'hips':(0,5*S(t),0),'chest':(0,-8*S(t),0),'head':(-8,5*S(t),0),'jaw':(3+4*S(2*t),0,0)},wave(t,'tail',4,11,.8)))
    return p
def _T2(j):return (np.sin(j[:,0]*12.9+j[:,1]*78.2)*43758.5)%1

@pet
def comp_pig():
    p=Pet('comp_pig',3900,res=110)
    p.bone('hips',(0,.5,-.27));p.bone('chest',(0,.52,.12),'hips');p.bone('head',(0,.68,.34),'chest');p.bone('ear*',(.12,.85,.36),'head')
    p.bone('fore*',(.12,.4,.17),'chest');p.bone('foreL*',(.13,.2,.18),'fore*');p.bone('hind*',(.13,.42,-.33),'hips');p.bone('hindL*',(.14,.2,-.36),'hind*')
    T=[(0,.67,-.52),(0,.72,-.58),(.045,.79,-.6),(.0,.83,-.63),(-.04,.775,-.65),(0,.735,-.66)];p.bone('tail',T[0],'hips')
    p.skin(.03,1)
    p.ell('hips','skin',(0,.55,-.3),(.215,.225,.26));p.ell('hips','skin',(0,.5,-.07),(.215,.215,.27));p.ell('chest','skin',(0,.53,.13),(.205,.225,.2));p.ell('hips','skin',(.11,.47,-.33),(.11,.2,.15),both=True);p.ell('chest','skin',(.1,.45,.16),(.1,.18,.12),both=True)
    p.cap('chest','skin',(0,.56,.16),(0,.7,.36),.19,.155);p.ell('head','skin',(0,.745,.352),(.17,.166,.15))
    p.cap('fore*','skin',(.12,.4,.17),(.13,.22,.17),.092,.066);p.cap('foreL*','skin',(.13,.22,.17),(.135,.09,.2),.062,.054);p.cap('hind*','skin',(.13,.4,-.33),(.14,.24,-.38),.11,.068);p.cap('hindL*','skin',(.14,.24,-.38),(.14,.09,-.34),.062,.054)
    p.skin(.013,.9)
    p.ell('head','face',(0,.75,.4),(.165,.16,.165));p.ell('head','face',(.075,.675,.42),(.095,.095,.13),both=True);p.ell('head','face',(0,.63,.42),(.1,.08,.13));p.cap('head','face',(0,.755,.5),(0,.745,.64),.092,.072);p.ell('head','snout',(0,.75,.665),(.078,.066,.03),rot=(-14,0,0));p.ell('head','face',(0,.665,.555),(.062,.036,.07));p.brick('head','mouth',(0,.693,.62),(.075,.006,.07),soft=.005,cut=True)
    p.ell('head','nostril',(.028,.755,.7),(.014,.021,.022),both=True,cut=True);p.ell('head','face',(.075,.845,.485),(.045,.02,.05),both=True)
    p.sheet('ear*','ear',[[(.07,.875,.42),(.125,.87,.36),(.14,.8,.33)],[(.13,.925,.43),(.2,.915,.375),(.2,.835,.345)],[(.2,.93,.455),(.255,.88,.43),(.225,.84,.385)],[(.24,.86,.5),(.25,.85,.495),(.24,.845,.48)]],thick=.028,bulge=-.025,step=(8,9))
    p.ball('head','eye',(.075,.79,.44),(.024,.026,.018),look=(.75,.16,.64),both=True,sit=.5,n=12)
    p.tube('tail','tailp',T,[.024,.022,.02,.018,.014,.004],7,smooth=4)
    for b,x,z in(('foreL*',.135,.215),('hindL*',.14,-.325)):
        for s in(-1,1):p.box(b,'hoof',(x+s*.029,.045,z+.012),(.025,.045,.055),taper=(.85,.7),bevel=.3,lean=(0,-.022))
    def one(a,low,shade,ear,snout,nost,hoof,iris,shine,k=.35):
        def skin(c):
            y=c.P[:,1];o=skinned(a,shade,k=k,pores=30)(c);o=mix(o,rgb(shade)[None],sm(.35,1,c.N[:,1])*.38);o=mix(o,rgb(low)[None],sm(.42,.12,y+.05*(fbm(c.P*8)-.5))*.95+sm(-.3,-.9,c.N[:,1])*sm(.2,.3,y)*.4*(y<.6));o=mix(o,rgb(shine)[None],sm(.62,.75,fbm(c.P*4.5+3))*sm(-.2,.3,c.N[:,1])*.45);h=fbm(c.P*V(60,60,9),2);return o*(.93+.14*h)[:,None]
        def face(c):o=skin(c);return mix(o,rgb(low)[None],np.maximum(spot(c,(.105,.7,.53),.05,soft=1.4)*.35,0))
        def sn(c):o=mix(rgb(snout)[None],rgb(low)[None],sm(.045,.08,np.hypot(c.P[:,0],(c.P[:,1]-.752)*1.2))*.8);return o
        def er(c):return mix(mix(rgb(ear)[None],rgb(low)[None],.3),rgb(ear)[None],sm(.5,.2,abs(c.uv[:,0]-.5))*1)*(.8+.4*fbm(c.P*22))[:,None]
        return dict(skin=skin,face=face,snout=sn,mouth=rgb(nost),nostril=rgb(nost)*.7,ear=er,eye=eye(iris,'100a08',size=.6,iris_at=.9,rim='1c100c'),tailp=skin,hoof=wood(hoof,k_dark(hoof),n=3))
    k_dark=lambda h:rgb(h)*.5
    p.coat('mrwiggles',**one('e6b4a4','a87c70','b89488','c08078','dc9488','7a4038','4c3a34','30201a','f8dcd0'))
    p.coat('goldenpig',**one('f4c414','f07808','c89a10','f08c10','f8b020','b02c10','c86008','6a1c0c','fff07c'))
    p.coat('lucky',**one('f4c414','f07808','c89a10','f08c10','f8b020','b02c10','c86008','6a1c0c','fff07c'))
    p.coat('silverpig',**one('b4b4c0','70707e','84848e','8c8c98','a0a0ac','3c3c46','50505a','34343c','f0f0fa'))
    def over(c,o):
        o=mix(o,o*.45,np.maximum(line(c,[(0,.69,.7),(.045,.695,.665),(.085,.715,.6),(.1,.735,.57)],.0065)*c.m('face','snout'),0)[:,None]);return shadeby(o,clip(line(c,[(.05,.835,.56),(.095,.845,.52),(.135,.82,.47)],.006)+line(c,[(.06,.79,.62),(.085,.75,.6)],.004)+line(c,[(.05,.81,.62),(.075,.78,.6)],.004),0,1)*c.m('face'),.4)
    p.over(over)
    p.clip('Idle',3.4,lambda t:both(dict(chest=(1.2*S(t),0,0),head=(-3+5*S(t),9*S(t),3*S(t+1)),tail=(8*S(4*t),18*S(4*t),0)),{'ear*':lambda s:(0,0,s*(6*S(t)+14*max(0,S(3*t+s))**4))}))
    p.clip('Run',.5,lambda t:both(trot(t,amp=30,knee=('foreL*','hindL*')),dict(root=(3*S(2*t),0,3*S(t),0,.025+.022*S(2*t),0),head=(-3-4*S(2*t),0,0),tail=(0,20*S(2*t),0)),{'ear*':lambda s:(0,0,s*14*S(2*t))}))
    return p
