from mould import *
from boss_d1 import *
# Gnolls: Hogger, all in his armour; Maggot Eye, rotten and bandaged
def ringmark(c,col,at,r,h,k=1.,hole='0c0808',both=True,gap=(0,0,0)):
    """a metal ring drawn on hide"""
    q=c.P.copy()
    if both:q[:,0]=abs(q[:,0])
    d=np.linalg.norm((q-V(*at))/r,axis=1);col=mix(col,rgb(hole)[None],sm(1.15,1.,d)*sm(.0,.1,d)*.75*k);return mix(col,rgb(h)[None]*(.75+.5*sm(-.8,.8,(q[:,1]-at[1])/r))[:,None],sm(.62,.72,d)*sm(1.02,.92,d)*k)
def gnoll(name,like,hog):
    m=Mould(name,like=like,tris=3300 if hog else 3900,tex=1024,res=120);x0,e,w,y,z=body2(m,dict(hips=.95,hipx=.17,knee=(.28,.56),ankle=(.31,.17),kz=.14,az=-.08,spine=1.12,chest=1.42,cz=.02,neck=(1.64,.36),sh=(.36,1.58,.12),arm=(.35,.33,.36)));m.grain=2.1
    m.hold('spine',(6,0,0));m.hold('upperarm.*',(-4,0,-30));m.hold('lowerarm.*',(0,14,-8));m.hold('head',(-10,0,0))
    s=m.skin;s(.03,2.9,'body');B='vest' if hog else 'skin'
    m.ell('chest','skin',(0,1.7,.02),(.31,.31,.32),(20,0,0));m.ell('chest','skin',(0,1.84,.06),(.2,.19,.26),(25,0,0));m.ell('chest','skin',(.2,1.6,.08),(.2,.2,.22),both=True);m.ell('chest',B,(0,1.42,.02),(.31,.26,.27));m.ell('spine','vest' if hog else 'band',(0,1.18,.0),(.25,.24,.21))
    m.run('chest','skin',[(0,1.78,.16),(0,1.72,.38)],[.27,.22]);m.run('head','skin',[(0,1.72,.36),(0,1.6,.56)],[.215,.165])
    m.ell('hips','pants',(0,.96,-.02),(.255,.17,.21));m.run('upperleg.*','pants',[(.16,.94,0),(.24,.72,.09)],[.17,.15]);m.run('upperleg.*','wrap',[(.24,.7,.1),(.28,.56,.14)],[.1,.082]);m.run('lowerleg.*','wrap',[(.28,.56,.13),(.3,.36,.0),(.31,.18,-.07)],[.082,.066,.07])
    m.ell('upperarm.*','skin',(.42,1.57,.12),(.18,.18,.17));m.run('upperarm.*','skin',[(.44,1.55,.12),(.58,1.55,.12),(.72,1.57,.12)],[.135,.13,.1]);m.run('lowerarm.*','cuff' if hog else 'wrap',[(.7,1.57,.12),(.86,1.57,.12),(1.05,1.57,.12)],[.1,.115,.085])
    m.brick('foot.*','paw',(.32,.085,.02),(.11,.085,.17),soft=.05);m.brick('toes.*','paw',(.32,.07,.18),(.125,.07,.1),(10,0,0),soft=.05)
    s(.012,.9,'hands');m.cap('hand.*','paw' if not hog else 'cuff',(1.0,1.57,.12),(1.08,1.57,.12),.08,.09);hand(m,'hand' if not hog else 'cuff',1.05,1.57,.12,.36,.12,.055,3,'claw',curl=.7,claw=.7)
    # the head: a hyena's, all grin
    H=V(0,1.5,.62);s(.01,1.7,'head')
    m.ell('head','skin',H+(0,.06,.0),(.175,.16,.19));m.ell('head','skin',H+(.09,-.02,.05),(.095,.11,.12),both=True);m.cap('head','skin',H+(0,.03,.1),H+(0,.01,.26),.13,.1);m.ell('head','skin',H+(.065,-.02,.23),(.065,.055,.09),both=True);m.ell('head','skin',H+(.075,.11,.13),(.07,.03,.05),(0,0,18),both=True)
    m.run('head','skin',[H+(.15,-.09,.04),H+(.12,-.19,.17),H+(.0,-.215,.27)],[.06,.055,.055],both=True);m.ell('head','skin',H+(0,-.18,.1),(.12,.065,.13));m.ell('head','maw',H+(0,-.095,.2),(.17,.062,.2),cut=True);m.ell('head','sock',H+(.082,.075,.185),(.038,.024,.04),(0,0,16),both=True,cut=True)
    m.ball('head','eye',H+(.08,.073,.158),(.028,.02,.02),look=(.3,0,1),both=True,n=8);m.ball('head','nose',H+(0,.058,.345),(.052,.036,.036),n=9)
    for i,x in enumerate((.02,.06,.1,.135)):
        for k in(1,-1):zz=.33-x*1.05-(.05 if i==3 else 0);h=(.055,.085,.06,.065)[i];m.tube('head','tooth',[H+(k*x,-.052,zz),H+(k*x,-.052-h,zz+.01)],[.021,.003],n=5,smooth=1);h=(.06,.065,.1,.06)[i];m.tube('head','tooth',[H+(k*x*1.02,-.17,zz-.02),H+(k*x*1.08,-.17+h,zz+.005)],[.022,.003],n=5,smooth=1)
    m.sheet('head','ear',[[H+(.07,.17,-.02),H+(.12,.14,.02),H+(.16,.07,-.0)],[H+(.13,.27,-.07),H+(.185,.22,-.04),H+(.2,.13,-.05)],[H+(.235,.37,-.12),H+(.24,.365,-.12),H+(.242,.36,-.12)]],both=True,thick=.03,step=(4,5))
    for i in range(5 if hog else 0):x=(i-2)*.04;m.tube('head','mane',[H+(x,-.22,.15-abs(x)*.6),H+(x*1.3,-.27,.17-abs(x)*.6),H+(x*1.4,-.33-.02*(i%2),.17-abs(x)*.6)],[.03,.026,.003],n=4,smooth=1)
    HB=H+V(0,0,-.05);GK=1.22;grow(m,HB,GK)
    # the crest from his brow to his waist: a tall stiff fin, ragged; and a brush of a tail
    C_=[(0,1.8,.5),(0,1.93,.36),(0,2.02,.18),(0,2.03,-.04),(0,1.93,-.24),(0,1.74,-.36),(0,1.5,-.36),(0,1.26,-.27)];N_=[(0,.5,.6),(0,.8,.45),(0,1,.1),(0,1,-.25),(0,.7,-.7),(0,.25,-.95),(0,-.1,-.8),(0,-.5,-.5)];hh=(.1,.2,.25,.25,.21,.16,.11,.03)
    for off in((-.055,0,.055) if hog else(-.05,.0,.05)):
        m.sheet('chest','mane',[[V(off,0,0)+V(*c)-V(*nrm(V(*n)))*.07 for c,n in zip(C_,N_)],[V(off*1.2,0,0)+V(*c)+V(*nrm(V(*n)))*h*.5 for c,n,h in zip(C_,N_,hh)],[V(off*(1.6 if hog else 2.2),0,0)+V(*c)+V(*nrm(V(*n)))*h for c,n,h in zip(C_,N_,hh)]],rim=(lambda u,o=off:.78+.22*abs(np.sin(u*34+o*40))) if hog else(lambda u,o=off:.5+.5*abs(np.sin(u*24+o*40))),step=(22 if off==0 else 15,3),thick=.05)
    T=[(0,.98,-.16),(0,.86,-.36),(0,.72,-.6),(0,.74,-.86),(0,.93,-1.04),(0,1.2,-1.14)];m.chain('tail',T,'hips');m.tube('tail+','mane',T,[.06,.1,.15,.16,.11,.004],n=7,smooth=2);[m.sway(f'tail{i}',(0,9,0),1,i*.6) for i in range(5)]
    toes(m,'toes.l','claw',.32,.26,.06,.08,3,.036,.06);toes(m,'toes.r','claw',-.32,.26,.06,.08,3,.036,.06)
    rag=lambda u:.5+.5*abs(np.sin(u*17+.7))**.8*(.75+.25*np.sin(u*41))
    for k in(1,-1):m.sheet('upperleg.l' if k>0 else 'upperleg.r','fringe',[[(k*.2+np.sin(a)*q,yy,.05+dz+np.cos(a)*q) for a in np.linspace(-PI,PI,9)] for q,yy,dz in((.15,.84,.0),(.185,.68,.03),(.2,.5,.06))],rim=rag,step=(14,3),thick=.015)
    if not hog:
        for i in range(3):m.tube('spine','band',ring((0,1.25-i*.085,.0),(.247-.004*i,.222),1,13,lambda a,i=i:.018*np.sin(a*2+i*2)),.075,n=5,flat=.22,up=(0,1,0),smooth=1,cap=False)
        for i in range(3):m.tube('lowerarm.*','wrap',ring((.8+i*.085,1.57,.12),.112-.006*i,0,10,lambda a,i=i:.014*np.sin(a+i*2)),.065,n=4,flat=.25,up=(1,0,0),smooth=1,cap=False)
    for i in range(4):t=i/3;m.tube('lowerleg.*','wrap',ring((.28+.03*t,.52-.3*t,.11-.16*t),(.085,.088),1,8,lambda a,i=i:.012*np.sin(a+i*2)),.045,n=4,flat=.28,up=(0,1,0),smooth=1,cap=False)
    if hog:
        # cuirass and its red-furred neck, belt and buckler of horn, thigh guards, flared cuffs
        W_=(.0,.09,.17,.22);fr=lambda k,lo:[m.onto((x,lo+(1.72-lo)*(abs(x)/.24)**2,.0),(0,0,k)) for x in(-.21,-.15,-.08,0,.08,.15,.21)]
        nk=[m.onto((-.24,1.5,.0),(0,1,0))]+fr(1,1.42)+[m.onto((.24,1.5,.0),(0,1,0))]+fr(-1,1.46)[::-1];nk=[p+nrm(p-V(0,1.55,0))*.022 for p in nk];nk.append(nk[0])
        m.tube('chest','red',nk,.055,n=5,flat=.7,smooth=1,cap=False)
        m.lathe('spine','belt',[(.262,-.06),(.28,-.05),(.285,.045),(.268,.06)],(0,1.04,0),n=16,squash=(1,.84))
        for a in np.radians((20,50,-20,-50,95,-95,140,-140,180)):m.ball('spine','stud',(np.sin(a)*.283,1.045,np.cos(a)*.24),(.02,.02,.012),look=(np.sin(a),0,np.cos(a)),n=5)
        m.tube('spine','horn',[(-.16,1.06,.25),(-.2,.97,.31),(-.13,.88,.34),(.0,.86,.32)],[.065,.055,.036,.004],n=7,smooth=3);m.lathe('spine','steel',[(.07,-.02),(.078,0),(.074,.03),(.0,.032)],(-.155,1.08,.245),(-10,0,10),n=8)
        m.sheet('upperleg.*','plate',[[(.02,.99,.2),(.17,1.0,.215),(.32,.98,.1),(.35,.97,-.06)],[(.05,.84,.25),(.2,.85,.27),(.37,.83,.14),(.4,.82,-.06)],[(.09,.66,.23),(.22,.63,.28),(.39,.64,.17),(.41,.66,-.03)]],rim=lambda u:.82+.18*np.sin(u*PI),step=(7,4),thick=.03)
        m.lathe('lowerarm.*','plate',[(.115,-.12),(.125,-.1),(.165,.11),(.185,.13),(.17,.12)],(.83,1.57,.12),(0,0,90),n=10,both=False);m.lathe('upperarm.*','plate',[(.125,-.04),(.14,-.03),(.15,.03),(.14,.05)],(.62,1.56,.12),(0,0,90),n=10)
        # one shoulder: three plates of beaten brass, a black rim to each, thrown back and out
        for i,(li,Ht,Wd,b) in enumerate(((14,.5,.36,.24),(40,.5,.37,.25),(68,.46,.33,.22))):
            li=np.radians(li);up=V(np.sin(li),np.cos(li),0);n=V(np.cos(li),-np.sin(li),0);o=V(.27+.085*i,1.74-.03*i*i,.1);q=lambda th,t:o+n*(np.cos(th)*b*(1-.15*t)+.05*t)+up*(Ht*t-.12)+V(0,0,np.sin(th)*Wd*(1+.25*t-.35*t*t))
            m.sheet('chest','brass',[[q(th,t) for th in np.linspace(-1.5,1.5,7)] for t in(0,.4,.75,1.)],rim=lambda u:.76+.24*(1-abs(u*2-1))**.9,step=(9,4),thick=.05)
        # the spiked headstall
        G=lambda p:HB+(H+V(*p)-HB)*GK
        m.tube('head','brass',[G((np.sin(a)*.2,.045+np.cos(a)*.195,.02-.07*np.cos(a)*0)) for a in np.linspace(-2.2,2.2,13)],.04,n=5,flat=.45,up=(0,0,1),smooth=1)
        for a in(-1.9,-1.0,0,1.0,1.9):
            d=V(np.sin(a),np.cos(a),0);p=G(d*(.19,.19,0)+(0,.045,.02));L=.26 if abs(a)<1.5 else .22;m.tube('head','horn',[p-d*.02,p+d*L*.5+V(0,.0,.035),p+d*L+V(0,.02,.0)],[.046,.036,.003],n=6,smooth=2);m.box('head','steel',p+V(0,0,.035),(.034,.034,.014),(0,0,np.degrees(-a)+45))
    if hog:P_=dict(skin=fur('5c4630','382618',way=(0,-.4,-1),k=.6),mane=lambda c:mix(rgb('0e0e10')[None],rgb('70706e')[None],sm(.5,.72,fbm(np.c_[c.uv[:,0]*30+c.uv[:,1]*5,c.uv[:,1]*2.2,c.uv[:,0]*0],2))),paw=flesh('5a4a3c','241a14','8a7a66',k=.8),eye=eye('d8d040','140c04',size=.35,iris_at=.8,core='fff080',rim='1a1008'),wrap=lambda c:mix(rgb('8e8064')[None],rgb('2e2218')[None],clip(sm(.4,.95,.5+.5*np.sin(c.P[:,1]*70+3*np.sin(c.P[:,0]*9)))*.85,0,1)),pants=leather('4a2c1c','22120c'),fringe=lambda c:mix(leather('4a2c1c','22120c')(c),rgb('8a2c10')[None],sm(.45,.75,c.uv[:,1])),claw=bone('2a221c','0c0806'),nose=flat('17151a','060608'),ear=fur('4a3a28','1a120c'),
        vest=metal('28242a','0c0a0c',k=.9),cuff=metal('2a262a','0c0a0c',k=.9),plate=metal('4c4440','1c1614',k=1.),belt=leather('241d1c','0c0a0a'),stud=metal('b89a5a','4a3414'),red=fur('6e2410','300c06',k=.8,way=(0,-1,0)),steel=metal('7c8086','26282c'),
        brass=lambda c:mix(mix(rgb('c0a870')[None],rgb('4a3418')[None],clip(sm(.45,.85,fbm(c.P*5+2,3))*.7+sm(.85,.2,c.uv[:,1])*.45,0,1))+V(.25,.23,.16)[None]*sm(.45,.3,fbm(c.P*V(4,7,4)+8))[:,None],rgb('221a14')[None],np.maximum(sm(.8,.86,c.uv[:,1]),sm(.82,.9,abs(c.uv[:,0]*2-1)))*.9),horn=lambda c:mix(rgb('3a1a08')[None],mix(rgb('a86a1c')[None],rgb('e8d49a')[None],sm(.4,.9,c.uv[:,1])),sm(.1,.4,c.uv[:,1])))
    else:P_=dict(skin=lambda c:mix(flesh('4c5054','262c32','747472',k=.8)(c),flesh('4e3a24','281c10','6a583c',k=.8)(c),np.maximum(sm(1.62,1.44,c.P[:,1]+.35*(fbm(c.P*5)-.5)),sm(.5,.62,fbm(c.P*3.2+4)))*sm(.75,.5,abs(c.P[:,0]))),mane=lambda c:mix(rgb('0e140a')[None],rgb('55663a')[None],sm(.42,.72,fbm(np.c_[c.uv[:,0]*30+c.uv[:,1]*5,c.uv[:,1]*2.2,c.uv[:,0]*0],2))),paw=flesh('585c60','2a2e32','84888a',k=.7),hand=lambda c:mix(flesh('585c60','2a2e32','84888a',k=.7)(c),flesh('4a201c','240c0a','6a3a34')(c),.85*sm(.42,.66,fbm(c.P*5+9)+.6*(c.P[:,0]*0+abs(c.P[:,0])-1.12))),eye=flat('60c0ff'),wrap=lambda c:mix(rgb('9a8a68')[None],rgb('4a3420')[None],clip(sm(.4,.95,.5+.5*np.sin(c.P[:,1]*70+3*np.sin(c.P[:,0]*9)))*.8+sm(.55,.7,fbm(c.P*4))*.3,0,1)),band=lambda c:mix(cloth('8e8064','4a3a28',fold=.6)(c),rgb('5a1a12')[None],sm(.4,.6,fbm(c.P*4+1)+.9*(1.17-c.P[:,1]))*.8),pants=leather('24362f','0e1614',40),fringe=leather('263a32','0e1614',40),claw=bone('16181e','060608'),nose=flat('241a18','0c0808'),ear=fur('6a5234','2a1c10'))
    m.coat(name,maw=flat('4a1210','140404',k=.6),sock=flat('100a08'),tooth=bone('cfae58' if hog else 'c8bc98','6a4a1c'),**P_)
    if not hog:m.kind(eye='glow')
    Y=lambda *p:snap(m,p,'y')
    fo=[(Y((.02,1.62,.4),(.2,1.55,.35),(.34,1.6,.2)),.018,.5),(Y((0,1.45,-.3),(0,1.2,-.25)),.018,.5),(Y((.03,1.55,-.35),(.2,1.62,-.3),(.32,1.66,-.1)),.018,.5),(Y((0,1.5,.3),(0,1.2,.25)),.016,.5)]+[(Y((.05,yy,.3),(.22,yy+.03,.2),(.3,yy+.05,.0)),.013,.35) for yy in((1.4,1.32) if not hog else())]
    def over(c,col):
        K=col.copy();q=c.m('skin');P=c.P;X=abs(P[:,0])
        for l,w_,g in fo:col=crease(c,col,l,w_,g)
        sp=cells(P*V(13,17,13),'near')+.35*(fbm(P*30)-.5);on=(P[:,1]>1.45)*sm(.25,.1,P[:,2]-.42)
        col=mix(col,rgb('160e08' if hog else '20262c')[None],q*on*sm(.3,.2,sp)*(.85 if hog else .45)*(1 if hog else sm(.5,.6,fbm(P*3+2))))
        col=mix(col,(rgb('7a6244') if hog else rgb('7a6a50'))[None],q*sm(.1,-.5,c.N[:,1])*sm(.1,.4,P[:,2])*.5)
        if hog:
            for a in((.17,1.42,.3),(.2,1.28,.26)):p=m.onto((a[0]*.5,a[1],0),(a[0]*.5,0,a[2]));col=ringmark(c,col,p,.06,'b8a070')
            for a in np.linspace(.4,2.8,5):
                p=m.onto((0,1.36,0),(np.sin(a),0,np.cos(a)));e=np.linalg.norm(np.c_[X-p[0],P[:,1]-p[1],P[:,2]-p[2]],axis=1);col=mix(col,rgb('c8a868')[None],c.m('vest')*sm(.022,.014,e))
            pl=c.part('upperleg.l','upperleg.r')*c.m('plate');col=mix(col,ringmark(c,col,(.25,.83,.27),.065,'a89470'),pl)
            tr=np.maximum(sm(.9,.95,c.uv[:,1]),sm(.08,.04,c.uv[:,1]))*c.m('plate');col=mix(col,rgb('8a7c6c')[None],tr*.8)
            ca=c.part('lowerarm.l','lowerarm.r')*c.m('plate')
            for an in range(6):
                a_=an/6*2*PI+.3;col=mix(col,ringmark(c,col,(.82,1.57+np.cos(a_)*.15,.12+np.sin(a_)*.15),.05,'c0a880'),ca)
            for zz in(.2,.04):col=mix(col,ringmark(c,col,(1.16,1.66,zz),.045,'c8a464'),c.m('cuff'))
            K=np.where((q>.5)[:,None],K,col)
        c=small(c,HB,GK);P=c.P;U=P-H;h=q*(U[:,2]>-.08)*(abs(U[:,0])<.26)*(U[:,1]>-.3)*(U[:,1]<.3)
        L=lambda pts,w_,hx,k,both=True:draw(c,col,[H+p for p in pts],w_,hx,k,both,on=h>.3)
        dk='140c08' if hog else '141a20'
        if not hog:col=mix(col,rgb('5a1e16')[None],h*sm(.2,.12,abs(U[:,1]+.1+.25*np.maximum(0,.12-U[:,2])))*sm(.0,.12,U[:,2])*(.55+.4*fbm(U*14)));col=mix(col,rgb('8a8878')[None],h*spot(c,H+(.085,.085,.15),(.085,.06,.09))*.7)
        col=mix(col,rgb('3e3022' if hog else '4a3c2c')[None],h*sm(.02,.2,U[:,2])*.75);col=mix(col,rgb(dk)[None],h*spot(c,H+(.08,.075,.17),(.055,.036,.06))*.8);col=L([(.015,.095,.2),(.07,.135,.19),(.14,.165,.1)],.013,dk,.7);col=L([(.01,.04,.3),(.05,.03,.28),(.09,-.01,.2)],.009,dk,.55);col=L([(.012,-.02,.34),(.06,-.045,.29),(.12,-.04,.18),(.17,-.03,.07)],.012,'5a1c18' if not hog else '6a3428',.8);col=L([(.03,-.165,.3),(.1,-.15,.2),(.17,-.08,.08)],.012,'5a1c18' if not hog else '5a2c22',.75);col=L([(0,.1,.25),(0,.16,.12)],.01,dk,.5)
        for i in range(3):col=L([(.02,.075+.012*i,.26-.035*i),(.05,.085+.012*i,.24-.035*i)],.006,dk,.5)
        return mix(K,col,np.maximum(q,0))
    m.over(over);m.fine(head=1.9);return m
@boss('hogger')
def hogger():return gnoll('hogger','hogger',True)
@boss('maggoteye')
def maggoteye():return gnoll('maggoteye','gnoll',False)
