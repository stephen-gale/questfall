"""House pets: the cats, the rabbits..."""
from petkit import *

@pet
def comp_cat():
    p=Pet('comp_cat',4200)
    p.bone('hips',(0,.5,-.3));p.bone('chest',(0,.5,.12),'hips');p.bone('neck',(0,.53,.3),'chest');p.bone('head',(0,.56,.44),'neck')
    p.bone('fore*',(.085,.47,.2),'chest');p.bone('foreL*',(.095,.25,.18),'fore*');p.bone('hind*',(.085,.48,-.34),'hips');p.bone('hindL*',(.1,.26,-.47),'hind*')
    T=[(0,.55,-.46),(0,.56,-.6),(0,.54,-.74),(0,.51,-.88),(0,.5,-1.0)];p.chain('tail',T,'hips')
    p.skin(.022,1)
    p.ell('hips','coat',(0,.5,-.31),(.115,.135,.19));p.ell('chest','coat',(0,.485,-.05),(.105,.115,.24));p.ell('chest','coat',(0,.485,.16),(.11,.145,.155));p.ell('chest','breast',(0,.42,.22),(.075,.09,.09));p.ell('chest','coat',(.05,.57,.13),(.05,.05,.08),both=True)
    p.cap('neck','coat',(0,.5,.24),(0,.57,.42),.1,.082);p.ell('hips','breast',(0,.41,-.1),(.07,.05,.2))
    p.cap('fore*','coat',(.08,.46,.18),(.095,.26,.15),.068,.042);p.cap('foreL*','leg',(.095,.26,.15),(.095,.07,.2),.04,.034);p.ell('foreL*','paw',(.095,.04,.235),(.044,.036,.068));p.ell('foreL*','paw',(.118,.03,.285),(.018,.022,.022));p.ell('foreL*','paw',(.095,.03,.295),(.018,.022,.022));p.ell('foreL*','paw',(.072,.03,.285),(.018,.022,.022))
    p.cap('hind*','coat',(.075,.48,-.34),(.1,.33,-.29),.1,.062);p.cap('hind*','coat',(.1,.32,-.29),(.1,.24,-.47),.055,.037);p.cap('hindL*','leg',(.1,.24,-.47),(.1,.06,-.41),.036,.032);p.ell('hindL*','paw',(.1,.038,-.36),(.042,.035,.07));p.ell('hindL*','paw',(.12,.028,-.3),(.017,.02,.022));p.ell('hindL*','paw',(.08,.028,-.3),(.017,.02,.022));p.ell('hindL*','paw',(.1,.028,-.292),(.017,.02,.022))
    p.run('tail+','tail',T,[.036,.033,.032,.03,.024])
    p.skin(.012,.8)
    p.ell('head','face',(0,.6,.49),(.104,.096,.11));p.ell('head','face',(.055,.565,.51),(.045,.045,.06),both=True);p.ell('head','face',(.036,.633,.54),(.032,.022,.04),both=True)
    p.cap('head','face',(0,.625,.55),(0,.592,.64),.04,.024);p.ell('head','muzzle',(.024,.561,.63),(.031,.027,.036),both=True);p.ell('head','muzzle',(0,.565,.59),(.045,.035,.05));p.ell('head','chin',(0,.522,.592),(.034,.019,.052));p.brick('head','mouth',(0,.539,.63),(.05,.006,.05),soft=.005,cut=True)
    p.sheet('head','ear',[[(.022,.672,.48),(.06,.69,.5),(.1,.635,.46)],[(.04,.715,.464),(.07,.728,.475),(.108,.68,.455)],[(.086,.758,.452),(.088,.76,.453),(.093,.752,.452)]],both=True,thick=.02,bulge=-.016,step=(6,6))
    p.ball('head','eye',(.04,.612,.5),(.028,.026,.02),look=(.42,.1,1),both=True,sit=.62);p.ball('head','nose',(0,.59,.6),(.0165,.011,.011),look=(0,.1,1),sit=.45,n=10)
    for y,k in((.553,.02),(.545,0),(.538,-.025)):p.tube('head','whisker',[(.045,y+.012,.64),(.11,y+.012+k*.6,.64),(.16,y+.012+k*1.6,.62)],[.0028,.0024,.0008],4,both=True,smooth=2,cap=False)
    def one(base,under,ink,eye_,nose='c07868',ear='c89084',leg=None,paw=None,tail=None,face=None):
        c=fur(base,k=.6,under=under) if ink is None else _tabby(base,ink,under);t=fur(base,k=.5) if ink is None else bands(fur(base,k=.5),fur(ink,k=.5),7,.45,.1)
        return dict(coat=c,breast=fur(under,k=.35),leg=leg or c,paw=paw or (fur(under,k=.35) if ink is None else fur(mix(rgb(base),rgb(under),.45),k=.6)),tail=tail or t,face=face or (c if ink is None else _bars(base,ink,under)),muzzle=fur(under,k=.35),mouth='6a2420',chin=fur(under,k=.35),ear=_ear(base,ear),eye=eye(eye_,slit=.42,size=.72,iris_at=.9),nose=nose,whisker='f0f0ec')
    p.coat('silvertabby',**one('a9aaae','eceaea','2b2b30','9cc418'))
    F=fur
    p.coat('blacktabby',**one('7c7566','d8d2c6','1d1a18','a8b428',ear='8a6a60'))
    p.coat('orangetabby',**one('d08428','e8b468','8a4310','a8b428'))
    p.coat('whitekitten',**one('e8e4de','f6f2ee',None,'b8c040',nose='e09a90',ear='eeb0a6'))
    cr=one('d47f22','f2eeea',None,'b8b428');cr['coat']=_patch('cf7a1e','f0ecea',4.3,.5);cr['leg']=fur('f0ecea',k=.35);cr['face']=_patch('cf7a1e','f0ecea',5,.38);cr['tail']=bands(fur('cf7a1e',k=.5),fur('f0ecea',k=.35),2.5,.5,.1);cr['paw']=fur('d08a3a',k=.35);p.coat('cornishrex',**cr)
    sp='2a211e';si=one('b8ad98','d0c8b8',None,'58a8e8',nose='181210',ear=sp);si['leg']=fur(sp,'140e0c');si['paw']=fur('8c8070',k=.4);si['face']=_mask('b8ad98',sp);si['muzzle']=si['chin']=fur(sp);si['tail']=lambda c:mix(fur('b8ad98')(c),fur(sp)(c),sm(.05,.35,c.uv[:,1]));si['coat']=fur('b8ad98',k=.3,under='d0c8b8');p.coat('siamese',**si)
    b=one('26262a','3c3c42',None,'d8a820',nose='101010',ear='4a3c3c');b['paw']=fur('1c1c20');b['muzzle']=b['chin']=fur('2c2c32');p.coat('bombaycat',**b)
    ca=one('1c1a1c','f0ecea',None,'98c028',nose='302020',ear='4a3838');ca['coat']=_calico;ca['face']=_patch('1c1a1c','c8702a',4.2,.62);ca['paw']=fur('f2eeea',k=.35);ca['leg']=fur('1c1a1c');ca['muzzle']=fur('f0ecea',k=.35);ca['tail']=fur('1c1a1c');p.coat('calicocat',**ca)
    def lines(c,o):
        e=line(c,[(.012,.618,.6),(.022,.632,.575),(.05,.645,.565),(.085,.63,.53)],.006);t=line(c,[(.107,.03,.32),(.107,.055,.29)],.0035)+line(c,[(.083,.03,.32),(.083,.055,.29)],.0035)
        return shadeby(o,clip(e*c.m('face')*.8+t*.8+line(c,[(0,.585,.7),(0,.55,.7)],.0035)*c.m('muzzle')*.9,0,1),.8)
    p.over(lines)
    def idle(t):return both(dict(chest=(1.2*S(t),0,0),head=(-2*S(t),7*S(t*1),2*S(t*2))),wave(t,'tail',4,7,.8),wave(t,'tail',4,3,.5,0))
    p.clip('Idle',3.2,idle)
    p.clip('Run',.62,lambda t:both(trot(t,amp=34,knee=('foreL*','hindL*')),dict(root=(2.5*S(2*t),0,0,0,.018*S(2*t),0),neck=(-3*S(2*t),0,0)),wave(t,'tail',4,8,.9)))
    return p
