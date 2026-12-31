from mould import *
from boss_d1 import *
# Ogres: the two-headed mages (Deadwind's, Kiggler, Krosh, Olm, Blindeye), Mug'thol, King Gordok and Maulgar
GO=dict(hips=.95,hipx=.25,knee=(.3,.54),ankle=(.32,.15),kz=.05,spine=1.2,chest=1.62,neck=(1.98,.14),sh=(.56,1.84,0),arm=(.46,.42,.36))
def spin(ry):return eul((0,ry,0))
def ogrehead(m,H,ry=0,eyes=2,horn=1,roar=False,tusk=1.,k=1.):
    """a heavy brow, a flat nose, a jaw like a drawer with tusks up out of it"""
    R=spin(ry);G=lambda *p:H+R@(V(*p)*k);E=lambda b,p,r,a=(0,0,0),**q:m.ell('head',b,G(*p),V(*r)*k,(a[0],a[1]+ry,a[2]),**q)
    E('skin',(0,.2,-.01),(.165,.19,.185));E('skin',(0,.05,.04),(.185,.14,.17));E('skin',(0,.03,.13),(.155,.105,.1));E('skin',(0,-.05,.1),(.15,.08,.12))
    if eyes==2:
        for s in(1,-1):E('skin',(s*.075,.205,.155),(.085,.032,.045),(0,s*14,s*14))
    else:E('skin',(0,.225,.155),(.12,.034,.045))
    E('skin',(0,.115,.19),(.06,.05,.05));E('skin',(0,.17,.17),(.036,.07,.04))
    for s in(1,-1):E('skin',(s*.045,.1,.18),(.035,.03,.035));E('skin',(s*.115,.12,.12),(.06,.055,.06));E('ear',(s*.19,.13,-.02),(.024,.085,.055),(0,s*-25,s*-8))
    if roar:E('maw',(0,.0,.2),(.095,.1,.13),cut=True)
    else:E('maw',(0,.028,.23),(.115,.026,.08),cut=True)
    if eyes==2:
        for s in(1,-1):E('sock',(s*.072,.17,.19),(.036,.02,.04),(0,0,s*12),cut=True);m.ball('head','eye',G(s*.072,.168,.165),(.026*k,.018*k,.018*k),look=R@V(s*.15,0,1),n=8)
    else:E('sock',(0,.178,.2),(.052,.024,.04),cut=True);m.ball('head','eye',G(0,.176,.172),(.042*k,.024*k,.022*k),look=R@V(0,0,1),n=9)
    if roar:
        for i in range(6):
            x=(i-2.5)*.028
            for u in(0,1):m.tube('head','tooth',[G(x,(.088 if u else -.09),.215-abs(x)*.6),G(x*.98,(.055 if u else -.055)+.01*(i%2),.225-abs(x)*.6)],[.014*k,.009*k],n=5,smooth=1)
    else:
        for s in(1,-1):m.tube('head','tooth',[G(s*.085,-.015,.19),G(s*.098,.05,.225),G(s*.096,.115*tusk,.222)],[.028*k,.024*k,.003],n=6,smooth=2)
        for i in range(5):x=(i-2)*.026;m.tube('head','tooth',[G(x,.0,.215-abs(x)*.4),G(x,.036,.222-abs(x)*.4)],[.013*k,.009*k],n=5,smooth=1)
    if horn:m.lathe('head','band',[(.05*k,0),(.055*k,.015),(.045*k,.045),(.0,.05)],G(0,.37,-.01),(-6,ry,0),n=8)
    if horn==1:m.tube('head','horn',[G(0,.39,-.01),G(0,.51,-.0),G(0,.66,.015)],[.042*k,.03*k,.003],n=7,smooth=2)
    elif horn==2:m.tube('head','horn',[G(0,.39,-.01),G(.01,.44,-.02)],[.036*k,.042*k],n=6,smooth=1)
    return G
def face(c,col,H,ry,k,q,dk,eyes,warp,roar=False):
    """its face drawn: `warp` the war paint round the eyes"""
    U=(c.P-H)@spin(ry)/k;c=C(**{**c.__dict__,'P':U});h=q*(abs(U[:,0])<.24)*(U[:,1]>-.16)*(U[:,1]<.42)*(U[:,2]>-.05);L=lambda pts,w,hx,a,b=True:draw(c,col,pts,w,hx,a,b,on=h>.3)
    f=sm(.0,.09,U[:,2])
    if warp:
        if eyes==2:col=mix(col,rgb(warp)[None],h*f*np.maximum(spot(c,(.075,.175,.17),(.05,.075,.08)),spot(c,(-.075,.175,.17),(.05,.075,.08)))*.85)
        else:col=mix(col,rgb(warp)[None],h*f*spot(c,(0,.18,.17),(.09,.06,.08))*.85)
    col=mix(col,rgb(dk)[None],h*f*(spot(c,(.075,.165,.18),(.036,.022,.05))+spot(c,(-.075,.165,.18),(.036,.022,.05)) if eyes==2 else spot(c,(0,.175,.18),(.055,.026,.05)))*.8)
    for l,w,a in(([(.015,.185,.19),(.07,.19,.19),(.14,.225,.13)],.012,.6),([(.02,.29,.16),(.08,.285,.15),(.13,.27,.1)],.009,.4),([(.02,.33,.13),(.08,.325,.12)],.008,.3),([(.05,.13,.2),(.09,.08,.2),(.135,.03,.16)],.012,.55),([(.0,.06,.24),(.06,.062,.23),(.12,.045,.18),(.15,.015,.13)],.011,.55),([(.0,-.055,.21),(.07,-.05,.2),(.12,-.03,.15)],.01,.45),([(.024,.093,.23),(.04,.088,.225)],.012,.85)):col=L(l,w,dk,a)
    return mix(col,np.clip(col*1.25,0,1),(h*spot(c,(0,.13,.24),(.035,.035,.04))*.7)[:])
def spiral(c,col,at,r,hx,k=.85,ax=1):
    """a coil tattooed: on the way `ax` its arm faces, both sides"""
    q=c.P.copy();q[:,0]=abs(q[:,0]);d=q-V(*at);a,b=[d[:,i] for i in(0,1,2) if i!=ax];R=np.hypot(a,b)/r;f=(R*2.1-np.arctan2(b,a)/(2*PI))%1
    return mix(col,rgb(hx)[None],(d[:,ax]>-.02)*sm(1.02,.96,R)*sm(.30,.24,abs(f-.5))*k)
