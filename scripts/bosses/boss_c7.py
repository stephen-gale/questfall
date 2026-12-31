from boss_c0 import *
from scipy.spatial.transform import Rotation as Rot
# The satyrs, Alzzin and Terestian Illhoof (one body, two coats of fur); Mother Shahraz; what a woman of the demons is built of
def turn(X,Y):
    """the turn that lays a plate's own x along X and its y along Y"""
    X=nrm(V(*X));Y=V(*Y);Y=nrm(Y-X*(X@Y));e=Rot.from_matrix(np.stack([X,Y,np.cross(X,Y)],1)).as_euler('YXZ',degrees=True);return(e[1],e[0],e[2])
def locks(a,b,n=46,stripe=None):
    """long fur or hair on a sheet: combed from root to tip, dark between the locks"""
    a,b=rgb(a),rgb(b)
    def f(c):
        u,v=c.uv.T;q=fbm(np.stack([u*n,v*3.,u*0],-1),2);g=abs(((u*9+.25*np.sin(v*6+u*20))%1)-.5)*2;o=mix(b[None],a[None],clip(sm(.3,.7,q)*.8+sm(.2,.8,g)*.35,0,1))*(1.1-.35*v)[:,None];return o if stripe is None else mix(o,rgb(stripe)[None],sm(.55,.75,fbm(np.stack([u*16,v*7,u*0+4],-1),2))*.7)
    return f
