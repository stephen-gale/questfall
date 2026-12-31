from mould import *
from boss_d1 import *
# Feugen and Stalagg, flesh giants bent double; Thaddius, sewn of the both of them
def giant(name,coats):
    m=Mould('feugenn',like='feugenn',tris=4500,tex=1024,res=120);x0,e,w,y,z=body2(m,dict(hips=1.02,hipx=.27,knee=(.46,.62),ankle=(.6,.15),kz=.14,az=-.06,spine=1.2,chest=1.58,cz=.06,neck=(1.72,.52),sh=(.56,1.82,.2),arm=(.62,.5,.72)));m.grain=2.5
    m.hold('spine',(8,0,0));m.hold('upperarm.*',(0,0,14));m.hold('lowerarm.*',(0,0,-34));m.hold('head',(-6,0,0))
    s=m.skin;s(.035,3.2,'body')
    m.ell('chest','skin',(0,1.95,-.02),(.52,.4,.4),(24,0,0));m.ell('chest','skin',(0,2.14,.0),(.34,.27,.29),(20,0,0));m.ell('chest','skin',(.3,1.86,.16),(.32,.26,.26),(0,0,-12),both=True);m.ell('chest','skin',(0,1.7,.02),(.42,.3,.29))
    m.ell('spine','skin',(0,1.38,-.06),(.3,.3,.21));m.ell('hips','pants',(0,1.0,-.08),(.36,.26,.31));m.ell('hips','pants',(.17,.92,-.13),(.2,.2,.24),both=True)
    m.ell('upperarm.*','skin',(.6,1.86,.18),(.27,.25,.25));m.run('upperarm.*','skin',[(.62,1.85,.2),(.88,1.85,.2),(1.12,1.83,.2)],[.23,.225,.185]);m.ell('upperarm.*','skin',(.92,1.74,.22),(.18,.12,.15))
    m.run('lowerarm.*','raw',[(1.12,1.82,.2),(1.36,1.82,.2),(1.7,1.82,.2)],[.085,.1,.07]);m.run('lowerarm.*','raw',[(1.14,1.8,.27),(1.4,1.8,.25),(1.66,1.82,.22)],[.04,.05,.04])
    m.run('upperleg.*','raw',[(.27,1.0,-.02),(.38,.8,.1),(.47,.62,.15)],[.13,.115,.085]);m.run('lowerleg.*','wrap',[(.47,.62,.14),(.53,.4,.02),(.6,.16,-.05)],[.1,.135,.135]);m.ell('foot.*','skin',(.62,.1,.07),(.17,.1,.27));m.ell('toes.*','skin',(.63,.07,.27),(.18,.065,.13))
    m.cap('head','skin',(0,1.86,.3),(0,1.78,.56),.2,.14);m.ell('spine','gore',(0,1.45,.2),(.2,.26,.16),cut=True)
    m.cap('hand.*','skin',(1.62,1.82,.2),(1.78,1.82,.2),.1,.11);s(.018,1.1,'hands');hand(m,'skin',1.66,1.82,.2,.84,.25,.078,4,'claw',curl=.5,claw=.75)
    H=m.at_('head')+V(0,.03,.03);s(.012,1.5,'head')
    m.ell('head','skin',H+(0,.17,.16),(.145,.16,.17));m.ell('head','skin',H+(0,.24,.12),(.15,.14,.16));m.ell('head','skin',H+(0,.075,.29),(.115,.035,.05));m.ell('head','skin',H+(.085,.0,.25),(.045,.05,.07),both=True);m.ell('head','skin',H+(0,.01,.325),(.032,.05,.03));m.ell('head','skin',H+(0,-.065,.3),(.09,.035,.05))
    m.run('head','skin',[H+(.105,.02,.14),H+(.1,-.14,.2),H+(.05,-.25,.29)],[.05,.045,.042],both=True);m.ell('head','skin',H+(0,-.27,.3),(.07,.05,.05));m.ell('head','maw',H+(0,-.14,.18),(.08,.13,.1))
    m.ell('head','sock',H+(.056,.045,.325),(.034,.022,.04),both=True,cut=True)
    m.ball('head','glow',H+(.056,.043,.3),(.02,.016,.014),look=(.1,0,1),both=True,n=8)
    for x,h in((-.07,.05),(-.035,.07),(0,.05),(.035,.07),(.07,.05)):m.tube('head','tooth',[H+(x,-.085,.318-abs(x)*.3),H+(x,-.085-h,.33-abs(x)*.3)],[.016,.003],n=5,smooth=1);m.tube('head','tooth',[H+(x*.9,-.25,.32-abs(x)*.3),H+(x*.95,-.25+h*1.15,.335-abs(x)*.3)],[.016,.003],n=5,smooth=1)
    m.sheet('head','maw',[[H+(-.04,-.2,.2),H+(.04,-.2,.2)],[H+(-.045,-.19,.3),H+(.045,-.19,.3)],[H+(-.02,-.24,.37),H+(.02,-.24,.37)]],thick=.03,step=(4,4))
    # the bolt through his skull; the mane down his cheeks
    m.tube('head','bolt',[H+(-.25,.09,.14),H+(.25,.09,.14)],.034,n=6,smooth=1)
    for k in(1,-1):m.lathe('head','bolt',[(0,0),(.055,.0),(.06,.03),(.05,.08),(.075,.1),(.078,.14),(0,.145)],H+(.15*k,.09,.14),(0,0,-90*k),n=6)
    for k in(1,-1):
        for i,(a,b,c_,r) in enumerate((((.13,.08,.16),(.2,-.1,.14),(.23,-.34,.1),.07),((.11,-.06,.22),(.18,-.24,.22),(.2,-.47,.2),.065),((.08,-.18,.28),(.13,-.34,.27),(.13,-.56,.28),.055),((.12,.06,.05),(.22,-.12,.02),(.27,-.3,-.03),.07))):m.tube('head','hair',[H+V(a[0]*k,*a[1:]),H+V(b[0]*k,*b[1:]),H+V(c_[0]*k,*c_[1:])],[r*.7,r,.006],n=5,flat=.6,up=(k,0,.4),smooth=2)
    for x in(-.03,.03):m.tube('head','hair',[H+(x,-.27,.3),H+(x*1.5,-.4,.33),H+(x*1.2,-.54,.33)],[.03,.04,.005],n=5,smooth=2)
    HB=m.at_('head');GK=1.32;grow(m,HB,GK)
    # bare ribs hanging from an open chest
    for k in(1,-1):
        for i,(yy,zz,L) in enumerate(((1.68,.32,.3),(1.6,.26,.34),(1.52,.18,.36),(1.46,.08,.32))):m.tube('chest','rib',[(k*(.2+.03*i),yy+.12,zz),(k*(.36+.02*i),yy,zz+.06),(k*(.35+.02*i),yy-L*.6,zz+.13),(k*(.26+.02*i),yy-L,zz+.12)],[.03,.045,.04,.006],n=5,flat=.6,up=(k,0,.2),smooth=2)
    for i,a in enumerate((-.06,.05,.0)):m.tube('spine','gut',[(a,1.6-.04*i,.12),(a*2,1.42,.2+.02*i),(-a,1.26,.17)],.045,n=5,smooth=2)
    # torn breeches, a sash, wrapped shins
    m.tube('spine','sash',ring((0,1.22,-.05),(.33,.28),1,13,lambda a:.015*np.cos(a*3)),.055,n=5,flat=.7,smooth=1,cap=False);m.tube('spine','sash',ring((0,1.15,-.06),(.35,.3),1,13,lambda a:.015*np.sin(a*2)),.05,n=5,flat=.7,smooth=1,cap=False)
    rag=lambda u:.55+.45*abs(np.sin(u*21+.4))**.7*(.75+.25*np.sin(u*50))
    m.sheet('hips','pants',[[(np.sin(a)*.38,1.1,np.cos(a)*.32-.07) for a in np.linspace(-PI,PI,9)],[(np.sin(a)*.44,.92,np.cos(a)*.37-.09) for a in np.linspace(-PI,PI,9)],[(np.sin(a)*.49,.71,np.cos(a)*.37-.07) for a in np.linspace(-PI,PI,9)]],rim=rag,step=(26,3),thick=.02)
    for i in range(4):
        t=i/3.6;c=V(.485+.115*t,.56-.4*t,.1-.15*t);q=ring(c,(.145+.02*np.sin(i*2),.15),1,9,lambda a,i=i:.02*np.sin(a*2+i));m.tube('lowerleg.*','wrap',q,.034,n=4,flat=.5,up=(0,1,0),smooth=1,cap=False)
    toes(m,'toes.l','claw',.63,.36,.06,.13,4,.036,.07);toes(m,'toes.r','claw',-.63,.36,.06,.13,4,.036,.07)
    for c,k in coats.items():
        m.coat(c,skin=flesh(k['skin'],k['dark'],k['light'],k=.55),raw=lambda q,k=k:mix(flesh(k['raw'],'48200f',k['bone'],k=.9)(q),rgb('b0a898')[None],sm(.56,.66,fbm(q.P*(V(6,30,30) if abs(q.P[:,1].mean())>1.4 else V(30,6,30)),2))*.65),pants=cloth('3e2c1a','1c120a',fold=.7),gore=skinned('5a1610','200605',k=.9),claw=bone('3c403e','16181a'),maw=flat('5c1614','1a0505',k=.7),sock=flat('1c1614'),glow=flat(k['eye']),tooth=bone('d8c8a0','7a5a34'),bolt=metal('b09c84','5a4836',k=.6),hair=fur('302428','0e0a0c',way=(0,1,.1),k=.9),rib=bone('90684a','4a2a18'),gut=skinned('8a3228','3a100c'),sash=cloth('382c4c','16101e',fold=.8),wrap=lambda q:mix(rgb('8a7658')[None],rgb('3a2c1e')[None],clip(sm(.35,.95,.5+.5*np.sin(q.P[:,1]*62+3*np.sin(q.P[:,0]*9)+4*fbm(q.P*6)))*.85,0,1)))
    m.kind(glow='glow')
    sp=snap(m,[(0,2.3,-.3),(0,1.95,-.5),(0,1.6,-.3),(0,1.32,-.25)],'y',(0,0,.0))
    fo=[(snap(m,l,'y'),w,g) for l,w,g in(([(.05,1.9,-.4),(.3,2.05,-.3),(.45,2.1,0)],.022,.45),([(.08,1.62,-.3),(.3,1.75,-.25),(.42,1.8,0)],.02,.45),([(.02,1.92,.4),(.18,1.72,.4),(.4,1.66,.3)],.02,.5))]+[(snap(m,l,'x',(0,1.84,.2)),w,g) for l,w,g in(([(.75,1.98,.35),(.95,1.86,.4),(1.1,1.75,.35)],.018,.45),([(.75,1.7,.38),(.9,1.8,.42),(1.08,1.9,.35)],.016,.35),([(.7,1.95,.0),(.95,1.85,-.02),(1.1,1.8,.0)],.02,.4))]
    k=next(iter(coats.values()))
    def over(c,col):
        K=col.copy();q=c.m('skin');P=c.P;X=abs(P[:,0])
        col=mix(col,mix(skinned('5e1e16','2a0808',k=.9)(c),rgb('2a0808')[None],sm(.5,.9,.5+.5*np.sin(P[:,0]*90+P[:,1]*40+6*fbm(P*6)))*.5),np.maximum(patch(C(P=np.c_[X,P[:,1:]],S=c.S),(.58,1.92,.4),(.2,.24,.2),.8),0));col=draw(c,col,sp,.045,'8a3a1e',.8,False);col=draw(c,col,sp,.018,'3e120a',.8,False)
        for l,w,g in fo:col=crease(c,col,l,w,g)
        col=mix(col,rgb('3a1812')[None],sm(1.07,1.12,X)*sm(1.2,1.13,X)*sm(.45,.55,fbm(P*14))*(P[:,1]>1.6)*.7)
        hx=X-1.66
        for i in range(4):u=1-2*i/3;col=draw(c,col,[(1.86,1.9,.2+u*.13),(2.05,1.89,.2+u*.2),(2.25,1.84,.2+u*.27)],.02,k['dark'],.0+.45) if i<3 else col
        for u in(-.67,0,.67):col=crease(c,col,[(1.92,1.9,.2+u*.16),(2.05,1.87,.2+u*.22),(2.12,1.8,.2+u*.26)],.02,.55)
        h=q*(c.part('head')|((P[:,2]>.44)&(X<.36)&(P[:,1]>1.2)&(P[:,1]<2.4)&(P[:,2]>.62-.0*X)))*(c.m('maw')<.3);c0=c;c=small(c,HB,GK);P=c.P;X=abs(P[:,0])
        def L(col,pts,w,k,both=True):return mix(col,draw(c,col,[H+p for p in pts],w,'1c1c1e',k,both),h)
        U=P-H;cap=np.maximum(sm(.255,.285,U[:,1]+.25*np.maximum(X-.075,0)-.18*sm(.2,.05,U[:,2])*1.+.05*(fbm(P*30)-.5)+.16*sm(.12,.0,U[:,2])),sm(.1,.04,U[:,2])*sm(-.05,.05,U[:,1]))
        col=mix(col,rgb('17161a')[None],h*cap*.95)
        for a in range(4):col=L(col,[(.02+.035*a,.33-.02*a,.17),(.022+.03*a,.235+.01*a,.3-.02*a)],.006,.75)
        col=mix(col,rgb('2a3034')[None],h*(spot(c,H+(.056,.045,.32),(.05,.035,.06))*.7));col=L(col,[(.01,.055,.33),(.06,.08,.34),(.12,.1,.27)],.011,.8);col=L(col,[(.035,-.01,.33),(.08,-.05,.32),(.1,-.12,.27)],.01,.55);col=L(col,[(.012,-.012,.355),(.016,-.02,.355)],.009,.9);col=L(col,[(0,.13,.32),(.05,.14,.31)],.006,.4)
        return mix(K,col,np.maximum(q,0))
    m.over(over);m.fine(head=2.);return m