def trunk(m,hides,tris,over,H1,H2=None):
    x,e,w,y,z=body2(m,GO);m.grain=2.45
    m.hold('upperarm.*',(-4,0,-31));m.hold('lowerarm.*',(0,20,-8));m.hold('head',(-2,0,0))
    s=m.skin;s(.035,3.,'body')
    m.ell('spine','skin',(0,1.27,.09),(.55,.36,.48));m.ell('spine','skin',(0,1.1,.1),(.52,.26,.46));m.ell('hips','under',(0,.88,-.0),(.46,.17,.41));m.ell('hips','skin',(.2,.86,-.2),(.24,.22,.23),both=True)
    m.ell('chest','skin',(0,1.62,.02),(.52,.3,.37));m.ell('chest','skin',(.2,1.66,.21),(.25,.18,.17),(0,0,8),both=True);m.ell('chest','skin',(.27,1.86,-.05),(.3,.19,.25),(0,0,-14),both=True);m.ell('chest','skin',(0,1.88,-.04),(.32,.2,.25));m.ell('chest','skin',(.22,1.6,-.2),(.25,.25,.17),both=True)
    m.ell('upperarm.*','skin',(.6,1.82,0),(.25,.235,.235));m.run('upperarm.*','skin',[(.62,1.8,0),(.8,1.81,0),(1.02,1.83,0)],[.215,.2,.155]);m.run('lowerarm.*','skin',[(1.0,1.83,0),(1.17,1.84,.0),(1.43,1.84,0),(1.53,1.84,0)],[.155,.185,.13,.1])
    m.run('upperleg.*','skin',[(.24,.88,0),(.29,.6,.05)],[.25,.205]);m.run('lowerleg.*','skin',[(.3,.52,.05),(.32,.34,-.03),(.33,.15,-.02)],[.185,.19,.16])
    for h in H1,H2:
        if h is not None:m.run('head' if h is H1 or 1 else 'chest','skin',[h+(0,-.2,-.16),h+(0,-.02,-.05)],[.2,.15])
    return x,e,w,y,z
def feet(m,boot=False):
    if boot:m.run('foot.*','shoe',[(.33,.16,-.05),(.34,.1,.12)],[.17,.13]);m.ell('toes.*','shoe',(.35,.085,.26),(.17,.09,.17));return
    m.ell('foot.*','skin',(.34,.11,.05),(.17,.115,.24));m.ell('toes.*','skin',(.36,.075,.24),(.175,.075,.12))
    for i in range(4):x=.225+i*.092;m.cap('toes.*','skin',(x,.065,.3),(x+.01,.055,.385-.018*i),.058-.004*i,.05-.004*i);m.ball('toes.*','nail',(x+.012,.075,.43-.018*i),(.032,.028,.022),look=(0,.5,1),both=True,n=6)
def loin(m,mat,rows,b='hips',rim=None,step=(5,6)):m.sheet(b,mat,rows,rim=rim,step=step,thick=.022)
def cord(m,b,mat,y,r,h,sq=.86,z=.06,n=18):m.lathe(b,mat,[(r-.01,-h),(r+.022,-h*.6),(r+.03,0),(r+.022,h*.6),(r-.01,h)],(0,y,z),n=n,squash=(1,sq))
def tones(top,low,dark,light,y0=.6,y1=1.9):
    """his hide: one colour above, another below, shadow in its folds"""
    A,B=flesh(top,dark,light,k=.35),flesh(low,dark,top,k=.35);return lambda c:mix(B(c),A(c),sm(y0,y1,c.P[:,1])*sm(1.75,.9,abs(c.P[:,0])))
def bandy(a,rim,mid=None,r=.0):
    """a wrap round a forearm: cream borders, folds, a stripe of another colour"""
    def f(c):
        u=(abs(c.P[:,0])-.98)/.3;o=cloth(a,None,fold=.6)(c)
        if mid:o=mix(o,rgb(mid)[None],sm(.4,.44,u)*sm(.62,.58,u))
        return mix(o,rgb(rim)[None]*(.75+.4*fbm(c.P*20))[:,None],np.maximum(sm(.16,.13,u),sm(.84,.87,u)))
    return f
FOLDS=[('y',[(0,1.5,.4),(.18,1.49,.42),(.38,1.54,.32),(.46,1.68,.2)],.022,.55),('y',[(0,1.82,.3),(0,1.65,.35),(0,1.52,.35)],.018,.45),('y',[(0,1.47,.5),(0,1.05,.5)],.016,.35),('y',[(.02,1.33,.5),(.18,1.31,.48),(.32,1.36,.4)],.016,.35),('y',[(.0,1.19,.55),(.25,1.17,.5),(.48,1.2,.25)],.018,.35),('y',[(0,1.9,-.3),(0,1.5,-.35),(0,1.05,-.4)],.024,.5),('y',[(.08,1.62,-.35),(.3,1.5,-.35),(.47,1.45,-.15)],.02,.45),('y',[(.1,1.85,-.25),(.3,1.75,-.3),(.42,1.6,-.25)],.018,.35),('y',[(.25,1.18,-.4),(.5,1.22,-.1)],.018,.35)]
def drawn(m):
    o=[(snap(m,p,w),t,k) for w,p,t,k in FOLDS];X=lambda *p:snap(m,p,'x',(0,1.82,0));o+=[(X((.62,1.62,.15),(.78,1.66,.22),(.95,1.78,.2)),.018,.4),(X((.7,1.98,.12),(.85,1.9,.18),(.98,1.8,.18)),.016,.35),(X((1.1,1.98,.05),(1.25,1.9,.12),(1.4,1.85,.13)),.014,.35)];return o+[(snap(m,[(.12,.62,.2),(.3,.55,.3),(.46,.6,.15)],'y',(.3,0,0)),.02,.5),(snap(m,[(.18,.3,.2),(.3,.42,.25),(.45,.4,.1)],'y',(.32,0,0)),.016,.35),(snap(m,[(.2,.52,-.2),(.4,.5,-.2)],'y',(.3,0,0)),.02,.4)]
def tattoo(c,col,hx,q):
    P=c.P;X=abs(P[:,0]);K=col;col=spiral(c,col,(.86,1.96,.0),.135,hx)
    a=np.arctan2(P[:,2],P[:,1]-1.82);t=abs(((a/(2*PI)*7)%1)-.5)*2;col=mix(col,rgb(hx)[None],sm(.02,-.02,t*.13-(.72-X))*(X>.58)*.8*sm(.0,.03,X-.6)*(X<.72));return mix(K,col,q*(X>.55)*(X<1.02))
