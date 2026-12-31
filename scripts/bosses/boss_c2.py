from boss_c0 import *
# The dreadlords: Balnazzar and Sathrovarr (teal, purple wings), Banehollow and Anetheron (gold and brown, crimson wings), Mal'Ganis (green plate, a cowl)
def dread(name,like,mal=False,coats=()):
    m=Mould(name,like=like,tris=2100 if mal else 2200,res=130);m.strict=1;taller(m,.24,.45);r=rig(m);m.hold('upperarm.*',(0,0,-14));m.hold('lowerarm.*',(0,-12,-6));hy,S,E,W,H=r.hy,r.S,r.E,r.W,r.H
    m.skin(.03,3.,'body');torso(m,'mail',waist=.6,seat='hide',w=1.06);m.ell('chest','skin',H+(0,-.02,.03),(.15,.1,.14));arm(m,delt=1.05);l=leg(m,'hide',.92,hock=.17,knee=.12,hoof=None,calf=1.1)
    fingers(m,'skin','claw',k=1.05,long=1.3,cl=1.5);hoof(m,k=1.25,h=.27,ln_=1.15)
    for i in range(7):t=(i-3)*.75+PI;m.tube('foot.*','hide',[(l.x+np.sin(t)*.09,.33,-.05+np.cos(t)*.09),(l.x+np.sin(t)*.15,.2,-.03+np.cos(t)*.15),(l.x+np.sin(t)*.17,.06,-.02+np.cos(t)*.19)],[.05,.045,.004],n=4,smooth=1)
    s=.42;C=H+(0,.27,.06);p=face(m,C,s,ear=(.42,.62,-.12) if not mal else(.4,.3,-.2),eyes='glow',jaw=.9,brow=1.35,gaunt=1.15,earw=.2,nose=1.15)
    Hn=[(.1,.3,.15),(.3,.34,.32),(.43,.55,.45),(.41,.88,.47),(.29,1.25,.4)] if not mal else[(.14,.24,.12),(.45,.24,.22),(.66,.45,.3),(.66,.85,.3),(.5,1.22,.24)]
    m.tube('head','horn',[p(*q) for q in Hn],[.1*s,.105*s,.1*s,.075*s,.004],n=7,smooth=3,both=True)
    if mal:
        for a,b,c_,q in(((.28,.1,.05),(.36,-.3,.1),(.3,-.62,.2),.08),((.29,.1,-.1),(.4,-.35,-.05),(.42,-.72,.05),.09)):m.tube('head','fur',[p(*a),p(*b),p(*c_)],[q*s,q*1.1*s,.004],n=5,smooth=2,both=True)
        m.tube('head','skin',[p(0,-.44,.3),p(0,-.62,.33)],[.05*s,.004],n=5,smooth=1)
        shell(m,'chest','plate2',(0,S[1]+.0,-.03),(0,S[1]+.92,-.12),.33,.02,mid=.345,span=(38,322),step=(16,6),thick=.04)
    else:shell(m,'chest','plate2',(0,S[1]-.02,-.02),(0,S[1]+.42,-.1),.33,.4,span=(72,288),step=(14,3),thick=.05,rim=lambda u:.84+.16*abs(np.cos(u*PI))**2)
    # pauldrons: a broad scrolled slab with an upturned point, a second under it
    y=S[1]
    def slab(a,b,c_,mat,rim=None):m.sheet('chest',mat,[[(x,yy-dz*.62,zz) for zz,dz in((q,.3),(q*.6,.06),(0,0),(-q*.6,.06),(-q,.3))] for x,yy,q in(a,b,c_)],both=True,thick=.05,step=(8,3),rim=rim)
    slab((.44,y+.2,.23),(.68,y+.16,.23),(.92,y+.13,.17),'plate2');slab((.2,y+.25,.27),(.48,y+.3,.28),(.8,y+.5,.19),'plate2',rim=lambda u:.72+.28*abs(np.cos(u*PI*2))**.7)
    if mal:
        for z in(.12,-.12):spike(m,'chest','trim',(.72,y+.3,z),(.95,y+.62,z*1.4),.045,both=True)
    # bracers: a flared cuff with a point at the elbow, a jewel, a guard over the hand
    for sg in(0,):
        shell(m,'lowerarm.*','plate',W+(.05,0,0),E+(.02,0,0),.098,.17,mid=.14,up=(0,1,0),step=(14,3),rim=lambda u:.7+.3*abs(np.cos(u*PI))**3,thick=.035);shell(m,'hand.*','plate',W+(.02,0,0),W+(.2,0,0),.1,.13,span=(-95,95),up=(0,1,0),step=(8,2),rim=lambda u:.65+.35*sm(0,.5,.5-abs(u-.5)))
        if mal:m.ball('lowerarm.*','gem',E+(.13,.15,0),(.06,.04,.05),n=9);spike(m,'lowerarm.*','trim',E+(.06,.14,0),E+(-.16,.3,0),.04)
        else:m.ball('lowerarm.*','gem',E+(.17,.14,0),(.05,.025,.035),n=7)
    # belt, its ribbed roll behind, the banner before and behind with a skull
    ring(m,'hips','belt',(0,hy+.08,0),.27,.205,.045);m.plate('hips','plate',[(0,.13),(.12,.04),(.1,-.06),(0,-.17),(-.1,-.06),(-.12,.04)],(0,hy+.1,.225),(-6,0,0),thick=.05);m.ball('hips','gem',(0,hy+.06,.26),(.03,.05,.02),n=7)
    for z,L in((.21,.78),(-.2,.62)):
        flap(m,'cloth',hy+.02,.115,L,z,w2=.14,rim=lambda u:.93+.07*np.cos(u*PI*6));zz=z+np.sign(z)*(.055+.01);skull(m,'hips',(0,hy+.02-L*.7,zz+np.sign(z)*.01),(0,0,np.sign(z)),.72,mat='trim')
    # legs: a pointed plate on the thigh, a lesser over the knee, a flared greave
    x=l.x;K=r.K[1]
    shell(m,'upperleg.*','plate',(x+.035,r.T[1]-.02,.0),(x+.01,K+.13,.1),.2,.165,mid=.2,span=(-75,125),step=(12,3),thick=.035,rim=lambda u:.55+.45*sm(.05,.6,u));shell(m,'lowerleg.*','plate',(x,K-.12,.06),(x,K+.17,.13),.165,.175,span=(-105,105),step=(10,2),thick=.035,rim=lambda u:.6+.4*(1-abs(u-.5)*2)**1.5)
    shell(m,'lowerleg.*','plate',(x,.24,-.07),(x,K-.03,.02),.16,.22,mid=.185,span=(-140,140),step=(14,3),thick=.035,rim=lambda u:.7+.3*abs(np.cos(u*PI*2))**2)
    if mal:
        for q in(1,-1):spike(m,'lowerleg.*','trim',(x+q*.15,K+.02,.1),(x+q*.3,K+.18,.1),.04)
    # wings: like a cloak, from a hooked wrist high over his head to the ground
    R=m.at_('wing.l');d=S[1]-2.12;q=lambda L:[(a,b+d+.0,c_) for a,b,c_ in L];ap=(.2,3.2,-.36)
    f=[q([ap,(.62,3.27,-.42),(1.1,3.12,-.52),(1.5,2.72,-.6),(1.92,2.2,-.62)]),q([ap,(.6,3.18,-.55),(1.1,2.86,-.78),(1.48,2.2,-1.02),(1.52,1.25,-1.3),(1.28,.18,-1.62)]),q([ap,(.4,2.9,-.55),(.7,2.4,-.75),(.92,1.8,-.92),(1.0,1.3,-1.05),(.95,.62,-1.2)]),q([ap,(.24,2.85,-.42),(.27,2.4,-.48),(.36,1.9,-.55),(.45,1.4,-.62)])]
    wing(m,f,[(*R,.08),(.17,2.55+d,-.27,.055),(.16,2.95+d,-.33,.055),(.2,3.2+d,-.36,.08),(.32,3.24+d,-.4,.06)],r=.05,claws=[((.19,3.24+d,-.3),(.12,3.4+d,.06),.07,(.0,.1,0)),((.24,3.25+d,-.36),(.3,3.5+d,-.22),.045,(0,.02,0))],scal=.1,tat=.16,seg=5,low=5)
    if mal:
        shell(m,'wing.*','plate',(.18,3.05+d,-.34),(.21,3.32+d,-.36),.09,.13,step=(8,2),rim=spikes(3,.7));
        for i in range(6):t=i/5;m.tube('wing.*','fur',[(.32+t*.75,3.22+d-.1*t*t,-.42-.1*t),(.4+t*.8,3.36+d-.1*t*t,-.47-.1*t),(.55+t*.85,3.3+d-.24*t*t,-.62-.1*t)],[.06,.055,.004],n=4,smooth=1)
    m.kind(glow='glow',gem='glow')
    T=dict(coats)
    def suit(c):
        out=dict(skin=skinned(c['skin'],c['dk'],pores=30,k=.35),mail=metal(c['plate'],c['pd'],k=.7),hide=fur(c['hide'],c['hd'],k=.8,way=(0,1,.1)),plate=plated(c['plate'],c['trim'],c['pd'],wu=.06,wv=.09,scroll=None),plate2=plated(c['p2'],c['trim'],'0a0705',wu=.045,wv=.08,scroll=c['scroll'],cells=(4,2)),trim=metal(c['trim'],'3a3020'),belt=bands(c['trim'],c['pd'],n=16,at=.6),cloth=cloth(c['cloth'],c['cd'],trim=c['trim'],hem=.07,fold=.7),horn=bone(c['horn'],c['hod'],rings=13),claw=bone(c['claw'],'0a0a0a'),hoof=bone('4a342a','20130e'),glow=c['eye'],gem=c['gem'],pit=flat('100a06'),fur=hair('1a120e','362820'),bone_=skinned(c['bone'],c['bd'],k=.6),mem=webbed(c['mem'],c['md'],c['mt'],n=3))
        return out
    for n,c in T.items():m.coat(n,**suit(c))
    F=[([(0,1.12),(0,.05)],.8),([(.0,1.08),(.32,1.13),(.6,1.28)],1.1),([(0,.93),(.4,1.0),(.8,.9)],1),([(0,.68),(.3,.58),(.75,.66),(1.0,.9)],1.2),([(0,.38),(.3,.5),(.7,.44)],1),([(0,.26),(.35,.38),(.66,.31)],.9),([(0,.13),(.35,.24),(.64,.18)],.9),([(0,.6),(.14,.52),(.08,.42),(0,.38)],.8)]
    if mal:F=[([(0,.98),(.35,1.05),(.55,1.35)],1.3),([(0,.98),(0,.7)],1.1),([(0,.7),(.35,.6),(.8,.7),(1.0,.95)],1.2),([(0,.32),(.16,.4),(.2,.52),(.12,.6),(.05,.54),(.1,.48)],1.1),([(.24,.56),(.7,.46)],1),([(.2,.32),(.66,.33)],.9),([(0,.3),(.12,.16),(.62,.2)],1),([(0,.18),(.1,.02),(0,-.04)],1)]
    B=[([(0,.82),(.4,.7),(.9,.78)],1.3),([(0,.56),(.2,.48),(.45,.55),(.75,.5)],1),([(0,.4),(.2,.33),(.45,.4),(.7,.35)],1),([(0,.27),(.3,.2),(.65,.25)],.9),([(.1,1.06),(.9,1.08)],1)]
    for n,c in T.items():
        m.over(flesh(m,('skin',),c['dk'],c['lt'],trunk=False,k=.5),only=[n]);m.over(flesh(m,('mail',),c['pd'],c['pl'],arms=False,legs=False,k=.6),only=[n]);m.over(piped(m,'mail',F,B,c['trim'],w=.024),only=[n]);m.over(faced(m,p,s,('skin',),c['dk'],c['lt'],lips=c['lip'],socket='140c0c',k=.95,over=[([(.13,-.05),(.14,-.2)],.022,'120e12'),([(.1,-.04),(.105,-.14)],.015,'120e12')] if not mal else[([(0,.4),(0,.16)],.02,c['dk'])]),only=[n])
    m.over(grade(m,.68));m.fine(head=1.9);return m
