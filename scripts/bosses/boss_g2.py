from boss_g1 import *
from boss_g1 import _T_
# ---- Icecrown's own: Lord Marrowgar, all bone and cold light
def longbone(m,b,a,e,r,p='bone',n=6,both=False,knob=1.7,s=2):
    """a long bone: its shaft waisted, its ends knuckled"""
    a,e=V(*a),V(*e);d=e-a;m.tube(b,p,[a,a+d*.1,a+d*.3,a+d*.68,a+d*.9,e],[r*knob*.7,r*knob,r*.95,r*.9,r*knob*.95,r*knob*.6],n,smooth=1,both=both)
def spikes(m,b,l,p='spike',n=4,both=False,s=1):
    for at,to,r in l:at,to=V(*at),V(*to);m.tube(b,p,[at-(to-at)*.12,at+(to-at)*.5+V(0,.0,0),to],[r,r*.6,.003],n,smooth=s,both=both)
def swirl_light(a,b,bands=5,k=1.):
    """a whirl of light, for a lathe drawn as `light`: streaks wound round it, gone at its top and foot"""
    a,b=rgb(a),rgb(b)
    def f(c):
        u,v=c.uv.T;th=np.arctan2(c.P[:,0],c.P[:,2]);n=fbm(np.stack([np.cos(th+v*5)*1.6,np.sin(th+v*5)*1.6,v*bands*1.6],-1)+3,3);w=sm(.42,.66,n);return mix(a[None],b[None],w)*(w*sm(0,.18,v)*sm(1,.75,v)*k)[:,None]
    return f