def mage(name,like,variant,coats):
    """two heads on one neck: a two-eyed one with a horn, a one-eyed one with a stub of one"""
    m=Mould(name,like=like,tris=4600 if variant=='plain' else 3700,tex=1024,res=120);HA=V(-.19,2.04,.25);HB=V(.235,2.02,.23);RA,RB=(-6,8) if variant!='kroshh' else(-2,34);KA=KB=.94
    x,e,w,y,z=trunk(m,None,0,None,HA,HB)
    feet(m)
    s=m.skin;s(.012,.9,'hands');hand(m,'skin',1.44,1.84,0,.4,.14,.056,3,'nail',curl=.75,claw=.35)
    s(.012,1.8,'head');ogrehead(m,HA,RA,2,1,k=KA);ogrehead(m,HB,RB,1,0 if variant=='olmm' else 2,k=KB)
    m.lathe('lowerarm.*','wrap',[(.19,-.15),(.228,-.14),(.236,-.1),(.226,-.05),(.234,0),(.226,.06),(.232,.1),(.222,.14),(.17,.15)],(1.13,1.83,0),(0,0,-90),n=12) if variant!='olmm' else None
    cord(m,'spine','cord',1.055,.545,.05);m.lathe('hips','cloth',[(.5,-.12),(.55,-.08),(.56,.0),(.54,.09)],(0,.94,.04),n=18,squash=(1,.86))
    if variant=='olmm':
        O=lambda a,y_,d=.025:(lambda p:p*V(1,0,1)*min(1,(.6-.28*sm(1.5,1.95,y_))/np.hypot(p[0],p[2]))+V(0,y_,0)+nrm(V(p[0],0,p[2]))*d)(m.onto((0,y_,.0),(np.sin(np.radians(a)),0,np.cos(np.radians(a)))))
        rows=[]
        for t in np.linspace(0,1,7):
            a0,a1=12+(-72-12)*t,84-24*t;Y=lambda u:1.86-.8*t+(.06*(1-t))*np.sin(u*PI);rows.append([O(a0+(a1-a0)*u,Y(u),.03) for u in np.linspace(0,1,7)])
        m.sheet('chest','robe',rows,step=(9,8),thick=.03)
        m.sheet('chest','robe',[[O(a,yy,.03) for a in np.linspace(a0,a1,5)] for yy,a0,a1 in((1.97,95,175),(1.7,120,176),(1.45,135,184),(1.2,145,192),(1.04,150,196))],step=(5,7),thick=.03)
        m.sheet('hips','robe',[[(xx,yy,zz-abs(xx+.06)*.35) for xx in np.linspace(-.25,.14,5)] for yy,zz in((1.02,.57),(.75,.6),(.45,.57),(.2,.54))],step=(6,6),thick=.025)
        m.sheet('upperarm.r','robe',[[(-.55,2.0,.24),(-.62,2.0,.2)],[(-.6,1.75,.27),(-.72,1.75,.2)],[(-.62,1.45,.24),(-.8,1.45,.16)]],step=(3,4),thick=.02)
        # the hood of the one-eyed head
        R=spin(RB);G=lambda a,t:HB+R@V(np.sin(a)*(.2+.05*t),.17+np.cos(a)*(.235+.06*t if np.cos(a)>0 else .27),.13-.33*t)
        m.sheet('head','robe',[[HB+R@V(np.sin(a)*q*(1 if np.cos(a)>0 else .95),.13+np.cos(a)*q*(1.3 if np.cos(a)>0 else .95),zz) for a in np.linspace(-2.75,2.75,15)] for q,zz in((.205,.17),(.23,.1),(.235,-.02),(.21,-.14),(.13,-.22),(.02,-.25))],step=(14,6),thick=.035)
        m.sheet('chest','robe',[[O(a,yy,d) for a in np.linspace(20,150,8)] for yy,d in((2.0,.02),(1.93,.05),(1.84,.03))],step=(9,3),thick=.03)
        # the horned head's iron eye-piece, his right shoulder's plate, gems, bracers with a glow in them, ankle cuffs
        R=spin(RA);G=lambda *p:HA+R@V(*p);m.lathe('head','iron',[(.05,0),(.055,.03),(.035,.04),(.03,.03),(0,.03)],G(-.08,.19,.17),aimY(R@V(-.2,.05,1)),n=8);m.tube('head','iron',[G(-.1,.23,.16),G(-.17,.24,.05),G(-.19,.2,-.08)],.03,n=4,flat=.5,smooth=1);m.lathe('head','iron',[(.045,0),(.05,.03),(0,.05)],G(-.18,.2,.0),aimY(R@V(-1,.1,0)),n=7)
        for i,(li,Ht,Wd,b_) in enumerate(((25,.4,.3,.23),(52,.42,.3,.24),(80,.38,.26,.22))):
            li=np.radians(li);up=V(-np.sin(li),np.cos(li),0);n=V(-np.cos(li),-np.sin(li),0);o=V(-.47-.08*i,2.0-.035*i*i,.0);q=lambda th,t:o+n*(np.cos(th)*b_*(1-.2*t))+up*(Ht*t-.05)+V(0,0,np.sin(th)*Wd*(1.1-.6*t*t))
            m.sheet('chest','iron',[[q(th,t) for th in np.linspace(-1.4,1.4,6)] for t in(0,.4,.75,1.)],rim=lambda u:.6+.4*(1-abs(u*2-1)),step=(8,4),thick=.05)
        for k in(1,-1):m.lathe('chest','gem',[(.085,-.02),(.095,.02),(.04,.07),(0,.075)],m.onto((k*.34,1.86,0),(0,0,1)),aimY((k*.2,.1,1)),n=6)
        m.lathe('lowerarm.*','iron',[(.175,-.05),(.2,-.045),(.265,.05),(.27,.075),(.2,.08)],(1.08,1.83,0),(0,0,-90),n=10);m.lathe('lowerarm.*','iron',[(.18,-.05),(.2,-.045),(.25,.03),(.25,.055),(.17,.06)],(1.24,1.84,0),(0,0,-90),n=10)
        m.lathe('lowerarm.*','magic',[(.15,-.07),(.185,-.05),(.18,.06),(.145,.08)],(1.37,1.84,0),(0,0,-90),n=10);m.tube('lowerarm.*','gem',[(1.4,2.0,0),(1.43,2.13,0)],[.06,.004],n=6,smooth=1)
        m.lathe('lowerleg.*','wrap',[(.19,-.08),(.224,-.07),(.224,.06),(.19,.07)],(.33,.32,-.04),n=11);m.lathe('foot.*','iron',[(.185,-.05),(.235,-.04),(.215,.04),(.18,.05)],(.335,.19,.0),n=10,squash=(1,1.1));m.tube('foot.*','gem',[(.34,.2,.2),(.345,.34,.25)],[.055,.004],n=5,smooth=1)
    else:
        W=.17 if variant=='plain' else .13;loin(m,'loin',[[(-W*q,yy,zz),(-W*.5*q,yy,zz+.015),(W*.5*q,yy,zz+.015),(W*q,yy,zz)] for yy,q,zz in((1.03,1,.545),(.8,1,.57),(.6,1.05,.555),(.42,1.1,.545))],rim=None if variant=='plain' else(lambda u:.8+.2*(1-abs(u*2-1))))
        if variant=='plain':loin(m,'loin',[[(-.13,yy,zz),(0,yy,zz-.01),(.13,yy,zz)] for yy,zz in((1.02,-.4),(.85,-.46),(.68,-.45))],step=(4,4))
    if variant=='kroshh':
        s(.02,.6,'pads');[m.ell('chest','pad',(k*.6,2.03,0),(.25,.13,.29),(0,0,-k*24)) for k in(1,-1)]
        for a0 in(0,180):m.sheet('hips','pelt',[[(np.sin(a)*r*1.02,yy,.05+np.cos(a)*r*.88) for a in np.radians(np.linspace(a0+22 if not a0 else a0-158+158-68+8,a0+158 if not a0 else a0+158,9))] for yy,r in((1.03,.555),(.9,.6),(.72,.605))] if a0==0 else [[(np.sin(a)*r*1.02,yy,.05+np.cos(a)*r*.88) for a in np.radians(np.linspace(202,338,9))] for yy,r in((1.03,.555),(.9,.6),(.72,.605))],rim=lambda u:.62+.38*np.sin(u*PI)**.6*(.8+.2*np.sin(u*37)),step=(12,4),thick=.03)
        m.lathe('lowerleg.*','sock2',[(.19,-.07),(.225,-.06),(.22,.0),(.225,.06),(.19,.07)],(.325,.3,-.04),n=11)
        for k in(1,-1):
            c='chest'
            for i,(li,Ht,Wd,b_) in enumerate(((66,.44,.34,.26),)):
                li=np.radians(li);up=V(k*np.sin(li),np.cos(li),0);n=V(k*np.cos(li),-np.sin(li),0);o=V(k*.55,1.98,.0);q=lambda th,t:o+n*(np.cos(th)*b_*(1-.15*t)+.04*t)+up*(Ht*t-.08)+V(0,0,np.sin(th)*Wd*(1+.15*t-.45*t*t))
                m.sheet(c,'pad',[[q(th,t) for th in np.linspace(-1.45,1.45,6)] for t in(0,.4,.75,1.)],rim=lambda u:.62+.38*abs(np.sin(u*PI*3)),step=(9,4),thick=.045)
            for zz,L,l in((.2,.36,46),(.02,.44,58),(-.18,.36,50),(.12,.3,80)):l=np.radians(l);d=V(k*np.sin(l),np.cos(l),.0);p=V(k*.66,2.06,zz);m.tube(c,'antler',[p,p+d*L*.5+V(0,-.03,0),p+d*L+V(0,.05,-.02)],[.055,.045,.003],n=5,flat=.6,up=(0,0,1),smooth=2)
            m.plate(c,'gemd',[(np.cos(a)*.085,np.sin(a)*.095) for a in np.linspace(0,2*PI,7)[:-1]],(k*.46,1.85,.28),aim((k*.25,.1,1)),thick=.05,bevel=.4)
            m.sheet(c,'sock2',[[(k*.44,1.78,.33),(k*.53,1.78,.31)],[(k*.45,1.55,.37),(k*.55,1.55,.33)],[(k*.47,1.28,.4),(k*.52,1.26,.38)]],step=(3,4),thick=.018)
        m.ball('head','antler',HA+spin(RA)@V(-.2,.03,-.02),.025,n=6)
    F=drawn(m);bib=[(V(*p)) for p in((0,0,0),)]
    for c_,k in coats.items():
        base=dict(skin=tones(*k['skin']),ear=tones(*k['skin']),under=cloth(k['cloth'],None,fold=.6),cloth=cloth(k['cloth'],None,fold=.7),cord=cloth(k['cream'],'5a4a34',fold=.5),wrap=bandy(k.get('wrap',k['cloth']),k['cream'],k.get('mid')),maw=flat('2a0a10','0c0406'),sock=flat('0c0c10'),eye=flat(k['eye']),tooth=bone('cfc4a4','6a5434'),band=flat('1c1a1c','0a0a0c'),horn=k.get('horn') or grad('4a4a50','a8a8ac'),nail=bone(k.get('nail','3a3634'),'141010'),
            loin=lambda c,k=k:mix(mix(cloth(k['cloth'],None,fold=.6)(c),rgb(k.get('mid',k['cloth']))[None],sm(.3,.22,abs(c.P[:,0]/.17))*(.5+.5*np.sin(c.P[:,1]*40))*.6),rgb(k['cream'])[None]*.9,sm(.66,.72,abs(c.uv[:,0]*2-1))))
        if variant=='olmm':base.update(robe=cloth('4e0a56','1c0224','7a2a86',fold=.8),iron=metal('2e2830','0e0c10',k=.9),gem=bone('b89c5c','4a3414'),magic=lambda c:mix(rgb('3a1048')[None],rgb('f0a0ff')[None],sm(.5,.62,fbm(c.P*V(9,12,12)+3))),wrap=cloth('7c1410','300606',fold=.7))
        if variant=='kroshh':base.update(pelt=fur('3e2614','1a0e06',k=.8),pad=lambda c:mix(mix(fur('38200f','160c05')(c),rgb('9a7a5a')[None],sm(.86,.92,c.uv[:,1])*(abs(c.uv).max()>1e-6)),rgb('80c8e0')[None],sm(.6,.64,fbm(c.P*7+4,2))*sm(.75,.6,c.uv[:,1])*.9),antler=grad('6a3c20','c8a478'),gemd=metal('4a4a4e','141416'),sock2=cloth('2e1e20','120a0c',fold=.7),loin=cloth('2e1e20','120a0c','6a4a34',fold=.7),nail=bone('3a1410','160606'))
        m.coat(c_,**base)
        if k.get('glow',1):m.kind(eye='glow')
        def over(c,col,k=k):
            q=np.maximum(c.m('skin'),c.m('ear'));K=col.copy();P=c.P;X=abs(P[:,0]);dk=k['skin'][2]
            for l,w_,g in F:col=crease(c,col,l,w_,g)
            col=tattoo(c,col,k['ink'],q)
            if variant=='olmm':
                on=(q>.5)&(P[:,2]>.05)&(X<.5)&(P[:,1]<1.9);lift=lambda pts:snap(m,pts,'y')
                for pts in([(.02,1.74,.3),(.12,1.8,.3),(.24,1.83,.3)],[(.03,1.74,.3),(.06,1.68,.3),(.2,1.66,.3)],[(.1,1.42,.4),(.07,1.56,.4),(.03,1.6,.4),(0,1.6,.4)],[(.2,1.42,.4),(.22,1.55,.4),(.16,1.62,.4),(.24,1.66,.35)]):col=draw(c,col,lift(pts),.028,k['ink'],.9,True,on)
            if variant=='kroshh':
                r=np.where(P[:,2]>0,1.62+.35*(X/.45)**1.3,1.52+.6*(X/.45))+.05*np.sin(X*60)+.04*(fbm(P*12)-.5);b=q*(P[:,1]>1.2)*sm(-.012,.012,P[:,1]-r)*(X<.62)*(1-(np.linalg.norm(P-HA-V(0,.12,.05),axis=1)<.285))*(1-(np.linalg.norm(P-HB-V(0,.12,.05),axis=1)<.285))
                col=mix(col,fur('3a2412','140a04')(c),b);t=P[:,1]-r;st=abs((X*13)%1-.5)*2;col=mix(col,rgb('88d0e8')[None],b*sm(.04,.06,t)*sm(.24-.1*st,.2-.1*st,t)*sm(.55,.4,st)*.95)
            for H,ry,ey in((HA,RA,2),(HB,RB,1)):col=face(c,col,H,ry,KA,np.maximum(q,0),'0c0c14' if variant!='plain' else dk,ey,k['warp'])
            return mix(K,col,q)
        m.over(over,only=[c_])
    m.fine(head=1.9);return m