def satyr(name,like,coats):
    m=Mould(name,like=like,tris=2700,res=130);m.strict=1;m.hold('upperarm.*',(0,0,-14));m.hold('lowerarm.*',(0,-14,4));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;L=W[0]-E[0];y=S[1]
    m.skin(.03,3.,'body');torso(m,waist=.6,w=1.05,seat='fur');arm(m,k=.95,delt=1.12);l=leg(m,'fur',.98,hock=.17,knee=.1,hoof=None,calf=1.15);m.run('lowerarm.*','skin',[E+(.05,0,0),E+(L*.6,0,0),W+(.04,0,0)],[w*.22,w*.27,w*.2])
    fingers(m,'skin','claw',k=1.4,long=1.15,cl=1.35)
    x=l.x
    # shaggy bells of fur to the ground, the hoof's grey showing through
    n_=11;A=np.linspace(0,2*PI,n_)
    m.sheet('lowerleg.*','shag',[[(x+np.sin(t)*q,yy,zz+np.cos(t)*q*k_) for t in A] for yy,q,zz,k_ in((.5,.135,-.08,1.),(.3,.18,-.02,1.05),(.13,.25,.04,1.14),(.03,.3,.08,1.18))],step=(16,4),thick=.02,rim=lambda t:.93+.07*np.cos(t*PI*16))
    m.run('lowerleg.*','hoof',[(x,.2,.02),(x,.09,.07),(x,.045,.1)],[.1,.15,.16])
    # flaps of fur at the hips, a belt of silver studs
    for q in(1,-1):m.sheet('hips','flap',[[(q*.05,hy+.13,.25),(q*.2,hy+.13,.2),(q*.3,hy+.13,.0),(q*.2,hy+.12,-.2),(q*.06,hy+.12,-.24)],[(q*.12,hy-.1,.3),(q*.33,hy-.1,.25),(q*.42,hy-.1,.0),(q*.31,hy-.1,-.24),(q*.1,hy-.1,-.29)],[(q*.2,hy-.26,.3),(q*.4,hy-.33,.26),(q*.5,hy-.33,.0),(q*.38,hy-.33,-.25),(q*.12,hy-.3,-.31)]],thick=.03,step=(8,3),rim=lambda t:.86+.14*np.cos(t*PI*10))
    ring(m,'hips','belt',(0,hy+.15,.0),w*.63,w*.5,.02,seg=16)
    for a in np.radians([0,32,-32,68,-68,115,-115,165,-165]):m.ball('hips','silver',(np.sin(a)*w*.66,hy+.15,np.cos(a)*w*.53),(.035,.045,.025),look=(np.sin(a),0,np.cos(a)),n=6)
    # an elf's head: long ears, eyebrows like feelers, hair to the shoulders and down his back, a beard to the belly
    s=.4;C=H+(0,.27,.06);p=face(m,C,s,ear=(.5,.42,-.35),jaw=.85,brow=1.15,nose=1.1,gaunt=1.1,earw=.16,eye_r=1.1);m.ell('head','hair',p(0,.2,-.1),V(.35,.34,.4)*s)
    m.tube('head','brow',[p(.05,.09,.42),p(.24,.16,.36),p(.5,.24,.3),p(.72,.3,.26)],[.035*s,.045*s,.03*s,.003],n=4,smooth=2,both=True)
    m.sheet('head','shag',[[p(-.27,-.16,.22),p(-.12,-.3,.42),p(0,-.32,.46),p(.12,-.3,.42),p(.27,-.16,.22)],[p(-.42,-.85,.3),p(-.2,-.9,.56),p(0,-.92,.62),p(.2,-.9,.56),p(.42,-.85,.3)],[p(-.42,-1.5,.3),p(-.2,-1.65,.48),p(0,-1.7,.54),p(.2,-1.65,.48),p(.42,-1.5,.3)],[p(-.1,-1.95,.3),p(-.05,-2.15,.34),p(0,-2.2,.36),p(.05,-2.15,.34),p(.1,-1.95,.3)]],thick=.07,step=(8,6),bulge=.03)
    for q in(1,-1):m.sheet('head','shag',[[p(q*.1,.36,.32),p(q*.3,.3,.2),p(q*.36,.2,-.02)],[p(q*.33,.0,.3),p(q*.42,-.05,.16),p(q*.42,-.05,-.06)],[p(q*.36,-.75,.28),p(q*.47,-.8,.14),p(q*.45,-.75,-.06)]],thick=.05,step=(4,4),rim=lambda t:.9+.1*np.cos(t*PI*6))
    m.sheet('head','shag',[[p(-.34,.2,-.2),p(-.15,.42,-.35),p(.15,.42,-.35),p(.34,.2,-.2)],[p(-.5,-.4,-.42),p(-.2,-.35,-.66),p(.2,-.35,-.66),p(.5,-.4,-.42)],[p(-.55,-1.2,-.62),p(-.2,-1.2,-.82),p(.2,-1.2,-.82),p(.55,-1.2,-.62)],[p(-.06,-2.2,-.6),p(-.02,-2.25,-.62),p(.02,-2.25,-.62),p(.06,-2.2,-.6)]],thick=.06,step=(8,6))
    m.tube('head','horn',[p(.13,.38,.0),p(.28,.8,-.12),p(.54,1.2,-.5),p(.88,1.42,-1.15),p(1.25,1.34,-2.0)],[.13*s,.135*s,.115*s,.075*s,.004],n=7,smooth=3,both=True)
    # fur on his shoulders and at the elbows, standing off
    m.sheet('chest','tuft',[[(w*.75,y+.2,.2),(w*.85,y+.27,.03),(w*.75,y+.2,-.17)],[(w*1.1,y+.17,.27),(w*1.28,y+.27,.04),(w*1.1,y+.17,-.22)],[(w*1.38,y-.03,.24),(w*1.62,y+.0,.05),(w*1.38,y-.03,-.18)]],both=True,thick=.05,step=(8,4),rim=lambda t:.78+.22*abs(np.sin(t*PI*5)))
    m.sheet('lowerarm.*','tuft',[[E+(-.06,.09,.13),E+(-.1,.14,0),E+(-.06,.09,-.13)],[E+(.14,.2,.2),E+(.14,.25,0),E+(.14,.2,-.2)],[E+(.42,.25,.24),E+(.46,.31,0),E+(.42,.25,-.24)]],thick=.05,step=(8,4),rim=lambda t:.8+.2*abs(np.sin(t*PI*5)))
    # his tail, a diamond of hair at its end
    t0=[(0,hy+.02,-.2),(.03,hy-.3,-.5),(.06,hy-.75,-.8),(.1,.36,-1.1),(.14,.3,-1.42)];m.chain('tl',t0,'hips');m.tube('tl+','skin',t0,[.085,.07,.055,.045,.035],n=6,smooth=2)
    for i in range(1,4):m.sway(f'tl{i}',(0,9,0),1,i*.7)
    e=V(*t0[4]);m.tube('tl3','shag',[e+(0,0,.03),e+(.0,.02,-.15),e+(.0,.05,-.42)],[.05,.13,.004],n=4,smooth=1)
    m.kind(glow='glow')
    for n,c in coats.items():
        m.coat(n,skin=skinned(c['skin'],c['dk'],pores=30,k=.25),fur=hair(c['fur'],c['furl']),shag=locks(c['hl'],c['hd']),tuft=locks(c['hl'],c['hd']),flap=locks(c['furl'],c['fur']),hair=hair(c['hd'],c['hl'],n=70),brow=flat(c['hl'],c['hd']),horn=bone(c['horn'],c['hod'],rings=11),hoof=bone(c['hoof'],c['hod']),claw=bone(c['claw'],'16140c'),belt=flat('161210'),silver=metal('9a9a98','3a3836'),glow=c['eye'])
        m.over(flesh(m,('skin',),c['dk'],c['lt'],k=.65),only=[n]);m.over(faced(m,p,s,('skin',),c['dk'],c['lt'],lips=c['lip'],socket=c['dk'],k=.95),only=[n])
        def limbs(k,col,c=c):
            P=k.P;ax=abs(P[:,0]);g=k.m('skin')*(P[:,1]>y-.6)*(P[:,2]>-.35);col=mix(col,rgb(c['hand'])[None]*(.7+.6*fbm(P*9))[:,None],g*sm(E[0]+.05,E[0]+.8*L,ax)*.85);f=k.m('fur');K=r.K[1];col=mix(col,rgb(c['skin'])[None]*(.6+.6*fbm(P*V(30,5,30)))[:,None],f*sm(.2,.05,abs(P[:,1]-K-.12))*sm(-.1,.3,k.N[:,2])*.7);return mix(col,rgb(c['hd'])[None]*(.4+.6*fbm(P*V(34,5,34)))[:,None],f*sm(.45,.15,P[:,1])*.7)
        m.over(limbs,only=[n])
    m.over(grade(m,.8));m.fine(head=1.9);return m