@boss('marrowgar')
def marrowgar():
    m=Mould('marrowgar',tris=1900,tex=1024,res=110)
    pose(m,{'hips':((0,1,0),(0,0,1)),'spine':((0,1,.12),(0,0,1)),'chest':((0,1,.12),(0,0,1)),'head':((0,1,.1),(0,0,1)),'upperarm.l':(.3,-.9,.25),'lowerarm.l':(-.62,-.28,.72),'hand.l':((-.4,-.3,.85),(-.15,-.95,-.3)),'upperarm.r':(-.4,-.88,.15),'lowerarm.r':(.05,-.35,.9),'hand.r':((.1,-.25,.95),(0,.95,.25))})
    # four skulls: one above, one each side, one low in front
    sk=[('head',V(0,2.1,.24),.2,(0,1),8),('chest',V(.36,1.84,.42),.185,(1,4),6),('chest',V(-.36,1.84,.42),.185,(1,4),6),('chest',V(.0,1.5,.62),.2,(1,4),10)]
    for i,(b,C,k,fg,tl) in enumerate(sk):
        m.skin(.014,.8,'head');yaw=(0,24,-24,0)[i];n0=len(m.hard);T=skull(m,C,k,b=b,tilt=tl,fangs=fg,eyes=None);Ry=eul((0,yaw,0))
        for sx in(1,-1):m.ball(b,'soul',T(sx*.27,-.0,.58),.2*k,n=6);m.tube(b,'glint',[T(sx*.1,.03,.78),T(sx*.27,.0,.86),T(sx*.44,.1,.72)],[.04*k,.1*k,.02*k],4,smooth=1)
        spikes(m,b,[(T(x,.85,z),T(x*1.35,1.15+.25*(z<0),z-.35),.07*k) for x,z in((0,.1),(.3,.0),(-.3,.0),(.18,-.5),(-.18,-.5))]+[(T(sx*.62,-.1,.1),T(sx*1.0,.05,-.15),.08*k) for sx in(1,-1)],n=4)
        if yaw:
            for h in m.hard[n0:]:h['v']=(h['v']-C)@Ry.T+C;h['n']=h['n']@Ry.T
            for q in m.groups[-1]['l']:
                for a in('c','a','b'):
                    if a in q:q[a]=Ry@(q[a]-C)+C
                if 'R' in q:q['R']=Ry@q['R']
    # his great cage of ribs, the cold light in it, the spine and its fan of black spikes
    for i in range(6):
        y=1.92-i*.135;W=(.36,.46,.5,.48,.42,.33)[i];D=W*.95
        a=[(np.sin(q)*W,y-.13*np.sin(q*.5)**2-.03*i*np.sin(q),.08-np.cos(q)*D) for q in np.linspace(.1,PI-(.22 if i<4 else .5),7)];m.tube('chest','rib',a,[.035,.045,.048,.045,.04,.034,.012],5,.7,smooth=1,both=True)
    m.ball('chest','aura',(0,1.6,.1),(.5,.5,.48),n=12);m.lathe('chest','soulfire',[(.0,1.22),(.2,1.3),(.3,1.55),(.24,1.8),(0,1.98)],(0,0,.08),n=10)
    vertebrae(m,[(0,1.0,-.12),(0,1.15,-.22),(0,1.35,-.33)],.075,4,'spine',barbs=.2);vertebrae(m,[(0,1.35,-.33),(0,1.7,-.4),(0,2.0,-.28),(0,2.12,-.02)],.085,7,'chest',barbs=.1)
    for x,h,z in((0,.72,-.3),(.12,.7,-.3),(.24,.62,-.28),(.36,.5,-.22),(.46,.34,-.14)):
        for s_ in((1,-1) if x else (1,)):m.tube('chest','spike',[(s_*x*.6,1.9-.1*x,z),(s_*x*1.1,1.98+h*.4,z-.2),(s_*x*1.35,2.0+h*.95,z-.16)],[.045,.034,.004],5,smooth=2)
    for y,z,l in((1.75,-.42,.34),(1.55,-.42,.3),(1.36,-.36,.24)):spikes(m,'chest',[((0,y,z),(0,y+.16,z-l),.05)])
    m.sheet('chest','bone',[[(.1,1.98,-.25),(.3,2.0,-.2),(.46,1.94,-.08)],[(.14,1.75,-.36),(.32,1.76,-.33),(.46,1.76,-.2)],[(.22,1.5,-.38),(.28,1.5,-.36),(.33,1.5,-.31)]],both=True,step=(5,4),thick=.05)
    longbone(m,'chest',(.06,2.0,.2),(.42,1.86,.05),.032,both=True)
    # a pelvis, a last tail of spine lost in the whirl
    m.sheet('hips','bone',[[(.08,1.12,-.08),(.26,1.2,-.1),(.42,1.14,.02),(.4,1.06,.16)],[(.06,1.0,.0),(.2,1.0,.0),(.32,.98,.06),(.32,.95,.14)],[(.04,.86,.08),(.1,.84,.1),(.16,.85,.13),(.18,.88,.16)]],both=True,step=(6,4),thick=.05);m.sheet('hips','bone',[[(-.14,1.02,.1),(0,1.08,.18),(.14,1.02,.1)],[(-.05,.86,.14),(0,.82,.18),(.05,.86,.14)]],step=(4,3),thick=.05)
    spikes(m,'hips',[((s_*.4,1.12,.04),(s_*.62,1.22,.0),.045) for s_ in(1,-1)]);vertebrae(m,[(0,1.04,-.06),(0,.8,-.02),(0,.5,-.03)],(.07,.04),5,'hips',barbs=.08)
    m.bone('whirl',(0,0,0),'root');m.sway('whirl',(0,70,0),1)
    for i,(k,y0,y1) in enumerate(((1.,.02,.92),(.8,.05,1.0),(.55,.1,.85))):m.lathe('whirl','whirl',[(1.0*k,y0),(.98*k,y0+.12),(.74*k,y0+.34),(.62*k,(y0+y1)/2),(.5*k,y1-.18),(.3*k,y1)],n=18,squash=(1,.92))
    for i in range(5):a=i*1.26;m.tube('whirl','eddy',[(np.sin(a+t*2.2)*(1.02-.42*t+.06*i%.1),.06+t*.75,np.cos(a+t*2.2)*(1.0-.42*t)) for t in np.linspace(0,1,7)],[.004,.03,.05,.055,.045,.03,.004],4,.5,smooth=1)
    # arms, and the axe of bone they hold
    longbone(m,'upperarm.*',(.36,1.7,.02),(.79,1.71,.01),.045);longbone(m,'lowerarm.*',(.79,1.74,.0),(1.22,1.72,.01),.034);longbone(m,'lowerarm.*',(.8,1.67,.04),(1.22,1.68,.03),.03);spikes(m,'lowerarm.*',[((.79,1.74,-.02),(.68,1.8,-.16),.05)])
    m.ball('hand.*','bone',(1.38,1.7,.02),(.1,.05,.1),n=8)
    for i in range(4):z=(i-1.5)*.062+.02;m.tube('hand.*','bone',[(1.45,1.72,z),(1.57,1.7,z),(1.6,1.6,z),(1.52,1.53,z)],[.03,.034,.03,.016],5,smooth=1)
    m.tube('hand.*','bone',[(1.38,1.68,.1),(1.42,1.6,.14),(1.5,1.55,.12)],[.03,.028,.012],5,smooth=1)
    h='hand.r';X,Y=-1.54,1.62;longbone(m,h,(X,Y,-.95),(X,Y,1.15),.05,knob=1.75);m.ball(h,'bone',(X,Y+.07,-1.0),.085,n=7);m.ball(h,'bone',(X,Y-.07,-1.0),.085,n=7)
    for z in(.62,.72):m.tube(h,'spike',round_(.075,0,7) and [(X+np.cos(a)*.08,Y+np.sin(a)*.08,z) for a in np.linspace(0,2*PI,7)],.03,4,smooth=1,cap=False)
    for i in range(6):  # (the blade: ribs fanned from the haft down to an edge of bone)
        z=.7+i*.075;t=(i-2.5)/2.5;m.tube(h,'rib',[(X,Y,z),(X,Y+.22,.92+t*.32),(X,Y+.46,.9+t*.5),(X,Y+.8-.16*t*t,.86+t*.66)],[.035,.045,.036,.028],5,.6,smooth=1,up=(1,0,0))
    O=[(-.72,.5),(-.4,.66),(0,.72),(.4,.68),(.78,.48),(.6,.72),(.25,.9),(-.2,.9),(-.55,.74)];m.plate(h,'edge',[(z,y) for z,y in O],(X,Y,.86),(0,-90,0),thick=.05,bevel=.45)
    for z,l,k in((.62,.42,-.1),(.82,.5,.06),(1.02,.44,.2),(1.16,.3,.3)):m.tube(h,'edge',[(X,Y,z),(X,Y-l*.55,z+k*.4),(X,Y-l,z+k*1.5)],[.06,.075,.004],5,.35,smooth=2,up=(1,0,0))
    m.tube(h,'edge',[(X,Y,1.1),(X,Y-.05,1.35),(X,Y-.02,1.62)],[.055,.05,.003],5,smooth=1);m.ball(h,'glare2',(X,Y+.3,.9),(.16,.5,.55),n=10)
    # four scythe-limbs from his back
    for u,(p0,p1,p2,tip,bend,k) in{'u':((.16,1.79,-.08),(.75,2.2,.01),(1.5,2.27,.17),(2.2,1.2,.3),(2.08,2.1,.22),1.),'d':((.2,1.48,-.07),(.72,1.71,.13),(1.3,1.61,.26),(1.78,.6,.5),(1.72,1.42,.4),.88)}.items():
        p0,p1,p2,tip,bend=map(lambda q:V(*q),(p0,p1,p2,tip,bend));p0=V(.12,p0[1],-.34)
        longbone(m,f'{u}0.*',p0,p1,.065*k,n=6);longbone(m,f'{u}1.*',p1,p2,.06*k,n=6);spikes(m,f'{u}0.*',[(p1,p1+V(.04,.32,-.02),.06*k),(p1,p1+V(.08,.1,-.28),.05*k),(p0*.5+p1*.5,p0*.5+p1*.5+V(-.05,.2,-.06),.04*k)],'horn');spikes(m,f'{u}1.*',[(p1*.6+p2*.4,p1*.6+p2*.4+V(-.06,.22,0),.045*k),(p2,p2+V(.0,.16,-.24),.05*k)],'horn')
        m.tube(f'{u}2.*','blade',[p2-V(.06,-.02,0),p2+(bend-p2)*.35+V(0,.05,0),p2+(bend-p2)*.8,(bend+tip)/2+V(.05,.08,0),tip],[.07*k,.15*k,.17*k,.12*k,.004],7,.45,smooth=2,up=(0,.15,1))
        spikes(m,f'{u}2.*',[(p2+(bend-p2)*.3+V(0,.1,0),p2+(bend-p2)*.25+V(.02,.42*k,-.02),.075*k),(bend+V(-.12,.0,0),bend+V(.12,.24*k,-.02),.07*k),((bend+tip)/2+V(.07,.18,0),(bend+tip)/2+V(.24,.22,0),.055*k),((bend+tip)/2+V(-.06,.2,0),(bend+tip)/2+V(-.2,.02,0),.05*k)],'horn')
    bw=bonewhite('485c60','10191d')
    m.coat('marrowgar',bone=bw,rib=bonewhite('5a8a8c','10282c'),blade=scythe('3e5054','0e1619'),horn=bone('28302f','55625e'),spike=bone('151c1f','4a7072'),edge=bonewhite('6a8886','1c3032'),tooth=flat('8a9a90'),pit=flat('0a3a3c'),soul=flat('2ce0d8'),glint=flat('1cc8c0'),aura=flat('06403e'),glare2=flat('042c2c'),soulfire=swirl_light('053c3a','129890',3,.7),whirl=swirl_light('023c3a','0a8a84',4,.6),eddy=lambda c:rgb('0c6a64')[None]*(sm(0,.3,c.uv[:,1])*sm(1,.7,c.uv[:,1])*.8)[:,None])
    def cold(c,o):  # (the light within falling on the bone round it)
        d=np.linalg.norm((c.P-V(0,1.55,.1))*V(1,1,1),axis=1);inn=sm(.1,-.7,np.sum(c.N*nrm(c.P-V(0,1.55,.1)),1));k=c.m('bone','rib','spike','horn')*np.maximum(sm(.75,.35,d)*inn,.25*sm(1.0,.4,d));k=np.maximum(k,c.m('rib')*sm(.1,-.6,np.sum(c.N*nrm(c.P-V(0,1.55,.1)),1))*(d<.8))
        q=np.linalg.norm(c.P-V(-1.54,1.62,.9),axis=1);k=np.maximum(k,c.m('rib','edge')*sm(.5,.1,q)*.8);k=np.maximum(k,c.m('bone')*sm(.95,.6,c.P[:,1])*(abs(c.P[:,0])<.6)*.6);return mix(o,rgb('2fd8d0')[None],k*.85)
    m.over(cold);m.kind(soul='glow',glint='glow',aura='halo',glare2='halo',soulfire='light',whirl='light',eddy='light');m.fine(head=1.7);return m
def scythe(a,d):
    b=bonewhite(a,d);A=rgb(a);D=rgb(d)
    def f(c):u=c.uv[:,0];o=b(c);w=abs(fbm(c.P/c.S*V(20,5,20)+2,2)-.5);o=mix(o,D[None],sm(.05,.0,w)*.7);o=mix(o,D[None]*1.2,sm(.12,.05,abs(u-.62))*.6);return mix(o,clip(A*1.8,0,1)[None],np.maximum(sm(.08,.02,u),sm(.92,.98,u))*.6)
    return f