BLUE=dict(skin=('5e8094','2a4676','18264a','86a0a6'),cloth='2c4424',cream='9a907a',mid='6a4420',ink='5e3e14',eye='c8e060',warp='5a5a2a')
@boss('twinmage','kigler','blindeyes')
def twinmage():return mage('twinmage','ogremage','plain',{'twinmage':BLUE,'kigler':{**BLUE,'skin':('587a96','264a84','162650','809ca8')},'blindeyes':dict(skin=('9a7c54','86643c','4a3018','bca078'),cloth='8a2410',cream='a89a80',mid='a03818',ink='8a2c12',eye='ffb060',warp='a87048',horn=grad('6a5434','c0b08c'))})
@boss('kroshh')
def kroshh():return mage('kroshh','ogremage','kroshh',{'kroshh':dict(skin=('7a2818','6a140e','300806','8e5230'),cloth='2e1e20',cream='a08a6c',wrap='2a1a1c',ink='3a1412',eye='60f0f0',warp='1c1a1c',horn=flat('16161a','08080a'))})
@boss('olmm')
def olmm():return mage('olmm','ogremage','olmm',{'olmm':dict(skin=('5a5660','2a2a36','121218','7a7680'),cloth='7c1410',cream='9a9486',ink='9a8c6c',eye='ff4020',warp='141218',horn=grad('6a5020','c8ac6c'),nail='6a1c10')})

