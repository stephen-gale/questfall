from boss_e3 import *
# The Qiraji's own people: Battleguard Sartura, veiled and winged, and the Prophet Skeram, robed on eight clawed legs
def knot(a,b):
    a=a*2-1;q=(b%1)*2-1;r_=np.hypot(a/.5,q/.72);w=.5*np.sin(b*PI*2);return np.maximum(sm(.3,.18,abs(r_-.85)),sm(.13,.06,abs(a-w*.5))*sm(.7,.6,abs(a)))
@boss('sarturra')
def sartura():
    m=Mould('sarturra',like='swarmguard',tris=2200,res=140);m.grain=2.3;s=m.skin;m.hold('upperarm.*',(0,0,-14));m.hold('lowerarm.*',(0,8,4))
    s(.018,1,'body')
    m.ell('chest','skin',(0,1.84,.0),(.2,.11,.12));m.ell('chest','bodice',(0,1.7,.01),(.175,.15,.125));m.ell('chest','bodice',(.075,1.71,.1),(.085,.08,.07),both=True);m.cap('spine','bodice',(0,1.62,.0),(0,1.4,.0),.125,.11);m.ell('hips','spots',(0,1.28,-.01),(.19,.14,.15))
    m.cap('chest','skin',(0,1.86,0),(0,2.05,.01),.07,.06);m.ell('chest','skin',(.19,1.87,-.0),(.075,.07,.07),both=True);m.cap('upperarm.*','skin',(.2,1.87,0),(.32,1.88,0),.062,.06)
    # full trousers, gathered at the shin
    m.ell('upperleg.*','silk',(.135,1.14,-.0),(.14,.17,.165));m.ell('hips','silk',(0,1.13,-.03),(.17,.13,.15));m.cap('upperleg.*','silk',(.145,1.14,.0),(.18,.84,.04),.13,.145);m.cap('lowerleg.*','silk',(.18,.82,.03),(.18,.6,-.02),.145,.085)
    m.cap('lowerleg.*','black',(.18,.62,-.02),(.17,.36,-.04),.055,.045)
    # hoofed feet: white plates, two dark claws
    m.tube('foot.*','whitep',[(.18,.56,-.05),(.18,.44,-.1),(.18,.33,-.06)],[.03,.055,.035],n=6,smooth=2);m.tube('foot.*','whitep',[(.18,.4,-.04),(.18,.33,.03),(.18,.26,.12)],[.05,.07,.05],n=6,smooth=2)
    for q in(-1,1):m.tube('toes.*','claw',[(.18+q*.03,.3,.07),(.18+q*.055,.25,.17),(.18+q*.055,.13,.25)],[.045,.045,.005],n=5,smooth=2)
    m.tube('foot.*','claw',[(.18,.38,-.08),(.18,.3,-.15),(.18,.22,-.17)],[.035,.028,.004],n=5,smooth=1)
    # a sash and a panel at each hip, a waistband
    m.tube('hips','sash',[(.2*np.sin(a),1.27-.02*np.cos(a),.17*np.cos(a)-.01) for a in np.linspace(0,2*PI,13)],.028,n=5,smooth=1)
    m.sheet('hips','panel',[[(.19,1.29,.1),(.215,1.3,-.0),(.19,1.29,-.1)],[(.29,1.08,.11),(.32,1.08,.0),(.29,1.08,-.1)],[(.33,.88,.04),(.345,.86,.0),(.33,.88,-.04)]],step=(4,5),thick=.02,both=True)
    m.sheet('hips','silk2',[[(-.1,1.28,.15),(0,1.28,.17),(.1,1.28,.15)],[(-.12,1.05,.19),(0,1.05,.21),(.12,1.05,.19)],[(-.07,.82,.2),(0,.76,.22),(.07,.82,.2)]],step=(5,5),thick=.015)
    # bell sleeves with a dark woven hem, green talons in them
    A=np.linspace(0,2*PI,11);cuff=lambda x,r_,dy=0:[(x,1.89+dy+r_*np.cos(a),r_*np.sin(a)) for a in A]
    m.ell('upperarm.*','silk',(.36,1.885,0),(.085,.075,.075));m.cap('upperarm.*','silk',(.36,1.885,0),(.56,1.89,0),.075,.075);m.ell('lowerarm.*','silk',(.56,1.89,0),(.075,.075,.075));m.sheet('lowerarm.*','sleeve',[cuff(.52,.07),cuff(.68,.09),cuff(.84,.125,-.01),cuff(.99,.175,-.03)],step=(12,7),thick=.02)
    for q in(-.05,0,.05):m.tube('hand.*','green',[(.86,1.86,q),(1.0,1.85,q*1.3),(1.12,1.79,q*1.2)],[.035,.034,.004],n=5,smooth=1)
    # beetle-horn shoulders, banded, curling up to black points
    m.tube('chest','green',[(.12,1.94,-.03),(.22,1.97,-.02),(.32,1.96,.0),(.42,1.97,.02),(.485,2.05,.03)],[.05,.075,.085,.085,.075],n=8,smooth=2,both=True);m.tube('chest','claw',[(.465,2.02,.03),(.505,2.12,.03),(.475,2.24,.01)],[.077,.055,.004],n=7,smooth=3,both=True)
    m.tube('chest','band',[(.27,1.965+.09*np.cos(a),-.005+.09*np.sin(a)) for a in np.linspace(0,2*PI,9)],.024,n=4,smooth=1,both=True)
    # the head: a brow and gold eyes over the veil, a silver diadem with a horn, jointed antennae, great faceted eyes at the sides
    H=V(0,2.14,.02);s(.01,.42,'head');m.ell('head','skin',H,(.085,.11,.1));m.ell('head','veil',H+(0,-.04,.03),(.08,.075,.09));m.ell('head','silver',H+(0,.06,-.02),(.1,.08,.11));m.ell('head','skin',H+(0,.015,.075),(.065,.022,.03))
    m.sheet('head','veil',[[H+(-.075,-.01,.07),H+(0,-.005,.12),H+(.075,-.01,.07)],[H+(-.085,-.08,.06),H+(0,-.08,.125),H+(.085,-.08,.06)],[H+(-.07,-.19,.07),H+(0,-.2,.13),H+(.07,-.19,.07)]],step=(6,5),thick=.015,rim=lambda u:.9+.1*abs(np.cos(u*PI*3)))
    m.ball('head','eye',H+(.036,.018,.1),(.024,.015,.015),look=(.2,0,1),both=True,n=8);m.ball('head','facet',H+(.105,.02,-.0),(.045,.06,.07),both=True,n=9)
    m.tube('head','silver',[H+(.11*np.sin(a),.06+.025*np.cos(a),.0+.12*np.cos(a)) for a in np.radians(np.linspace(-95,95,9))],.024,n=5,smooth=1)
    m.tube('head','claw',[H+(0,.08,.1),H+(0,.17,.11),H+(0,.27,.05),H+(0,.33,-.02)],[.035,.035,.022,.003],n=6,smooth=2);m.tube('head','claw',[H+(.08,.08,-.07),H+(.1,.17,-.1),H+(.05,.26,-.12)],[.035,.03,.003],n=5,smooth=2,both=True)
    for a,b_,r_ in((.09,.2,.018),(.21,.3,.014),(.31,.42,.012)):m.tube('head','whitep',[H+(.035+a*.12,a,.07-a*.1),H+(.035+b_*.12+.004,(a+b_)/2,.075-a*.1),H+(.035+b_*.12,b_,.07-b_*.1)],[r_*.7,r_,r_*.5],n=5,smooth=1,both=True)
    # four long glassy wings
    def wing(b,at,to,w,up):
        at,to=V(*at),V(*to);d=nrm(to-at);sd=nrm(np.cross(d,V(*up)));L=np.linalg.norm(to-at);R=[]
        for t,k in((0,.12),(.3,.42),(.62,.8),(.84,1.),(.94,.72),(1,.05)):R.append([at+d*L*t+sd*w*k*q for q in(-1,0,1)])
        m.sheet(b,'wing',R,step=(4,7),thick=.006,both=True)
    wing('wing.*',(.06,1.86,-.13),(.72,2.62,-1.25),.17,(0,.6,1));wing('hind.*',(.06,1.8,-.13),(.78,1.5,-1.25),.14,(0,1,.4));wing('hind.*',(.05,1.77,-.13),(.42,1.02,-1.15),.11,(.8,.6,.3))
    S_=rgb('505e8c');D=rgb('1c2240')
    silk=lambda c,k=1.:mix(D[None]*1.5,S_[None]*1.3*k,sm(.0,1.1,.5+.5*np.sin(np.arctan2(c.P[:,0]-np.sign(c.P[:,0])*.18,c.P[:,2])*4+c.P[:,1]*4+fbm(c.P*4)*3))*(.6+.6*fbm(c.P*6)))*(.85+.3*fbm(c.P*V(30,4,30),2))[:,None]*V(1.06,1,.92)
    hem=lambda c,o,v:mix(mix(o,rgb('12121c')[None],sm(.78,.8,v)),rgb('b0b0a8')[None],np.maximum(sm(.035,.018,abs(v-.79)),np.maximum(sm(.03,.015,abs(v-.985)),knot((v-.79)/.2,c.uv[:,0]*8)*sm(.79,.8,v))))
    m.coat('sarturra',skin=skinned('8c6040','4c3020',k=.3),bodice=lambda c:mix(S_[None]*.9*(.7+.5*fbm(c.P*8))[:,None],rgb('b8bcc8')[None],sm(.22,.08,abs(((c.P[:,1]*9+.9*abs(((abs(c.P[:,0])*9)%1)-.5))%1)-.5)*2)*.8),spots=lambda c:mix(rgb('9c6428')[None]*(.75+.5*fbm(c.P*8))[:,None],rgb('0c0806')[None],sm(.09,.16,cells(c.P*11,'near')*0+cells(c.P*9))*0+sm(.12,.05,abs(cells(c.P*13+4,'near')-.3))),
        silk=silk,silk2=lambda c:silk(c,1.1),sleeve=lambda c:hem(c,silk(c,1.12),c.uv[:,1]),veil=lambda c:mix(rgb('7c84a0')[None],rgb('c8ccd8')[None],sm(.2,.8,.5+.5*np.sin(c.P[:,0]*70+c.P[:,1]*14))),black=skinned('16141a','060508'),whitep=bone('c4c8d0','4c5260'),claw=bone('4c5048','0c0e10'),green=ramp((-.8,'042418'),(-.1,'0c5c3c'),(.8,'1c9460')),facet=lambda c:mix(rgb('02180e')[None],rgb('14905c')[None],sm(.0,.3,cells(c.P*70))*(.5+.6*sm(-.3,.7,c.N[:,1]))),band=lambda c:mix(rgb('14141c')[None],rgb('b0b0a8')[None],sm(.3,.6,abs(np.sin(c.uv[:,1]*PI*10)))),
        silver=metal('9098a8','3c4456'),eye=ember('ffa820','fff0a0'),sash=ramp((-1,D),(.6,S_*1.4)),panel=lambda c:mix(rgb('0a080c')[None],rgb('a8a89c')[None],sm(.86,.93,abs(c.uv[:,0]*2-1))),wing=lambda c:mix(mix(rgb('4c5450')[None],rgb('848466')[None],sm(.3,1,c.uv[:,1]))*(.7+.6*fbm(np.stack([c.uv[:,0]*8,c.uv[:,1]*3,c.P[:,0]*0],-1),2))[:,None],rgb('20241f')[None],np.maximum(sm(.9,.97,abs(c.uv[:,0]*2-1)),sm(.09,.03,abs(((c.uv[:,0]*3)%1)-.5))*.55)))
    m.lift.update(wing=.8);m.kind(eye='glow',wing='clear');m.fine(head=2.2);return m
