from boss_f0 import *
# Vagash the yeti: a hill of white fur, a small blue face low before its shoulders, great curling horns
@boss('vagash')
def vagash():
    m=Mould('vagash',like='yeti',tris=3400,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'hips':(0,.11,0),'upperarm.*':(.1,.0,-.02),'lowerarm.*':(.02,0,0),'wrist.*':(-.04,0,0),'head':(0,-.04,.1),'upperleg.*':(.02,.02,0),'lowerleg.*':(.02,-.05,.02),'foot.*':(.0,-.08,-.02)});m.hold('upperarm.*',(-8,0,-16))
    U,E,W=(m.at_(b) for b in('upperarm.l','lowerarm.l','wrist.l'));L,K,A=(m.at_(b) for b in('upperleg.l','lowerleg.l','foot.l'));c=m.at_('head')+V(0,.0,.04)
    s(.028,2.4,'body');m.ell('hips','skin',(0,.62,-.03),(.26,.14,.2));m.ell('spine','skin',(0,.76,.02),(.27,.2,.24));m.ell('chest','skin',(0,.98,-.0),(.29,.22,.24));m.ell('chest','skin',(.12,1.02,.14),(.14,.1,.11),both=True);m.ell('chest','skin',(.13,1.23,-.03),(.19,.16,.2),both=True)
    m.ell('upperarm.*','skin',(U[0]+.02,U[1]+.02,U[2]-.08),(.15,.16,.165));m.run('upperarm.*','skin',[(U[0]-.05,U[1]+.02,U[2]-.06),(U[0]+.12,U[1],U[2]-.03),E],[.15,.13,.105]);m.run('lowerarm.*','skin',[E,E+(.13,0,0),W],[.095,.115,.07])
    m.run('upperleg.*','skin',[(L[0]+.0,.6,.0),(L[0]+.01,.42,.03),K],[.125,.135,.105]);m.run('lowerleg.*','skin',[K,A+(0,.02,0),A+(0,-.05,.0)],[.105,.1,.115])
    hand(m,'hand.*',W+(-.02,0,0),(1,0,0),(0,-.35,1),.92,claw='claw',skin='blue',curl=.95,fat=1.55,long=.8)
    s(.03,.4,'neck');m.cap('chest','skin',(0,1.17,.02),c+(0,.0,-.04),.17,.11)
    s(.014,.8,'feet');m.ell('foot.*','skin',(A[0]+.01,.055,.03),(.125,.07,.15))
    for i in range(4):x=(i-1.5)*.066;z=.25-abs(x)*.35;m.cap('toes.*','skin',(A[0]+.02+x*.8,.045,.13),(A[0]+.02+x*1.15,.036,z),.038,.034);m.ell('toes.*','claw',(A[0]+.02+x*1.2,.038,z+.028),(.027,.024,.034))
    # the face: an ape's, dark blue, heavy brow, flat nose, a great bared mouth
    s(.013,2.0,'head');m.ell('head','blue',c+(0,.05,.0),(.105,.12,.11));m.cap('head','blue',c+(.02,.075,.1),c+(.085,.09,.06),.026,.024,both=True);m.ell('head','blue',c+(0,.03,.12),(.03,.03,.035));m.ell('head','blue',c+(.024,.018,.125),(.022,.017,.02),both=True);m.ell('head','blue',c+(0,-.03,.085),(.085,.05,.055));m.ell('head','blue',c+(0,-.115,.06),(.08,.04,.065));m.ell('head','blue',c+(.075,.0,.05),(.04,.05,.05),both=True);m.ell('head','gum',c+(0,-.068,.12),(.066,.034,.06),cut=True)
    m.ball('head','throat',c+(0,-.07,.07),(.06,.032,.045),n=7)
    for q in(1,-1):
        m.ball('head','eye',c+(q*.042,.056,.107),(.025,.018,.016),look=(q*.3,0,1),n=7);m.sheet('head','ear',[[c+(q*.095,.09,.03),c+(q*.1,.045,.05),c+(q*.095,.0,.03)],[c+(q*.15,.115,-.0),c+(q*.15,.06,.02),c+(q*.13,.01,.01)],[c+(q*.225,.145,-.05),c+(q*.225,.135,-.045),c+(q*.215,.12,-.05)]],step=(3,3),thick=.012)
        hp=[(.06,.14,.0),(.13,.17,-.0),(.23,.225,.01),(.33,.26,.02),(.42,.245,.03),(.49,.235,.03),(.55,.28,.02),(.575,.33,.01)];m.tube('head','horn',[c+V(q*x,y,z) for x,y,z in hp],[.05,.054,.05,.045,.036,.026,.015,.003],n=8,smooth=2,cap=False)
        m.tube('head','tooth',[c+(q*.045,-.095,.105),c+(q*.049,-.06,.122),c+(q*.047,-.03,.118)],[.013,.011,.002],n=5,smooth=1,cap=False)
    ar=lambda y,k,z,r:[c+(k*np.sin(a),y,z+r*np.cos(a)) for a in np.radians((-70,-35,0,35,70))]
    teeth(m,'head',ar(-.04,.06,.075,.045),(0,-1,.05),6,.026,.012,jag=.15);teeth(m,'head',ar(-.095,.055,.075,.042),(0,1,.05),5,.024,.011,jag=.15,seed=1)
    # the beard, and the long lock down his belly
    for x,y,z,l,w in((0,-.13,.1,.2,.06),(.045,-.12,.09,.18,.055),(-.045,-.12,.09,.18,.055),(.085,-.08,.06,.17,.05),(-.085,-.08,.06,.17,.05),(.1,-.02,.03,.14,.05),(-.1,-.02,.03,.14,.05)):feather(m,'head',c+(x,y,z),c+(x*1.25,y-l,z+.0),w,'beard',(x*4,.2,1),step=(2,4))
    j=m.chain('lock',[(0,.99,.27),(0,.77,.31),(0,.55,.33),(0,.39,.34)],'chest')
    for b,p,q,w in(('lock0',(0,1.03,.22),(0,.66,.31),.07),('lock1',(.015,.79,.27),(.01,.47,.335),.075),('lock2',(-.01,.63,.28),(0,.28,.335),.06)):feather(m,b,p,q,w,'lock',(0,.1,1),step=(2,4),thick=.02)
    for i in range(3):sway(m,f'lock{i}',(3,0,2),1,.5*i)
    # fur hanging in points at elbows, wrists, hem of the legs
    for b,p,t,w in(('lowerleg.*',(A[0]+.08,.2,.02),(.04,-.13,.0),.1),('lowerleg.*',(A[0],.2,.1),(0,-.12,.05),.11),('lowerleg.*',(A[0],.2,-.09),(0,-.13,-.05),.11),('lowerleg.*',(A[0]-.075,.2,.0),(-.03,-.13,0),.1)):feather(m,b,p,V(*p)+V(*t),w,'tuft',nrm(V(t[0]*.2,.3 if 'arm' in b else 0,t[2]+.02)) if 'arm' in b else (p[0]-A[0]+1e-3,.1,p[2]),step=(2,3))
    fur=lambda a,d,l,f=30,w=(0,-1,.05):(lambda c_:pelt(c_.P,w,a,d,l,f=f,g=7))
    m.coat('vagash',skin=flat('888'*2),blue=flat('345866','182c3e'),gum=flat('4a1210','200404'),throat=flat('240404'),tooth=bone('d8c49c','7a5a30'),eye=flat('c8f05a','5a9a2a'),claw=horn('a88468','5a3c2c','c8a88c'),ear=flat('34627c','142c44'),horn=banded('86684a','4a3422','a08468',8,.75),beard=fur('9cbcc4','4a7688','dcecec',60),lock=fur('98a49c','566a64','d0d6d0',50),tuft=fur('7a8a78','3c4c42','a8b4a4',34))
    def f(c_,col):
        P=c_.P;X=abs(P[:,0]);n=fbm(P*5,3);k=c_.m('skin');b=c_.m('blue');arm=sm(U[0]+.05,U[0]+.2,X)*(P[:,1]>.9);d=V(0,-1,.1)[None]*(1-arm[:,None])+np.stack([np.sign(P[:,0]),-.25+0*X,-.1+0*X],-1)*arm[:,None]
        o=pelt(P,d,'9a968c','565c54','c8c4bc',f=26,g=6);lo=pelt(P,d,'76836f','37473c','a4ae9c',f=26,g=6);w=np.maximum(sm(1.06,.7,P[:,1]+.25*(n-.5))*(1-arm)*(1-.8*spot(c_,V(.2,.52,.05),(.16,.12,.2))),sm(E[0]-.05,E[0]+.12,X)*arm*.9);o=mix(o,lo,w)
        fr=sm(.08,.16,P[:,2])*(1-arm);t=np.maximum(spot(c_,V(0,.83,.26),(.22,.15,.2)),sm(.13,.02,X)*sm(.56,.7,P[:,1])*sm(1.16,1.0,P[:,1]))*fr;o=mix(o,pelt(P,d,'3f8ea2','1c5468','86c8d0',f=26,g=6),t*.85)
        o=mix(o,pelt(P,d,'1e4460','0c2238','3a7890',f=26,g=6),np.maximum(spot(c_,V(.11,.955,.24),(.13,.055,.12)),0)*fr*.95);bl=mix(rgb('345a6c')[None],rgb('182c40')[None],n[:,None][:,0]);bl=bl*(.7+.6*fbm(P*18,3))[:,None]
        o=mix(o,bl,np.maximum(sm(W[0]-.06,W[0]+.02,X)*arm,sm(.09,.05,P[:,1]+.04*(n-.5))));o=mix(col,o,k)
        h=P-c;g=fbm(P*22,3);z=mix(rgb('2c4c60')[None],rgb('4c7e90')[None],sm(.4,.75,g));z=mix(z,rgb('0e2036')[None],np.maximum.reduce([spot(c_,c+V(.043,.054,.1),(.034,.024,.04))*.95,line(c_,[c+(.02,.1,.11),c+(.09,.11,.07)],.007)*.7,line(c_,[c+(.028,.03,.13),c+(.07,-.02,.115),c+(.085,-.08,.08)],.008)*.75,spot(c_,c+V(.018,.014,.145),(.011,.009,.02))*.95,line(c_,[c+(.0,.075,.12),c+(0,.12,.11)],.006)*.6]));z=mix(z,rgb('5a201c')[None],spot(c_,c+V(0,-.068,.12),(.078,.044,.06),False)*.6);hn=(X>.5)
        z2=mix(bl,rgb('4a8298')[None],sm(.5,.8,fbm(P*V(12,30,30),2))*.6);return mix(o,np.where(hn[:,None],z2,z),b)
    m.over(f);m.fine(head=2.0);return m