def kit(k):
    return dict(skin=tones(*k['skin']),ear=tones(*k['skin']),under=cloth(k['cloth'],None,fold=.6),cloth=cloth(k['cloth'],None,fold=.7),cord=cloth(k['cream'],'5a4a34',fold=.5),wrap=bandy(k['cloth'],k['cream']),maw=flat('2a0a10','0c0406'),sock=flat('0c0c10'),eye=flat(k['eye']),tooth=bone('cfc4a4','6a5434'),band=flat(k.get('band','2a140c'),'0a0606'),horn=k['horn'],nail=bone(k.get('nail','3a2418'),'140c08'))
@boss('mugthul')
def mugthul():
    m=Mould('mugthul',tris=4600,tex=1024,res=120);H=V(0,2.02,.25);trunk(m,None,0,None,H);feet(m);s=m.skin
    s(.012,.9,'hands');hand(m,'skin',1.44,1.84,0,.4,.14,.056,3,'nail',curl=.75,claw=.5)
    s(.012,1.8,'head');ogrehead(m,H,0,2,1)
    m.lathe('lowerarm.*','wrap',[(.19,-.15),(.228,-.14),(.236,-.1),(.226,-.05),(.234,0),(.226,.06),(.232,.1),(.222,.14),(.17,.15)],(1.13,1.83,0),(0,0,-90),n=12)
    cord(m,'spine','cord',1.055,.545,.05);m.lathe('hips','cloth',[(.5,-.12),(.55,-.08),(.56,.0),(.54,.09)],(0,.94,.04),n=18,squash=(1,.86))
    loin(m,'loin',[[(-.17*q,yy,zz),(-.085*q,yy,zz+.015),(.085*q,yy,zz+.015),(.17*q,yy,zz)] for yy,q,zz in((1.03,1,.545),(.8,1,.57),(.6,1.05,.555),(.42,1.1,.545))])
    F=drawn(m);k=dict(skin=('9a6e30','80561f','3e2410','b8924a'),cloth='141c5a',cream='a49a8c',eye='58b8f0',horn=grad('5a2c16','c4b08c'))
    m.coat('mugthul',**kit(k),loin=lambda c:mix(cloth('141c5a',None,fold=.8)(c),rgb('a49a8c')[None],sm(.62,.68,abs(c.uv[:,0]*2-1))));m.kind(eye='glow')
    def over(c,col):
        q=np.maximum(c.m('skin'),c.m('ear'));K=col.copy();P=c.P
        for l,w_,g in F:col=crease(c,col,l,w_,g)
        col=mix(col,rgb('4a2c14')[None],q*sm(.56,.7,fbm(P*9+2))*sm(1.2,.6,P[:,1])*.45)
        col=tattoo(c,col,'145a70',q);U=P-H
        C_=C(**{**c.__dict__,'P':U*V(1,1,1)});col=face(c,col,H,0,1.,q,'2a160a',2,None)
        col=mix(col,rgb('1a4a7a')[None],q*sm(.1,.14,U[:,2])*np.maximum(spot(C_,(-.09,.17,.18),(.05,.1,.08)),spot(C_,(.09,.17,.18),(.05,.1,.08)))*.85);col=mix(col,rgb('3a2010')[None],q*sm(.12,.16,U[:,2])*sm(.5,.6,fbm(V(1,.3,1)*P*40))*spot(C_,(0,.075,.2),(.12,.03,.1))*.7)
        return mix(K,col,q)
    m.over(over);m.fine(head=1.9);return m
