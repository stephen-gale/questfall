from boss_e7 import *
# The old gods and what serves them: C'Thun, Yogg-Saron, General Vezax, Herald Volazj; and the Devourer of Souls
def teeth_(m,b,p,P,d,r,n=5,both=False,pr='tooth'):
    P=V(*P);d=V(*d);m.tube(b,p if p else pr,[P-d*.12,P+d*.45,P+d],[r,r*.8,.004],n=n,smooth=1,both=both)
def veiny(a,b,v,k=4.,w=.05,rough=.5):
    a,b,v=rgb(a),rgb(b),rgb(v)
    def f(c):
        P=np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1)/c.S*3;n=fbm(P*3.2,3);o=mix(b[None],a[None],sm(.25,.8,n+.35*c.N[:,1]));cr=sm(w,w*.25,cells(P*k+2));o=mix(o,v[None],cr*.6);return o*(1-rough*.4+rough*.8*fbm(P*11,2))[:,None]
    return f
@boss('cthunn')
def cthun():
    m=Mould('cthunn',tris=1900,res=120);m.grain=3.4;s=m.skin;s(.05,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    # the shell: a ring of hide on six legs of flesh, a rim of claws, and the great eye sitting up out of it
    N_=12
    for i in range(N_):
        a=2*PI*i/N_;m.ell('hips','hide',(1.62*np.sin(a),1.12,1.62*np.cos(a)),(.6,.52,.6));m.ell('hips','hide',(1.5*np.sin(a),1.42,1.5*np.cos(a)),(.5,.34,.5))
    m.ell('hips','pit',(0,.95,0),(1.55,.45,1.55))
    for i in range(6):
        a=2*PI*(i+.5)/6;o=V(np.sin(a),0,np.cos(a));sd=V(np.cos(a),0,-np.sin(a));m.cap('hips','root',o*1.78+V(0,.9,0),o*1.9+V(0,.4,0),.27,.13);m.cap('hips','root',o*1.9+V(0,.4,0),o*1.66+V(0,.04,0),.13,.15)
        for q in(-1,1):T('hips','rootd',[o*1.72+V(0,.12,0),o*1.75+sd*q*.45+V(0,.1,0),o*1.62+sd*q*.98+V(0,.02,0)],[.17,.12,.01],n=4,sm_=1)
    for i in range(18):
        a=2*PI*(i+.5*(i%2)*0+.25)/18;o=V(np.sin(a),0,np.cos(a));k=(.9,.62,1.12)[i%3];y=(1.55,1.34,1.6)[i%3];up=(.55,.12,1.)[i%3];T('hips','spike',[o*1.72+V(0,y-.06,0),o*(1.95)+V(0,y+.1*k,0),o*(1.98+.5*k)+V(0,y+.16+.42*k*up,0)],[.21*k**.5,.19*k**.5,.004],n=5,sm_=1)
    for i in range(12):
        a=2*PI*(i+.5)/12;o=V(np.sin(a),0,np.cos(a));T('hips','spike',[o*1.36+V(0,1.6,0),o*1.5+V(0,1.86,0),o*1.62+V(0,2.12,0)],[.15,.11,.004],n=5,sm_=1)
    # lidded eyes all round the shell, open ones peering from between
    for i in range(12):
        a=2*PI*(i+.5)/12;o=V(np.sin(a),0,np.cos(a));big=i%2==0;y=1.02 if big else 1.2;r=.33 if big else .19
        if big:m.ball('hips','lid',o*2.14+V(0,y,0),(r,r*.95,r*.55),look=(o[0],.0,o[2]),n=9)
        else:m.ball('hips','small',o*2.15+V(0,y,0),(r*1.25,r*1.05,r*.55),look=(o[0],.12,o[2]),n=8)
    for i in range(12):
        a=2*PI*i/12;o=V(np.sin(a),0,np.cos(a));m.ball('hips','small' if i%2 else 'lid',o*2.06+V(0,1.46,0),(.13,.12,.07),look=(o[0],.35,o[2]),n=6)
    E_=V(0,2.32,.0);m.ball('head','orb',E_,(1.28,1.3,1.28),n=20)
    for q in(-1,1):m.sheet('head','eyelid',[[E_+V(q*(np.sin(t)*.0+np.cos(t)*w)*1.0,np.sin(t)*1.24,np.sqrt(max(.02,1.33**2-(np.cos(t)*w)**2-(np.sin(t)*1.24)**2))) for t in np.radians(np.linspace(-84,84,11))] for w in(.44,.56,.7)],step=(12,1),thick=.07,rim=None)
    # eye stalks, three a side
    for n_,at,h,ln in(('stalk0',(1.95,0,.95),1.9,.32),('stalk1',(2.25,0,-.35),2.5,.42),('stalk2',(1.35,0,-1.6),2.95,.3)):
        a=V(*at);o=nrm(a*(1,0,1));top=a+o*ln+V(0,h,0);face=nrm(V(.1,.1,1)*1.+o*.35)
        T(n_+'.*','stalk',[a+V(0,.1,0),a+o*.32+V(0,h*.3,0),a+o*.12+V(0,h*.62,0),top-face*.12],[.2,.15,.11,.1],n=6,sm_=2,both=True);m.ball(n_+'.*','orb2',top,(.24,.24,.24),look=tuple(face),both=True,n=10)
        for g in(-.5,.5):T(n_+'.*','spike',[top+V(g*.2,.16,-.05),top+V(g*.4,.34,-.12)],[.06,.004],n=4,both=True)
    def eye(at,look,r,sl,wd,rim=.1):
        L=nrm(V(*look));sd=nrm(np.cross((0,1,0),L));up=np.cross(L,sd);at=V(*at)
        def f(c,o):
            for sg in(1,-1):
                M_=V(sg,1,1);d=(c.P-at*M_)/r;L2=L*M_;x=d@(sd*M_);y=d@(up*M_);z=d@L2
                a=np.arctan2(y,x);rr=np.hypot(x,y);w=wd*np.sqrt(clip(1-(y/sl)**2,0,1));e=abs(x)/np.maximum(w,1e-3);k=sm(1.05,.95,e)*(abs(y)<sl)*(z>0)
                ir=fbm(np.stack([a*7,rr*3,a*0],-1),2);I=mix(rgb('fff0a0')[None],rgb('f0a018')[None],sm(.05,.55,e*.8+.4*(ir-.5)));I=mix(I,rgb('8c2c08')[None],sm(.6,1.,e+.35*(ir-.5)));I=mix(I,rgb('080204')[None],sm(.2,.13,e)*(abs(y)<sl*.86));o=mix(o,I,k)
                if at[0]==0:break
            return o
        return f
    main=eye(E_,(0,.0,1),1.3,.88,.3)
    def orb(c):
        d=(c.P-E_)/1.3;n=fbm(d*4,3);o=mix(rgb('5c2c5c')[None],rgb('b07c84')[None],sm(.2,.8,.5+.4*c.N[:,1]+.5*(n-.5)));a=np.arctan2(d[:,1],d[:,0]*1.8);v=abs(fbm(np.stack([a*3.2,d[:,2]*2.5,a*0],-1),3)-.5);o=mix(o,rgb('8c1838')[None],sm(.035,.008,v)*sm(-.4,.3,d[:,2])*.8);o=mix(o,rgb('380c2c')[None],sm(.9,.35,np.hypot(d[:,0]*1.5,d[:,1]*.72))*(d[:,2]>0)*.6);return main(c,o)
    def orb2(c):
        o=mix(rgb('6c4048')[None],rgb('c09890')[None],sm(-.4,.9,c.N[:,1]+.4*(fbm(c.P*8)-.5)))
        for at,h,ln in(((1.95,0,.95),1.9,.32),((2.25,0,-.35),2.5,.42),((1.35,0,-1.6),2.95,.3)):a=V(*at);ot=nrm(a*(1,0,1));top=a+ot*ln+V(0,h,0);face=nrm(V(.1,.1,1)+ot*.35);near=np.linalg.norm(c.P*V(1,1,1)-top,axis=1)<.3;near|=np.linalg.norm(c.P*V(-1,1,1)-top,axis=1)<.3;o=np.where(near[:,None],eye(top,face,.24,.85,.42)(c,o),o)
        return o
    lid=lambda c:mix(mix(rgb('2c1814')[None],rgb('684438')[None],sm(-.5,.8,c.L[:,1]+.5*(fbm(c.P*8)-.5))),rgb('0c0404')[None],np.maximum(sm(.09,.03,abs(c.L[:,1]+.05)),sm(.05,.02,abs(c.L[:,0]))*.6))
    m.coat('cthunn',hide=lambda c:mix(mix(veiny('a88474','5c3c3c','3c2024',5.,.025)(c),rgb('d8c4ac')[None],sm(.62,.85,fbm(c.P*2.6,3)+.12*c.N[:,1])*.6),rgb('2c1814')[None],sm(.95,.45,c.P[:,1])*.8),pit=flat('140808'),root=veiny('5c4034','24140f','0c0606',5.),rootd=ramp((-1,'0c0808'),(1,'342820')),spike=lambda c:mix(mix(rgb('8c6c5c')[None],rgb('d8c8d0')[None],sm(.05,.5,c.uv[:,1]+.2*(fbm(c.P*7)-.5))),rgb('1c2464')[None],sm(.66,.92,c.uv[:,1]+.2*(fbm(c.P*9)-.5))),lid=lid,
        small=lambda c:mix(mix(rgb('d0a040')[None],rgb('5c2008')[None],sm(.35,.75,np.hypot(c.L[:,0],c.L[:,1]))),rgb('0c0404')[None],np.maximum(sm(.2,.12,abs(c.L[:,0])),sm(.78,.85,np.hypot(c.L[:,0],c.L[:,1])))),orb=orb,orb2=orb2,eyelid=lambda c:mix(mix(rgb('4c2038')[None],rgb('a87078')[None],fbm(c.P*6)),rgb('240814')[None],sm(.35,.0,c.uv[:,1])),stalk=lambda c:mix(veiny('9c7468','4c2c30','2c1418',9.)(c),rgb('2c1418')[None],sm(.35,.1,abs(((c.uv[:,1]*9)%1)-.5))*.5))
    m.lift.update(orb=1.12) if hasattr(m,'lift') else None;m.fine(head=1.3);return m
@boss('yoggsaron')
def yogg():
    m=Mould('yoggsaron',tris=2500,res=130);m.grain=3.6;s=m.skin;s(.06,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    # a hill with a mouth in it as wide as itself
    m.ell('hips','hide',(0,.9,-.75),(2.5,1.55,1.75));m.ell('crown','hide',(0,1.8,-.35),(1.7,.85,1.2));m.ell('hips','hide',(0,.6,-1.9),(1.5,1.05,1.2));m.ell('crown','hide',(0,2.0,.3),(1.35,.5,.55))
    for a in np.radians(np.linspace(-84,84,13)):m.ell('crown','hide',(2.2*np.sin(a),.35+1.72*np.cos(a),.62-.25*abs(np.sin(a))),(.4,.36,.46))
    m.ell('hips','pit',(0,.72,.95),(1.92,1.05,1.5),cut=True)
    s(.12,.6,'pool');m.ell('hips','slime',(0,-.16,-.3),(2.85,.36,2.25));m.ell('hips','slime',(0,-.1,1.0),(2.3,.34,.95));m.ell('hips','slime',(1.7,-.08,.5),(1.0,.3,1.0),both=True)
    # little mouths along the brow on stalky lumps, each ringed with teeth
    MO=[((.62,2.22,.62),.27,(.15,.45,1)),((1.3,2.0,.5),.25,(.4,.35,1)),((1.95,1.62,.35),.33,(.8,.2,1))]
    for at,r,lk in MO:
        L=nrm(V(*lk));at=V(*at);m.ell('crown','hide',at-L*.12,(r*1.05,r*1.05,r*1.05),both=True);m.ball('crown','gob',at+L*r*.62,(r*.72,r*.6,r*.42),look=lk,both=True,n=9);sd=nrm(np.cross((0,1,0),L));u=np.cross(L,sd)
        for k in range(7):a=2*PI*k/7;c=at+L*r*.95+(sd*np.cos(a)*.72+u*np.sin(a)*.6)*r;T('crown','tooth',[c-L*.05,c+L*.03-(sd*np.cos(a)*.42+u*np.sin(a)*.45)*r],[.035,.004],n=4,both=True)
        T('crown','horn',[at+u*r*.8-L*.05,at+u*r*1.5+L*.02],[r*.35,.004],n=5,both=True)
    # great fangs: hung from the lip, and a palisade up from the gum
    for a in np.radians((-78,-66,-53,-41,-30,-19,-8,8,19,30,41,53,66,78)):
        i=abs(np.degrees(a));L=.5+.28*(int(i)%3==0)+.22*(int(i)%2);p=V(1.98*np.sin(a),.42+1.42*np.cos(a),.98-.22*abs(np.sin(a)));T('crown','tooth',[p+V(0,.1,0),p+V(.04*np.sin(a),-L*.45,.1),p+V(-.05*np.sin(a),-L,.02)],[.13,.1,.004],n=6,sm_=1)
    for i,x in enumerate(np.linspace(-1.95,1.95,14)):
        L=(.95,.6,1.2,.7)[i%4]*(1.2 if abs(x)>1.6 else 1);z=1.5-.32*(x/1.95)**2;T('hips','tusk',[(x,.0,z),(x*1.04,L*.5,z+.14),(x*1.0,L,z+.02)],[.15,.12,.004],n=6,sm_=2)
    for x,L in((.75,.55),(1.45,.7),(.2,.45)):T('hips','tusk',[(x,.02,1.05),(x,L,1.1)],[.12,.004],n=5,both=True)
    # horn plates: frills at the cheeks, a jagged comb over the top, scutes down the back
    for x,y,z,d in((2.15,1.15,.35,(.42,.25,.1)),(2.32,.8,.3,(.46,.05,.1)),(2.4,.45,.3,(.42,-.12,.15)),(2.3,1.2,-.3,(.36,.3,-.1)),(2.45,.7,-.5,(.4,.1,-.1))):T('hips','horn',[V(x,y,z)-V(*d)*.3,V(x,y,z)+V(*d)*.4,V(x,y,z)+V(*d)],[.22,.17,.004],n=5,both=True)
    for i,x in enumerate((-1.05,-.72,-.4,-.14,.14,.4,.72,1.05)):T('crown','horn',[(x,2.42-.22*x*x,.0),(x*1.05,2.6-.2*x*x,-.06),(x*1.1,2.78+.1*(i%2)-.2*x*x,-.16)],[.2,.15,.004],n=5)
    for z,y,w in((-.55,2.6,.5),(-1.15,2.42,.62),(-1.8,1.98,.62),(-2.4,1.42,.54)):m.sheet('crown' if z>-1 else 'hips','scute',[[(-w,y-.14,z+.1),(0,y+.06,z+.2),(w,y-.14,z+.1)],[(-w*1.05,y-.26,z-.25),(0,y+.02,z-.2),(w*1.05,y-.26,z-.25)],[(-w*.5,y-.42,z-.55),(0,y-.24,z-.7),(w*.5,y-.42,z-.55)]],step=(6,4),thick=.07)
    for x,y,z,r in((1.35,2.02,-.55,.26),(1.75,1.72,-.95,.2),(1.0,2.24,-.35,.13),(1.62,1.5,-1.45,.14)):m.ball('crown','blister',(x,y,z),(r,r*.8,r),both=True,n=10)
    # its arms: bent back legs of slick teal going to a point (the bones that wave)
    m.shift({'arm0.*':(-.35,.9,-.2)},alone=True)
    T('arm0.*','armA',[(1.55,1.0,-1.4),(2.0,1.45,-1.55),(2.42,1.62,-1.55)],[.42,.4,.34],n=8,sm_=2,both=True);T('arm1.*','armB',[(2.3,1.62,-1.55),(2.55,2.05,-1.6),(2.6,2.55,-1.38)],[.35,.3,.24],n=8,sm_=1,both=True);T('arm2.*','armC',[(2.6,2.45,-1.42),(2.55,2.95,-1.15),(2.32,3.3,-.8)],[.25,.21,.17],n=7,sm_=1,both=True);T('arm3.*','armD',[(2.34,3.24,-.86),(2.05,3.55,-.4),(1.72,3.42,.1),(1.6,3.05,.38)],[.18,.14,.09,.004],n=7,sm_=1,both=True)
    for y,z,x in((1.1,-2.0,1.45),):T('hips','arm',[(x-.3,y,z),(x+.45,y+.35,z-.35),(x+.95,y-.35,z-.7),(x+1.0,-.3,z-.85)],[.34,.34,.22,.004],n=7,sm_=2,both=True);T('hips','arm',[(.7,.9,-2.5),(1.0,1.15,-3.0),(1.2,.4,-3.35),(1.2,-.3,-3.35)],[.28,.26,.18,.004],n=7,sm_=2,both=True)
    def hide(c):
        P=c.P;A=np.stack([abs(P[:,0]),P[:,1],P[:,2]],-1);n=fbm(A*1.7,3);w=abs(fbm(A*V(1.4,3.4,2.2)+3,3)-.5);o=mix(rgb('1c2024')[None],rgb('4c4c2c')[None],sm(.3,.75,n+.3*c.N[:,1]));o=mix(o,rgb('7c7440')[None],sm(.05,.0,w)*sm(-.1,.5,c.N[:,1])*.7);o=mix(o,rgb('342450')[None],sm(.5,.72,fbm(A*2.3+8,3))*sm(.6,-.3,c.N[:,1])*.8);o=mix(o,rgb('246c70')[None],sm(.56,.78,fbm(A*3+1,3))*sm(1.7,2.3,P[:,1])*.8)
        o=o*(.6+.8*fbm(A*9,2))[:,None]*(.45+.55*sm(.0,.09,cells(A*5)))[:,None];lip=sm(.32,.05,abs(np.hypot(P[:,0]/1.95,(P[:,1]-.35)/1.45)-1.05))*sm(.5,.85,P[:,2]);o=mix(o,rgb('5c2c6c')[None],lip*.75);return mix(o,rgb('1c9c80')[None],sm(.75,.0,P[:,1]+.3*(n-.5))*.85)
    armp=lambda a,b_:lambda c:mix(mix(rgb('2c2420')[None],rgb('40302c')[None],fbm(c.P*5)),mix(rgb('0c5c60')[None],rgb('48c4b0')[None],sm(-.2,.8,c.N[:,1]*.4+a+(b_-a)*c.uv[:,1])),np.maximum(sm(.3,.75,a+(b_-a)*c.uv[:,1]+.25*(fbm(c.P*3)-.5)),sm(.25,.16,cells(c.P*V(5,5,5),'near'))*.9))
    m.coat('yoggsaron',hide=hide,pit=lambda c:mix(mix(rgb('0c0a2c')[None],rgb('2c3c98')[None],sm(.35,.7,fbm(np.stack([np.arctan2(c.P[:,0],c.P[:,1]-.3)*5,c.P[:,2]*5+2*np.sin(c.P[:,0]*2),c.P[:,0]*0],-1),3))),rgb('581c58')[None],sm(.7,1.4,c.P[:,2])*.6),gum=lambda c:mix(rgb('4c2c5c')[None],rgb('28a088')[None],sm(.4,.05,c.P[:,1]+.2*(fbm(c.P*4)-.5))),slime=lambda c:mix(rgb('108468')[None],rgb('58e0b0')[None],sm(.3,.8,fbm(c.P*V(1.6,2,1.6),3)+.15*c.N[:,1])),tooth=blade('1c8c74' if 0 else '3c4434','6c6448','b0a480','2c2c20',.7),tusk=blade('1ca088','6c6448','b4a884','2c2c20',.7),horn=blade('2c2c20','5c5438','a89c68','8c8454'),
        scute=lambda c:mix(mix(rgb('2c2818')[None],rgb('84784c')[None],sm(.2,.9,fbm(np.stack([c.uv[:,0]*18,c.uv[:,1]*2,c.uv[:,0]*0],-1),2)+.2)),rgb('2c8c80')[None],sm(.82,.95,c.uv[:,1])*.7),blister=lambda c:mix(rgb('6c7844')[None],rgb('dcd890')[None],sm(-.2,.8,c.N[:,1])),gob=mouth_(),arm=armp(0,1),armA=armp(0,.25),armB=armp(.25,.5),armC=armp(.5,.75),armD=armp(.75,1))
    m.kind(slime='glow');m.fine(crown=1.2);return m
def mouth_():return lambda c:mix(rgb('0c0414')[None],rgb('5c2c6c')[None],sm(.6,1.,np.hypot(c.L[:,0],c.L[:,1])))
@boss('vezax')
def vezax():
    m=Mould('vezax',tris=1900,res=130);m.grain=2.6;s=m.skin;T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k);m.hold('upperarm.*',(0,0,-14));s(.045,1,'body')
    # a slab of a body: violet flanks, a banded pale belly, arms like gateposts
    m.ell('chest','hide',(0,1.68,-.02),(.52,.38,.36));m.ell('chest','hide',(0,1.9,-.14),(.46,.3,.32));m.ell('chest','flank',(.2,1.62,.2),(.22,.19,.14),both=True);m.ell('spine','flank',(0,1.32,.0),(.38,.3,.28));m.ell('spine','belly',(0,1.36,.12),(.25,.32,.2));m.ell('hips','belly',(0,1.05,.08),(.27,.22,.22));m.ell('hips','hide',(0,1.08,-.06),(.36,.24,.26))
    m.cap('upperarm.*','hide',(.5,1.75,.04),(.92,1.74,.06),.2,.17);m.ell('upperarm.*','hide',(.55,1.8,.02),(.24,.22,.24));m.cap('lowerarm.*','hide',(.95,1.74,.06),(1.38,1.74,.06),.18,.24);m.cap('upperleg.*','hide',(.25,1.12,.0),(.29,.62,.06),.24,.2);m.cap('lowerleg.*','hide',(.29,.62,.06),(.29,.16,-.02),.18,.22);m.ell('foot.*','hide',(.29,.12,.06),(.2,.12,.24))
    for q in(-.13,0,.13):T('toes.*','claw',[(.29+q*.8,.1,.22),(.29+q*1.2,.1,.36),(.29+q*1.4,.02,.52)],[.09,.08,.01],n=5)
    # cuffs of layered shell, thorned; greaves of the same, an eye of bone at each knee
    A=np.linspace(0,2*PI,11);cuff=lambda x,r_:[(x,1.74+r_*np.cos(a),.06+r_*np.sin(a)) for a in A]
    for x0,x1,r0,r1 in((.98,1.18,.2,.27),(1.12,1.32,.22,.29),(1.26,1.46,.23,.3)):m.sheet('lowerarm.*','shell',[cuff(x0,r0),cuff(x1,r1)],step=(10,1),thick=.04,rim=lambda u:.85+.15*abs(np.cos(u*PI*5)))
    for x,g,l in((1.06,0,.3),(1.2,.6,.26),(1.2,-.6,.26),(1.34,.15,.34),(1.4,-.75,.24),(1.4,.85,.24)):d=V(-.25,np.cos(g),np.sin(g));T('lowerarm.*','thorn',[V(x,1.74,.06)+d*(1,1,1)*.2,V(x,1.74,.06)+d*.3+V(0,.02,0),V(x,1.74,.06)+d*(.2+l)],[.075,.055,.003],n=5)
    claws(m,1.5,1.74,.06,1.35,skin='hide',nail='claw',n=3)
    ring=lambda y,r_,z=.0:[(.29+r_*np.sin(a),y,z+r_*1.02*np.cos(a)) for a in A]
    for b,y0,y1,r0,r1 in(('upperleg.*',1.02,.72,.24,.3),('upperleg.*',.8,.52,.25,.3),('lowerleg.*',.5,.14,.23,.3)):m.sheet(b,'shell',[ring(y0,r0,.03),ring((y0+y1)/2,(r0+r1)/2+.01,.02),ring(y1,r1,.0)],step=(10,2),thick=.04,rim=lambda u:.85+.15*abs(np.cos(u*PI*5)))
    T('lowerleg.*','fan',[(.29+.12*np.sin(a),.5+.14*np.cos(a),.33) for a in np.linspace(0,2*PI,9)],.035,n=5);T('lowerleg.*','thorn',[(.29,.5,.3),(.29,.56,.42),(.29,.68,.5)],[.08,.06,.003],n=5)
    # shoulder shells with a row of great amber thorns, and a ridge of them down his back
    m.sheet('chest','shell',[[(.3,2.16,.22),(.32,2.26,0),(.3,2.14,-.26)],[(.58,2.06,.32),(.64,2.16,.0),(.58,2.04,-.34)],[(.8,1.84,.26),(.88,1.9,.0),(.8,1.82,-.28)]],step=(6,5),thick=.05,both=True)
    for x,y,z,l in((.42,2.14,.14,.34),(.58,2.1,.08,.44),(.74,1.98,.02,.42),(.5,2.12,-.16,.36),(.68,2.0,-.2,.36)):T('chest','amber',[(x-.02,y-.04,z),(x+.04,y+l*.45,z),(x+.12,y+l,z-.04)],[.1,.09,.003],n=5,both=True)
    for y,z,l in((2.2,-.28,.3),(1.98,-.42,.32),(1.72,-.42,.3),(1.44,-.32,.24)):T('chest' if y>1.6 else 'spine','amber',[(0,y,z+.04),(0,y+.08,z-l*.5),(0,y+.24,z-l)],[.11,.09,.003],n=5)
    m.sheet('chest','shell',[[(-.34,2.12,-.24),(0,2.28,-.26),(.34,2.12,-.24)],[(-.46,1.84,-.4),(0,1.98,-.48),(.46,1.84,-.4)],[(-.36,1.44,-.34),(0,1.42,-.46),(.36,1.44,-.34)]],step=(8,5),thick=.05,rim=lambda u:.85+.15*abs(np.cos(u*PI*2.5)))
    # the head: a long curved beak of plate to his belly, feelers back over it, orange fans opened round his neck, tendrils beneath
    H=V(0,1.98,.32);s(.02,.75,'head');m.ell('head','hide',H,(.19,.2,.22));m.ell('head','hide',H+(.1,.0,.1),(.09,.09,.1),both=True)
    T('head','beak',[H+(0,.2,-.1),H+(0,.17,.12),H+(0,-.04,.28),H+(0,-.34,.33),H+(0,-.68,.27),H+(0,-.92,.16)],[.11,.15,.14,.1,.06,.004],n=8,sm_=2);m.ball('head','eye',H+(.13,.0,.17),(.055,.032,.035),look=(.6,.1,1),both=True,n=9)
    T('head','feeler',[H+(.08,.16,-.02),H+(.22,.42,.0),H+(.26,.68,-.04),H+(.12,.92,-.02)],[.055,.045,.034,.003],n=6,sm_=2,both=True)
    for i,(a,l) in enumerate(((62,.46),(38,.55),(14,.6),(-10,.54),(-34,.42))):
        a=np.radians(a);d=V(np.cos(a),np.sin(a),-.05);n_=V(-np.sin(a),np.cos(a),0);o=H+V(.13,-.02,.08-i*.012);m.sheet('head','fan',[[o-n_*.03,o+d*.02+V(0,0,.03),o+n_*.03],[o+d*l*.55-n_*.1,o+d*l*.55+V(0,0,.05),o+d*l*.55+n_*.1],[o+d*l*.97-n_*.01,o+d*l,o+d*l*.97+n_*.01]],step=(2,4),thick=.018,both=True)
    for x,y0,l,p in((.1,-.12,.56,'fanr'),(.2,-.14,.62,'limbv'),(.045,-.18,.5,'limbv')):T('head',p,[H+(x,y0,.12),H+(x*1.25,y0-l*.45,.24),H+(x*1.0,y0-l,.14)],[.05,.045,.003],n=6,sm_=2,both=True)
    # two arched limbs out of his back: violet on his left, ember-orange on his right
    m.shift({'limb0.*':(.0,-.05,-.1),'limb1.*':(.02,.02,-.08)},alone=True)
    PL=[m.at_(f'limb{i}.L') for i in range(4)];PL.append(PL[3]+(PL[3]-PL[2])*V(.35,1.35,1));Rr=[.12,.1,.085,.065,.004]
    for sx,p in((1,'limbv'),(-1,'limbo')):
        for i in range(4):
            b=f'limb{i}.'+('L' if sx>0 else 'R');a,c=PL[i]*V(sx,1,1),PL[i+1]*V(sx,1,1);d=c-a;o=nrm(np.cross(d,V(0,0,sx)));o=o*np.sign(o@V(sx*.3,1,0));T(b,p,[a-d*.06,(a+c)/2+o*.05,c+d*.04],[Rr[i],(Rr[i]+Rr[i+1])/2+.012,max(Rr[i+1],.004)],n=6,sm_=1)
            for t in(.3,.8):
                if i<3 or t<.5:q=a+d*t+o*.06;T(b,'thorn',[q,q+o*.1+nrm(d)*.02,q+o*.24+nrm(d)*.05],[.05,.035,.003],n=4)
    sh=lambda c:mix(mix(rgb('08202c')[None],rgb('1c587c')[None],sm(.15,.85,c.uv[:,1]*.7+.6*(fbm(np.stack([c.uv[:,0]*20,c.uv[:,1]*2.5,c.uv[:,0]*0],-1),2)-.2))),rgb('c08428')[None],np.maximum(sm(.86,.9,c.uv[:,1]),sm(.025,.01,abs(abs(((c.uv[:,0]*5)%1)-.5)-.28-.12*c.uv[:,1]))*.45*sm(.3,.6,c.uv[:,1])))*(1-.5*sm(.95,1,c.uv[:,1]))[:,None]
    m.coat('vezax',hide=veiny('1c5470','0c2030','0a1824',12.,.035,1.),flank=veiny('70408c','30144c','241038',12.,.035,1.),belly=ribbed('a88c60','3c2820',14),shell=sh,claw=blade('0c2c3c','0c1c28','4c8ca4','a8c0c0'),thorn=bone('c8b890','6c4c28'),amber=blade('7c3408','b05c10','e8b048','f0d080',.7),fan=lambda c:mix(mix(rgb('6c1c04')[None],rgb('d07010')[None],sm(.0,.6,c.uv[:,1])),rgb('142430')[None],np.maximum(sm(.12,.04,abs(c.uv[:,0]-.5))*.85,sm(.55,.75,fbm(np.stack([c.uv[:,0]*8,c.uv[:,1]*5,c.P[:,0]*0],-1),2))*.7)),fanr=blade('4c1008','a83c0c','e88030','6c1804'),
        beak=lambda c:mix(mix(rgb('143c54')[None],rgb('3c7c94')[None],sm(.2,.75,fbm(np.stack([c.uv[:,0]*14,c.uv[:,1]*4,c.uv[:,0]*0],-1),2)+.15*c.N[:,1])),rgb('061420')[None],sm(.12,.03,abs(((c.uv[:,1]*11)%1)-.5))*.8),feeler=ramp((-1,'0c2c3c'),(1,'2c6c88')),limbv=lambda c:mix(rgb('3c1c54')[None],rgb('8c58a4')[None],sm(.1,.8,fbm(c.P*7)+.3*c.N[:,1]))*(1-.45*sm(.2,.05,abs(((c.uv[:,1]*6)%1)-.5)))[:,None],limbo=lambda c:mix(rgb('5c1c08')[None],rgb('c0601c')[None],sm(.1,.8,fbm(c.P*7)+.3*c.N[:,1]))*(1-.45*sm(.2,.05,abs(((c.uv[:,1]*6)%1)-.5)))[:,None],eye=ember('f0e070','ffffc0'))
    m.kind(eye='glow');m.fine(head=1.9);return m
@boss('volazj')
def volazj():
    m=Mould('volazj',like='faceless',tris=2700,res=130);m.grain=2.5;s=m.skin;T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k);m.hold('upperarm.*',(0,0,-10));s(.045,1,'body')
    m.ell('chest','hide',(0,1.62,.0),(.46,.36,.32),(10,0,0));m.ell('chest','hide',(.2,1.62,.18),(.2,.2,.15),both=True);m.ell('chest','hide',(0,1.84,-.12),(.44,.24,.28));m.ell('spine','hide',(0,1.3,.0),(.32,.28,.24));m.ell('hips','hide',(0,1.06,-.03),(.34,.22,.25))
    m.ell('upperarm.*','hide',(.46,1.73,.05),(.24,.23,.23));m.cap('upperleg.*','hide',(.22,1.08,.0),(.27,.6,.1),.23,.17);m.cap('lowerleg.*','hide',(.27,.6,.1),(.27,.2,-.04),.16,.16);m.ell('foot.*','hide',(.27,.13,.06),(.19,.13,.25))
    for q in(-.11,.0,.11):m.ell('toes.*','hide',(.27+q,.08,.28),(.075,.08,.1));T('toes.*','nail',[(.27+q,.1,.32),(.27+q*1.1,.08,.42),(.27+q*1.1,.02,.47)],[.05,.04,.004],n=5)
    for y,z,l in((.42,-.12,.26),(.28,-.16,.22),(.55,-.08,.2)):T('lowerleg.*','spike',[(.3,y,z+.04),(.36,y+.06,z-l*.4),(.4,y+.2,z-l)],[.07,.055,.003],n=5)
    # his right arm split in two great feelers, heavy as a trunk; his left one lash that curls up at its tip
    s(.03,.9,'arms')
    for b,P,R in(('L',[(.45,1.71,.05),(.82,1.69,.08),(1.0,1.68,.09),(1.2,1.66,.12),(1.36,1.62,.2),(1.47,1.64,.34),(1.4,1.72,.45),(1.28,1.74,.42)],[.2,.155,.14,.115,.09,.065,.045,.02]),('R',[(-.45,1.71,.05),(-.8,1.7,.1),(-1.02,1.72,.18),(-1.26,1.68,.22),(-1.5,1.6,.24),(-1.72,1.58,.34),(-1.84,1.66,.5)],[.23,.24,.21,.18,.14,.085,.02]),('R',[(-.8,1.66,-.02),(-1.0,1.58,-.1),(-1.24,1.6,-.1),(-1.42,1.66,-.06),(-1.6,1.74,.0)],[.18,.165,.13,.09,.02])):
        for i in range(len(P)-1):x=abs(P[i][0]+P[i+1][0])/2;m.cap(('upperarm.' if x<.77 else 'lowerarm.' if x<1.15 else 'hand.')+b,'feel',P[i],P[i+1],R[i],R[i+1])
    # shoulder shells with their long spikes, a mantle of plate across the back
    m.sheet('chest','plateb',[[(.24,1.98,.24),(.28,2.08,.04),(.24,1.98,-.2)],[(.48,1.96,.3),(.54,2.06,.04),(.48,1.96,-.26)],[(.7,1.74,.3),(.78,1.84,.04),(.7,1.76,-.24)]],step=(7,5),thick=.05,both=True,rim=lambda u:.85+.15*abs(np.cos(u*PI*2)))
    T('chest','spikeb',[(.6,1.94,.06),(.86,2.02,.06),(1.3,2.02,.04)],[.12,.09,.003],n=6,sm_=2,both=True);T('chest','spikeb',[(.6,1.84,.24),(.78,1.84,.34),(1.0,1.8,.44)],[.08,.06,.003],n=5,both=True);T('chest','spikeb',[(.56,1.9,-.18),(.74,1.94,-.28),(.94,1.96,-.4)],[.08,.06,.003],n=5,both=True)
    m.sheet('chest','plateb',[[(-.56,2.0,-.16),(-.25,2.1,-.22),(0,2.13,-.24),(.25,2.1,-.22),(.56,2.0,-.16)],[(-.6,1.86,-.27),(-.28,1.88,-.38),(0,1.88,-.42),(.28,1.88,-.38),(.6,1.86,-.27)]],step=(10,3),thick=.06)
    # belt: straps, horns of bronze curling from a blue stone, one behind too; a long loincloth edged with gold
    A=np.linspace(0,2*PI,17);T('spine','belt',[(.355*np.sin(a),1.24,.275*np.cos(a)-.0) for a in A],.05,n=5,flat=1.6 if 0 else None) if 0 else m.sheet('spine','belt',[[(.35*np.sin(a),1.34,.27*np.cos(a)) for a in A],[(.375*np.sin(a),1.14,.29*np.cos(a)) for a in A]],step=(18,2),thick=.035)
    for z in(1,-1):
        m.ball('spine','gem',(0,1.23,z*.3),(.085,.1,.05),n=6);T('spine','goldt',[(0,1.35,z*.3),(.12,1.24,z*.31),(0,1.11,z*.32),(-.12,1.24,z*.31),(0,1.35,z*.3)],.022,n=4)
    T('spine','goldt',[(.1,1.22,.3),(.3,1.14,.3),(.46,1.18,.2),(.52,1.32,.14)],[.045,.055,.04,.003],n=6,sm_=2,both=True)
    for z,b in((.33,1),(-.32,-1)):m.sheet('hips','cloth',[[(-.15,1.14,z*.92),(0,1.14,z),(.15,1.14,z*.92)],[(-.17,.75,z*1.12),(0,.75,z*1.2),(.17,.75,z*1.12)],[(-.015,.22,z*1.2),(0,.2,z*1.25),(.015,.22,z*1.2)]],step=(4,7),thick=.02)
    band_=lambda b,at,r,ax:m.sheet(b,'rune',[[V(*at)+(V(k,0,0) if ax else V(0,k,0))+r*(V(0,np.cos(a),np.sin(a)) if ax else V(np.sin(a),0,np.cos(a))) for a in np.linspace(0,2*PI,11)] for k in(-.075,.075)],step=(12,1),thick=.03)
    band_('upperarm.L',(.74,1.69,.07),.185,1);band_('upperleg.L',(.24,.82,.05),.235,0)
    # the head: a hooded plate running down into a segmented trunk, violet folds and gills beside it, small horns
    H=V(0,1.92,.26);s(.02,.75,'head');m.ell('head','hide',H,(.25,.24,.26));m.ell('head','hide',H+(.13,-.1,.12),(.12,.2,.12),both=True)
    T('head','trunk',[H+(0,.16,-.3),H+(0,.25,-.08),H+(0,.17,.17),H+(0,-.08,.3),H+(0,-.42,.32),H+(0,-.74,.24),H+(0,-.98,.12)],[.17,.22,.2,.15,.105,.06,.004],n=9,sm_=2)
    m.sheet('head','plateb',[[H+(-.3,.02,-.24),H+(-.16,.24,-.26),H+(0,.3,-.27),H+(.16,.24,-.26),H+(.3,.02,-.24)],[H+(-.28,.06,.02),H+(-.15,.28,.03),H+(0,.35,.03),H+(.15,.28,.03),H+(.28,.06,.02)],[H+(-.16,.04,.24),H+(-.09,.16,.3),H+(0,.2,.33),H+(.09,.16,.3),H+(.16,.04,.24)]],step=(10,5),thick=.04)
    for x,y0,l in((.13,-.08,.6),(.21,-.1,.5),(.07,-.18,.7)):T('head','tend',[H+(x,y0+.12,.2),H+(x*1.25,y0-l*.4,.29),H+(x*1.1,y0-l,.16)],[.065,.055,.003],n=6,sm_=2,both=True)
    T('head','spike',[H+(.22,.12,.1),H+(.31,.22,.08),H+(.34,.36,.02)],[.06,.045,.003],n=5,both=True);m.ball('head','eye',H+(.17,.03,.2),(.04,.026,.03),look=(.6,.1,1),both=True,n=8)
    fl=lambda c:mix(veiny('946078','3c1c4c','2c1238',14.,.03,1.)(c),rgb('c89c98')[None],sm(.55,.85,fbm(c.P*4,3)+.2*c.N[:,1])*.45)
    plb=lambda c:mix(mix(rgb('34261c')[None],rgb('8c7450')[None],sm(.2,.8,fbm(c.P*5,3)+.25*c.N[:,1])),rgb('140c08')[None],np.maximum(sm(.06,.02,cells(c.P*6))*.8,sm(.93,.99,np.maximum(c.uv[:,1],abs(c.uv[:,0]*2-1)))))
    def rune(c):u,v=c.uv.T;k=abs(((u*7+.9*abs(v-.5))%1)-.5);return mix(mix(rgb('2c2820')[None],rgb('40d0c0')[None],sm(.18,.1,k)*sm(.42,.36,abs(v-.5))),rgb('8c7038')[None],sm(.4,.43,abs(v-.5)))
    def loin(c):
        u,v=c.uv.T;a=abs(u*2-1);o=np.tile(rgb('14140c'),(len(u),1))*(.7+.8*fbm(c.P*9))[:,None];o=mix(o,rgb('a08830')[None],np.maximum(sm(.76,.82,a),sm(.06,.03,abs(v-.62-.12*abs(((u*3)%1)-.5)*2))));d_=abs(u-.5)*2.2+abs(v-.38)*4.5;return mix(mix(o,rgb('a08830')[None],sm(.62,.56,d_)),rgb('38b8a8')[None],sm(.42,.36,d_))
    m.coat('volazj',hide=fl,feel=lambda c:mix(mix(fl(c),rgb('1c2438')[None],sm(.85,1.7,abs(c.P[:,0]))*.8),rgb('3c98a8')[None],sm(.05,.015,cells(c.P*9))*sm(.1,-.4,c.N[:,1])*sm(.5,.7,abs(c.P[:,0]))*.8),nail=bone('6c5c58','1c1014'),spike=blade('5c3c54','241428','6c5464','120a14'),spikeb=blade('8c7048','4c3420','b89868','18100c'),plateb=plb,belt=lambda c:mix(rgb('241c18')[None]*(.7+.7*fbm(c.P*9))[:,None],rgb('8c7038')[None],np.maximum(sm(.4,.44,abs(c.uv[:,1]-.5)),sm(.03,.015,abs(abs(((c.uv[:,0]*8)%1)-.5)-.35+.3*abs(c.uv[:,1]-.5))))),gem=gem_('2c70c0'),goldt=metal('8c6c34','2c1c0c'),cloth=loin,rune=rune,
        trunk=lambda c:mix(plb(c),rgb('140c08')[None],np.maximum(sm(.13,.03,abs(((c.uv[:,1]*13+.35*abs(np.sin(c.uv[:,0]*PI*2)))%1)-.5)),sm(.85,1,c.uv[:,1])*.7)*.8),tend=lambda c:mix(rgb('3c1c3c')[None],rgb('a06878')[None],sm(.2,.8,fbm(c.P*8)+.25*c.N[:,1]))*(1-.7*sm(.5,1,c.uv[:,1]))[:,None],eye=ember('60e0d8','d0fff0'))
    m.kind(eye='glow');m.fine(head=1.9);return m