@boss('alzzin')
def alzzin():return satyr('alzzin','satyr',dict(alzzin=dict(skin='3a6c62',dk='0c2a2a',lt='7cb8a8',lip='4a7a70',fur='6a5c14',furl='948424',hl='56481a',hd='1c1808',horn='7c7644',hod='2a2410',hoof='77725a',claw='8a8464',hand='76844a',eye='a8b020')))
@boss('illhooff')
def illhooff():return satyr('illhooff','illhooff',dict(illhooff=dict(skin='8a2a1c',dk='300a08',lt='c06a58',lip='4a100c',fur='30281c',furl='4c4230',hl='32241c',hd='0e0a08',horn='3a3a36',hod='101010',hoof='5c5c5a',claw='6a6e6e',hand='94401c',eye='c0601a')))
# ---- a woman
def fem(m,s='skin',bust=1.,hip=1.,seat='skin',top='skin',k=None,waist=1.,deep=1.):
    r=rig(m);k=k or r.w/.22;hy=r.hy;v=r.u/.7;E=lambda b,a,c,q,**o:m.ell(b,a,V(c[0]*k,hy+c[1]*v,c[2]*k),V(q[0]*k,q[1]*v,q[2]*k),**o)
    E('hips',seat,(0,.02,-.01),(.225*hip,.16,.16*deep));E('hips',seat,(.1,-.03,-.08),(.12*hip,.14,.12),both=True);E('spine',s,(0,.25,.0),(.14*waist,.24,.105*deep*waist));E('chest',top,(0,.5,-.01),(.175,.2,.125));E('chest',top,(.082,.52,.105),(.092*bust,.09*bust,.085*bust),both=True)
    m.cap('chest',s,(.07*k,r.S[1]+.02,r.S[2]-.02),r.S+(0,.0,0),.07*k,.075*k,both=True);m.cap('chest',s,(0,r.S[1]-.02,r.S[2]-.01),r.H+(0,.09*k,.01),.062*k,.052*k);return r
def limbs(m,s='skin',k=1.,fore=None):
    r=rig(m);q=r.w/.22*k;m.run('upperarm.*',s,[r.S,r.S*.5+r.E*.5,r.E],[.075*q,.066*q,.052*q]);m.run('lowerarm.*',fore or s,[r.E,r.E*.7+r.W*.3,r.W],[.052*q,.056*q,.038*q])