@boss('skeramm')
def skeram():
    m=Mould('skeramm',like='mindslayer',tris=1500,res=130);m.grain=2.5;s=m.skin;m.hold('upperarm.*',(0,0,-22));m.hold('lowerarm.*',(0,0,6))
    s(.03,1,'body');m.ell('chest','robe',(0,1.6,-.0),(.26,.24,.19));m.cap('spine','robe',(0,1.5,0),(0,1.0,0),.2,.2);m.cap('chest','robe',(0,1.75,-.02),(0,1.88,.02),.17,.1)
    # the robe to the ground, torn at its hem, its front open on red
    ring=lambda y,rx,rz,z=0,n=19:[(np.sin(a)*rx*(1+.035*np.sin(a*8)),y,z+np.cos(a)*rz*(1+.035*np.sin(a*8))) for a in np.linspace(-PI,PI,n)]
    m.sheet('hips','robe',[ring(1.42,.2,.18),ring(1.05,.25,.23),ring(.6,.32,.3),ring(.1,.4,.38)],step=(20,4),thick=.001,rim=lambda u:.93+.07*abs(np.sin(u*PI*11)))
    m.sheet('hips','redp',[[(-.075,1.45,.2),(.075,1.45,.2)],[(-.1,.95,.27),(.1,.95,.27)],[(-.15,.5,.35),(.15,.5,.35)],[(-.2,.12,.415),(.2,.12,.415)]],step=(4,7),thick=.02,rim=lambda u:.93+.07*abs(np.sin(u*PI*4)))
    for x0,x1 in((.085,.16),):m.sheet('hips','trim',[[(x0,1.62,.2),(x1,1.62,.165)],[(x0+.02,1.2,.235),(x1+.03,1.2,.19)],[(x0+.05,.7,.32),(x1+.075,.7,.265)],[(x0+.085,.2,.41),(x1+.12,.2,.34)]],step=(2,9),thick=.02,both=True)
    # a mantis's jointed forelegs and spine of pale gold down the breast, an emerald at the throat
    for y,z,w in((1.62,.21,.1),(1.48,.225,.11),(1.34,.235,.105),(1.2,.25,.09)):m.tube('chest' if y>1.4 else 'spine','goldb',[(-w,y+.045,z-.03),(-w*.45,y-.015,z+.015),(0,y-.05,z+.03),(w*.45,y-.015,z+.015),(w,y+.045,z-.03)],[.012,.022,.03,.022,.012],n=5,smooth=2)
    m.tube('spine','goldb',[(0,1.66,.235),(0,1.4,.255),(0,1.1,.28),(0,.94,.31),(0,.8,.32),(.0,.68,.32)],[.016,.02,.016,.035,.03,.003],n=5,smooth=2)
    m.tube('chest','goldb',[(.07,1.68,.2),(.16,1.6,.2),(.19,1.4,.21),(.15,1.24,.25),(.17,1.05,.27)],[.02,.022,.018,.016,.003],n=5,smooth=2,both=True)
    m.ball('chest','emerald',(0,1.7,.24),(.035,.035,.025),n=9);m.tube('chest','goldb',[(.045*np.sin(a),1.7+.045*np.cos(a),.235) for a in np.linspace(0,2*PI,9)],.014,n=4,smooth=1)
    m.sheet('hips','trim',[[(np.sin(a)*.235,1.2,-.0+np.cos(a)*.215) for a in np.radians(np.linspace(100,260,7))],[(np.sin(a)*.25,1.12,-.0+np.cos(a)*.225) for a in np.radians(np.linspace(100,260,7))]],step=(8,1),thick=.02)
    # long sleeves, empty, with figured cuffs
    A=np.linspace(0,2*PI,11);cuff=lambda x,r_,dy=0:[(x,1.7+dy+r_*np.cos(a),r_*.85*np.sin(a)) for a in A]
    m.sheet('upperarm.*','robe',[cuff(.16,.11),cuff(.32,.12),cuff(.46,.125)],step=(10,2),thick=.001);m.sheet('lowerarm.*','robe',[cuff(.42,.122),cuff(.6,.13),cuff(.76,.145)],step=(10,2),thick=.001);m.sheet('lowerarm.*','trimc',[cuff(.75,.15),cuff(.9,.168)],step=(12,1),thick=.03);m.ball('lowerarm.*','pit',(.84,1.7,0),(.02,.14,.12),n=9)
    # the shell: three barbed plates down each arm, a collar, a long tail of plates behind
    def plate(b,p,R,st=(7,3),rim=None,both=True):m.sheet(b,p,R,both=both,step=st,thick=.03,rim=rim)
    barb=lambda u:.8+.2*abs(np.cos(u*PI*2.5))
    for b,x0,x1,w,y in(('upperarm.*',.1,.44,.2,1.87),('upperarm.*',.32,.64,.2,1.86),('lowerarm.*',.52,.9,.17,1.86)):plate(b,'shell',[[(x0+(x1-x0)*t,y+.03*np.sin(t*PI)-w*.9*abs(q)**1.8-(.0),w*q*(1-.45*t)*1.05) for q in(-1,-.6,0,.6,1)] for t in(0,.33,.66,1.)],rim=barb)
    m.sheet('chest','shell',[[(np.sin(a)*r_*1.25,y,-.02+np.cos(a)*r_) for a in np.radians(np.linspace(28,332,13))] for y,r_ in((1.99,.13),(1.92,.21),(1.8,.29),(1.66,.32))],step=(14,3),thick=.03,rim=lambda u:.82+.18*abs(np.cos(u*PI*5)))
    for y0,y1,w,z in((1.78,1.36,.2,-.26),(1.48,1.06,.185,-.27),(1.18,.72,.15,-.275)):m.sheet('spine' if y0<1.7 else 'chest','shell',[[(x*w,y0+(y1-y0)*t-.0,z-.05*(1-x*x)-.03*t) for x in(-1,-.5,0,.5,1)] for t in(0,.5)]+[[(x*w*.9,y0+(y1-y0)*(.72+.28*(1-abs(x))),z-.05*(1-x*x)-.04) for x in(-1,-.5,0,.5,1)]],step=(7,3),thick=.03)
    for b,x,y,z in(('upperarm.*',.2,1.88,.1),('upperarm.*',.26,1.88,-.1),('upperarm.*',.42,1.88,.09),('upperarm.*',.46,1.88,-.09),('lowerarm.*',.62,1.875,.08),('lowerarm.*',.66,1.875,-.08)):m.ball(b,'stud',(x,y-.03,z),(.045,.035,.04),n=7)
    for x,y,z in((.12,1.66,-.31),(.12,1.4,-.325),(.1,1.12,-.33),(.17,1.76,.2)):m.ball('chest' if y>1.5 else 'spine','stud',(x,y,z),(.04,.045,.03),both=True,n=7)
    # his small wrapped head, sunk in the collar; the two great feelers
    H=V(0,1.93,.13);s(.01,.4,'head');m.ell('head','wrap',H,(.085,.1,.1));m.ell('head','cowl',H+(0,.035,-.025),(.105,.1,.105));m.cap('head','cowl',H+(0,.09,.02),H+(0,.09,.09),.035,.018)
    m.ball('head','eye',H+(.038,.012,.08),(.022,.012,.014),look=(.3,0,1),both=True,n=8);m.sheet('chest','wrap',[[H+(-.09,-.02,.06),H+(0,-.02,.125),H+(.09,-.02,.06)],[H+(-.08,-.12,.07),H+(0,-.14,.14),H+(.08,-.12,.07)],[H+(-.02,-.2,.11),H+(0,-.22,.13),H+(.02,-.2,.11)]],step=(5,4),thick=.02)
    m.tube('chest','feel',[(.05,1.98,-.1),(.12,2.18,-.13),(.17,2.42,-.14)],[.028,.036,.03],n=6,smooth=1,both=True);m.tube('chest','feel',[(.165,2.4,-.14),(.36,2.2,-.12),(.56,1.98,-.1),(.62,1.78,-.1)],[.03,.028,.024,.02],n=5,smooth=1,both=True);m.tube('chest','feel',[(.615,1.8,-.1),(.72,1.3,-.08),(.86,.78,-.05)],[.02,.015,.003],n=5,smooth=2,both=True)
    # eight legs: a stalk, a horned knee, a banded shin, a black claw
    m.bone('legd.*',(.1,.62,-.18),'hips');m.bone('toed.*',(.24,.62,-.52),'legd.*');m.sway('legd.*',(5,0,0),2,.6,['Running_A'])
    m.shift({f'toe{q}.*':v for q,v in(('a',(.0,-.42,-.04)),('b',(.02,-.42,.0)),('c',(.02,-.42,-.0)))})
    for q,ang in(('a',18),('b',66),('c',112),('d',158)):
        a=np.radians(ang);o=V(np.sin(a),0,np.cos(a));P=lambda r_,y:o*r_+V(0,y,0);b1,b2=f'leg{q}.*',f'toe{q}.*';side=np.cross(o,(0,1,0))
        m.tube(b1,'stalk',[P(.2,.5),P(.34,.62),P(.52,.58)],[.05,.05,.055],n=6,smooth=1)
        m.tube(b2,'knee',[P(.5,.82),P(.53,.68),P(.56,.52)],[.005,.075,.095],n=6,flat=.9,up=side,smooth=1)
        m.tube(b2,'trimr',[P(.55,.53),P(.565,.46)],[.105,.102],n=7,smooth=1)
        m.tube(b2,'shinr',[P(.56,.48),P(.605,.38),P(.65,.25),P(.665,.16)],[.085,.115,.105,.065],n=7,smooth=1);m.tube(b2,'black',[P(.655,.22),P(.68,.12),P(.655,.0)],[.075,.052,.003],n=5,smooth=1);m.tube(b2,'black',[P(.6,.3),P(.55,.18),P(.55,.08)],[.055,.035,.003],n=5,smooth=1)
    R,Rd=rgb('54104c'),rgb('20041f')
    def shell(c):
        u,v=c.uv.T;A=np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1);n=fbm(A*9,3);o=mix(rgb('5c0c28')[None],rgb('b8485c')[None],sm(.25,.75,v+.7*(n-.5)));k=cells(A*V(13,9,13)+2.3,'near');q=abs(((u-.5)*7+2*(fbm(A*5+4)-.5)+v*2)%1-.5)*2;o=mix(o,rgb('100410')[None],np.maximum(sm(.36,.29,k+.3*(n-.5)),sm(.3,.2,q)*sm(.45,.55,fbm(A*7+9,2))));o=mix(o,rgb('d87884')[None],sm(.62,.75,n)*sm(.2,.6,v)*.6);o=mix(o,rgb('d87884')[None],sm(.05,.02,abs(v-.86))*.6);return mix(o,rgb('14040c')[None],np.maximum(sm(.93,.97,v),sm(.93,.98,abs(u*2-1))))
    tr=lambda g:lambda c:mix(rgb('0e0a0c')[None],rgb('b09860')[None],np.maximum(sm(.7,.8,abs(c.uv[:,0]*2-1)) if g else sm(.6,.72,abs(c.uv[:,1]*2-1)),knot(c.uv[:,0] if g else c.uv[:,1],(c.uv[:,1]*9 if g else c.uv[:,0]*7))))
    m.coat('skeramm',robe=lambda c:mix(Rd[None],R[None]*1.15,sm(.1,.9,.5+.5*np.sin(np.arctan2(c.P[:,0],c.P[:,2])*8+c.P[:,1]*2))*(.55+.7*fbm(c.P*6))),redp=lambda c:mix(rgb('200406')[None],rgb('780c14')[None],sm(.1,.9,.5+.5*np.sin(c.uv[:,0]*24+c.P[:,1]*3))*(.5+.8*fbm(c.P*7))),trim=tr(1),trimc=tr(0),trimr=tr(0),goldb=bone('c0ac7c','6c5428'),emerald=gem_('0c7c54'),pit=flat('0a040a'),shell=shell,stud=lambda c:mix(rgb('5c3c20')[None],rgb('d8c49c')[None],sm(-.3,.5,c.N[:,1]*.5+abs(c.N[:,2])*.6+.3)),wrap=bands('c8b898','6c5c40',n=26,way=(.2,1,0)),cowl=skinned('8c1420','2c0408'),eye=ember('ffb040'),
        feel=ramp((-1,'140a0a'),(0,'2c1814'),(1,'543428')),stalk=bands('4c3024','180c0a',n=7),knee=ramp((0,'7c2084'),(.5,'5c1460'),(1,'2c0830'),by='v'),shinr=lambda c:mix(mix(rgb('5c0c3c')[None],rgb('a81428')[None],sm(.0,.35,c.uv[:,1]))*(.75+.5*fbm(np.stack([c.uv[:,0]*12,c.uv[:,1]*3,c.uv[:,0]*0],-1),2))[:,None],rgb('1c0418')[None],sm(.6,1,c.uv[:,1])),black=bone('4c3c40','08060a'))
    m.kind(eye='glow');m.fine(head=2.);return m