@boss('devourer')
def devourer():
    # three heads in one mass, adrift: a pale woman's face before, two dark ones behind, a ruff of blue crystal between
    m=Mould('devourer',tris=3700,res=150);m.grain=2.8;s=m.skin;T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    s(.05,1,'mass');C=V(0,1.95,0)
    m.ell('chest','rock',C+(0,.12,-.5),(.98,.72,.68));m.ell('chest','rock',C+(.42,.2,-.5),(.66,.78,.62),both=True);m.ell('chest','rock',C+(0,.1,.05),(.62,.8,.5));m.ell('chest','rock',C+(0,-.4,-.35),(.8,.35,.6))
    def face(part,skin,F,yaw,k,sf,mouth):
        """a long face looking along yaw"""
        c,sn=np.cos(np.radians(yaw)),np.sin(np.radians(yaw));W=lambda x,y,z:F+V(x*c+z*sn,y,-x*sn+z*c)*k;e=lambda p,at,r_,rot=0:m.ell(part,p,W(*at),tuple(np.array(r_)*k),(rot,yaw,0))
        s(.022*k,sf,part+str(yaw))
        e(skin,(0,.12,0),(.4,.58,.4));e(skin,(0,-.38,.1),(.29,.34,.3));e(skin,(0,-.62,.16),(.16,.14,.16));e(skin,(0,.24,.3),(.3,.15,.12))
        for x in(-1,1):e(skin,(x*.23,-.1,.25),(.11,.075,.11));e(skin,(x*.16,.115,.385),(.15,.045,.085),);e(skin,(x*.045,-.2,.42),(.05,.045,.06))
        m.cap(part,skin,W(0,.1,.38),W(0,-.17,.5),.05*k,.06*k);e(skin,(0,-.335,.39),(.15,.04,.07));e(skin,(0,-.46,.37),(.12,.045,.07))
        for x in(-1,1):m.ell(part,'sock',W(x*.165,.035,.43),tuple(np.array((.1,.05,.07))*k),(0,yaw,0),cut=True)
        m.ell(part,'sock',W(0,-.4,.44),tuple(np.array((.115,.035 if not mouth else .06,.08))*k),(0,yaw,0),cut=True)
        return W
    Fr=C+V(0,-.12,.5);W=face('head','fair',Fr,0,1.,.5,False)
    for x in(-1,1):m.ball('head','eye',W(x*.165,.02,.385),(.085,.026,.036),look=(x*.12,0,1),rot=(0,0,0),n=10)
    face('chest','stone',C+V(.72,.06,-.62),118,1.02,.6,True);face('chest','stone',C+V(-.72,.06,-.62),-118,1.02,.6,True)
    # the ruff: shards standing out round the front face, russet outside and blue within; a tall one at the crown
    def shard(at,d,l,w,b='head',inner=True):
        at,d=V(*at),nrm(V(*d));sd=nrm(np.cross(d,(0,0,1)));u=nrm(np.cross(sd,d));u=u*np.sign(u[2]+1e-6);P=lambda t,x,z:at+d*l*t+sd*w*x+u*w*z
        m.sheet(b,'shardb',[[P(0,-.5,-.18),P(0,-.2,-.5),P(0,.2,-.5),P(0,.5,-.18)],[P(.72,-.62,-.12),P(.72,-.25,-.55),P(.72,.25,-.55),P(.72,.62,-.12)],[P(1,-.06,-.2),P(1.02,-.03,-.26),P(1.02,.03,-.26),P(1,.06,-.2)]],step=(3,2),thick=.03);m.sheet(b,'crystal',[[P(0,-.46,-.15),P(0,0,.12),P(0,.46,-.15)],[P(.71,-.57,-.09),P(.71,0,.24),P(.71,.57,-.09)],[P(.97,-.05,-.18),P(.99,0,-.12),P(.97,.05,-.18)]],step=(2,2),thick=.02)
    Z=C+V(0,.05,.36)
    for x,y,dx,dy,l,w in((0,.6,0,1,.78,.44),(.26,.52,.5,1,.52,.34),(.42,.4,1,.75,.56,.36),(.5,.14,1.3,.35,.55,.38),(.5,-.14,1.3,-.12,.5,.36),(.44,-.4,1,-.5,.42,.32),(.3,-.66,.45,-1,.66,.3),(.0,-.78,0,-1,.55,.26)):
        for sx in((1,-1) if x else(1,)):shard(Z+V(x*sx,y,0),(dx*sx,dy,.42),l,w)
    for x,y,l in((.34,.56,.42),(.2,.72,.4),(.55,.02,.4)):
        for sx in(1,-1):shard(Z+V(x*sx,y,-.14),(x*sx*1.6,y+.2,.1),l,.3)
    for x,z,l in((0,-.35,.62),(.22,-.3,.48),(-.22,-.3,.48),(.4,-.12,.4),(-.4,-.12,.4)):T('chest','under',[C+(x,-.5,z),C+(x*1.15,-.5-l*.5,z+.03),C+(x*1.2,-.55-l,z+.08)],[.16,.13,.004],n=5)
    def rock(c):
        A=np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1);n=fbm(A*4,3);e=cells(A*V(6,11,6)+1.6*(fbm(A*3+5,2)-.5)[:,None]);o=mix(rgb('0c0608')[None],rgb('54302c')[None],sm(.02,.2,e)*(.4+.9*n));o=mix(o,rgb('a88880')[None],sm(.2,.32,e)*sm(-.1,.7,c.N[:,1])*.45);return mix(o,rgb('d05c40')[None],sm(1.7,1.35,c.P[:,1]+.2*(n-.5))*.85)
    def fair(c):
        d=c.P-Fr;x=abs(d[:,0]);y=d[:,1];n=fbm(c.P*7,3);o=mix(rgb('5c4434')[None],rgb('b0946c')[None],sm(.2,.8,.55+.4*(n-.5)+.35*c.N[:,1]*.5));o=mix(o,rgb('8c3c24')[None],sm(.32,.5,y+.2*(fbm(np.stack([x*18,y*2,x*0],-1),2)-.5)));k=lambda P_,w:line(c,[Fr+V(*p) for p in P_],w)
        o=mix(o,rgb('5c2018')[None],np.maximum(sm(.055,.02,np.hypot(x-.13,(y-.3)*.8)),np.maximum(sm(.03,.012,abs(np.hypot((x-.11),(y-.34)*.7)-.1))*(y>.28),sm(.028,.01,abs(x-.3-.08*np.sin(y*14)))*(y<-.05)*(y>-.3)))*.75)
        o=mix(o,rgb('2c1410')[None],sm(.14,.02,np.hypot((x-.165)*.75,(y-.035)*1.3))*.85);o=mix(o,rgb('2c1810')[None],sm(.022,.008,abs(y-.14-.28*(x-.05)))*(x>.05)*(x<.3)*.85);o=mix(o,rgb('4c2c20')[None],sm(.02,.006,abs(x-.1-.35*(-.15-y)))*(y<-.18)*(y>-.36)*.7)
        o=mix(o,rgb('6c241c')[None],sm(.0,.03,.17-x)*sm(.065,.04,abs(y+.4))*sm(.2,.3,d[:,2])*.8);return o
    m.coat('devourer',rock=rock,fair=fair,sock=flat('100406'),stone=lambda c:mix(mix(rgb('0c0608')[None],rgb('5c3834')[None],sm(.2,.85,fbm(c.P*6,3)+.3*c.N[:,1])),rgb('8c949c')[None],sm(.55,.9,c.N[:,1]*.6+fbm(c.P*4+3)*.6)*.6)*(1-.5*sm(.05,.0,abs(fbm(c.P*5+6,3)-.5)))[:,None],shardb=lambda c:mix(rgb('3c1c14')[None],rgb('8c5040')[None],sm(.2,.8,fbm(np.stack([c.uv[:,0]*9,c.uv[:,1]*3,c.P[:,0]],-1),2)))*(1-.4*sm(.9,1,c.uv[:,1]))[:,None],crystal=lambda c:mix(mix(rgb('0c2c98')[None],rgb('38a8d8')[None],sm(.2,.9,1-c.uv[:,1]+.5*(fbm(c.P*4)-.5))),rgb('a0e8f0')[None],sm(.06,.02,abs(c.uv[:,0]-.5))*.6+sm(.6,.8,fbm(c.P*5+2))*.25),under=ramp((0,'a84430'),(.6,'d87850'),(1,'5c1c14'),by='v'),eye=ember('c8d820','f0ff80'))
    m.kind(eye='glow');m.fine(head=1.9);return m
