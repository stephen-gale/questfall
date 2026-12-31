from boss_f0 import *
# The worgen: Archmage Arugal's son, the Big Bad Wolf, and the White Wolf of the braids and arm blades
def wolfman(name,white):
    m=Mould(name,like='worgen',tris=3300,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'hips':(0,.24,0),'upperarm.*':(.1,-.02,-.05),'lowerarm.*':(-.06,0,0),'wrist.*':(-.1,0,0),'head':(0,-.06,.12),'upperleg.*':(.02,0,0),'lowerleg.*':(.05,-.09,.09),'foot.*':(.02,-.15,-.13)})
    m.hold('head',(4,0,0));m.hold('upperarm.*',(0,0,-22))
    D=.24
    U,E,W=(m.at_(b) for b in('upperarm.l','lowerarm.l','wrist.l'));L,K,A=(m.at_(b) for b in('upperleg.l','lowerleg.l','foot.l'));c=m.at_('head')+V(0,.02,.12)
    s(.032,2.4,'body');m.ell('hips','skin',(0,1.05+D,-.01),(.215,.17,.175));m.ell('spine','skin',(0,1.27+D,.01),(.19,.24,.16));m.ell('chest','skin',(0,1.62+D,.05),(.4,.3,.3));m.ell('chest','skin',(.18,1.52+D,.19),(.2,.17,.16),both=True);m.ell('chest','skin',(0,1.85+D,.0),(.3,.2,.27));m.cap('chest','skin',(0,1.76+D,.05),c+(0,.02,-.1),.27,.21)
    m.ell('upperarm.*','skin',(U[0]+.03,U[1]+.01,U[2]-.02),(.19,.19,.19));m.run('upperarm.*','skin',[(U[0]-.1,U[1],U[2]),(U[0]+.16,U[1]-.01,U[2]),E],[.16,.135,.08]);m.run('lowerarm.*','skin',[E,E+(.14,0,0),W],[.085,.1,.07])
    m.ell('upperleg.*','skin',(L[0]+.0,.93+D,.0),(.155,.24,.18));m.run('upperleg.*','skin',[(L[0],1.0+D,0),(L[0]+.03,.74+D*.7,.06),K],[.14,.115,.08]);m.run('lowerleg.*','skin',[K+(0,.03,.02),K+(0,-.15,-.05),A],[.09,.08,.058])
    hand(m,'hand.*',W,(1,0,.0),(0,-.35,1),1.6,claw='claw',curl=1.25,fat=1.35,long=.95)
    s(.02,1.3,'feet');paw(m,'foot.*','skin','claw',(A[0],0,.07),.29,4,h=.75)
    # the head: a long wrinkled muzzle hung open, all its teeth bare
    s(.026,2.2,'head');m.ell('head','skin',c+(0,.03,-.05),(.18,.18,.2));m.cap('head','skin',c+(0,.03,.1),c+(0,-.045,.42),.125,.072);m.ell('head','skin',c+(.045,-.075,.36),(.045,.04,.085),both=True);m.cap('head','skin',c+(0,-.15,.0),c+(0,-.21,.34),.1,.055,flat=(0,1,.1,.7));m.cap('head','skin',c+(.035,.12,.15),c+(.14,.13,.05),.032,.045,both=True);m.ell('head','skin',c+(.13,-.05,-.0),(.09,.13,.12),both=True);m.ell('head','gum',c+(0,-.125,.28),(.1,.038,.24),(8,0,0),cut=True)
    m.ball('head','nose',c+(0,-.005,.49),(.05,.04,.035),n=9);m.ball('head','throat',c+(0,-.13,.14),(.09,.035,.12),n=7);m.ball('head','tongue',c+(0,-.155,.27),(.04,.018,.12),(10,0,0),n=6)
    for q in(1,-1):
        m.ball('head','eye',c+(q*.092,.075,.172),(.036,.026,.03),look=(q*.6,.1,1),n=8);m.sheet('head','ear',[[c+(q*.07,.15,-.02),c+(q*.13,.17,.04),c+(q*.18,.1,-.04)],[c+(q*.09,.25,-.07),c+(q*.16,.26,-.03),c+(q*.21,.18,-.09)],[c+(q*.16,.38,-.17),c+(q*.17,.38,-.17),c+(q*.18,.37,-.17)]],step=(2,3),thick=.02)
        for z,l,r in((.4,.115,.02),(.17,.07,.016)):m.tube('head','tooth',[c+(q*(.05+(.4-z)*.12),-.07,z),c+(q*(.056+(.4-z)*.12),-.075-l*.6,z+.015),c+(q*(.05+(.4-z)*.12),-.075-l,z)],[r,r*.75,.002],n=5,smooth=1,cap=False)
        m.tube('head','tooth',[c+(q*.045,-.2,.345),c+(q*.052,-.12,.365),c+(q*.047,-.075,.36)],[.019,.014,.002],n=5,smooth=1,cap=False)
    ar=lambda y,k,z,r,e:[c+(k*np.sin(a),y+e*(1-np.cos(a)),z+r*np.cos(a)) for a in np.radians((-90,-62,-32,0,32,62,90))]
    teeth(m,'head',ar(-.085,.075,.2,.235,.02),(0,-1,.05),12,.045,.013,jag=.25);teeth(m,'head',ar(-.185,.07,.17,.2,.03),(0,1,.0),11,.042,.012,jag=.25,seed=2)
    # the mane: a standing crest from the brow down the back, tufts at cheeks, elbows and heels
    B_=[c+(0,.13,.06),c+(0,.17,-.05),(0,1.97+D,.12),(0,2.0+D,-.02),(0,1.94+D,-.17),(0,1.79+D,-.27),(0,1.6+D,-.29),(0,1.42+D,-.22)];T_=[c+(0,.26,.13),c+(0,.4,-.05),(0,2.29+D,.03),(0,2.31+D,-.18),(0,2.16+D,-.4),(0,1.9+D,-.5),(0,1.52+D,-.46),(0,1.24+D,-.32)]
    for x,k,jj in((0,1,0),(-1,.8,.37),(1,.8,.71)):
        for b,a_,e_ in(('head',0,3),('chest',1.7,8)):
            i0=int(a_);A_=[V(*q)+(x*.085,-.02*abs(x),0) for q in B_[i0:e_]];Q=[V(*q)*(1,1,1)*k+(1-k)*V(*w)+(x*.12,0,0) for q,w in zip(T_[i0:e_],B_[i0:e_])];n_=7 if b=='head' else 13;m.sheet(b,'mane',[A_,[(p+q)/2 for p,q in zip(A_,Q)],Q],step=(n_*2,2),thick=.001,rim=lambda u,n_=n_,jj=jj:.55+.45*abs(((u*n_+jj)%1)*2-1)+.1*np.sin(u*37+jj*9))
    for p,t,w in(((.17,-.02,-.02),(.08,-.05,-.17),.07),((.15,-.13,-.02),(.06,-.13,-.14),.07),((.08,-.21,.02),(.02,-.16,-.06),.06)):feather(m,'head',c+p,c+V(*p)+V(*t),w,'tuft',(1,.2,.4),True,step=(2,3))
    for x,y,z in((0,1.4+D,.22),(.1,1.42+D,.2),(-.1,1.42+D,.2),(.2,1.4+D,.1),(-.2,1.4+D,.1),(.2,1.4+D,-.1),(-.2,1.4+D,-.1)):feather(m,'chest',(x,y,z),(x*.95,y-.17,z*.9),.075,'tuft',(x*2,0,z*2),step=(2,3))
    # belt and loincloth, before and behind
    Y=1.12+D
    m.sheet('hips','belt',[ring((0,Y+dy,-.005),(0,1,0),.225+k,.2+k,15) for dy,k in((-.085,.022),(-.04,.035),(.04,.03),(.09,.005))],step=(18,3),thick=.02)
    for z,q in((.24,1),(-.235,-1)):
        m.sheet('hips','cloth',[[(-.13,Y-.05,z*.95),(0,Y-.05,z*1.04),(.13,Y-.05,z*.95)],[(-.125,Y-.3,z*1.2),(0,Y-.3,z*1.32),(.125,Y-.3,z*1.2)],[(-.09,Y-.52,z*1.22),(0,Y-.54,z*1.36),(.09,Y-.52,z*1.22)],[(-.012,Y-.74,z*1.25),(0,Y-.76,z*1.28),(.012,Y-.74,z*1.25)]],step=(4,6),thick=.012)
    wr=lambda b,p,q,r0,r1,paint,both=True,rows=4:cuff(m,b,p,q,r0,r1,paint,both=both,rows=rows,n=10,thick=.02)
    if white:
        for x in(-.13,-.045,.045,.13):spike(m,'hips',(x,Y+.05,.235-abs(x)*.25),(0,-.1,.02),.014,'pale',n=4,smooth=1)
        wr('lowerarm.*',E+(.03,0,0),W+(-.03,0,0),.145,.115,'leather',rows=5);wr('lowerleg.*',K+(0,-.17,-.05),A+(0,.05,-.01),.115,.1,'leather')
        # shoulder and arm plates: wood edged in steel, one over another down the outer arm
        for b,x,y,w_,h_,t in(('upperarm.*',U[0]+.06,.21,.2,.21,.16),('upperarm.*',U[0]+.21,.19,.18,.18,.14),('upperarm.*',U[0]+.35,.17,.16,.155,.12),('lowerarm.*',E[0]+.2,.19,.17,.18,.12)):
            o=V(x,U[1]+y,U[2]);G=[[o+(i*w_*.5,-.09*abs(j)**1.6+.03*(i+1)*.5,j*h_) for j in(-1,-.5,0,.5,1)] for i in(-1,-.3,.4,1)];m.sheet(b,'wood',G,step=(6,3),both=True,thick=.03)
            e=[o+(-.5*w_,-.09,-h_),o+(.5*w_,-.06,-h_),o+(.62*w_,-.02,-h_*.5),o+(.55*w_,.05,0),o+(.62*w_,-.02,h_*.5),o+(.5*w_,-.06,h_),o+(-.5*w_,-.09,h_)];m.tube(b,'steel',e,.02,n=4,smooth=1,both=True)
        for z in(-.055,.055):m.sheet('lowerarm.*','blade',[[(W[0]-.13,W[1]+.12,W[2]+z-.03),(W[0]-.13,W[1]+.15,W[2]+z),(W[0]-.13,W[1]+.12,W[2]+z+.03)],[(W[0]+.12,W[1]+.2,W[2]+z*1.2-.034),(W[0]+.12,W[1]+.235,W[2]+z*1.2),(W[0]+.12,W[1]+.2,W[2]+z*1.2+.034)],[(W[0]+.45,W[1]+.17,W[2]+z*1.7-.004),(W[0]+.45,W[1]+.18,W[2]+z*1.7),(W[0]+.45,W[1]+.17,W[2]+z*1.7+.004)]],step=(4,5),both=True,thick=.014)
        # the mask, with braids and beads hung from its cheeks
        m.sheet('head','leather',[[c+(-.185,.02,.02),c+(-.15,.13,.13),c+(0,.13,.2),c+(.15,.13,.13),c+(.185,.02,.02)],[c+(-.2,.05,-.1),c+(-.15,.2,-.0),c+(0,.23,.06),c+(.15,.2,-.0),c+(.2,.05,-.1)],[c+(-.17,.12,-.17),c+(-.1,.25,-.1),c+(0,.29,-.1),c+(.1,.25,-.1),c+(.17,.12,-.17)]],step=(8,3),thick=.014);m.sheet('head','leather',[[c+(-.05,.14,.16),c+(0,.155,.17),c+(.05,.14,.16)],[c+(-.05,.105,.27),c+(0,.13,.28),c+(.05,.105,.27)],[c+(-.02,.075,.36),c+(0,.09,.37),c+(.02,.075,.36)]],step=(2,3),thick=.012)
        for q in(1,-1):
            m.sheet('head','leather',[[c+(q*.195,.06,-.09),c+(q*.19,.05,.08)],[c+(q*.215,-.08,-.07),c+(q*.19,-.06,.06)],[c+(q*.19,-.2,.0),c+(q*.18,-.2,.04)]],step=(2,3),thick=.012)
            m.chain(f'braid{"l" if q>0 else "r"}',[c+(q*.19,-.17,.03),c+(q*.2,-.33,.04),c+(q*.2,-.5,.04)],'head')
            j=[b[0] for b in m.bones if b[0].startswith(f'braid{"l" if q>0 else "r"}')]
            m.tube(j[0],'leather',[c+(q*.19,-.15,.03),c+(q*.2,-.36,.04)],[.026,.024],n=5,smooth=1);m.tube(j[-1],'leather',[c+(q*.2,-.34,.04),c+(q*.2,-.46,.04)],[.022,.014],n=5,smooth=1);m.ball(j[-1],'gold',c+(q*.2,-.45,.04),(.028,.028,.028),n=6);m.tube(j[-1],'gold',[c+(q*.2,-.47,.04),c+(q*.2,-.51,.04),c+(q*.2,-.58,.04)],[.012,.026,.002],n=5,smooth=1,cap=False)
            for b in j:sway(m,b,(5,0,4*q))
    else:
        for x in(-.19,.19,-.23,.23):spike(m,'hips',(x,Y-.0,.18-(abs(x)-.19)*1.8),(x*.12,-.12,.035),.02,'pale',n=4,smooth=1)
        m.box('hips','cloth',(0,Y+.005,.265),(.05,.05,.02),bevel=.01);wr('upperarm.*',E+(-.16,0,0),E+(-.05,0,0),.145,.135,'wrap',rows=3);wr('lowerarm.*',E+(.03,0,0),W+(-.04,0,0),.165,.12,'wrap',rows=6);wr('lowerleg.*',K+(0,-.17,-.05),A+(0,.05,-.01),.125,.105,'wrap',rows=4)
        # the elbow guard: a round of bone tiles laced with leather, a spike through it
        m.sheet('lowerarm.*','tiles',[[E+(.1+.05*np.sin(a)*0+r*np.cos(a)*.95,.17-.6*r*r*1.8+.02,r*np.sin(a)) for a in np.linspace(0,2*PI,11)] for r in(.19,.13,.05,.001)],step=(12,4),both=True,thick=.03);spike(m,'lowerarm.*',E+(.1,.17,0),(.0,.24,.0),.04,'pale',n=6,both=False,smooth=1)
    ly=lambda a,d,l,n:(lambda c_:(lambda w,g:mix(rgb(a)[None]*(.65+.7*g)[:,None],rgb(d)[None],clip(sm(.32,.48,abs(w-np.floor(w)-.5))+sm(.62,.72,fbm(c_.P*V(30,30,30)+4,2))*.5,0,1)))(c_.uv[:,1]*n+.35*np.sin(c_.uv[:,0]*2*PI),fbm(c_.P*22,3)))
    def cloth(a,d,l):
        def f(c_):
            u,v=c_.uv.T;g=fbm(np.stack([u*9,v*1.4,u*0],-1),3);o=mix(rgb(a)[None]*(.6+.8*g)[:,None],rgb(d)[None],sm(.45,1,v)*.75+sm(.4,.5,abs(u-.5))*.6);h=abs(v*3.2-.9*(1-abs(u-.5)*2)-.2);o=mix(o,rgb(d)[None]*.5,sm(.1,.03,abs((h%1)-.5))*(v<.62)*.8);return mix(o,rgb(l)[None],np.maximum(sm(.055,.03,np.hypot((u-.5)*.26,((v*5)%1-.5)*.2))*(v<.62),sm(.03,.0,abs(abs(u-.5)-.43))*.45))
        return f
    tl=lambda a,d:(lambda c_:(lambda e,g:mix(rgb(a)[None]*(.65+.7*g)[:,None],rgb(d)[None],sm(.13,.04,e)))(cells(c_.P*9+3,'edge'),fbm(c_.P*16,3)))
    fur=lambda a,d,l:(lambda c_:pelt(c_.P,(0,.9,-1),a,d,l,f=22,g=4))
    com=dict(skin=flat('444'*2),gum=flat('7a1614','3a0606'),throat=flat('2a0404'),tongue=flat('8a2a24'),tooth=bone('e0c48c','8a5520'),pale=bone('e0d4c4','7a5a40'))
    if white:C_=(('807866','40382c','b0a894'),('5a4636','2c2018','8a7058'),('b4b8b8','6e7074','e6eaec'));m.coat(name,**com,eye=flat('5af0ee','1a8a9a'),nose=flat('0c0c0e','303034'),claw=horn('2c241e','0c0806','8a7c70'),mane=fur(*C_[2]),tuft=fur(*C_[0]),ear=fur('8c8678','4a4238','b8b2a4'),leather=ly('56321c','20100a','8a5a34',4.5),belt=ly('4e2c18','200e08','8a5a34',2.5),cloth=cloth('5e341a','26120a','a87a4a'),wood=banded('7a4418','3c1c08','6a3812',5,.6),steel=metal('7c7f84'),blade=horn('8a7a2c','5a4a14','c0b45c'),gold=metal('b8943a'))
    else:C_=(('32384e','10131e','5c6480'),('161c30','080a12','36405e'),('4c465a','1e1b28','7c7288'));m.coat(name,**com,eye=flat('ff5a34','c01810'),nose=flat('0a0c14','2a3044'),claw=horn('0c0a0e','07060a','7a4624'),mane=fur(*C_[2]),tuft=fur('242a3e','0c0e18','464e68'),ear=fur('2a3048','0e111c','525a78'),belt=ly('96662a','3a220c','c89a4a',3),wrap=ly('8e602a','33200e','c89a4a',4.5),cloth=cloth('9a662a','3a1c10','d8ac5a'),tiles=tl('857c70','6a3a1a'),leather=flat('5a3a1c'))
    def f(c_,col):
        P=c_.P;k=c_.m('skin');X=abs(P[:,0]);n=fbm(P*3,3);arm=sm(U[0]-.04,U[0]+.12,X)*(P[:,1]>1.5);leg=sm(1.26,1.1,P[:,1])
        d=V(0,-.8,-.5)[None]*(1-arm[:,None])+np.stack([np.sign(P[:,0]),-.2+0*X,-.35+0*X],-1)*arm[:,None];o=pelt(P,d,*C_[0],f=20,g=3)
        up=np.maximum(sm(1.86,2.19,P[:,1]+.2*(n-.5))*(1-arm),0);o=mix(o,pelt(P,d,*C_[2],f=20,g=3),up*.75*sm(.35,.1,P[:,2]-c[2]))
        dk=np.maximum(np.maximum(sm(E[0]+.1,W[0],X)*(P[:,1]>1.5),sm(.7,.3,P[:,1])),0);o=mix(o,pelt(P,d,*C_[1],f=22,g=3),dk*.92);o=o*(.72+.5*n)[:,None]
        o=o*(1-.45*sm(.05,.0,abs(P[:,0]))*sm(.12,.25,P[:,2])*(P[:,1]>1.4)*(P[:,1]<1.99))[:,None]
        h=P-c;hd=sm(-.12,.05,h[:,2])*(P[:,1]>c[1]-.3)*(X<.3)
        if white:
            o=mix(o,pelt(P,(0,.1,-1),'c4c0b6','7a7468','f0eee8',f=30,g=5),hd*.7);mk=hd*sm(.29,.24,h[:,2]-.5*(h[:,1]-.05))*sm(-.055,-.02,h[:,1]+.25*np.maximum(0,.1-h[:,2]));g_=fbm(P*24,3);o=mix(o,rgb('56321c')[None]*(.6+.8*g_)[:,None],mk);o=mix(o,rgb('1c1816')[None],np.maximum.reduce([line(c_,[c+(.02+.018*i,.07-.012*i,.24+.06*i),c+(.09,-.03-.01*i,.2+.07*i)],.008) for i in range(3)])*.7)
        else:o=mix(o,pelt(P,(0,.1,-1),'2c3248','0c0f1a','626a88',f=30,g=5),hd*.85);o=mix(o,rgb('080a12')[None],np.maximum.reduce([line(c_,[c+(.015+.018*i,.085-.014*i,.22+.06*i),c+(.1,-.03-.01*i,.18+.07*i)],.009) for i in range(4)])*.75)
        o=mix(o,rgb('4a0e0c')[None],spot(c_,c+V(0,-.125,.29),(.125,.05,.27),False)*.75);o=mix(o,rgb('060608')[None],spot(c_,c+V(.092,.075,.172),(.055,.038,.05))*.85);return mix(col,o,k)
    m.over(f);m.fine(head=1.9);return m
@boss('arugalson','bigbadwolf')
def arugalson():
    m=wolfman('arugalson',False);m.coat('bigbadwolf');return m
@boss('perobas')
def perobas():return wolfman('perobas',True)