def _tabby(base,ink,under,n=12):
    a,i=fur(base,k=.6,under=under,at=-.3),fur(ink,k=.5)
    def f(c):
        q=c.P/c.S;w=fbm(q*5+2,2);s=np.sin((q[:,2]*n+q[:,1]*1.6*abs(q[:,0]*6)+w*.9)*2*PI);k=sm(.15,.5,s+.45*sm(.52,.6,q[:,1])-1.2*sm(-.1,-.6,c.N[:,1])-.5*sm(.45,.7,fbm(q*13+8,2)));return mix(a(c),i(c),k*.93)
    return f
def _bars(base,ink,under):
    a,i=fur(base,k=.5,under=under,at=-.2),fur(ink,k=.4)
    def f(c):
        q=c.P;r=np.hypot(q[:,0]*1.1,(q[:,1]-.6)*.9);s=np.sin((q[:,2]*13+r*3+fbm(q*14)*.7)*2*PI);t=np.sin(abs(q[:,0])*150+fbm(q*20)*2);top=sm(.04,.07,q[:,1]-.6)*sm(.62,.57,q[:,2]);return mix(a(c),i(c),clip(sm(.35,.65,s)*sm(.02,.05,abs(q[:,0]))*sm(.56,.5,q[:,2])*(1-top)+top*sm(.2,.6,t),0,1)*.9)
    return f
def _patch(a,b,n,at):
    x,y=fur(a,k=.6),fur(b,k=.35);return lambda c:mix(y(c),x(c),sm(at-.04,at+.04,fbm(c.P/c.S*n+2.2,2)+.16*c.N[:,1]))
def _calico(c):
    k,w,o=fur('1c1a1c',k=.6)(c),fur('f0ecea',k=.35)(c),fur('c06a26',k=.6)(c);x=mix(k,o,sm(.55,.6,fbm(c.P/c.S*4+7.7,2)));return mix(x,w,sm(-.05,-.25,c.N[:,1]+.35*(fbm(c.P/c.S*6)-.5)))
def _mask(a,b):
    x,y=fur(a,k=.5),fur(b,k=.5);return lambda c:mix(y(c),x(c),sm(.1,.17,np.linalg.norm((c.P-V(0,.59,.6))*(1,1,.8),axis=1)))
def _ear(a,b):
    x,y=rgb(a),rgb(b)*.8;return lambda c:mix(x[None]*(.8+.4*fbm(c.P*60))[:,None],y[None],sm(.42,.25,abs(c.uv[:,0]-.5))*sm(.95,.6,c.uv[:,1])*(c.N[:,2]>.05))