def hand(m,s,b,at,d,dn,k,claw=None,fst=False):
    """a small hand of its own at a wrist: `d` the way the arm goes, `dn` the way its fingers curl"""
    at=V(*at);d=nrm(V(*d));dn=nrm(V(*dn));sd=np.cross(d,dn);m.ell(b,s,at+d*.05*k,(.05*k,)*3)
    for i in range(4):
        o=sd*(i-1.5)*.024*k;p=[at+d*.07*k+o,at+d*.12*k+o+dn*.01*k,at+d*(.13 if fst else .165)*k+o*1.1+dn*.045*k,at+d*(.09 if fst else .18)*k+o*1.1+dn*(.06 if fst else .09)*k];m.tube(b,s,p,[.019*k,.018*k,.015*k,.011*k],n=4,smooth=1)
        if claw and not fst:m.tube(b,claw,[p[3],p[3]+nrm(p[3]-p[2])*.05*k],[.011*k,.002],n=4,smooth=1)
    m.tube(b,s,[at+d*.02*k+sd*.03*k,at+d*.08*k+sd*.065*k+dn*.02*k,at+d*.12*k+sd*.05*k+dn*.05*k],[.02*k,.017*k,.01*k],n=4,smooth=1)
@boss('shahraz')
def shahraz():
    m=Mould('shahraz',like='shivarra',tris=2700,res=130);m.strict=1;m.hold('upperarm.*',(0,0,18));m.hold('lowerarm.*',(0,-8,0));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;y=S[1]
    m.skin(.02,3.,'body');fem(m,top='bod',seat='skirt',bust=1.12);limbs(m,'skin',1.)
    B=[('armb.*','foreb.*',m.at_('armb.l'),m.at_('foreb.l'),V(.86,1.42,.14)),('armc.*','forec.*',m.at_('armc.l'),m.at_('forec.l'),V(.5,1.0,.0))]
    for a,f_,p0,p1,p2 in B:m.run(a,'skin',[p0,p0*.5+p1*.5,p1],[.075,.064,.05]);m.run(f_,'skin',[p1,p1*.7+p2*.3,p2],[.05,.054,.036])
    for q in(1,-1):m.run('upperleg.'+'lr'[q<0],'skin',[(q*.1,hy,0),(q*.14,.6,.0)],[.1,.07]);m.run('lowerleg.'+'lr'[q<0],'skin',[(q*.14,.6,.0),(q*.16,.13,-.02)],[.06,.045]);m.ell('foot.'+'lr'[q<0],'skin',(q*.17,.05,.06),(.06,.05,.14))
    s=.33;C=H+(0,.2,.03);p=face(m,C,s,ear=(.3,.38,-.12),jaw=.72,brow=.75,nose=.75,gaunt=.8,earw=.15,eye_r=1.35);hand(m,'skin','hand.*',W,(1,0,0),(0,-1,0),.95,fst=True)
    hand(m,'skin','foreb.*',B[0][4],B[0][4]-B[0][3],(0,-.3,1),.95,'claw');hand(m,'skin','forec.*',B[1][4],B[1][4]-B[1][3],(0,.2,1),.95,fst=True)
    # bracers: black gauntlets, a crescent of gold standing off each, a red cuff
    def brace(b,p1,p2,out):
        p1,p2,out=V(*p1),V(*p2),nrm(V(*out));d=nrm(p2-p1);shell(m,b,'plate',p1*.05+p2*.95,p1*.9+p2*.1,.05,.082,mid=.074,up=out,step=(10,2),thick=.02);shell(m,b,'red',p1*.02+p2*.98,p1*.25+p2*.75,.052,.066,up=out,step=(8,1),thick=.018)
        m.plate(b,'cres',[(-.2,.0),(-.13,-.02),(.08,-.02),(.17,.0),(.14,.07),(.02,.11),(-.12,.09)],(p1*.55+p2*.45)+out*.075,turn(d,out),thick=.03)
    brace('lowerarm.*',E,W,(0,1,0));brace('foreb.*',B[0][3],B[0][4],(.6,.8,0));brace('forec.*',B[1][3],B[1][4],(.95,.25,0));shell(m,'upperarm.*','plate',S*.35+E*.65,S+(-.02,0,0),.078,.105,up=(0,1,0),step=(10,2),thick=.02,rim=lambda t:.8+.2*abs(np.cos(t*PI)))
    # pauldrons: a swept bowl edged in gold, a spiked sun on it
    for q in(1,-1):
        P=lambda x,yy,z:(q*x,y+yy,z)
        m.sheet('chest','pad',[[P(.13,.05,.2),P(.12,.2,.12),P(.12,.24,-.04),P(.13,.12,-.18)],[P(.27,.02,.22),P(.28,.14,.13),P(.28,.18,-.05),P(.27,.08,-.22)],[P(.44,.0,.17),P(.5,.08,.09),P(.5,.1,-.06),P(.44,.03,-.18)]],thick=.05,step=(8,4))
        A=[];n=7
        for i in range(n):t=np.radians(-35+i*32);A+=[(np.cos(t-.13)*.12,np.sin(t-.13)*.12),(np.cos(t+.1)*.19,np.sin(t+.1)*.19),(np.cos(t+.2)*.12,np.sin(t+.2)*.12)]
        m.plate('chest','sun',[(a*q,b) for a,b in A+[(-.12,.02),(-.05,-.12),(.05,-.12)]],P(.4,.24,-.05),(8,-14*q,-22*q),thick=.04)
        m.sheet('chest','pad',[[P(.1,.05,.16),P(.1,.1,.0),P(.1,.05,-.16)],[P(.15,.28,.15),P(.17,.33,.0),P(.15,.28,-.16)]],thick=.035,step=(6,2),rim=lambda t:.8+.2*abs(np.cos(t*PI)))
    # the crown: a black and gold cap, horned plumes at each side, two prongs between, violet light behind
    h=[(.0,-.02),(.13,-.02),(.17,.07),(.24,.12),(.35,.1),(.3,.16),(.33,.24),(.45,.27),(.55,.34),(.6,.47),(.56,.62),(.47,.6),(.4,.7),(.33,.62),(.27,.66),(.32,.52),(.32,.42),(.24,.32),(.14,.29),(.115,.33),(.13,.43),(.1,.52),(.045,.6),(.075,.48),(.05,.37),(.0,.3)]
    m.ball('head','plate',p(0,.24,-.02),V(.46,.42,.5)*s,n=10);m.plate('head','crown',h+[(-a,b) for a,b in h[-2:0:-1]],p(0,.25,.36),(-7,0,0),thick=.09,bow=.12,bevel=.4);m.sheet('head','vio',[[p(-.42,.25,.05),p(0,.3,-.5),p(.42,.25,.05)],[p(-.75,.95,.05),p(0,.9,-.4),p(.75,.95,.05)],[p(-.5,1.3,.18),p(0,1.15,.1),p(.5,1.3,.18)]],thick=.03,step=(6,4));m.sheet('head','vio',[[p(-.28,.1,-.3),p(0,.1,-.48),p(.28,.1,-.3)],[p(-.16,-.65,-.22),p(0,-.68,-.32),p(.16,-.65,-.22)]],thick=.03,step=(4,2))
    for z_,w_ in((-.1,.8),(-.3,.55)):m.sheet('head','flame',[[p(-w_*.6,.7,z_),p(0,.7,z_),p(w_*.6,.7,z_)],[p(-w_,1.4,z_),p(0,1.4,z_),p(w_,1.4,z_)],[p(-.1,2.5,z_),p(0,2.6,z_),p(.1,2.5,z_)]],thick=.001,step=(4,4))
    # her skirts: a long bell open before and behind over a red panel, golden clasps low on it
    A=np.linspace(-PI,PI,17);m.sheet('hips','robe',[[(np.sin(t)*a,yy,np.cos(t)*b-.03*(1-yy)) for t in A] for yy,a,b in((hy+.13,.185,.15),(hy-.05,.275,.235),(.75,.34,.31),(.35,.41,.4),(.06,.46,.47))],step=(20,6),thick=.02)
    for q,z in((1,.0),(-1,.0)):
        m.sheet('hips','panel',[[(x_,yy,q*zz-.03*(1-yy)) for x_ in(-ww,-ww*.4,ww*.4,ww)] for yy,zz,ww in((hy+.06,.205,.06),(hy-.15,.29,.09),(.75,.34,.1),(.4,.415,.1))],step=(4,5),thick=.02)
        O=[(0,-.09),(.07,-.07),(.12,.0),(.115,.09),(.07,.15),(.085,.06),(.05,.0),(.015,-.0),(0,.03)];m.plate('hips','gold',O+[(-a,b) for a,b in O[-2:0:-1]],(0,.42,q*.435-.02),(0,0 if q>0 else 180,0),thick=.03)
    ring(m,'hips','gold',(0,hy+.13,0),.19,.15,.02,seg=14);O=[(0,-.07),(.05,-.02),(.12,.05),(.05,.05),(0,.09)];m.plate('hips','gold',O+[(-a,b) for a,b in O[-2:0:-1]],(0,hy+.09,.19),(-12,0,0),thick=.035)
    for i in range(11):
        t=(i-5)*.5
        if abs(t)<.25:continue
        yy=hy-.2-.07*np.sin(i*2.);q=.285;m.tube('hips','gold',[(np.sin(t)*q,yy+.05,np.cos(t)*q*.9),(np.sin(t)*q*1.05,yy-.05,np.cos(t)*q*.95)],[.02,.004],n=4,smooth=1)
    # four golden scimitars, hooked at the end; a violet gem on each pommel
    def blade(b,at,fw,up,k=1.):
        at,fw,up=V(*at),nrm(V(*fw)),V(*up);up=nrm(up-fw*(up@fw));T=turn(fw,up);O=[(.13,-.045),(.4,-.06),(.68,-.05),(.84,-.17),(.88,-.05),(.98,.04),(1.02,.2),(.98,.36),(.9,.19),(.8,.08),(.62,.045),(.4,.03),(.13,.05)]
        m.plate(b,'blade',[(a*k,c_*k) for a,c_ in O],at,T,thick=.032,bevel=.55);m.tube(b,'grip',[at-fw*.14*k,at+fw*.12*k],[.02,.02],n=5,smooth=1);m.tube(b,'gem',[at-fw*.12*k,at-fw*.17*k,at-fw*.25*k],[.018,.03,.002],n=5,smooth=1)
        m.plate(b,'gold',[(a*k,c_*k) for a,c_ in((.1,.09),(.17,.08),(.16,-.08),(.12,-.14),(.0,-.17),(-.12,-.12),(-.02,-.13),(.0,-.2),(.04,-.14),(.09,-.12),(.1,-.18),(.13,-.11),(.09,-.05))],at,T,thick=.04)
    for q in(1,-1):
        bn='lr'[q<0];X=lambda v:V(v[0]*q,v[1],v[2]);blade('handslot.'+bn,X(r.G+(-.02,.02,0)),(0,.05,1),(-q,0,0));a=X(B[1][4]+nrm(B[1][4]-B[1][3])*.1);blade('forec.'+bn,a,(.25*q,-.1,1),(0,1,.1))
    m.kind(glow='glow',gem='glow',flame='light')
    G='7a5a20';Bk='201a18'
    def robe(c):
        u,v=c.uv.T;a=abs(u-.5)*2;q=fbm(c.P*V(12,3,12)+3,3);blk=rgb('1c1816')[None]*(.6+.9*q)[:,None];red_=rgb('380a08')[None]*(.5+1.*q)[:,None];g=rgb('6e521e')[None]*(.6+.7*fbm(c.P*30))[:,None]
        e=.2+.12*sm(.35,1,v);o=mix(blk,red_,sm(.02,-.0,a-e-.05*sm(.5,1,v)));o=mix(o,red_,sm(.42,.4,v+.05*np.cos(a*9)));o=mix(o,g,sm(.02,.008,abs(a-e-.05*sm(.5,1,v)))*sm(.4,.42,v));net=np.minimum(abs(((a*5+v*7)%1)-.5),abs(((a*5-v*7)%1)-.5));o=mix(o,g,sm(.05,.02,net)*sm(.34,.3,v)*.9);w_=curls(a*2.2+.2,v*4.4-3.2);o=mix(o,g,w_*(v>.72)*(v<.93)*(a>.42)*.9);o=mix(o,red_,sm(.93,.94,v));return mix(o,g,np.maximum(sm(.012,.005,abs(v-.935)),sm(.98,.985,v)))
    pl=plated(Bk,G,'070504',wu=.07,wv=.1,scroll='6e5220',cells=(2,1.4),k=.6)
    def crown(c):
        x,y_=c.uv.T;X=abs(x-.5)*2;f=metal('6a4e20','20140a',k=.8)(c);b=rgb('1c1614')[None]*(.6+.8*fbm(c.P*22))[:,None];front=sm(-.2,.2,c.N[:,2]);ins=np.maximum(sm(.1,.13,y_)*sm(.44,.4,y_)*sm(.46,.42,X),sm(.68,.72,X)*sm(.5,.54,y_)*sm(.93,.9,X)*sm(.92,.88,y_));o=mix(f,b,ins);o=mix(o,f,np.maximum.reduce([ln(X,y_,[(0,.2),(.2,.22),(.42,.3)],.012),ln(X,y_,[(.0,.15),(.4,.17)],.01),curls(X*3+.35,y_*6-.9)*(y_<.42)*(X>.12),ln(X,y_,[(.0,.24),(0,.4)],.02),ln(X,y_,[(.08,.26),(.09,.4)],.012)])*ins);back=mix(rgb('5a3a78')[None],rgb('8a6ab0')[None],fbm(c.P*8))*(.8+.3*y_)[:,None];return mix(back,o,front)
    def bod(c):
        P=c.P;X=abs(P[:,0])/w;Y=(P[:,1]-hy)/u;o=rgb('201a1a')[None]*(.6+.9*fbm(P*V(30,14,30)))[:,None];sk_=skinned('8a7a80','3a2c34',k=.2)(c);cut=sm(.03,-.03,Y-.86+.0)*1.;low=sm(.0,.05,X*1.1-(.98-Y)*1.2+0)*0;v_=sm(.05,.0,X*.9-(Y-.62)*1.05)*(P[:,2]>0);top=sm(.86,.9,Y+.1*X);o=mix(o,sk_,np.maximum(v_,top));o=mix(o,rgb('8a6826')[None],np.maximum(ln(X,Y,[(0,.62),(.24,.86),(.5,.9),(.9,.84)],.018),ln(X,Y,[(0,.6),(.18,.5),(.5,.44),(.8,.5)],.014))*(P[:,2]>0));return o
    def mid(c,col):
        P=c.P;g=c.m('skin')*(P[:,1]<hy+.52*u)*(P[:,1]>hy)*(abs(P[:,0])<w*.95);X=abs(P[:,0])/w;Y=(P[:,1]-hy)/u;o=mix(col,rgb('201a1a')[None]*(.6+.9*fbm(P*22))[:,None],g*np.where(P[:,2]>0,np.maximum(sm(.38,.42,Y+.1*X),sm(.3,.36,X+.1*(Y-.2))),sm(1.,.9,Y)));return mix(o,rgb('8a6826')[None],g*np.where(P[:,2]>0,np.maximum(ln(X,Y,[(0,.4),(.2,.38),(.32,.26),(.36,.02)],.016),ln(X,Y,[(0,.52),(.2,.6),(.3,.56),(.1,.44)],.016)),0))
    m.coat('shahraz',skin=skinned('8a7a80','3a2c34',pores=40,k=.2),bod=bod,skirt=flat('4c0f0a'),robe=robe,panel=cloth('4c100a','200604',trim=G,hem=.05,fold=.8),plate=pl,pad=plated(Bk,'6c501e','070504',wu=.07,wv=.13,scroll='7c5c22',cells=(2.5,2),k=.6),sun=metal('6a4e1e','140e08',k=.9),cres=plated('241c14','6c501e','0a0705',wu=.1,wv=.18),red=plated('4a100c','6a4c1c','140404',wu=0,wv=.12),gold=metal('6c501e','2c1c08',k=.7),blade=lambda c:mix(metal('946e2a','46300e',k=.7)(c),rgb('4a300e')[None],curls(c.uv[:,0]*8,c.uv[:,1]*5-1.2)*sm(.2,.25,c.uv[:,0])*sm(.72,.68,c.uv[:,0])*(c.uv[:,1]<.45)*.7),grip=bands('1c1412','4a3418',n=8),gem='8a50c8',glow='b890e8',claw=bone('4a3440','1a1018'),crown=crown,vio=skinned('5c3c7c','2c1840',k=.4),flame=fade(fire('5a30a0','8a68d0','281060'),side=.7,tip=.5))
    m.over(mid);m.over(flesh(m,('skin',),'3a2a34','b8a8ac',lines=False,trunk=False,legs=False));m.over(faced(m,p,s,('skin',),'2c1e28','b0a0a6',lips='4a1c24',socket='1c1420',k=.8,age=.4,over=[([(.0,.05),(.14,.1),(.3,.1)],.016,'14100e'),([(.04,-.08),(.2,-.07),(.33,-.02)],.012,'14100e')]))
    m.fine(head=2.);return m