@boss('gordokk')
def gordokk():
    m=Mould('gordokk',tris=2700,tex=1024,res=120);H=V(0,2.0,.25);trunk(m,None,0,None,H);feet(m,True);s=m.skin
    s(.012,.9,'hands');m.cap('hand.*','glove',(1.38,1.84,0),(1.5,1.84,0),.14,.13);hand(m,'glove',1.44,1.84,0,.4,.14,.058,3,'nail',curl=.8,claw=.4)
    s(.012,1.8,'head');ogrehead(m,H,0,2,0)
    # trousers in rags with red bands and fur, boots with fur tops
    s(.02,1.2,'breech');m.ell('hips','breech',(0,.89,.02),(.54,.19,.48));m.ell('hips','breech',(.21,.85,-.21),(.27,.24,.255),both=True);m.run('upperleg.*','breech',[(.25,.88,0),(.3,.56,.06)],[.275,.24])
    for b,x_,yy,r,h,mt in(('upperleg.*',.3,.56,.27,.07,'fur'),('lowerleg.*',.325,.3,.235,.06,'fur'),('lowerleg.*',.315,.44,.22,.045,'redm')):m.lathe(b,mt,[(r*.72,-h*1.5),(r*1.06,-h),(r,.0),(r*.86,h),(r*.7,h*1.1)],(x_,yy,.04 if yy>.5 else -.02),n=13)
    m.sheet('upperleg.*','redp',[[(np.sin(a)*q+.27,yy,.04+np.cos(a)*q) for a in np.radians(np.linspace(-30,130,7))] for yy,q in((.95,.29),(.78,.33),(.62,.32))],rim=lambda u:.72+.28*(1-abs(u*2-1)),step=(7,4),thick=.04)
    # belly plate, two breast plates, the chains that hold them
    P1=[(k*.24,1.68,.4) for k in(1,-1)];bz=m.onto((0,1.24,0),(0,-.06,1));m.lathe('spine','disc',[(.31,-.05),(.33,-.02),(.32,.015),(.29,.02),(.27,.0),(.2,.05),(.1,.075),(0,.085)],bz-V(0,0,.0),aimY((0,-.12,1)),n=18)
    D=[]
    for k,rd in((1,.17),(-1,.135)):
        p=m.onto((k*.23,1.62,0),(0,0,1));D.append(p);m.lathe('chest','disc',[(rd,-.04),(rd*1.1,-.01),(rd*1.05,.02),(rd*.9,.02),(rd*.85,.01),(rd*.4,.05),(0,.055)],p,aimY((k*.25,.1,1)),n=12)
        pts=[H+(k*.17,.02,-.16),(k*.27,1.98,.12),(k*.27,1.86,.26),p+V(k*.0,rd,.02)];links(m,'chest','chain',pts,.05,.016,n=7);links(m,'spine','chain',[p+V(0,-rd,.02),p+V(-k*.03,-rd-.12,.07),bz+V(k*.2,.27,.02)],.05,.016,n=4)
    m.lathe('hips','belt',[(.5,-.07),(.55,-.06),(.56,.0),(.55,.05),(.5,.06)],(0,1.0,.05),n=18,squash=(1,.87))
    for a in np.radians((35,75,115,150,180,-35,-75,-115,-150)):m.plate('hips','plate',[(-.08,.05),(.08,.05),(.07,-.04),(0,-.09),(-.07,-.04)],(np.sin(a)*.575,.99,.05+np.cos(a)*.5),(0,np.degrees(a),0),thick=.035,bow=.03)
    m.sheet('hips','plate',[[(-.17,.93,-.47),(0,.95,-.5),(.17,.93,-.47)],[(-.2,.84,-.5),(0,.84,-.54),(.2,.84,-.5)],[(-.1,.7,-.48),(0,.68,-.51),(.1,.7,-.48)]],step=(5,4),thick=.035)
    # arms: fur, a studded red band, fur; shoulders black over red over ivory
    for x_,r in((1.03,.2),(1.33,.17)):m.lathe('lowerarm.*','fur',[(r*.7,-.1),(r*1.08,-.08),(r*1.22,.0),(r*1.0,.08),(r*.7,.09)],(x_,1.835,0),(0,0,-90),n=12)
    m.lathe('lowerarm.*','redm',[(.17,-.09),(.205,-.08),(.215,0),(.2,.08),(.16,.09)],(1.18,1.835,0),(0,0,-90),n=12)
    for a in(0,1.05,2.1,3.14,4.2,5.25):m.ball('lowerarm.*','stud',(1.18,1.835+.215*np.cos(a),.215*np.sin(a)),(.03,.03,.02),look=(0,np.cos(a),np.sin(a)),both=True,n=5)
    s(.02,.9,'pads')
    for k in(1,-1):
        m.ell('chest','black',(k*.6,2.05,0),(.25,.13,.29),(0,0,-k*22));m.ell('chest','redpad',(k*.68,1.96,0),(.24,.13,.3),(0,0,-k*34))
        for i,(li,Ht,Wd,b_,mt) in enumerate(((84,.4,.33,.25,'redp'),)):
            li=np.radians(li);up=V(k*np.sin(li),np.cos(li),0);n=V(k*np.cos(li),-np.sin(li),0);o=V(k*(.44+.09*i),2.0-.03*i*i,.0);q=lambda th,t:o+n*(np.cos(th)*b_*(1-.25*t))+up*(Ht*t-.12)+V(0,0,np.sin(th)*Wd*(1+.1*t-.55*t*t))
            i=2;o=V(k*.6,1.95,0);m.sheet('chest',mt,[[q(th,t) for th in np.linspace(-1.5,1.5,7)] for t in(0,.4,.75,1.)],rim=lambda u:.8+.2*np.sin(u*PI),step=(9,4),thick=.06)
        for zz,L,l in((.2,.3,98),(0,.4,104),(-.2,.3,98)):l=np.radians(l);d=V(k*np.sin(l),np.cos(l),0);p=V(k*.78,1.9,zz*.9);m.tube('chest','tusk',[p,p+d*L*.5,p+d*L+V(0,-.05,0)],[.085,.065,.003],n=6,smooth=2)
    # helm
    m.lathe('head','black',[(.19,-.02),(.212,-.01),(.215,.05),(.19,.12),(.12,.17),(0,.19)],H+(0,.215,.0),(-4,0,0),n=16,squash=(.93,1.02))
    m.tube('head','redm',ring(H+(0,.232,.0),(.205,.225),1,15,lambda a:-.012*np.sin(a)),.04,n=4,flat=.5,up=(0,1,0),smooth=1,cap=False)
    m.plate('head','redm',[(-.05,.0),(-.03,.12),(0,.17),(.03,.12),(.05,.0),(0,-.05)],H+(0,.24,.218),(-24,0,0),thick=.03)
    for k in(1,-1):m.sheet('head','redp',[[H+(k*.2,.24,.12),H+(k*.225,.24,0),H+(k*.2,.24,-.14)],[H+(k*.225,.1,.13),H+(k*.25,.08,.0),H+(k*.22,.08,-.15)],[H+(k*.2,-.04,.15),H+(k*.235,-.1,.02),H+(k*.2,-.1,-.13)]],step=(4,4),thick=.03)
    m.tube('head','horn',[H+(0,.34,.1),H+(0,.48,.13),H+(0,.64,.12)],[.055,.038,.003],n=7,smooth=2);m.tube('head','horn',[H+(.18,.27,.04),H+(.29,.31,.05),H+(.33,.43,.07),H+(.27,.54,.09)],[.058,.052,.038,.003],n=6,smooth=2,both=True)
    # the great horned fist
    m.lathe('hand.r','redp',[(.13,-.16),(.2,-.14),(.28,.0),(.27,.14),(.2,.26),(.0,.3)],(-1.6,1.82,0),(0,0,90),n=11);m.lathe('hand.r','tusk',[(.2,-.02),(.31,.0),(.3,.03),(.2,.05)],(-1.47,1.82,0),(0,0,90),n=11)
    for a,L,w_ in((0,.5,.9),(1.1,.34,.3),(2.4,.34,.3),(3.6,.34,.3),(5.0,.34,.3)):d=nrm(V(-w_,np.cos(a)*(.3 if a==0 else 1),np.sin(a)*(1 if a else .0)));p=V(-1.68,1.82,0)+V(0,np.cos(a),np.sin(a))*.13;m.tube('hand.r','tusk',[p,p+d*L*.55,p+d*L+V(-.05,0,0)],[.1,.07,.003],n=6,smooth=2)
    F=drawn(m);k=dict(skin=('97795a','7c5c3e','3c2616','b49a78'),cloth='1c1412',cream='6a5c50',eye='f07030',horn=grad('4a3222','cabd9c'),nail='1a1412')
    dome=lambda c:mix(metal('504844','14100e',k=.8)(c),rgb('a49a90')[None],sm(.35,.0,abs(np.hypot(c.L[:,0],c.L[:,2])/max(1e-6,np.hypot(c.L[:,0],c.L[:,2]).max())-.45)/.3)*.0+.45*sm(.6,.9,.5+.5*np.cos(np.hypot(c.L[:,0],c.L[:,2])*42))*sm(.4,.6,fbm(c.P*6)+.15))
    m.coat('gordokk',**{**kit(k),'glove':leather('2e2623','100c0a'),'shoe':leather('2c211c','0e0a08'),'breech':leather('30241f','120c0a'),'fur':fur('4a3c30','1c1410',k=.9,way=(0,-1,0)),'redm':metal('5a180e','1e0604',k=.9),'redp':lambda c:mix(mix(metal('6a2010','200806',k=.9)(c),rgb('9a8a70')[None],sm(.7,.8,c.uv[:,1])*.8),rgb('8a7a6a')[None],sm(.62,.7,fbm(c.P*4+3,2))*.3),'plate':metal('5e5650','1c1614'),'belt':metal('4e160c','180504'),'redpad':metal('5e1c0e','1e0804',k=.9),'black':metal('342c2a','0a0808',k=.9),'chain':metal('3e362e','14100c'),'stud':metal('8a8074','2a221c'),'tusk':bone('c0b08c','5a4426'),'disc':dome})
    m.kind(eye='glow')
    def over(c,col):
        q=np.maximum(c.m('skin'),c.m('ear'));K=col.copy();P=c.P
        for l,w_,g in F:col=crease(c,col,l,w_,g)
        col=mix(col,rgb('7a4a24')[None],q*sm(1.25,1.08,P[:,1])*.5);col=tattoo(c,col,'7a2210',q);col=face(c,col,H,0,1.,q,'22120a',2,'6a2014')
        d=c.m('disc');bz_=[(bz,.32)]+[(p,r) for p,r in zip(D,(.17,.135))]
        for p,r in bz_:e=np.linalg.norm((P-p)[:,:2],axis=1)/r;col=mix(col,rgb('6a1e10')[None],d*(e<1.3)*sm(.86,.92,e)*.95)
        return mix(K,col,np.maximum(q,d))
    m.over(over);m.fine(head=1.9);return m
