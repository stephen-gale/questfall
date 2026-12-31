from boss_c0 import *
# The pit lords: Magtheridon (red plate, a shield of a belly-plate on chains), Azgalor (his body bare-bellied), Brutallus (wingless, green-black plate, saws for hands)
def shield(red,silver):
    """Magtheridon's belly plate: silver flames over red, two great drops below"""
    R,Si=rgb(red),rgb(silver)
    def f(c):
        u,v=c.uv.T;x=abs(u-.5)*2;q=fbm(c.P*V(6,2,6)+3,3);o=mix(R[None]*1.25,R[None]*.45,clip(q*1.3-.1,0,1));w=.026
        L=np.maximum.reduce([ln(x,v,[(0,.36),(.2,.2),(.44,.34),(.62,.16)],w*1.1),ln(x,v,[(0,.45),(.12,.36),(.34,.46),(.55,.33),(.95,.3)],w),ln(x,v,[(.06,.5),(.12,.66),(.0,.82)],w),ln(x,v,[(.0,.46),(.07,.53),(0,.63)],w),ln(x,v,[(.12,.5),(.34,.44),(.55,.5),(.6,.66),(.48,.84),(.28,.88),(.12,.74),(.1,.56)],w*1.1),ln(x,v,[(.62,.16),(.8,.32),(.72,.5)],w)])
        o=mix(o,R[None]*.2,np.maximum(L,ln(x,v,[(.12,.54),(.34,.48),(.55,.54),(.6,.7)],w*1.4))*.6);o=mix(o,Si[None]*(.6+.6*q)[:,None],sm(.4,.7,L));e=np.minimum(np.minimum(u,1-u)/.05,np.minimum(v/.07,(1-v)/.09));o=mix(o,R[None]*.15,sm(2.,1.3,e));return mix(o,Si[None]*(.55+.6*q)[:,None],sm(1.25,1.,e))
    return f
def layered(a,b,trim):
    """Brutallus's belly plate: a green leaf-shaped heart with tan ribs over dark wings"""
    A,B,T=rgb(a),rgb(b),rgb(trim)
    def f(c):
        u,v=c.uv.T;x=abs(u-.5)*2;q=fbm(c.P*V(7,2,7)+3,3);o=mix(A[None]*1.3,A[None]*.35,clip(q*1.4-.1,0,1));o=mix(o,B[None]*(.6+.8*q)[:,None],sm(.02,-.04,.62-.35*abs(v-.3)-x));k=abs(((v*5+x*1.6)%1)-.5)*2;o=mix(o,B[None]*.4,sm(.35,.05,k)*sm(.45,.7,v)*.8);o=mix(o,A[None]*1.8,sm(.55,.75,k)*sm(.5,.7,v)*.35)
        w=.03;L=np.maximum.reduce([ln(x,v,[(.24,.05),(.26,.3),(.5,.46),(.9,.44)],w),ln(x,v,[(.6,.12),(.72,.3),(.66,.42)],w)]);G=np.maximum(ln(x,v,[(0,.17),(.1,.23),(0,.3)],.05),ln(x,v,[(0,.5),(.07,.54),(0,.58)],.03));o=mix(o,B[None]*.3,L);o=mix(o,T[None]*(.6+.6*q)[:,None],sm(.4,.7,L));o=mix(o,rgb('1a1024')[None],G);o=mix(o,T[None],ln(x,v,[(0,.7),(.07,.76),(0,.84)],.03));e=np.minimum(np.minimum(u,1-u)/.05,np.minimum(v/.06,(1-v)/.06));return mix(o,T[None]*(.4+.5*q)[:,None],sm(1.3,1.,e))
    return f
