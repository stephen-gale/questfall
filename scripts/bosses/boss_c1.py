from boss_c0 import *
# Illidan: horns coiled before him, blindfold, black topknot, fel tattoos, tattered wings, breeches and fur cuffs, cloven hooves, the Warglaives
@boss('illidan')
def illidan():
    m=Mould('illidan',tris=2900,res=130);m.strict=1;taller(m,.2);r=rig(m);m.hold('upperarm.*',(0,0,-16));m.hold('lowerarm.*',(0,-10,-4))
    m.skin(.03,3.,'body');torso(m,waist=.6,seat='pants');arm(m,delt=1.05);l=leg(m,'pants',.8,hoof=None,calf=1.25,knee=.07,hock=.1)
    fist(m);hoof(m,k=1.12,h=.24)
    s=.43;C=r.H+(0,.25,.05);p=face(m,C,s,ear=(.85,.3,-.5),eyes=None,jaw=1.05,brow=1.1);m.cap('head','hair',p(.31,.12,.02),p(.3,-.12,-.0),.07*s,.05*s,both=True)
    m.ball('head','glow',p(.125,-.0,.335),V(.062,.028,.035)*s,rot=(0,22,12),both=True,n=7)
    H=[(.24,.14,.1),(.5,.02,.28),(.84,-.02,.55),(1.12,.16,.78),(1.2,.52,.85),(1.07,.9,.74),(.84,.98,.55),(.72,.8,.42),(.72,.58,.38)];m.tube('head','horn',[p(*q) for q in H],[.115*s,.125*s,.125*s,.115*s,.1*s,.08*s,.055*s,.032*s,.003],n=6,smooth=2,both=True)
    for x in(.1,.24):spike(m,'head','horn',p(x,.24,.22-x*.3),p(x*1.15,.4,.27-x*.3),.05*s,both=True)
    # his hair: a bound topknot falling behind him, loose locks at the front and sides
    m.tube('head','wrap',[p(0,.42,-.1),p(0,.62,-.16)],[.085*s,.075*s],n=7,smooth=1);m.tube('head','hair',[p(0,.58,-.1),p(0,.74,-.2),p(0,.86,-.45),p(0,.7,-.95),p(0,.25,-1.25),p(0,-.35,-1.3)],[.1*s,.19*s,.2*s,.17*s,.11*s,.004],n=7,smooth=2)
    for a,b,c_,q in(((.3,.05,.12),(.36,-.35,.2),(.26,-.75,.33),.06),((.32,.0,.02),(.5,-.3,.02),(.72,-.62,.06),.07),((.31,.05,-.1),(.5,-.35,-.2),(.95,-.55,-.15),.075),((.28,.05,-.2),(.42,-.45,-.36),(.6,-.95,-.4),.09),((.12,.05,-.32),(.2,-.45,-.46),(.22,-1.05,-.5),.1),((.3,-.1,.1),(.33,-.35,.12),(.45,-.62,.2),.045)):m.tube('head','hair',[p(*a),p(*b),p(*c_)],[q*s,q*s*1.05,.003],n=5,smooth=2,both=True)
    # bandaged forearms
    E,W=r.E,r.W
    shell(m,'lowerarm.*','wrap',E+(.03,0,0),W+(.03,0,0),.115,.09,mid=.13,rim=tatter(.93),step=(12,3),thick=.02,up=(0,1,0))
    # the rolled cloth at his waist, a green tabard edged with gold hung askew, tassets at the hips and behind
    y=r.hy+.13
    for d,q in((.045,.036),(-.03,.042)):ring(m,'hips','wrap',(0,y+d,0),.292,.225,q,wave=.006,seg=12)
    m.plate('hips','green',[(-.19,.12),(.17,.1),(.2,-.04),(.12,-.3),(.0,-.52),(-.07,-.4),(-.18,-.18)],(-.05,y-.06,.262),(8,-6,4),thick=.02,bow=.05)
    for sx in(1,-1):
        for a,w,L in((62,.1,.24),(100,.1,.2)):t=np.radians(a)*sx;m.plate('hips','green',[(-w,.1),(w,.1),(w*1.1,-L*.55),(0,-L),(-w*1.1,-L*.55)],(np.sin(t)*.31,y-.08,np.cos(t)*.245),(6,np.degrees(t),0),thick=.018)
    for x,w,L in((-.13,.075,.28),(0,.085,.36),(.13,.075,.28)):m.plate('hips','green',[(-w,.1),(w,.1),(w,-L*.7),(0,-L),(-w,-L*.7)],(x,y-.06,-.25),(-8,180-x*90,0),thick=.018)
    # fur cuffs with a leather band of gold keys, wrappings under
    h,a=l.hock,l.ankle;x=l.x;top=V(x,.5,-.1)
    shell(m,'lowerleg.*','key',(x,.5,-.0),(x,.3,-.05),.2,.225,flat=.95,thick=.02,step=(14,1));shell(m,'lowerleg.*','fur',(x,.6,.02),(x,.46,.0),.13,.235,rim=spikes(10,.7),thick=.05,step=(20,1));shell(m,'lowerleg.*','fur',(x,.345,-.045),(x,.2,-.045),.215,.25,rim=spikes(9,.55),thick=.05,step=(18,1))
    ring(m,'lowerleg.*','wrap',(x,.2,-.03),.13,.13,.035,seg=8)
    # wings
    R=m.at_('wing.l');up=lambda q:[(a,b+.2,c_) for a,b,c_ in q];ap=(.52,2.86,-.5)
    f=[[ap,(.98,3.0,-.62),(1.5,2.72,-.78),(1.95,2.1,-.92),(2.16,1.5,-1.0)],[ap,(.9,2.78,-.68),(1.3,2.35,-.86),(1.6,1.75,-1.0),(1.72,1.2,-1.06)],[ap,(.8,2.6,-.72),(1.02,2.15,-.9),(1.2,1.6,-1.02),(1.25,1.12,-1.08)],[ap,(.62,2.5,-.66),(.72,2.1,-.8),(.8,1.6,-.9),(.8,1.15,-.95)],[ap,(.36,2.35,-.42),(.28,2.0,-.42),(.3,1.6,-.5),(.36,1.25,-.6)]]
    wing(m,[up(q) for q in f],[(*R,.09),(.24,2.45,-.3,.085),(.42,2.8,-.42,.1),(.52,3.06,-.5,.125),(.62,3.1,-.54,.08)],r=.062,claws=[((.5,3.1,-.46),(.34,3.52,-.3),.055,(-.03,0,-.03)),((.6,3.12,-.52),(.78,3.44,-.42),.042,(.0,.02,0))],scal=.16,tat=.14,seg=3,low=4)
    # the Warglaives
    O=[(-.05,.1),(-.05,.3),(-.09,.55),(-.2,.86),(-.4,1.12),(-.16,1.04),(.05,.84),(.17,.6),(.2,.4),(.31,.36),(.24,.24),(.12,.16),(.09,.1)];G=r.G
    for sg in(1,-1):
        o=[(x_*.82,y_*sg*.82) for x_,y_ in O];m.plate('handslot.*','fel',[(x_*1.0+.028*(x_>-.03 or abs(y_)>.7),y_*1.02) for x_,y_ in o],G+(0,0,0),(90,0,0),thick=.012);m.plate('handslot.*','blade',o,G,(90,0,0),thick=.04,bevel=.6)
        m.tube('handslot.*','gold',[G+(0,0,sg*.09),G+(.02,0,sg*.15)],[.045,.03],n=6,smooth=1)
    m.tube('handslot.*','wrap',[G+(0,0,-.13),G+(0,0,.13)],[.03,.03],n=6,smooth=1)
    sk,dk,lt='7a6388','2a1a34','bda6c8'
    trs_=webbed('4e1c28','1a0c12','73323f')
    key_=lambda c:None
    def key(c):
        u=c.uv[:,0]*7;v=c.uv[:,1];o=skinned('2a1712','120808',pores=30)(c);x_=abs((u%1)-.5);e=np.maximum(x_/.34,abs(v-.5)/.3);sq=sm(1.06,.96,e)*sm(.56,.66,e);gap=((u%2)<1)*(v<.5)*(x_<.13)+((u%2)>=1)*(v>.5)*(x_<.13);return mix(o,rgb('b8892e')[None]*(.8+.5*fbm(c.P*30))[:,None],sq*(1-gap))
    green=lambda c:mix(plated('20462a','a8862c','0c1c10',wu=.07,wv=.07,scroll='86782a',cells=(2,2.5))(c),rgb('0c1c10')[None],0.)
    def bandage(a,b,n=5):
        p_=cloth(a,b,fold=.5);return lambda c:p_(c)*(.6+.5*sm(0,.35,abs(((c.uv[:,1]+c.uv[:,0]*.35)*n)%1-.02)))[:,None]
    m.kind(glow='glow',fel='glow')
    m.coat('illidan',skin=skinned(sk,'5d4570',pores=30,k=.35),pants=cloth('5a2630','240c12',fold=.55),hair=hair('0c0a10','2a2834'),band=flat('0a0a0c','161a16'),glow='1c9a14',fel='3aa626',horn=bone('5c4e3e','2a211a',rings=16),wrap=bandage('85715c','3c2f28'),fur=hair('a89880','e0d4bc',40),key=key,hoof=bone('3a2c26','1c1412'),green=green,claw=bone('54372c','20100e'),bone_=skinned('8a6e98','4a3558',pores=30,k=.5),mem=trs_,blade=plated('2c6038','7a9a5a','0e2414',wu=.05,wv=.04,scroll='5fd04a',cells=(1.5,5)),gold=metal('a8782c','4a2c0c'))
    m.over(flesh(m,('skin',),dk,lt));m.over(faced(m,p,s,('skin',),dk,lt,lips='5a3a58'));m.over(scalp(p,s,('skin',),'0c0a10',[(0,.17),(.05,.24),(.16,.23),(.24,.16),(.27,-.1),(.3,-.3)],back=.0))
    def band(c,col):Y=(c.P[:,1]-p(0,0,0)[1])/s;g=c.part('none')+(c.m('skin')*(abs(c.P[:,0])<.42*s));return mix(col,rgb('0b0c0c')[None]*(.7+.9*fbm(c.P*V(8,60,8)))[:,None],g*sm(.078,.066,abs(Y-.012+.0*Y)))
    m.over(band)
    def tat(c,col):
        X=abs(c.P[:,0])/r.w;Y=(c.P[:,1]-r.hy)/r.u;g=c.m('skin')*(c.P[:,1]<r.H[1]+.1);F=sm(0,.3,c.N[:,2])*g;B=sm(0,.3,-c.N[:,2])*g;d=np.zeros(len(X))
        for q,w in(([(.1,.78),(.2,.92),(.42,.86),(.62,.72),(.85,.76)],.045),([(.3,.8),(.5,.92),(.8,.98),(1.0,.9)],.04),([(.42,.86),(.3,1.02),(.22,1.12)],.035),([(.62,.72),(.55,.55),(.62,.42)],.035),([(.95,.95),(.8,1.12),(.55,1.18)],.04),([(.62,.24),(.5,.1),(.36,.0)],.04),([(.7,.3),(.62,.12)],.04)):d=np.maximum(d,ln(X,Y,q,w)*F)
        for q,w in(([(.12,1.0),(.4,.9),(.8,.98)],.045),([(.2,.6),(.45,.42),(.62,.2)],.05),([(.5,.75),(.3,.55)],.035)):d=np.maximum(d,ln(X,Y,q,w)*B)
        t=(abs(c.P[:,0])-r.S[0])/(r.E[0]-r.S[0]);a=np.arctan2(c.P[:,1]-r.S[1],c.P[:,2]);
        for q in([(.1,1.6),(.3,1.1),(.55,1.5),(.75,1.0)],[(.8,.4),(1.0,1.0),(1.1,1.8)],[(.75,2.2),(1.0,1.7)]):d=np.maximum(d,ln(t,a*.35,[(x_,y_*.35) for x_,y_ in q],.05)*g)
        d=d*sm(.25,.45,fbm(c.P*9,2)+.12);e=sm(.2,.6,d);return mix(col,rgb('1f7a2c')[None]*(.75+.6*fbm(c.P*8+4))[:,None],e*.92)
    m.over(tat);m.over(grade(m));m.fine(head=1.9);return m