@boss('maulgarr')
def maulgarr():
    m=Mould('maulgarr',tris=3300,tex=1024,res=120);H=V(0,1.93,.34);trunk(m,None,0,None,H)
    m.ell('chest','skin',(0,1.95,-.08),(.36,.24,.27));m.ell('chest','skin',(0,1.75,-.22),(.36,.3,.2));m.run('head','skin',[(0,1.95,.05),(0,2.02,.25)],[.27,.21]);feet(m);m.ell('toes.*','skin',(.36,.09,.26),(.2,.09,.15));m.ell('hips','under',(0,.9,.0),(.5,.16,.43));s=m.skin
    s(.012,.9,'hands');hand(m,'skin',1.45,1.84,0,.46,.15,.06,4,'nail',curl=.45,claw=.3)
    s(.012,1.8,'head');K_=1.14;G=ogrehead(m,H,0,1,0,roar=True,k=K_);m.ell('head','skin',H+(0,-.13,.13),(.135,.075,.12))
    # horns: two tall ones on his brow, more behind, two great ones out of his back
    for p,d,r in(((-.045,.36,.06),(-.0,.52,.1),.055),((.05,.36,.05),(.05,.48,.03),.055),((.14,.32,-.02),(.14,.2,-.1),.05),((-.14,.32,-.04),(-.12,.17,-.1),.05)):p=H+V(*p);d=V(*d);m.tube('head','horn',[p-d*.1,p+d*.35+V(np.sign(d[0])*.015,0,.02),p+d*.7,p+d],[r*1.2,r,r*.72,r*.3],n=6,smooth=2)
    for p,d,r in(((.24,1.98,-.22),(.2,.62,-.42),.15),((-.2,2.0,-.24),(-.1,.38,-.3),.11),((.45,2.0,-.12),(.16,.3,-.12),.07),((-.03,2.14,-.1),(0,.3,-.16),.075),((.18,2.12,-.02),(.08,.24,-.08),.06),((-.24,2.12,-.02),(-.05,.24,-.1),.06),((.4,1.8,-.32),(.16,.2,-.26),.07)):
        p=V(*p);d=V(*d);m.tube('chest','horn',[p-d*.15,p+d*.3+V(0,-.02,-.04),p+d*.68+V(0,-.01,-.03),p+d],[r*1.25,r,r*.65,.008],n=7,smooth=2 if r>.1 else 1)
    # one shoulder of stone with a spike, red hide showing under it; a chain across him
    s(.02,.7,'pad');m.ell('chest','stone',(-.6,2.05,.0),(.28,.16,.31),(0,0,24));m.ell('chest','stone',(-.7,1.99,.0),(.23,.13,.27),(0,0,40))
    for i,(li,Ht,Wd,b_,mt) in enumerate(((84,.46,.38,.25,'red'),)):
        li=np.radians(li);up=V(-np.sin(li),np.cos(li),0);n=V(-np.cos(li),-np.sin(li),0);o=V(-.56,1.98,.0);q=lambda th,t:o+n*(np.cos(th)*b_*(1-.15*t))+up*(Ht*t-.12)+V(0,0,np.sin(th)*Wd*(1+.1*t-.45*t*t));m.sheet('chest',mt,[[q(th,t) for th in np.linspace(-1.5,1.5,7)] for t in(0,.4,.75,1.)],rim=lambda u,i=i:.78+.22*(abs(np.sin(u*PI*4)) if i==0 else np.sin(u*PI)),step=(12 if i==0 else 9,4),thick=.07 if i else .03)
    p=V(-.74,2.12,.06);m.tube('chest','stone',[p-(-.08,.08,0),p+(-.1,.15,.02),p+(-.2,.32,.04)],[.12,.07,.004],n=7,smooth=1)
    m.ball('chest','iron',(-.42,1.9,.36),(.05,.05,.03),look=(-.2,.1,1),n=7)
    f=lambda a,yy:(lambda p:p+nrm(V(p[0],0,p[2]))*.02)(m.onto((0,yy,0),(np.sin(np.radians(a)),0,np.cos(np.radians(a)))))
    links(m,'chest','iron',[V(-.42,1.9,.37)]+[f(a,yy) for a,yy in((-32,1.72),(-10,1.6),(15,1.48),(42,1.36),(68,1.27))],.085,.024,n=9);links(m,'chest','iron',[f(a,yy) for a,yy in((68,1.27),(95,1.24),(120,1.32),(150,1.44),(180,1.56),(205,1.68))]+[V(-.36,1.86,-.36)],.085,.024,n=11)
    # bracers, the kilt
    m.lathe('lowerarm.*','fluff',[(.14,-.16),(.225,-.15),(.21,-.1),(.2,.1),(.215,.19),(.14,.2)],(1.15,1.835,0),(0,0,-90),n=13)
    m.lathe('lowerarm.*','red',[(.2,-.12),(.245,-.11),(.25,.0),(.235,.11),(.19,.12)],(1.15,1.835,0),(0,0,-90),n=13)
    for a in np.arange(6)*PI/3+.3:m.ball('lowerarm.*','stud',(1.15,1.835+.25*np.cos(a),.25*np.sin(a)),(.036,.036,.022),look=(0,np.cos(a),np.sin(a)),both=True,n=6)
    m.lathe('hips','red',[(.5,-.1),(.55,-.08),(.56,.0),(.55,.06),(.5,.08)],(0,.99,.05),n=18,squash=(1,.87))
    El=lambda a,r,yy:(np.sin(np.radians(a))*r,yy,.05+np.cos(np.radians(a))*r*.87)
    for a in(52,82,112,-52,-82,-112):m.sheet('hips','red',[[El(a-13,.57,1.0),El(a,.58,1.0),El(a+13,.57,1.0)],[El(a-12,.6,.85),El(a,.61,.85),El(a+12,.6,.85)],[El(a-9,.61,.7+.03*(abs(a)>100)),El(a,.62,.66),El(a+9,.61,.7)]],step=(3,4),thick=.025);m.ball('hips','stud',El(a,.63,.76),(.035,.035,.02),look=El(a,1,0),n=5)
    for sg,L in((1,1.),(-1,1.05)):
        z_=lambda u:(.56+.02*u if sg>0 else -.47-.04*u);W=.24 if sg>0 else .27
        m.sheet('hips','fluff',[[(x_*W,yy,z_(u)) for x_ in(-1,-.5,0,.5,1)] for u,yy in((0,.98),(1,.7),(1.2,.44))],rim=lambda u:.8+.2*abs(np.sin(u*34))*np.sin(u*PI)**.3,step=(12,4),thick=.02)
        m.sheet('hips','red',[[(x_*W*.8,yy,z_(u)+.028*sg) for x_ in(-1,-.5,0,.5,1)] for u,yy in((0,1.0),(1,.74),(1.2,.52))],rim=lambda u:.8+.2*np.sin(u*PI),step=(6,5),thick=.02)
    m.ball('hips','skull',(0,.76,.62),(.062,.055,.03),look=(0,0,1),n=8);m.box('hips','skull',(0,.69,.62),(.05,.04,.025));m.ball('hips','stud',(.12,.93,.61),(.035,.035,.02),both=True,n=6);[m.ball('hips','stud',(x_,.58,.625),(.025,.025,.015),n=5) for x_ in(-.05,.05)]
    F=drawn(m);k=dict(skin=('8e5e42','7a4028','44180c','aa8262'),cloth='4a120a',cream='8a7a6a',eye='ff9040',horn=None,nail='5a2414')
    red=lambda c:mix(leather('5a140c','260604')(c),rgb('8a3a28')[None],sm(.55,.66,fbm(c.P*5+7))*.5)
    m.coat('maulgarr',**{**kit(k),'horn':lambda c:mix(rgb('5c1e12')[None],rgb('b0907c')[None],sm(.35,1.,c.uv[:,1]+.3*(fbm(c.P*V(20,5,20))-.5)))*(.8+.35*fbm(c.P*22))[:,None],'red':red,'stone':lambda c:mix(flesh('665e58','2a2320','928a80',k=.7)(c),rgb('17100e')[None],sm(.035,.012,abs(fbm(c.P*7)-.5))*.7),'iron':metal('4a423a','16120e'),'fluff':fur('9a9088','4a403a',way=(0,-1,0),k=.8),'stud':metal('9a9088','3a302a'),'skull':bone('b8a888','4a3a28'),'tooth':bone('c8a878','6a3a20'),'maw':flat('3a0a08','140202')});m.kind(eye='glow')
    def over(c,col):
        q=np.maximum(c.m('skin'),c.m('ear'));K=col.copy();P=c.P;X=abs(P[:,0])
        for l,w_,g in F:col=crease(c,col,l,w_,g)
        rd=np.maximum(sm(-.02,-.25,P[:,2])*sm(1.7,1.95,P[:,1]),sm(.5,.15,P[:,1]));rd=np.maximum(rd,sm(2.1,2.3,P[:,1]));col=mix(col,rgb('5a1c12')[None],q*clip(rd*(.6+.8*(fbm(P*7)-.3)),0,.8))
        fl=1.1+.2*np.maximum(0,np.sin(X*11+.6))+.1*np.sin(X*23);col=mix(col,rgb('5e1c10')[None],q*sm(.015,-.015,P[:,1]-fl+.09)*(P[:,1]>.8)*(X<.62)*.75)
        col=mix(col,rgb('3a1a12')[None],q*sm(.17,.11,cells(P*9,'near'))*sm(.5,.6,fbm(P*3+9))*(P[:,1]>1.2)*.7)
        col=face(c,col,H,0,K_,q,'4a140a',1,None,True)
        U=(P-H)/K_;C_=C(**{**c.__dict__,'P':U});h=q*(U[:,2]>.05)*(U[:,1]<.3)*(X<.3);col=draw(c,col,[H+V(*p)*K_ for p in((0,.115,.25),(.07,.09,.22),(.105,.0,.17),(.07,-.1,.17),(0,-.115,.2))],.016,'5e160e',.85,True,h>.3);col=mix(col,rgb('d85020')[None],h*spot(C_,(0,.18,.18),(.1,.05,.07))*.35)
        return mix(K,col,q)
    m.over(over);m.fine(head=1.9);return m