def pit(name,like,red=True,shielded=True,tones=None):
    m=Mould(name,like=like,tris=2400,res=130);m.strict=1;br=not red;t0=[(0,1.55,-1.7),(0,1.12,-2.3),(0,.72,-2.95),(0,.42,-3.6),(0,.3,-4.35)]
    m.chain('tailb',t0,'tail')
    for i in range(1,4):m.sway(f'tailb{i}',(0,7,0),1,i*.8)
    m.skin(.09,3.,'body');E=m.ell;Rn=m.run;a='skin'
    # his trunk: a man's breast on a great barrel sloping to the tail
    E('chest',a,(0,2.72,.82),(.86,.62,.6));E('chest',a,(.36,2.9,1.14),(.42,.27,.3),(-8,14,-6),both=True);E('chest',a,(.5,3.12,.62),(.45,.32,.45),(0,0,-16),both=True);E('chest',a,(0,3.05,.35),(.62,.5,.5));E('chest',a,(0,2.0,.84),(.82,.84,.84));E('chest',a,(0,1.5,.72),(.55,.5,.66));E('hips',a,(0,1.86,-.25),(.78,.74,1.05));E('hips',a,(0,1.72,-1.15),(.74,.66,.7))
    m.tube('tail+' if 0 else 'tailb+',a,t0,[.52,.4,.28,.17,.02],n=10,smooth=2);E('tail',a,(0,1.6,-1.6),(.6,.56,.55))
    # legs: four pillars, a shaggy hem of hide over broad clawed feet
    for h,q,T,K,F_ in(('legf.*','toef.*',(.6,1.75,.72),(.76,1.0,.92),(.8,.16,1.06)),('legb.*','toeb.*',(.6,1.55,-1.2),(.82,.95,-1.3),(.84,.16,-1.22))):
        T,K,F_=V(*T),V(*K),V(*F_);E(h,a,T+(.12,-.12,0),(.47,.7,.56));Rn(h,a,[T,K],[.44,.3]);Rn(q,a,[K,(K*.5+F_*.5)+(0,.02,-.04),F_+(0,.12,-.05)],[.3,.27,.4]);E(q,a,F_+(0,-.02,.06),(.48,.2,.48))
        if br and h[3]=='f':m.sheet(q,'wrap',[[(K[0]+np.sin(t)*r_,y_,K[2]+.0+np.cos(t)*r_*1.05) for t in np.linspace(0,2*PI,11)] for y_,r_ in((K[1]+.16,.36),(K[1]-.25,.38),(.34,.42))],step=(12,2),thick=.03,rim=lambda u:.92+.08*np.sin(u*40))
        for x_,z_,yw in((-.24,.3,-22),(0,.42,0),(.26,.28,30)):d=V(np.sin(np.radians(yw)),0,np.cos(np.radians(yw)));p=F_+(x_,.03,z_-.06);m.tube(q,'claw',[p-d*.1+(0,.05,0),p+d*.14+(0,.1,0),p+d*.36+(0,-.0,0),p+d*.5+(0,-.13,0)],[.15,.17,.1,.004],n=6,smooth=2)
    # arms
    E('arm.*',a,(.95,3.08,.8),(.4,.38,.4));Rn('arm.*',a,[(.95,3.05,.8),(1.24,2.7,.84),(1.42,2.35,.87)],[.34,.31,.25]);Rn('fore.*',a,[(1.42,2.35,.87),(1.5,2.05,1.0),(1.52,1.72,1.16)],[.26,.29,.2])
    if not br:
        E('fore.*',a,(1.52,1.56,1.23),(.17,.24,.22))
        for i in range(4):
            z_=1.4-i*.13;p=[(1.55,1.5,1.24+(z_-1.24)*.7),(1.62,1.32,z_),(1.54,1.12,z_+.02),(1.4,1.04,z_+.02)];m.tube('fore.*',a,p,[.085,.08,.07,.055],n=5,smooth=1);m.tube('fore.*','claw',[(1.44,1.07,z_+.02),(1.33,1.0,z_+.03),(1.27,.88,z_+.04)],[.055,.045,.003],n=5,smooth=1)
        m.tube('fore.*',a,[(1.44,1.6,1.35),(1.34,1.45,1.5),(1.27,1.28,1.5)],[.09,.08,.06],n=5,smooth=1);m.tube('fore.*','claw',[(1.29,1.32,1.5),(1.24,1.2,1.5),(1.24,1.08,1.46)],[.055,.045,.003],n=5,smooth=1)
    # his head: small and flat, sunk between the shoulders, an ogre's under-jaw
    m.skin(.035,1.5,'head');b='head';D=V(0,-.04,.1);h=lambda x,y,z:V(x,y,z)+D
    E(b,a,h(0,3.5,1.2),(.29,.28,.34));E(b,a,h(0,3.3,1.3),(.3,.2,.27));E(b,a,h(0,3.23,1.42),(.23,.11,.19));E(b,a,h(0,3.1,1.1),(.42,.3,.4));m.cap(b,a,h(.05,3.55,1.5),h(.21,3.61,1.38),.055,.05,both=True);m.cap(b,a,h(0,3.56,1.5),h(0,3.45,1.55),.045,.065);E(b,a,h(.055,3.44,1.53),(.045,.035,.05),both=True);E(b,a,h(.16,3.43,1.42),(.09,.07,.09),both=True);E(b,a,h(.11,3.51,1.53),(.07,.035,.05),both=True,cut=True);E(b,a,h(0,3.35,1.56),(.19,.035,.08),cut=True)
    m.ball(b,'glow',h(.115,3.515,1.475),(.062,.03,.04),rot=(0,20,16),both=True,n=7)
    for x_,L in((.03,.09),(.09,.11),(.155,.14),(.2,.08)):m.tube(b,'tooth',[h(x_,3.31,1.565-x_*.4),h(x_*1.03,3.31+L,1.6-x_*.42)],[.028,.004],n=4,smooth=1,both=True)
    for x_ in(.06,.13):m.tube(b,'tooth',[h(x_,3.41,1.55-x_*.35),h(x_,3.34,1.57-x_*.35)],[.022,.004],n=4,smooth=1,both=True)
    if not br:
        for q in(1,-1):m.tube(b,'horn',[h(.14*q,3.68,1.32),h(.24*q,3.8,1.3),h(.27*q,3.95,1.28),h(.2*q,4.05,1.3)],[.07,.065,.045,.004],n=6,smooth=2);spike(m,b,'horn',h(.28*q,3.45,1.1),h(.52*q,3.7,1.0),.08)
        for q in(1,-1):m.tube(b,'tusk',[h(.24*q,3.08,1.22),h(.5*q,2.98,1.5),h(.7*q,3.12,1.78),h(.82*q,3.55,1.92),h(.86*q,4.05,1.84)],[.12,.125,.1,.065,.004],n=8,smooth=3)
    else:
        m.tube(b,'tusk',[h(.24,3.12,1.2),h(.52,3.02,1.46),h(.72,3.2,1.66),h(.76,3.62,1.7),h(.66,4.12,1.62)],[.13,.14,.12,.085,.004],n=8,smooth=3);spike(m,b,'tusk',h(.75,3.75,1.7),h(.9,3.82,1.7),.05);spike(m,b,'tusk',h(.73,3.8,1.68),h(.6,3.93,1.72),.045)
        m.tube(b,'tusk',[h(-.24,3.12,1.2),h(-.5,3.04,1.44),h(-.64,3.18,1.6),h(-.66,3.5,1.6)],[.13,.13,.1,.004],n=7,smooth=2)
    # the fire on his head and down his back, spines either side of it, one row along the tail
    def fl(b,at,w,hh,lean=0.,yaw=0.):
        at=V(*at);t=V(np.sin(np.radians(yaw)),0,np.cos(np.radians(yaw)));q=[(-1,0),(0,0),(1,0)];m.sheet(b,'flame',[[at+t*w*k*e+V(0,hh*v,-lean*v) for k in(-1,0,1)] for v,e in((0,.75),(.35,1),(.7,.55),(1,.06))],thick=.001,step=(2,5))
    for at,w,hh,ln_,y_ in(((0,3.68,1.3),.26,.78,.12,0),((0,3.7,1.22),.2,.75,.1,90),((0,3.6,.85),.3,.7,.2,0)):fl('head',V(*at)+D,w,hh,ln_,y_)
    for z_,y_,w,hh in((.45,3.38,.34,.55),(.0,2.85,.4,.75),(-.42,2.35,.42,.85),(-.9,2.2,.4,.75),(-1.35,2.05,.34,.6)):fl('chest' if z_>-.2 else 'hips',(0,y_,z_),w*1.15,hh*1.15,.22);fl('chest' if z_>-.2 else 'hips',(0,y_,z_),w*.55,hh*.9,.2,90)
    for z_,x_,k in((.2,.3,1.),(-.12,.34,1.1),(-.45,.36,1.15),(-.8,.36,1.1),(-1.15,.32,1.05),(-1.5,.26,1.)):
        for q in(1,-1):p=m.onto((x_*.5*q,2.,z_),(x_*.62*q,1,-.12));w=nrm(V(.32*q,1,-.35));bb='chest' if z_>-.1 else 'hips';m.sheet(bb,'spine',[[p+V(-.02*q,-.06,.17*k),p+V(.04*q,-.06,0),p+V(-.02*q,-.06,-.17*k)],[p+w*.17*k+V(0,0,.07*k),p+w*.17*k+V(.03*q,0,0),p+w*.17*k-V(0,0,.09*k)],[p+w*.36*k+V(0,0,.0),p+w*.37*k,p+w*.36*k-V(0,0,.01)]],thick=.035,step=(2,2))
    T=curve(np.array(t0,float),None,40)
    for i in range(10):
        u_=i/10.5;j=int(u_*40);p=T[j];r_=np.interp(u_*4,range(5),[.52,.4,.28,.17,.04]);bb=f'tailb{min(int(u_*4),3)}';d=nrm(T[min(j+1,40)]-T[max(j-1,0)]);up=nrm(np.cross(d,(1,0,0)))*(1 if np.cross(d,(1,0,0))[1]>0 else -1);k=.9-.05*i
        for q in((1,-1) if i<4 else(0,)):w=nrm(up+V(.5*q,0,0));c=p+w*r_*.9;m.sheet(bb,'spine',[[c-d*.15*k,c+V(.03*(q or 1),0,0),c+d*.15*k],[c+w*.16*k-d*.05*k,c+w*.16*k+V(.02*(q or 1),0,0),c+w*.16*k+d*.09*k],[c+w*.3*k+d*.03,c+w*.31*k+d*.035,c+w*.3*k+d*.04]],thick=.035,step=(2,2))
    # his shoulders
    def cap_(q,k,tr):m.sheet('chest' if tr else 'arm.l' if q>0 else 'arm.r','plate',[[(q*(.85+(x-.85)*1.12),2.95+(y_-2.95)*1.14+.03,.8+(z-.8)*1.1) for x,y_,z in R] for R in k],thick=.06,step=(8,4),rim=lambda t:.8+.2*abs(np.cos(t*PI*2)))
    for q in(1,-1):
        cap_(q,[[(.95,2.82,1.32),(1.2,3.12,1.2),(1.26,3.24,.8),(1.2,3.12,.4),(.95,2.82,.26)],[(1.12,2.66,1.34),(1.42,2.92,1.24),(1.5,3.0,.8),(1.42,2.92,.36),(1.12,2.66,.24)]],0)
        cap_(q,[[(.44,3.12,1.3),(.5,3.44,1.1),(.52,3.54,.75),(.5,3.44,.4),(.46,3.1,.2)],[(.74,2.98,1.42),(.8,3.42,1.2),(.82,3.56,.75),(.8,3.42,.32),(.74,2.96,.1)],[(1.02,2.8,1.42),(1.2,3.18,1.22),(1.26,3.3,.76),(1.2,3.18,.28),(1.02,2.8,.12)]],1)
        big=q>0 or br;p=V(.84*q,3.5,.78)
        if big and not br:m.tube('chest','trim',[p,p+(.02*q,.16,0)],[.15,.13],n=7,smooth=1);m.tube('chest','horn',[p+(0,.1,0),p+(.06*q,.42,-.0),p+(.0,.72,.03),p+(-.06*q,.98,.06)],[.125,.115,.07,.004],n=7,smooth=2)
        elif br:m.tube('chest','spine2',[p+(.1*q,-.05,-.1),p+(.2*q,.3,-.1),p+(.2*q,.56,-.05)],[.13,.09,.004],n=6,smooth=2)
        S_=((.72,3.3,1.25,.6,3.5,1.6),(.98,3.4,.3,1.1,3.72,.02),(1.2,3.1,1.1,1.42,3.3,1.3)) if not br else((.6,3.25,1.25,.5,3.55,1.5),(1.2,3.1,1.1,1.5,3.12,1.36),(1.25,3.12,.5,1.58,3.2,.36),(1.38,2.84,.85,1.72,2.7,.95),(.95,3.45,.35,1.05,3.76,.12))
        for x,y_,z,x2,y2,z2 in S_[:3 if big else 1]+(S_[3:] if br else()):spike(m,'chest','horn' if not br else 'spine2',(x*q,y_,z),(x2*q,y2,z2),.09,n=6)
        if not big:
            for z in(1.2,.8,.4):spike(m,'chest','trim',(1.15*q,3.12,z),(1.5*q,3.2,z*1.1-.08),.06)
    # bracers
    if not br:
        X=nrm(V(.1,-.62,.32));a0,b0=V(1.4,2.32,.88),V(1.52,1.84,1.1);shell(m,'fore.*','plate',V(1.54,1.72,1.16),V(1.38,2.36,.86),.4,.43,mid=.4,step=(14,3),thick=.05)
    else:
        a0,b0=V(1.36,2.48,.84),V(1.52,1.9,1.08);shell(m,'fore.*','plate',b0,a0,.36,.36,mid=.32,step=(14,3),thick=.05,rim=lambda t:.8+.2*abs(np.cos(t*PI*2.5)))
        for dx,dy,dz in((.75,.05,.0),(.4,.5,.4),(.5,.4,-.45),(.55,-.35,.35),(.0,.1,.75),(-.35,-.2,.45),(.1,.0,-.75)):c=a0*.6+b0*.4+(0,-.05 if dy<0 else .06,0);d=nrm(V(dx,dy,dz));spike(m,'fore.*','spine2',c+d*.28,c+d*.62,.085,n=5)
        # a saw for each hand: the edge forward, its back toothed; the light it's cut in
        def blade(q,O,mat,x,th):m.sheet if 0 else m.plate('fore.l' if q>0 else 'fore.r',mat,O,(1.52*q+x,1.86,1.1),(0,-90,0),thick=th,bevel=.5)
        BL=[(-.2,.05),(.17,.05),(.26,-.35),(.46,-.8),(.5,-1.02),(.8,-1.32),(.42,-1.24),(.34,-1.62),(.12,-1.3),(-.1,-1.05),(-.16,-.82),(-.32,-.8),(-.2,-.62),(-.38,-.5),(-.22,-.36),(-.36,-.2),(-.2,-.14)]
        for q in(1,-1):
            O=[(z_*1.,y_) for z_,y_ in BL];blade(q,O,'saw',0,.11);G=[(z_*1.12+.03,y_*1.05) for z_,y_ in BL];m.plate('fore.l' if q>0 else 'fore.r','fel',G,(1.52*q,1.86,1.08),(0,-90,0),thick=.17,bevel=.9)
    # the belly plate, hung on chains
    if shielded:
        o=0 if not br else .0;R=[]
        for y_,z_,w in((2.5,1.42,.56),(2.25,1.66,.66),(1.95,1.78,.64),(1.5,1.68,.52),(1.1,1.42,.2)) if not br else((2.52,1.42,.62),(2.25,1.7,.74),(1.9,1.8,.72),(1.5,1.68,.6),(1.12,1.42,.24)):R.append([(w*x,y_+.05*(1-abs(x)),z_-.32*x*x*(w/.6)) for x in(-1,-.5,0,.5,1)])
        m.sheet('chest','belly',R,thick=.07,step=(8,8),rim=lambda u:.9+.1*abs(np.cos(u*PI*2)))
        for q in(1,-1):
            m.tube('chest','chain',[(.76*q,3.0,1.42),(.68*q,2.72,1.5),(.5*q,2.38,1.56)],.04,n=4,smooth=2)
            if br:
                for i in range(4):y_=2.2-i*.26;w=.7-.1*i*(i>1);spike(m,'chest','spine2',(w*q,y_,1.5-.05*i),((w+.16)*q,y_+.1,1.78-.05*i),.055,n=5)
    # wings: a post up to a hooked wrist, four fingers
    if not br:
        ap=(.95,4.32,-.25);f=[[ap,(1.35,4.2,-.75),(1.72,3.65,-1.1),(1.95,2.75,-1.35)],[ap,(1.15,4.1,-1.05),(1.45,3.4,-1.6),(1.55,2.5,-2.0)],[ap,(.95,3.95,-1.1),(1.1,3.35,-1.75),(1.05,2.6,-2.15)],[ap,(.7,3.75,-.8),(.62,3.3,-1.15),(.5,2.75,-1.45)]]
        wing(m,f,[(.36,2.95,.35,.17),(.46,3.4,.15,.17),(.72,3.95,-.1,.18),(.95,4.32,-.25,.2)],r=.075,claws=[((.93,4.3,-.18),(1.08,5.25,.08),.15,(.1,.02,-.1))],claw='horn',scal=.2,tat=.06,seg=4,low=5)
    else:
        for q in(1,-1):m.tube('chest','back',[(.36*q,3.05,.2),(.62*q,3.32,-.15),(.72*q,3.6,-.32)],[.17,.16,.13],n=6,smooth=2);fl('chest',(.72*q,3.55,-.33),.2,.6,.12);fl('chest',(.72*q,3.55,-.33),.16,.55,.1,90)
    m.kind(glow='glow',flame='light',fel='halo')
    c=tones;SK=skinned(c['skin'],c['dk'],pores=26,k=.4);BK=scales(c['back'],c['bk'],n=54);PL=rgb(c['belly'])
    def hide(k):
        P=k.P;ax=abs(P[:,0]);col=SK(k);n=fbm(P*V(2.6,1.4,2.6)+4,3)-.5;saw=abs(((ax*1.6+P[:,2]*2.3+n*1.2)%1)-.5)-.25
        yb=np.interp(P[:,2],[-4.4,-2.9,-1.6,-.5,.3,.8],[.28,.6,1.45,2.0,2.45,3.3]);body=(P[:,1]-yb)/.3-saw*2.2+n*2.2
        arm_=(ax>1.0)*(P[:,1]>1.2);fr=sm(.1,.5,P[:,2]);out=(ax-(1.24+(3.05-P[:,1])*.2))/.16-(P[:,2]-.95)/.2-saw*2.+n*2.;leg_=(P[:,1]<1.75)*(P[:,2]>-1.75)*(ax>.35)
        d=np.where(arm_,out,body-2.2*sm(1.35,.8,P[:,1])*sm(.25,.4,ax)*sm(-1.9,-1.6,P[:,2]));d=np.where(P[:,2]>1.0,np.minimum(d,-(P[:,2]-1.)/.15+n*3+.5),d)*1.
        g=sm(-.05,.1,d);col=mix(col,rgb(c['raw'])[None]*(.6+.8*n+.4)[:,None],sm(-.45,-.1,d)*.75);col=mix(col,BK(k),g)
        zt=(P[:,2]<-1.6);under=np.where(zt,(-k.N[:,1]-.35)*4,(.46-.1*sm(1.6,2.6,P[:,1])*2-ax)/.07-3*sm(2.35,2.6,P[:,1]+ax*.8))*np.where(zt,1,sm(-.25,.25,np.where(P[:,2]>.6,k.N[:,2],-k.N[:,1])))
        u=sm(0,.6,under)*(P[:,1]<2.72)*(~arm_);s_=np.where(P[:,1]>1.4,P[:,1]*3.6,P[:,2]*3.);s_=s_-ax*ax*1.2;fr_=s_%1;o=PL[None]*(.62+.6*sm(0,.8,fr_)-.35*sm(.86,1.,fr_)+.25*(fbm(P*V(30,3,30))-.5))[:,None];o=mix(o,rgb('1c0a04')[None],sm(.1,.02,np.minimum(fr_,1-fr_)));col=mix(col,o,u);return mix(col,rgb('1c0c06')[None],sm(.0,.4,under)*sm(1.,.5,under)*(~arm_)*.7*(P[:,1]<2.72))
    m.coat(name,**{'skin':hide,'back':BK,'plate':plated(c['plate'],c['trim'],c['pd'],wu=.08,wv=.13,k=.6),'belly':(layered if br else shield)(c['plate'],c['b2']) if not br else layered(c['plate'],'20162a',c['b2']),'trim':metal(c['trim'],'2a2422',k=.6),'horn':bone('8e7850','2c2010',rings=0),'tusk':bone(c['tusk'],'3a2410'),'claw':bone(c['claw'],'2a140a'),'spine':bone(c['spine'],'4a2a10',rings=0),'spine2':bone('7a6a5c','1e161c'),'tooth':bone('b8a878','5a4420'),'glow':c['eye'],'flame':fade(fire('6ac808','d8e848','2a8a08'),side=.35,tip=.35),'fel':'0a2c03','chain':bands('6a6460','141010',n=30,at=.55),'mem':webbed(c['mem'],'301012',c['mt'],n=3),'bone_':scales(c['back'],c['bk'],n=54),'wrap':leather('4a3c2e','14100c'),'saw':metal('2c2028','0c070a',rust='3a2c22',k=1.)})
    Dk,Lt=rgb(c['dk']),rgb(c['lt'])
    def muscle(k,col):
        P=k.P;g=k.m('skin')*sm(.0,.3,k.N[:,2])*(P[:,2]>.4)*(P[:,1]>1.6)*(abs(P[:,0])<1.05)*(P[:,1]<3.25);X=abs(P[:,0]);Y=P[:,1];L=[[(0,3.1),(0,2.62)],[(0,2.66),(.25,2.62),(.55,2.7),(.82,2.92)],[(.05,3.12),(.35,3.2),(.7,3.16)],[(.5,2.62),(.62,2.3),(.6,2.0)],[(.7,2.7),(.8,2.45)],[(.64,2.25),(.78,2.1)],[(.62,2.0),(.76,1.85)]]
        for q in L:col=mix(col,Lt[None],ln(X,Y,[(x,y+.09) for x,y in q],.07)*g*.45);col=mix(col,Dk[None],ln(X,Y,q,.035)*g*.8)
        g=k.m('skin')*(P[:,2]>1.2)*(P[:,1]>3.0+D[1]);X=abs(P[:,0]);Y=P[:,1]-D[1];S=lambda x,y,a,b:sm(1.25,.4,np.hypot((X-x)/a,(Y-y)/b))*g
        col=mix(col,Lt[None],.5*np.maximum.reduce([S(0,3.52,.04,.1),S(.17,3.43,.08,.05),S(.12,3.6,.1,.025),S(0,3.22,.12,.05)]));col=mix(col,rgb('0a140c')[None],.9*S(.11,3.51,.1,.055));col=mix(col,Dk[None],.8*np.maximum.reduce([ln(X,Y,[(.03,3.57),(.12,3.6),(.25,3.68)],.022)*g,ln(X,Y,[(.08,3.45),(.16,3.38),(.24,3.26)],.018)*g,ln(X,Y,[(0,3.7),(.1,3.72),(.2,3.76)],.014)*g,ln(X,Y,[(0,3.16),(.14,3.17),(.24,3.24)],.018)*g]))
        return mix(col,rgb('12060a')[None],ln(X,Y,[(0,3.36),(.14,3.36),(.24,3.33)],.03)*g)
    m.over(muscle);m.over(lambda k,col:mix(col,Dk[None]*.6,k.m('skin')*sm(1.0,.15,k.P[:,1])*(k.P[:,2]>-1.8)*.55))
    if br:
        def runes(k,col):
            P=k.P;g=k.m('skin');G=rgb('3ad010');z=g*sm(.2,.5,k.N[:,2])*(P[:,2]>1.);a_=np.maximum.reduce([ln(P[:,0],P[:,1],q,.022) for q in([(-.5,3.0),(-.2,2.96),(.2,2.98),(.55,3.06)],[(-.55,2.9),(-.1,2.88),(.4,2.92)])])*z
            for x,y,zz in((.86,1.6,.9),(.95,1.5,-1.2)):
                d=np.hypot(P[:,1]-y,P[:,2]-zz)*1.;an=np.arctan2(P[:,1]-y,P[:,2]-zz);a_=np.maximum(a_,sm(.04,.01,d*abs(np.sin(an*2.5+.6)))*sm(.24,.1,d)*g*(abs(P[:,0])>.7))
            return mix(mix(col,G[None]*.35,sm(0,.4,a_)*.6),G[None],a_)
        m.over(runes)
    m.fine(head=1.9);return m
MAG=dict(skin='264c4a',dk='081a1c',lt='5c8a78',back='12302a',bk='050f0e',raw='6a2e24',belly='6e3c16',plate='6a1610',pd='1a0504',trim='6e6462',b2='786c66',tusk='a09070',claw='5c3822',spine='86653a',eye='6ac818',mem='5c2628',mt='82444a')
@boss('magtheridonn')
def magtheridonn():return pit('magtheridonn','magtheridonn',tones=MAG)
@boss('azgalor')
def azgalor():return pit('azgalor','magtheridonn',shielded=False,tones=MAG)
@boss('brutallus')
def brutallus():return pit('brutallus','brutallus',red=False,tones=dict(MAG,skin='40445a',dk='14141e',lt='8c94a0',back='121c20',bk='04080a',raw='2a2a34',belly='7a4418',plate='1c3014',pd='0a1008',trim='463a46',b2='8a7a5a',tusk='7a5a4c',claw='553820',spine='644626',eye='7ac818'))
