from boss_c0 import *
from boss_c3 import ringlet
# Kil'jaeden rising out of the Sunwell: great red wings hung to the ground, burning skulls on his shoulders, runed black plate
def zig(m,b,mat,at,rot,k,pts,r=.014,both=False):
    M=eul(rot);m.tube(b,mat,[V(*at)+M@(V(x,y,0)*k) for x,y in pts],r,n=3,smooth=1,cap=False,both=both,flat=.6)
RUNE=[(-.5,.35),(-.62,0),(-.3,-.25),(0,.25),(.3,-.25),(.62,0),(.5,.35)]
@boss('kiljaeden')
def kiljaeden():
    m=Mould('kiljaeden',tris=1350,res=130);m.strict=1;m.shift({'hips':(0,.2,0)});r=rig(m);m.hold('upperarm.*',(0,-14,4));m.hold('lowerarm.*',(0,-34,0));hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;L=W[0]-E[0]
    m.skin(.03,3.,'body');torso(m,waist=.56,w=1.02);arm(m,k=.86);fingers(m,'skin','claw',k=1.0,long=1.5,cl=1.5)
    m.run('hips','skin',[(.17,hy+.0,0),(.2,hy-.4,.03),(.21,.14,.03)],[.21,.215,.19],both=True)
    s=.46;C=H+(0,.27,.08);p=face(m,C,s,ear=(.42,.42,-.16),jaw=1.05,brow=1.4,nose=1.2,earw=.2,eye_r=1.25);m.ell('head','skin',p(0,.36,.0),V(.27,.27,.27)*s);m.ell('head','skin',p(0,.3,.18),V(.2,.17,.15)*s)
    m.tube('head','horn',[p(.2,.42,-.02),p(.34,.6,-.12),p(.38,.82,-.12),p(.28,.95,.02),p(.2,.9,.12)],[.1*s,.1*s,.08*s,.05*s,.004],n=6,smooth=2,both=True);spike(m,'head','horn',p(.12,.52,.12),p(.15,.72,.14),.05*s,both=True)
    for x in(.28,.2):spike(m,'head','horn',p(x,.12,.3-.2*(x>.25)),p(x*1.25,.17,.4-.2*(x>.25)),.02*s,both=True)
    for a,q in(((.12,-.4,.3),1.),((.2,-.3,.2),.8)):m.tube('head','skin',[p(*a),p(a[0]*1.25,-.65,a[2]+.2),p(a[0]*1.2,-1.0,a[2]+.3),p(a[0]*1.0,-1.45*q-.1,a[2]+.32)],[.07*s,.075*s,.055*s,.003],n=6,smooth=2,both=True)
    m.tube('head','skin',[p(0,-.44,.3),p(0,-.7,.5),p(0,-1.15,.62)],[.07*s,.07*s,.004],n=6,smooth=2)
    for x in(-.1,0,.1):spike(m,'head','steel' if x==0 else 'horn',p(x,-.56,.5),p(x*.4,-.86,.62),.07*s if x==0 else .04*s)
    # shoulders: black plate rimmed with steel, a rolled collar ending in a skull, a burning skull and horns on each
    y=S[1];k=w/.5;P=lambda a,b,c:(a*k,y+b*k,c*k)
    m.sheet('chest','plate',[[P(.2,.0,.4),P(.4,-.18,.44),P(.62,-.06,.36)],[P(.2,.2,.33),P(.46,.12,.4),P(.8,.1,.3)],[P(.22,.33,.05),P(.52,.36,.05),P(.95,.2,.02)],[P(.2,.24,-.25),P(.48,.2,-.32),P(.82,.12,-.26)],[P(.2,.05,-.32),P(.4,-.1,-.36),P(.64,-.02,-.3)]],both=True,thick=.055,step=(6,8))
    m.sheet('upperarm.*','plate',[[(S[0]+.02,y+.02,.33),(S[0]+.08,y+.3,.04),(S[0]+.02,y+.02,-.26)],[(S[0]+.3,y-.02,.27),(S[0]+.34,y+.26,.04),(S[0]+.3,y-.02,-.2)]],thick=.05,step=(8,2),rim=lambda t:.75+.25*(1-abs(t-.5)*2))
    m.tube('chest','bone',[P(.16,.12,-.3),P(.17,.36,-.12),P(.19,.33,.18),P(.23,.12,.38),P(.29,-.14,.44)],[.05,.065,.065,.06,.045],n=6,smooth=2,both=True)
    for q in(1,-1):skull(m,'chest',P(.3*q,-.2,.47),(0,.1,1),1.1);skull(m,'chest',P(.55*q,.42,.13),(.15*q,.35,1),2.5,mat='char',pit='fire')
    for q in(1,-1):
        for i,(x,z,h,b) in enumerate(((.55,.08,.52,.15),(.48,.16,.38,.1),(.62,.0,.42,.11))):
            x*=q;m.sheet('chest','flame',[[P(x-b*1.0,.5,z),P(x,.48,z),P(x+b*1.0,.5,z)],[P(x-b*.8+.02,.5+h*.5,z),P(x+.02,.5+h*.5,z+.03),P(x+b*.8,.5+h*.5,z)],[P(x-.02,.5+h,z-.02),P(x,.5+h,z-.02),P(x+.02,.5+h,z-.02)]],thick=.001,step=(3,3))
        m.ball('chest','aura',P(.55*q,.62,.1),(.2*k,.26*k,.2*k),n=6)
    for a,b,q in(((.68,.3,.22),(.98,.62,.3),.075),((.34,.34,.18),(.3,.72,.26),.07),((.62,.36,-.12),(.8,.76,-.2),.07),((.86,.15,.12),(1.22,.3,.24),.065)):spike(m,'chest','horn',P(*a),P(*b),q,n=6,bend=(.03,-.03,0),both=True)
    m.ball('chest','horn',P(.5,.14,.4),(.05,.09,.04),n=5,both=True)
    # bracers: runed black, great steel flanges at the elbow and wrist
    shell(m,'lowerarm.*','plate',W+(.02,0,0),E+(.02,0,0),w*.2,w*.3,mid=w*.25,up=(0,1,0),step=(12,2),thick=.035)
    m.sheet('lowerarm.*','steel',[[E+(.12,.12,.2),E+(.12,.2,0),E+(.12,.12,-.2)],[E+(-.08,.2,.22),E+(-.1,.32,0),E+(-.08,.2,-.22)]],thick=.05,step=(6,2),rim=lambda t:.6+.4*abs(np.cos(t*PI)));m.sheet('lowerarm.*','steel',[[W+(-.12,.1,.15),W+(-.12,.17,0),W+(-.12,.1,-.15)],[W+(.05,.13,.2),W+(.1,.2,0),W+(.05,.13,-.2)]],thick=.045,step=(6,2),rim=lambda t:.7+.3*(1-abs(t-.5)*2))
    for z,ro in((.13,(0,0,90)),(-.13,(0,180,90))):zig(m,'lowerarm.*','rune',E+(L*.55,.0,z*1.02),(0,0 if z>0 else 180,0),.16,[(-.7,.3),(-.35,-.3),(0,.3),(.35,-.3),(.7,.3)],.014)
    zig(m,'lowerarm.*','rune',E+(L*.55,.145,0),(-90,0,0),.15,[(-.7,.3),(-.35,-.3),(0,.3),(.35,-.3),(.7,.3)],.014)
    # the horned skull at his belt with fire in its jaws, two runed plates below, leather trunks, tassets on demon heads
    wr=.36;shell(m,'hips','trunks',(0,hy+.16*u,0),(0,hy-.34*u,.02),wr*.86,wr*1.2,mid=wr*1.12,flat=.8,step=(16,3),thick=.03,rim=lambda t:.72+.28*abs(np.cos(t*PI*2))**.6);ring(m,'hips','steel',(0,hy+.15*u,0),wr*.9,wr*.74,.035)
    z=wr*1.0;m.ball('hips','bone',(0,hy+.2*u,z+.02),(.15,.13,.1),n=8);m.ball('hips','fire',(0,hy+.05*u,z+.03),(.11,.11,.07),n=6);m.tube('hips','horn',[(.08,hy+.24*u,z),(.22,hy+.26*u,z+.04),(.33,hy+.36*u,z+.02)],[.055,.045,.004],n=6,smooth=2,both=True);m.ball('hips','fire',(0,hy+.23*u,z+.11),(.025,.045,.02),n=5)
    for x in(-.07,0,.07):spike(m,'hips','bone',(x,hy+.12*u,z+.09),(x,hy+.02*u,z+.1),.022)
    for i in range(2):
        yy=hy-.15*u-i*.21*u;m.plate('hips','plate',[(-.17,.1),(.17,.1),(.19,-.03),(.11,-.15),(0,-.19),(-.11,-.15),(-.19,-.03)],(0,yy,z+.05-.01*i),(-5,0,0),thick=.05);zig(m,'hips','rune',(0,yy-.03,z+.085-.01*i),(-5,0,0),.19,RUNE,.013)
    for a in(62,112):
        for q in(1,-1):
            t=np.radians(a)*q;c=V(np.sin(t)*wr*1.16,hy+.06*u,np.cos(t)*wr*.95);m.plate('hips','plate',[(-.05,0),(.05,0),(.09,-.2),(0,-.34),(-.09,-.2)],c+V(0,-.02,0),(6,np.degrees(t),0),thick=.03);zig(m,'hips','rune',c+V(np.sin(t),0,np.cos(t))*.035+V(0,-.18,0),(6,np.degrees(t),0),.09,[(-.5,.9),(.4,-.2),(0,-1.0),(-.4,-.2),(.5,.9)],.01)
            if a<90:skull(m,'hips',c+V(np.sin(t),0,np.cos(t))*.02,(np.sin(t),0,np.cos(t)),.85,mat='char')
    m.tube('chest','chain',[(.13,y+.18,.17),(.17,y-.1,.36),(.13,hy+.62*u,.35)],.02,n=3,smooth=3,both=True);m.tube('spine','chain',[(.13,hy+.62*u,.35),(.09,hy+.28*u,z)],.02,n=3,smooth=3,both=True)
    # wings
    R=m.at_('wing.l');d=y-2.04;q=lambda L_:[(a,b+d,c) for a,b,c in L_];ap=(.95,2.78,-.5)
    f=[q([ap,(1.38,2.6,-.42),(1.56,1.9,-.4),(1.55,1.1,-.45),(1.36,.28-d,-.5)]),q([ap,(1.2,2.45,-.58),(1.3,1.8,-.66),(1.24,1.1,-.75),(1.06,.42-d,-.82)]),q([ap,(1.0,2.4,-.66),(1.02,1.8,-.8),(.93,1.2,-.9),(.76,.66-d,-.95)]),q([ap,(.72,2.4,-.62),(.64,1.9,-.76),(.56,1.5,-.82),(.42,1.0-d*.5,-.86)]),q([ap,(.5,2.3,-.42),(.3,1.95,-.42),(.24,1.7,-.46),(.22,1.4,-.5)])]
    wing(m,f,[(*R,.12),(.34,2.3+d,-.32,.13),(.66,2.66+d,-.44,.15),(.95,2.78+d,-.5,.17),(1.2,2.72+d,-.5,.1)],r=.085,claws=[((.88,2.86+d,-.46),(1.24,3.36+d,-.34),.09,(-.05,.05,0)),((1.08,2.84+d,-.5),(1.4,3.08+d,-.5),.06,(0,.03,0))],claw='horn',scal=.34,tat=.22,seg=4,low=5,tipc='horn',first=1,k=1.7,tn=4)
    # the Sunwell's light he stands in
    A=np.linspace(0,2*PI,25)
    m.sheet('root','well',[[(np.sin(a)*q_,.03+.02*(q_<.9),np.cos(a)*q_) for a in A] for q_ in(.02,.7,1.5)],step=(24,3),thick=.001)
    for i in range(8):a=i*PI/4+.2;q_=.62+.12*(i%2);h=.42+.2*((i*3)%4)/3;c=V(np.sin(a)*q_,0,np.cos(a)*q_);t=V(np.cos(a),0,-np.sin(a));m.sheet('root','ray',[[c-t*.16,c,c+t*.16],[c-t*.12+(0,h*.5,0),c+(0,h*.5,0),c+t*.12+(0,h*.5,0)],[c-t*.02+(0,h,0),c+(0,h,0),c+t*.02+(0,h,0)]],step=(3,3),thick=.001)
    m.kind(glow='glow',rune='glow',fire='glow',flame='light',ray='light',well='light',aura='halo')
    sk,dk,lt='761e10','280604','b45830'
    m.coat('kiljaeden',skin=skinned(sk,'4c0c08',pores=60,k=.3),plate=plated('241c1a','6a645c','0c0806',wu=.07,wv=.09),steel=metal('4e4a44','2c2826',k=.6),bone=bone('867c64','3a3022',rings=5),char=metal('2c2420','0a0605',rust='6a4a20',k=.8),fire=lambda c:mix(rgb('e08a08')[None],rgb('ffd030')[None],fbm(c.P*22)),flame=fade(fire('c04a08','e0a030','801800'),side=.5,tip=.5),aura='3a1404',rune=flat('d89a10','b86a08'),glow='d8a010',horn=bone('86765a','2a1c14'),claw=bone('3a1214','0c0406'),trunks=leather('2e1e14','0c0704',stitch='5a4630'),chain=bands('6a645c','1a1614',n=26,at=.55),bone_=skinned('761a0c','300806',pores=50,k=.6),mem=webbed('4a1c24','1c080a','744054',n=4,edge='2a1218'),pit=flat('0a0504'),ray=fade('5a3a0c',side=.8,tip=.25),well=lambda c:rgb('6a4410')[None]*(sm(0,.35,c.uv[:,1])*sm(1,.4,c.uv[:,1])*(.6+.7*fbm(c.P*4)))[:,None])
    m.over(flesh(m,('skin',),dk,lt,legs=False));m.over(faced(m,p,s,('skin',),dk,lt,socket='1c0404',over=[([(0,.5),(.04,.36),(.02,.2)],.012,dk),([(.12,.5),(.1,.34),(.16,.2)],.012,dk)]))
    def ember(c,col):g=c.m('skin')*(c.part()==0);t=sm(.42,0,np.hypot(c.P[:,0]/1.4,c.P[:,1]-hy-.72*u))*sm(0,.5,c.N[:,2]);return mix(col,rgb('b8641c')[None],t*.55*g)
    m.over(ember);m.fine(head=1.9);return m