@boss('feugenn','stalag')
def feugenn():return giant('feugenn',{'feugenn':dict(skin='8c989a',dark='4a565e',light='c8d2d2',raw='5e3a26',bone='8a7048',eye='ffb040'),'stalag':dict(skin='909e9c',dark='46565a',light='cad6d4',raw='603e24',bone='8c7446',eye='ffc860')})

@boss('thadius')
def thadius():
    m=Mould('thadius',tris=4300,tex=1024,res=120);x0,e,w,y,z=body2(m,dict(hips=1.3,hipx=.2,knee=(.235,.78),ankle=(.25,.17),spine=1.48,chest=1.85,neck=(2.24,.06),sh=(.47,2.02,.0),arm=(.44,.44,.42)));m.grain=2.8
    m.hold('upperarm.*',(0,0,2));m.hold('spine',(4,0,0));m.hold('upperleg.*',(0,0,-5))
    s=m.skin;s(.03,2.8,'body')
    m.ell('chest','skin',(0,1.86,-.02),(.43,.3,.27));m.ell('chest','skin',(.19,1.93,.17),(.22,.16,.12),(0,0,-6),both=True);m.ell('chest','skin',(.18,2.0,-.17),(.23,.2,.14),both=True);m.ell('chest','skin',(.2,2.14,-.02),(.2,.11,.14),(0,0,-18),both=True);m.cap('chest','skin',(0,2.12,.0),(0,2.27,.06),.14,.12)
    m.ell('spine','skin',(0,1.6,0),(.33,.24,.22));m.ell('spine','skin',(.08,1.66,.17),(.09,.13,.07),both=True);m.ell('hips','pants',(0,1.28,-.01),(.3,.17,.22));m.ell('hips','pants',(.13,1.22,-.09),(.16,.15,.16),both=True)
    m.ell('upperarm.*','skin',(.52,2.03,0),(.19,.18,.18));m.run('upperarm.*','skin',[(.52,2.0,0),(.7,2.0,.0),(.9,2.02,0)],[.16,.155,.115]);m.ell('upperarm.*','skin',(.7,1.94,.04),(.13,.09,.1));m.run('lowerarm.*','skin',[(.9,2.02,0),(1.05,2.02,0),(1.35,2.02,0)],[.115,.14,.1])
    m.run('upperleg.*','pants',[(.2,1.28,0),(.23,1.06,.02)],[.2,.185]);m.run('upperleg.*','skin',[(.23,1.08,.02),(.24,.92,.03),(.235,.78,.03)],[.175,.155,.125]);m.run('lowerleg.*','boot',[(.235,.78,.02),(.24,.55,-.01),(.25,.2,-.03)],[.14,.165,.15])
    H=m.at_('head');s(.01,1.3,'head')
    m.ell('head','skin',H+(0,.15,.04),(.125,.155,.15));m.ell('head','skin',H+(0,.08,.1),(.108,.12,.1));m.ell('head','skin',H+(0,.155,.17),(.09,.022,.03));m.ell('head','skin',H+(0,.1,.195),(.02,.045,.028));m.ell('head','skin',H+(.06,.09,.15),(.04,.03,.04),both=True);m.ell('head','skin',H+(.0,-.02,.12),(.075,.05,.07));m.ell('head','skin',H+(.128,.11,.03),(.02,.04,.028),both=True)
    m.ell('head','sock',H+(.045,.128,.19),(.026,.013,.03),both=True,cut=True);m.ball('head','glow',H+(.045,.126,.168),(.02,.012,.012),look=(.1,0,1),both=True,n=8);m.ball('head','aura',H+(.045,.126,.19),(.07,.05,.05),both=True,n=8)
    # the half helm bolted over his right side, the steel jaw with its two valves
    m.sheet('head','plate',[[H+V(-.005,.29,.15*0+.14),H+(-.005,.315,.02),H+(-.005,.22,-.12)],[H+(-.08,.27,.13),H+(-.095,.3,.02),H+(-.08,.2,-.12)],[H+(-.135,.18,.12),H+(-.15,.19,.01),H+(-.12,.12,-.1)],[H+(-.125,.1,.13),H+(-.15,.06,.02),H+(-.11,.02,-.08)]],thick=.03,step=(6,6))
    for a,q in(((-.14,.2,.03),(0,0,90)),((-.1,.31,.02),(0,0,40))):m.lathe('head','bolt',[(.0,0),(.045,0),(.045,.045),(.026,.05),(.026,.085),(0,.09)],H+a,q,n=6)
    m.sheet('head','jaw',[[H+(np.sin(a)*.115,.062-.02*np.cos(a*2),.085+np.cos(a)*.115) for a in np.linspace(-1.7,1.7,7)],[H+(np.sin(a)*.125,.0,.085+np.cos(a)*.135) for a in np.linspace(-1.7,1.7,7)],[H+(np.sin(a)*.085,-.075,.08+np.cos(a)*.115) for a in np.linspace(-1.7,1.7,7)]],thick=.025,step=(12,4))
    for k in(1,-1):m.lathe('head','bolt',[(.0,0),(.05,0),(.05,.04),(.03,.045),(.03,.075),(0,.08)],H+(k*.09,-.01,.15),(35,k*50,-90*k*0+0),n=8)
    # a great staple down his breast, steel ribs at his flanks, the bolt in his right shoulder
    for yy in(2.0,1.92,1.84,1.76,1.68):m.box('chest' if yy>1.75 else 'spine','staple',m.onto((0,yy,0),(0,0,1))-V(0,0,.004),(.035,.011,.018),bevel=.3)
    for k in(1,-1):
        for i in range(2):m.tube('chest','rib',[(k*.42,1.76-i*.1,-.1),(k*.42,1.73-i*.1,.08),(k*.29,1.68-i*.09,.23)],[.03,.05,.008],n=5,flat=.5,up=(k,0,.4),smooth=2)
    m.lathe('upperarm.r','bolt',[(.09,0),(.09,.05),(.05,.055),(.05,.12),(.08,.125),(.08,.16),(.03,.18),(0,.18)],(-.56,2.14,.0),(0,0,22),n=6)
    # the pauldron: five plates fanned up from his left shoulder
    for i,(li,Ht,Wd,b) in enumerate(((8,.58,.3,.2),(22,.47,.33,.22),(37,.38,.33,.22),(53,.31,.3,.2),(68,.25,.25,.17))):
        li=np.radians(li);up=V(np.sin(li),np.cos(li),0);n=V(np.cos(li),-np.sin(li),0);o=V(.36+.075*i,2.08-.022*i*i,0)
        def q(th,t):
            p=o+n*(np.cos(th)*b*(1-.2*t)+.06*t)+up*(Ht*t-.06)+V(0,0,np.sin(th)*Wd*(1+.25*t-.45*t*t));return p
        m.sheet('chest','plate2',[[q(th,t) for th in np.linspace(-1.45,1.45,7)] for t in(0,.4,.75,1.)],rim=lambda u:.7+.3*(1-abs(u*2-1))**.8,step=(10,4),thick=.05)
    # belt, straps, strap round his thigh, knee bolts
    m.tube('spine','belt',ring((0,1.43,.0),(.325,.25),1,15),.085,n=5,flat=.45,up=(1,0,0),smooth=1,cap=False)
    prof=[(.345,-.1),(.35,-.06),(.35,.08),(.335,.11)];m.lathe('spine','belt',prof,(0,1.43,0),n=20,squash=(1,.8))
    for x in(-.16,.13):m.box('spine','strap',(x,1.43,.255-abs(x)*.12),(.022,.12,.022),(0,x*120,0));m.box('hips','brass',(x*1.05,1.29,.225),(.03,.03,.015),(0,x*90,0))
    m.box('spine','brass',(-.02,1.43,.285),(.055,.07,.014));m.box('spine','belt',(-.02,1.43,.292),(.035,.048,.014))
    m.tube('upperleg.l','strap',ring((.25,1.02,.02),(.185,.19),1,11,lambda a:.02*np.sin(a)),.034,n=4,flat=.5,up=(0,1,0),smooth=1,cap=False)
    for k in(1,-1):
        for sx in(1,-1):m.lathe('lowerleg.l' if k>0 else 'lowerleg.r','bolt',[(.07,0),(.07,.05),(.045,.055),(.045,.085),(0,.09)],(k*.235+sx*.125,.81,.03),(0,0,-90*sx),n=6)
    # boots: three cuffs, one within another, and a great shoe
    for yy,r1,r2,h in((.68,.2,.175,.12),(.52,.195,.165,.12),(.36,.195,.165,.12)):
        c=.235+.015*(.78-yy)/.6;m.lathe('lowerleg.*','boot2',[(r2,-h*.75),(r2+.012,-h*.5),(r1,h*.35),(r1+.012,h*.5),(r1-.02,h*.52)],(c,yy,-.01),n=11,squash=(1,1.05))
        for a in(150,):m.tube('lowerleg.*','boot2',[(c+.16,yy+.02,-.04),(c+.24,yy+.07,-.09),(c+.27,yy+.15,-.12)],[.05,.035,.004],n=5,flat=.5,up=(0,0,1),smooth=1)
    s(.025,.8,'shoe');m.ell('foot.*','shoe',(.26,.1,.04),(.17,.13,.24));m.ell('toes.*','shoe',(.27,.08,.2),(.175,.1,.18));m.ell('foot.*','shoe',(.26,.2,-.02),(.16,.09,.17));m.lathe('foot.*','boot2',[(.18,-.03),(.2,.0),(.19,.04),(.17,.05)],(.26,.24,.0),n=11,squash=(1,1.15))
    # gauntlets: laced cuffs, plates like a lobster's down the outside, dark gloves
    s(.015,1.,'hands');m.cap('lowerarm.*','cuff',(1.02,2.02,0),(1.32,2.02,0),.165,.125);hand(m,'glove',1.32,2.02,0,.46,.12,.042,4,curl=.45)
    m.tube('lowerarm.*','cuff',ring((1.0,2.02,0),.165,0,11),.032,n=5,smooth=1,cap=False)
    for i,(xx,r,L) in enumerate(((1.06,.19,.2),(1.18,.175,.2),(1.3,.155,.19),(1.42,.13,.18))):m.sheet('lowerarm.*' if i<3 else 'hand.*','plate2',[[(xx-.03,2.02+r*np.cos(a)*.9,r*np.sin(a)) for a in(-1.2,-.6,0,.6,1.2)],[(xx+L*.5,2.05+r*np.cos(a)*1.15,r*np.sin(a)*1.12) for a in(-1.2,-.6,0,.6,1.2)],[(xx+L*.75,2.12+r*np.cos(a)*1.25,r*np.sin(a)*.85) for a in(-1.2,-.6,0,.6,1.2)]],rim=lambda u:.55+.45*(1-abs(u*2-1)),step=(6,4),thick=.035)
    def trim(base,edge,wd=.16):
        A=metal(base,'0e1012',k=.9);B=metal(edge,'2a0808',k=.6)
        return lambda c:mix(A(c),B(c)*(.8+.4*sm(.9,1,c.uv[:,1]))[:,None],np.maximum(sm(1-wd-.03,1-wd+.02,c.uv[:,1]),sm(1-wd*.8,1-wd*.5,abs(c.uv[:,0]*2-1))))
    lea=lambda a,b:(lambda c:mix(rgb(a)[None],rgb(b)[None],clip(sm(.35,.75,fbm(c.P*V(7,18,7)+5,3))*.8+sm(.5,.95,.5+.5*np.sin(c.P[:,1]*70+5*fbm(c.P*5)))*.35,0,1)))
    m.coat('thadius',skin=flesh('9c8f66','5a4c26','cabd8a',k=.5),pants=lea('5c2412','240c06'),boot=lea('2a2420','100c0a'),boot2=trim('34322e','4a1210',.3),shoe=lea('38261c','140c08'),cuff=lea('5a2c16','24100a'),glove=lea('2c2a22','100e0a'),sock=flat('10241c'),glow=flat('60ffd0'),aura=flat('0a5a40'),plate=metal('303634','121414',k=.8),plate2=trim('3e4a42','6a1c1a'),jaw=metal('5e6866','242a2a'),bolt=metal('5e625e','242624',k=.7),staple=metal('7a5a26','2a1a08'),rib=metal('70746a','2a2c28'),belt=lambda c:mix(metal('302a26','0e0c0a',k=.7)(c),rgb('0a0808')[None],sm(.016,.012,np.hypot((np.arctan2(c.P[:,0],c.P[:,2])*.32+5)%.075-.0375,(abs(c.P[:,1]-1.43)-.035)))*(c.P[:,1]>1.3)),strap=lea('6a3014','2a1208'),brass=metal('9a7430','3a2408'))
    m.kind(glow='glow',aura='halo')
    Y=lambda *p:snap(m,p,'y');XX=lambda *p:snap(m,p,'x',(0,2.02,0))
    se=[(Y((0,2.1,.2),(0,1.9,.2),(0,1.7,.2),(0,1.52,.2)),False,.009),(Y((.02,1.72,.2),(.18,1.69,.2),(.36,1.72,.05)),True,.009),(Y((0,2.12,-.2),(0,1.95,-.2),(0,1.72,-.2),(0,1.52,-.2)),False,.009),(Y((.02,1.72,-.2),(.2,1.75,-.2),(.38,1.76,-.02)),True,.01),(Y((.06,2.16,.1),(.2,2.08,.2),(.38,2.02,.1)),True,.009),(Y((.05,2.12,-.15),(.2,2.05,-.2),(.4,1.98,-.1)),True,.009),(XX((.62,2.2,.05),(.62,2.05,.2),(.62,1.9,.15)),True,.009),(XX((.78,2.15,.0),(.8,2.05,.14),(.82,1.92,.1)),True,.008),(snap(m,[(.2,1.0,.2),(.3,.95,.2),(.4,1.0,.05)],'y',(.26,0,.02)),True,.008)]
    fo=[(Y((.03,1.83,.3),(.18,1.785,.3),(.35,1.85,.2)),.016,.6),(Y((0,2.08,.3),(0,1.85,.3)),.014,.55),(Y((.0,1.6,.3),(.15,1.6,.25)),.012,.45),(Y((.03,1.78,-.3),(.2,1.86,-.25),(.36,1.92,-.1)),.017,.5),(Y((.17,1.76,.2),(.17,1.55,.2)),.012,.4),(XX((.58,1.86,.15),(.66,2.0,.18),(.62,2.14,.12)),.013,.45)]
    def over(c,col):
        K=col.copy();q=c.m('skin');P=c.P
        for l,w_,g in fo:col=crease(c,col,l,w_,g)
        for l,two,w_ in se:col=seam(c,col,l,w_,'3a2408','6a4a20',both=two)
        h=q*c.part('head') if False else q*((P[:,1]>H[1]+.02)&(abs(P[:,0])<.16))
        f=lambda pts,w_,hx,k,both=True:draw(c,col,[H+p for p in pts],w_,hx,k,both,on=h>.3)
        col=f([(.012,.145,.21),(.05,.158,.2),(.09,.165,.15)],.011,'2a1a10',.8);col=mix(col,rgb('2c3a26')[None],h*spot(c,H+(.045,.126,.19),(.042,.026,.05))*.7);col=f([(.025,.06,.2),(.05,.04,.18)],.007,'5a4020',.5);col=f([(.012,.065,.225),(.016,.062,.22)],.007,'2a1a10',.9);col=f([(.02,.18,.2),(.07,.2,.17)],.005,'6a5030',.5)
        col=mix(col,fur('6a1a18','2a0808',k=.9,way=(0,.6,1))(c),h*sm(.2,.215,P[:,1]-H[1]+.04*(P[:,2]<H[2]+.1)*1+.03*fbm(P*50)-.02)*(P[:,0]>-.03))
        return mix(K,col,q)
    m.over(over);m.fine(head=2.2);return m