TEAL=dict(skin='8d8290',dk='2e2434',lt='cfc6cf',lip='5a3c4c',plate='123c3c',pd='04100f',pl='3a7470',p2='1c140e',scroll='a59a72',trim='a39a78',hide='24262a',hd='0a0b0d',cloth='46245e',cd='1c0c2a',horn='25484c',hod='0c1c20',claw='22585a',eye='1f8a4a',gem='1f8a6a',bone='8d8088',bd='4a3c4a',mem='4c2a5e',md='22102e',mt='6a4484')
GOLD=dict(TEAL,skin='a08676',dk='3c2018',lt='d8c4b2',plate='4e3110',pd='140a04',pl='9a6c2a',trim='b08a4a',scroll='a88a4e',hide='34161a',hd='12070a',cloth='8a2a14',cd='34100a',horn='54432e',hod='1c140c',claw='4a2418',eye='2f8a3a',gem='3f8a3a',bone='8a7258',bd='4e3020',mem='7a1e2a',md='2c0c0e',mt='94305e')
@boss('balnazzar','banehollow','anetheron')
def balnazzar():return dread('balnazzar','dreadlord',coats=[('balnazzar',TEAL),('banehollow',GOLD),('anetheron',dict(GOLD,skin='a48a78',mem='74202a',mt='8c3060'))])
@boss('sathrovarr')
def sathrovarr():return dread('sathrovarr','sathrovarr',coats=[('sathrovarr',TEAL)])
@boss('malganis')
def malganis():return dread('malganis','malganis',mal=True,coats=[('malganis',dict(TEAL,skin='7c6a66',dk='2c1c1c',lt='b8a49c',lip='5c2e30',plate='1e3014',pd='070c05',pl='56742e',p2='1c2c14',scroll='7a8a5a',trim='8a94a0',hide='1c201c',hd='080a08',cloth='30183c',cd='100616',horn='41322a',hod='140e0c',claw='26222c',eye='1f9a50',gem='4a1a80',bone='8a7470',bd='4a3030',mem='3a2c40',md='1a1220',mt='584860'))])
