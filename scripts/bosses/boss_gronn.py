from mould import *
# The gronn: Gruul (red), Grulloc and the like (brown): a mountain of a back, a small head slung low before it, one eye; arms to the ground
def gronn(name,skin,dark,pale,coats=()):
    m=Mould(name,like='grulloc',tris=4200,tex=1024,res=110)
    m.shift({'head':(0,-.16,.2),'lowerarm.*':(.1,0,0),'wrist.*':(.12,0,0),'upperleg.*':(.03,.0,0)})
    m.hold('spine',(24,0,0));m.hold('head',(-20,0,0));m.hold('upperarm.*',(-12,0,-34));m.hold('lowerarm.*',(0,14,-8))  # (hunched, his arms hung to the ground)
    H=m.at_('head');s=m.skin
    s(.05,3.2,'body')
    m.ell('chest','skin',(0,1.34,-.05),(.62,.46,.44),(18,0,0));m.ell('chest','skin',(0,1.62,-.14),(.42,.27,.33),(30,0,0));m.ell('chest','skin',(.3,1.18,.2),(.33,.24,.22),(0,0,12),both=True)
    m.ell('spine','skin',(0,1.0,.02),(.44,.3,.33));m.ell('hips','skin',(0,.76,0),(.34,.2,.26))
    m.ell('upperarm.*','skin',(.62,1.36,.1),(.3,.27,.27));m.run('upperarm.*','skin',[(.6,1.3,.16),(.86,1.3,.17),(1.14,1.28,.18)],[.25,.21,.165]);m.ell('upperarm.*','skin',(.88,1.22,.2),(.19,.14,.16))
    m.run('lowerarm.*','skin',[(1.12,1.28,.18),(1.34,1.28,.19),(1.74,1.28,.19)],[.17,.215,.145])
    m.run('upperleg.*','skin',[(.3,.76,0),(.34,.56,.05),(.32,.4,.04)],[.2,.215,.15]);m.run('lowerleg.*','skin',[(.32,.42,.05),(.31,.25,-.04),(.31,.1,0)],[.15,.135,.14]);m.ell('foot.*','fur',(.31,.09,.05),(.2,.12,.23))
    m.cap('head','skin',(0,1.32,.18),H+(0,.0,.1),.26,.17)
    for i in range(3):  # (hands: three great fingers and a thumb)
        z=.07+(i-1)*.115+.1;m.cap('hand.*','skin',(1.76,1.27,.18),(1.93,1.25,z),.1,.068);m.cap('handslot.*','skin',(1.93,1.25,z),(2.03,1.14,z+.0),.066,.05)
    m.cap('hand.*','skin',(1.78,1.24,.22),(1.86,1.1,.42),.075,.052)
    s(.018,1.6,'head')
    m.ell('head','skin',H+(0,.05,.2),(.165,.17,.2));m.ell('head','skin',H+(0,-.12,.28),(.155,.12,.17));m.ell('head','skin',H+(0,.12,.33),(.15,.05,.07),(-12,0,0));m.ell('head','skin',H+(0,-.01,.42),(.05,.045,.05));m.ell('head','skin',H+(.035,-.03,.43),(.03,.024,.03),both=True)
    m.ell('head','skin',H+(.12,-.03,.3),(.05,.06,.09),both=True);m.ell('head','skin',H+(0,-.225,.37),(.1,.05,.07));m.ell('head','maw',H+(0,-.12,.44),(.105,.062,.13),cut=True);m.ell('head','skin',H+(0,.075,.405),(.055,.045,.03),cut=True)
    # the eye, teeth, ears
    m.ball('head','eye',H+(0,.075,.372),.043,look=(0,-.05,1))
    for x,h,y in((-.085,.055,-.17),(-.05,.04,-.178),(-.015,.034,-.18),(.02,.036,-.18),(.055,.042,-.178),(.088,.055,-.17)):m.tube('head','tooth',[H+(x,y-.01,.405),H+(x*1.02,y+h,.425)],[.017,.003],n=5)
    for x in(-.07,-.035,0,.035,.07):m.tube('head','tooth',[H+(x,-.062,.405),H+(x,-.105,.42)],[.015,.003],n=5)
    m.sheet('head','skin',[[H+(.14,.12,.2),H+(.16,.05,.17),H+(.14,-.03,.2)],[H+(.24,.17,.13),H+(.23,.08,.1),H+(.19,.0,.14)],[H+(.3,.27,.07),H+(.3,.265,.065),H+(.295,.26,.065)]],both=True,thick=.03,step=(5,6))
    # spikes: a crest over the hump, a great one on each shoulder with little ones by it, elbows, calves
    def spike(b,at,to,r,n=6):to=V(*at)+V(*to);m.tube(b,'horn',smooth=2,pts=[V(*at)-(V(*to)-V(*at))*.15,V(*at)*.45+to*.55+(0,.0,.01),to],r=[r,r*.62,.004],n=n)
    for at,to,r in(((0,1.84,-.02),(0,.17,-.03),.085),((.2,1.8,-.06),(.07,.2,-.05),.085),((-.2,1.8,-.06),(-.09,.32,-.06),.1),((.1,1.76,-.26),(.02,.12,-.12),.06),((-.1,1.76,-.26),(-.02,.12,-.12),.06)):spike('chest',at,to,r)
    for at,to,r in(((.62,1.6,.13),(.06,.24,.05),.085),((.8,1.5,.05),(.03,.13,-.03),.05),((.92,1.46,.19),(.02,.1,.03),.04),((.5,1.6,.3),(.0,.09,.05),.04)):spike('upperarm.*',at,to,r)
    for at,to,r in(((1.18,1.42,.05),(.02,.15,-.08),.05),((1.28,1.47,.16),(.0,.1,.02),.034),((1.36,1.44,.28),(.0,.09,.06),.032),((1.2,1.43,.24),(-.02,.09,.05),.034)):spike('lowerarm.*',at,to,r)
    for y in(.36,.24):
        for x in(1,-1):spike('lowerleg.l' if x>0 else 'lowerleg.r',(x*.32,y,-.12),(x*.05,.05,-.14),.045)
    for i in range(3):
        for x in(1,-1):m.tube('toes.l' if x>0 else 'toes.r','horn',[(x*(.31+(i-1)*.12),.08,.2),(x*(.31+(i-1)*.13),.075,.31),(x*(.31+(i-1)*.135),.01,.37)],[.05,.042,.006],n=6)
    for i in range(3):z=.07+(i-1)*.115+.1;m.tube('handslot.*','horn',[(2.0,1.17,z),(2.06,1.1,z+.01),(2.06,1.02,z+.02)],[.036,.03,.004],n=6,both=False)
    # the tail
    m.chain('tail',[(0,.72,-.2),(0,.6,-.4),(0,.42,-.52),(0,.24,-.56)],'hips');m.tube('tail+','skin',[(0,.74,-.16),(0,.62,-.38),(0,.42,-.52),(0,.2,-.56)],[.13,.11,.075,.012],n=7,smooth=2);[m.sway(f'tail{i}',(0,7,0),1,i*.7) for i in range(3)]
    # what he wears: a rough loincloth, skulls at the belt; wrapped forearms, a band of skulls
    m.tube('hips','hide',[(np.sin(a)*.385,.84+.02*np.cos(a*3),np.cos(a)*.315) for a in np.linspace(0,2*PI,15)],.062,n=5,flat=.6,smooth=1);m.tube('hips','hide',[(np.sin(a)*.4,.775+.015*np.sin(a*4),np.cos(a)*.33) for a in np.linspace(0,2*PI,15)],.055,n=5,flat=.6,smooth=1)
    ragged=lambda u:.72+.28*abs(np.sin(u*9.5+.6))
    for z,b in((1,.36),(-1,.24)):m.sheet('hips','hide',[[(x,.79,z*(.33-.12*abs(x))) for x in(-.27,-.1,.1,.27)],[(x*.95,.58,z*(.39-.1*abs(x))) for x in(-.27,-.1,.1,.27)],[(x*.7,b,z*(.37-.05*abs(x))) for x in(-.27,-.1,.1,.27)]],rim=ragged,step=(12,4),thick=.035)
    m.sheet('hips','hide',[[(.36,.8,.2),(.41,.8,0),(.35,.8,-.2)],[(.46,.62,.2),(.5,.6,0),(.44,.62,-.2)]],rim=ragged,step=(8,3),thick=.03,both=True)
    def skull(b,at,w,k):
        w=nrm(V(*w));at=V(*at);up=V(-1,0,0) if b!='hips' else V(0,1,0);up=nrm(up-w*(up@w));r=np.cross(up,w);m.ball(b,'bone',at,V(.066,.07,.058)*k,look=w,n=8);m.ball(b,'bone',at-up*.062*k+w*.018*k,V(.042,.036,.04)*k ,look=w,n=6)
        for q in(1,-1):m.ball(b,'pit',at+w*.046*k+r*q*.028*k-up*.01*k,V(.021,.023,.02)*k,look=w,n=5)
    skull('hips',(0,.8,.375),(0,-.1,1),1.25)
    for a in(20,110,200,290):
        c=V(0,np.sin(np.radians(a)),np.cos(np.radians(a)))
        for x in(1,-1):skull('lowerarm.l' if x>0 else 'lowerarm.r',V(x*1.36,1.28,.19)+c*.245,c,.85)
    for x0,r in((1.36,.212),(1.46,.196),(1.56,.178),(1.65,.16)):m.tube('lowerarm.*','wrap',[(x0+.018*np.sin(a*2+x0*9),1.28+np.cos(a)*r,.19+np.sin(a)*r) for a in np.linspace(0,2*PI,12)],.066 if x0>1.4 else .085,n=4,flat=.5,up=(1,0,0),smooth=1)
    A=rgb(skin);m.coat(name,skin=skinned(skin,dark,pores=34,k=.34),fur=fur('2a1c16','100a08'),maw=flat('3a0c0a','140404'),eye=eye('ffb040','2a0800',white='f0d8b0',size=.4,iris_at=.5,core='fff0b0'),tooth=bone('d8c898','5a4426'),horn=bone('4a3c34','120c0a'),hide=cloth('6a5440','2c2018',fold=.6),wrap=cloth('70583f','30231a',fold=.45),bone=bone('d6caa4','8a7448'),pit=flat('140c08'))
    for c,(a,d,p) in dict(coats).items():m.coat(c,skin=skinned(a,d,pores=34,k=.34))
    tones={name:(skin,dark,pale),**dict(coats)}
    def marks(q):
        def f(c,col):
            a,d,p=map(rgb,tones[q]);k=c.m('skin');P=c.P;X=abs(P[:,0]);n=fbm(P*6,3)
            col=mix(col,p[None]*(.85+.3*n)[:,None],k*sm(.12,-.45,c.N[:,1]*.9-c.N[:,2]*.35)*sm(.62,.4,X)*sm(.6,.85,P[:,1])*.85)          # a pale belly and throat
            col=mix(col,(d*.35)[None],k*sm(1.52,1.72,P[:,1]+.25*n-.12-.35*X)*sm(.4,.2,X)*.92)                                       # the black hide down his spine
            col=mix(col,(d*.35)[None],k*sm(.3,.1,P[:,1]+.1*n)*.9)                                                       # dark shaggy feet
            for cx,cy,s_ in((.72,1.33,1.),(1.0,1.36,.62)):                                                                             # tattoos: spirals on the arms
                dx=X-cx;dy=P[:,1]-cy;r=np.hypot(dx,dy)/s_;th=np.arctan2(dy,dx);w=abs(((r/.052-th/(2*PI))%1)-.5)*2;col=mix(col,(d*.5)[None],k*sm(.45,.25,w)*sm(.17,.15,r)*(c.N[:,2]>-.1)*.8)
            for y0 in(1.05,1.16,1.27,1.4):col=mix(col,(d*.55)[None],k*sm(.018,.009,abs(P[:,1]-y0-.05*np.sin(X*7)))*sm(.12,.3,X)*sm(.56,.42,X)*(P[:,2]<-.1)*.7)
            col=mix(col,(d*.5)[None],c.part('head')*k*0);h=H
            col=mix(col,(d*.45)[None],k*np.maximum(spot(c,h+(0,.075,.4),(.085,.06,.07)),spot(c,h+(.035,-.045,.46),(.018,.014,.03)))*.8);col=mix(col,(p*.9)[None],k*line(c,[h+(.0,-.055,.45),h+(.09,-.07,.42),h+(.12,-.13,.38),h+(.08,-.2,.4),h+(0,-.21,.43)],.014)*.55)
            for y in(.15,.18,.21):col=mix(col,(d*.5)[None],k*line(c,[h+(0,y,.38-(y-.15)*1.6),h+(.09,y+.008,.34-(y-.15)*1.6)],.006)*.7)
            return col
        return f
    for q in tones:m.over(marks(q),only=[q])
    m.fine(head=1.9);return m
@boss('gruull','grulloc')
def gruull():return gronn('gruull','74291a','330c08','b08058',[('grulloc',('664224','30190c','a07c50'))])
