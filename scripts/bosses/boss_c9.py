from boss_c0 import *
from boss_c7 import turn,fem,limbs,hand,locks
# The Eredar Twins, Sironas, Charlga Razorflank
def fleg(m,s='skin',k=1.,hock=.15,knee=.12,low=None):
    r=rig(m);x=r.T[0];w=r.w*k;K=r.K[1];T=r.T[1];kn=V(x,K+.08,knee);ho=V(x+.01,K*.66,-hock);an=V(x+.02,.24,-hock*.45)
    m.run('upperleg.*',s,[(x*.72,T-.02,-.01),(x*.96,(T+K)*.5+.04,knee*.45),kn],[w*.52,w*.47,w*.31]);m.run('lowerleg.*',s,[kn,(x,K*.86,-hock*.3),ho],[w*.31,w*.33,w*.24]);m.run('lowerleg.*',low or s,[ho,an,(x+.02,.15,-.0)],[w*.24,w*.21,w*.24]);return NS(knee=kn,hock=ho,ankle=an,x=x)
@boss('alythess','sacrolash')
def alythess():
    m=Mould('alythess',tris=2700,res=140);m.strict=1;m.hold('upperarm.*',(0,0,-4));m.hold('lowerarm.*',(0,-10,0));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;y=S[1];L=W[0]-E[0];k=w/.22
    m.skin(.02,3.,'body');fem(m,top='bra',bust=1.18,hip=1.08,waist=.95);limbs(m,'skin',.92);l=fleg(m,'net');hand(m,'glove','hand.*',W,(1,0,0),(0,-1,0),1.15,'claw');x=l.x
    s=.4;C=H+(0,.23,.04);p=face(m,C,s,ear=(.3,.12,-.12),jaw=.74,brow=.75,nose=.78,gaunt=.85,earw=.14,eye_r=1.35)
    # ram's horns laid round from the brow to the cheek, a wave of hair between, long locks behind
    P=[];R_=[]
    for i in range(11):t=i/10;a=np.radians(62-t*350);q=.40-.2*t;P.append(p(.2+.36*sm(0,.6,t)+.06*t,.08+q*np.sin(a)*1.12,-.08-q*np.cos(a)*-1.*(1)));R_.append((.165+.06*np.sin(t*PI)-.12*t)*s if i<10 else .01)
    m.tube('head','horn',P,R_,n=7,smooth=1,both=True)
    m.ell('head','hair',p(0,.2,-.12),V(.35,.35,.36)*s);m.tube('head','hair',[p(.0,.4,.14),p(-.02,.6,.3),p(-.02,.72,.46),p(-.02,.62,.6),p(-.02,.48,.56),p(-.02,.5,.46)],[.13*s,.13*s,.12*s,.1*s,.08*s,.03*s],n=6,smooth=2,flat=1.35)
    m.sheet('head','locks',[[p(-.32,.25,-.15),p(-.14,.42,-.35),p(.14,.42,-.35),p(.32,.25,-.15)],[p(-.4,-.45,-.3),p(-.16,-.4,-.56),p(.16,-.4,-.56),p(.4,-.45,-.3)],[p(-.4,-1.05,-.38),p(-.15,-1.2,-.58),p(.15,-1.2,-.58),p(.4,-1.05,-.38)]],thick=.06,step=(9,5),rim=lambda t:.76+.24*abs(np.cos(t*PI*3)))
    for a,b in((.3,.0),(.38,-.18)):m.tube('head','locks',[p(a,-.05,b-.05),p(a+.12,-.5,b+.05),p(a+.02,-.85,b+.14),p(a+.14,-1.1,b+.2),p(a+.06,-1.2,b+.1)],[.08*s,.1*s,.09*s,.08*s,.02*s],n=5,smooth=2,both=True)
    ring(m,'chest','belt',(0,y+.075,.0),.075,.075,.028,seg=10);m.plate('chest','gold',[(0,-.045),(.045,.005),(.03,.035),(0,.018),(-.03,.035),(-.045,.005)],(0,y+.07,.085),thick=.015)
    # rags hung from her bodice; belt with a skull, a short open skirt, a long rag before
    zc=.16;m.sheet('chest','rag',[[(-.03,hy+.44*u,zc+.03),(0,hy+.45*u,zc+.05),(.03,hy+.44*u,zc+.03)],[(-.06,hy+.3*u,zc+.03),(0,hy+.3*u,zc+.05),(.06,hy+.3*u,zc+.03)],[(-.08,hy+.12*u,zc+.0),(0,hy+.12*u,zc+.03),(.09,hy+.12*u,zc+.0)]],thick=.015,step=(5,3),rim=lambda t:.8+.2*abs(np.sin(t*9)))
    for a,b,c_ in(((.02,hy+.56*u,.27),(.13,hy+.8*u,.2),(.23,hy+.86*u,.08)),((.03,hy+.55*u,.27),(.13,hy+.5*u,.27),(.215,hy+.6*u,.1))):m.tube('chest','gold',[a,b,c_],[.02,.024,.012],n=4,smooth=2,both=True)
    hr=.225*k*1.08;ring(m,'hips','belt',(0,hy+.09,.0),hr*.98,.21,.035,seg=16,tilt=-.035);ring(m,'hips','gold',(0,hy+.128,.0),hr*.95,.2,.012,seg=16,tilt=-.035);skull(m,'hips',(0,hy+.05,.245),(0,.12,1),1.35,mat='bone',n=8)
    A=np.radians(np.linspace(24,336,15));m.sheet('hips','skirt',[[(np.sin(t)*a,yy,np.cos(t)*b*(1 if np.cos(t)>0 else 1.24)-.01) for t in A] for yy,a,b in((hy+.08,hr*1.0,.215),(hy-.06,hr*1.18,.27),(hy-.26,hr*1.26,.32))],thick=.02,step=(22,3),rim=lambda t:clip(.42+.6*np.sin(t*PI)**.55+.05*np.sin(t*70),.2,1))
    m.sheet('hips','rag',[[(-.07,hy+.0,.23),(0,hy+.0,.255),(.07,hy+.0,.23)],[(-.1,hy-.22,.3),(0,hy-.22,.32),(.1,hy-.22,.3)],[(-.13,hy-.5,.3),(0,hy-.52,.33),(.13,hy-.5,.3)]],thick=.02,step=(6,4),rim=lambda t:.85+.15*abs(np.sin(t*13)))
    # garters, arm bands, scrolled boots over shaggy hooves
    T=r.T[1];m.tube('upperleg.*','belt',[(x*1.02+np.sin(t)*w*.53,1.12,.03+np.cos(t)*w*.53) for t in np.linspace(0,2*PI,10)],.028,n=4,smooth=1,cap=False);spike(m,'upperleg.*','gold',(x+w*.5,1.12,.03),(x+w*.85,1.15,.01),.03,n=4)
    at=S*.55+E*.45;m.tube('upperarm.*','belt',[at+V(0,np.cos(t)*.092,np.sin(t)*.092) for t in np.linspace(0,2*PI,9)],.024,n=4,smooth=1,cap=False);spike(m,'upperarm.*','belt',at+V(0,.09,0),at+V(-.01,.2,0),.028,n=4)
    shell(m,'lowerleg.*','boot',(x+.02,.2,-.01),(x,.5,-.11),.155,.12,mid=.105,span=(-180,180),step=(14,4),thick=.025,rim=lambda t:.8+.2*abs(np.cos(t*PI*2))**1.5);m.lathe('lowerleg.*','gold',[(.158,-.012),(.17,0),(.155,.014)],(x+.02,.215,-.012),n=12)
    for i in range(9):t=i/9*2*PI;m.tube('foot.*','tuft',[(x+.02+np.sin(t)*.07,.21,-.01+np.cos(t)*.07),(x+.02+np.sin(t)*.115,.13,.01+np.cos(t)*.13),(x+.02+np.sin(t)*.12,.05,.02+np.cos(t)*.16)],[.045,.045,.004],n=4,smooth=1)
    hoof(m,k=.92,h=.15,z=.05,ln_=1.3)
    # long guards on her forearms: two blades back past the elbow, a crystal, a flange at the wrist, rags
    shell(m,'lowerarm.*','boot',W+(-.02,0,0),E+(.02,0,0),.075,.115,mid=.085,up=(0,1,0),step=(12,3),thick=.022,rim=lambda t:.72+.28*abs(np.cos(t*PI))**1.5)
    for a,b,r_ in(((.12,.09,.03),(-.28,.27,.03),.045),((.18,.09,-.02),(-.12,.3,-.04),.04)):m.tube('lowerarm.*','gold',[E+V(*a),E+V(*a)*.4+V(*b)*.6+V(0,-.02,0),E+V(*b)],[r_,r_*.8,.003],n=4,smooth=2)
    m.ball('lowerarm.*','gem',E+(L*.55,.115,0),(.075,.04,.04),n=6);m.ball('lowerarm.*','aura',E+(L*.55,.13,0),(.13,.09,.09),n=6);shell(m,'lowerarm.*','gold',E+(L*.8,.02,0),W+(.03,.02,0),.085,.13,span=(-80,80),up=(0,1,0),step=(8,2),thick=.025,rim=lambda t:.6+.4*(1-abs(t-.5)*2));m.sheet('lowerarm.*','rag',[[W+(-.05,.05,.06),W+(-.05,.08,0),W+(-.05,.05,-.06)],[W+(.18,.07,.09),W+(.18,.12,0),W+(.18,.07,-.09)],[W+(.42,.06,.1),W+(.42,.12,0),W+(.42,.06,-.1)]],thick=.015,step=(5,4),rim=lambda t:.8+.2*abs(np.sin(t*10)))
    t0=[(0,hy+.02,-.2),(0,hy-.2,-.32),(0,hy-.48,-.42),(0,hy-.72,-.47),(0,hy-.95,-.44)];m.chain('tail',t0,'hips');m.tube('tail+','net0',t0,[.075,.065,.055,.045,.004],n=7,smooth=2);m.tube('tail1','belt',[V(*t0[1])*.6+V(*t0[2])*.4,V(*t0[2])*.8+V(*t0[3])*.2],[.066,.06],n=7,smooth=1)
    for i in range(1,4):m.sway(f'tail{i}',(0,8,0),1,i*.7)
    m.kind(glow='glow',gem='glow',aura='halo')
    for n,c in dict(alythess=dict(skin='803420',dk='2c0e0a',lt='c07a56',lip='2a0c10',legs='78281a',cloth='30202c',cd='100a10',gold='5c4626',hair='140e0a',hl='362818',horn='5a4634',hod='30241c',gem='7a30d0',eye='5a30c0',halo='2a0c50',glove='3c0c10',spot='4a2830',fur='6a1c10'),sacrolash=dict(skin='6c547a',dk='1e1430',lt='b4a0bc',lip='241436',legs='4a3464',cloth='2c2148',cd='0e0a1c',gold='5c5c64',hair='10141e',hl='2c3a50',horn='564868',hod='241c34',gem='4ab020',eye='6ac818',halo='0c4010',glove='1e1240',spot='342650',fur='2c2048')).items():
        SK=skinned(c['skin'],c['dk'],pores=44,k=.18);CL=lambda k,c=c:mix(rgb(c['cloth'])[None],rgb(c['cd'])[None],clip(sm(.3,.75,fbm(k.P*V(26,5,26),3))+.2*sm(.5,1,k.uv[:,1]),0,1))
        def bra(k,c=c,SK=SK,CL=CL):
            P=k.P;X=abs(P[:,0])/w;Y=(P[:,1]-hy)/u;f=P[:,2]>0;jag=.06*abs(np.sin(X*22+P[:,2]*30));on=sm(.02,-.02,np.where(f,Y-(.6+.32*np.clip(X-.12,0,1)),Y-.72))*sm(-.02,.02,Y-.5+jag);cup=sm(1.05,.9,np.hypot((X-.36)/.26,(Y-.8)/.12))*f;return mix(SK(k),CL(k),on*(1-cup))
        def net(k,c=c,SK=SK):
            P=k.P;o=SK(k);a=np.arctan2(abs(P[:,0])-x,P[:,2])*1.5;q=np.minimum(abs(((a+P[:,1]*6)%1)-.5),abs(((a-P[:,1]*6)%1)-.5));g=sm(1.12,1.1,P[:,1])*(P[:,2]>-.3);o=mix(o,rgb(c['legs'])[None]*(.7+.6*fbm(P*12))[:,None],g*.8);return mix(o,rgb(c['dk'])[None]*.6,g*sm(.06,.02,q)*.8)
        bt=plated(c['cloth'],c['gold'],c['cd'],wu=.0,wv=.1,scroll=c['gold'],cells=(3,1.6),k=.7)
        m.coat(n,skin=SK,net=net,net0=SK,bra=bra,rag=lambda k,CL=CL,c=c:mix(CL(k),rgb(c['cd'])[None],sm(.2,.05,abs(((k.uv[:,0]*3)%1)-.5))*.7),skirt=CL,belt=leather('1c1614','080606'),gold=metal(c['gold'],'1c1610',k=.8),boot=bt,horn=bone(c['horn'],c['hod'],rings=16),hair=hair(c['hair'],c['hl']),locks=locks(c['hl'],c['hair']),bone=bone('8a7a5a','3a2c1a'),pit=flat('0c0806'),hoof=bone('2c2622','0c0a08'),tuft=hair(c['fur'],None),claw=bone('1c1418','080608'),glove=skinned(c['glove'],'0c0408'),gem=lambda k,c=c:mix(rgb(c['gem'])[None],rgb(c['gem'])[None]*1.6+.1,sm(.1,.7,k.N[:,1])),aura=c['halo'],glow=c['eye'])
        m.over(flesh(m,('skin','bra'),c['dk'],c['lt'],k=.4,front=[([(0,.44),(0,.06)],.014),([(.3,.42),(.26,.2),(.34,.05)],.016),([(0,1.02),(.0,.75)],.016),([(.1,1.05),(.5,1.06),(.95,1.0)],.014)],arms=False,legs=False),only=[n]);m.over(faced(m,p,s,('skin',),c['dk'],c['lt'],lips=c['lip'],socket=c['dk'],k=.8,age=.3,brows=c['hair']),only=[n])
        def spots(k,col,c=c):
            P=k.P;ax=abs(P[:,0]);q=noise(P*V(16,9,16)+5);g=np.maximum(k.m('skin','bra')*sm(w*.75,w*1.0,ax)*sm(E[0]-.1,S[0],ax)*(P[:,1]>y-.2)*sm(-.3,.4,k.N[:,1]),k.m('net')*sm(1.1,1.16,P[:,1])*sm(.5,.8,abs(k.N[:,0])));col=mix(col,rgb(c['spot'])[None],sm(.62,.68,q)*g*.8);nav=sm(.028,.012,np.hypot(P[:,0],(P[:,1]-hy-.16*u)*.7))*(P[:,2]>0)*k.m('skin');col=mix(col,rgb(c['dk'])[None],nav*.8);return mix(col,rgb(c['legs'])[None],k.m('skin')*sm(at[0],at[0]+.02,ax)*(P[:,1]>y-.3)*.6)
        m.over(spots,only=[n])
    m.over(grade(m,.72));m.fine(head=2.1);return m
@boss('sironas')
def sironas():
    m=Mould('sironas',tris=2700,res=140);m.strict=1;m.hold('upperarm.*',(0,0,-6));m.hold('lowerarm.*',(0,-10,0));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;y=S[1];L=W[0]-E[0]
    m.skin(.02,3.,'body');fem(m,s='mid',top='jerkin',seat='trouser',bust=1.05,hip=1.05);limbs(m,'skin',.92,fore='sleeve');l=fleg(m,'trouser',1.05);hand(m,'glove','hand.*',W,(1,0,0),(0,-1,0),1.1,'claw');x=l.x
    s=.4;C=H+(0,.23,.04);p=face(m,C,s,ear=(.2,.3,-.18),jaw=.76,brow=.75,nose=.8,gaunt=.9,earw=.13,eye_r=1.4);m.ell('head','hair',p(0,.17,-.09),V(.35,.35,.4)*s)
    for a,b,L_ in((.34,.14,.95),(.36,-.06,.8)):m.tube('head','braid',[p(a,-.02,b),p(a+.04,-.35,b+.04),p(a+.04,-.35-L_*.6,b+.1),p(a+.02,-.35-L_,b+.1)],[.055*s,.05*s,.05*s,.01*s],n=5,smooth=2,both=True)
    m.tube('head','skin',[p(.2,-.3,.12),p(.24,-.55,.24),p(.2,-.9,.3)],[.05*s,.045*s,.004],n=5,smooth=2,both=True)
    # shoulders of leaves, each edged in bone, two long horns rising by her neck
    for i,(a,rl) in enumerate(((.0,-8),(.05,14),(.0,34))):
        for z in(-.12,.02,.15):m.sheet('chest','leaf',[[(.2+a,y+.03+.05*i,z-.07),(.2+a,y+.07+.05*i,z),(.2+a,y+.03+.05*i,z+.07)],[V(.2+a,y+.05+.05*i,z*1.3)+V(np.cos(np.radians(rl)),np.sin(np.radians(rl)),0)*.2+V(0,-.02,-.08),V(.2+a,y+.09+.05*i,z*1.3)+V(np.cos(np.radians(rl)),np.sin(np.radians(rl)),0)*.2,V(.2+a,y+.05+.05*i,z*1.3)+V(np.cos(np.radians(rl)),np.sin(np.radians(rl)),0)*.2+V(0,-.02,.08)],[V(.2+a,y+.09+.05*i,z*1.7)+V(np.cos(np.radians(rl)),np.sin(np.radians(rl)),0)*(.5-.05*i)+V(0,.04,q) for q in(-.008,0,.008)]],both=True,thick=.025,step=(4,4))
    for a,b,c_,q in(((.2,y+.1,-.02),(.32,y+.25,-.05),(.2,y+.52,-.1),.035),((.26,y+.12,-.08),(.4,y+.24,-.1),(.36,y+.43,-.14),.03)):m.tube('chest','horn',[a,b,V(*b)*.5+V(*c_)*.5+V(.035,.03,0),c_],[q,q,q*.75,.003],n=6,smooth=2,both=True)
    m.sheet('chest','jerk2',[[(np.sin(t)*.13,y+.1,np.cos(t)*.12) for t in np.radians(np.linspace(40,320,9))],[(np.sin(t)*.24,y-.0,np.cos(t)*.17+.02) for t in np.radians(np.linspace(28,332,9))]],thick=.025,step=(12,2))
    # a wrapped belt with a carved buckle, bracers, greaves, a long cloak
    ring(m,'hips','belt',(0,hy+.1,.0),.265,.2,.04,seg=16);ring(m,'hips','leather2',(0,hy+.18,.0),.21,.165,.028,seg=16);m.plate('hips','buckle',[(-.1,.03),(-.05,.06),(0,.045),(.05,.06),(.1,.03),(.07,-.04),(0,-.07),(-.07,-.04)],(0,hy+.1,.225),(-5,0,0),thick=.035)
    shell(m,'lowerarm.*','cuff',W+(-.02,0,0),E+(.03,0,0),.072,.095,mid=.082,up=(0,1,0),step=(12,3),thick=.02);shell(m,'upperarm.*','cuff',S*.42+E*.58,S*.62+E*.38,.09,.095,step=(10,1),thick=.018);shell(m,'lowerleg.*','boot',(x+.02,.1,.03),(x+.01,.42,-.1),.165,.095,mid=.115,step=(12,4),thick=.02)
    hoof(m,k=.95,h=.14,z=.06,ln_=1.35)
    m.sheet('chest','cloak',[[(-.22,y+.06,-.07),(-.1,y+.08,-.15),(.1,y+.08,-.15),(.22,y+.06,-.07)],[(-.27,y-.35,-.22),(-.1,y-.35,-.29),(.1,y-.35,-.29),(.27,y-.35,-.22)],[(-.35,y-.9,-.4),(-.12,y-.9,-.48),(.12,y-.9,-.48),(.35,y-.9,-.4)],[(-.46,y-1.46,-.62),(-.16,y-1.48,-.7),(.16,y-1.48,-.7),(.46,y-1.46,-.62)]],thick=.02,step=(10,9))
    t0=[(0,hy+.02,-.2),(0,hy-.2,-.28),(0,hy-.5,-.36),(0,hy-.8,-.42)];m.tube('hips','skin',t0,[.07,.06,.05,.004],n=6,smooth=2)
    m.kind(glow='glow');sk,dk,lt='3e2c44','120a18','7c6484';R_='5a1a10';RD='1c0806'
    def lea(k):
        P=k.P;q=fbm(P*V(5,3,5)+3,3);w_=abs(np.sin(9*q+P[:,1]*7+abs(P[:,0])*9));o=mix(rgb(R_)[None],rgb(RD)[None],sm(.3,.85,w_));o=mix(o,rgb('8a3a1c')[None],sm(.25,.0,w_)*sm(.5,.65,fbm(P*8,2))*.7);return o*(.75+.5*fbm(P*30))[:,None]
    def trous(k):P=k.P;o=lea(k);b=rgb('281e12')[None]*(.6+.9*fbm(P*V(18,3,18)))[:,None];g=sm(-.2,.3,-k.N[:,2]+.35*abs(k.N[:,0])*1.);o=mix(o,b,g*(P[:,1]<hy-.05));return mix(o,rgb('0c0808')[None],sm(.03,.0,abs(P[:,1]-hy-.02))*.8)
    def jerk(k):
        P=k.P;X=abs(P[:,0])/w;Y=(P[:,1]-hy)/u;o=lea(k);v_=sm(.03,-.03,X-.05-.42*np.clip(Y-.34,0,1))*(P[:,2]>0)*sm(.3,.36,Y);o=mix(o,skinned(sk,dk,k=.2)(k),v_);o=mix(o,rgb('b05a30')[None],ln(X,Y,[(.05,.36),(.2,.72),(.33,1.05)],.02)*(P[:,2]>0)*.8);side=sm(.3,.38,X-.1*Y)*sm(.5,.42,Y)*sm(.12,.2,Y)*(P[:,2]>-.02);o=mix(o,skinned(sk,dk,k=.2)(k),side);bk=(P[:,2]<0);return mix(o,rgb('a04a24')[None],sm(.05,.015,abs(((Y*4+X*1.4)%1)-.5))*bk*.7)
    def cloak(k):
        u_,v=k.uv.T;xx=abs(u_-.5)*2;q=fbm(np.stack([u_*16,v*2.5,v*0],-1),3);o=mix(rgb('3a2a18')[None],rgb('140e08')[None],sm(.3,.75,q));wv=lambda v0:abs(v-v0-.035*np.cos(xx*PI*2.2)-.0*xx);o=mix(o,rgb('70201a')[None],np.maximum(sm(.014,.006,wv(.62)),sm(.014,.006,wv(.82))));t=sm(.35,.3,v+.12*xx);r_=mix(rgb('7a2614')[None],rgb('240a06')[None],sm(.25,.75,abs(((v*11+xx*1.6)%1)-.5)*2));o=mix(o,r_,t);o=mix(o,rgb('b04a24')[None],sm(1,.3,np.hypot(xx/.35,(v-.12)/.09))*.6);h=v>.915;o=np.where(h[:,None],rgb('100c0a')[None],o);o=mix(o,rgb('8a7a6a')[None],h*sm(.03,.012,abs(((u_*6)%1)-.5)));return mix(o,rgb('6a1c14')[None],np.maximum(sm(.96,.975,xx),sm(.012,.005,abs(v-.915))))
    lf=lambda k:mix(mix(rgb('6a2212')[None],rgb('240a06')[None],sm(.3,.75,fbm(k.P*V(9,20,9),2))),rgb('8a7a6c')[None],np.maximum(sm(.17,.1,np.minimum(k.uv[:,0],1-k.uv[:,0])),sm(.86,1.,k.uv[:,1])))
    m.coat('sironas',skin=skinned(sk,dk,pores=44,k=.25),mid=jerk,jerkin=jerk,jerk2=lea,trouser=trous,sleeve=skinned(sk,dk,k=.25),glove=lambda k:mix(skinned('2a1c30','0c0610')(k),rgb('7a3018')[None],sm(.62,.7,fbm(k.P*V(40,40,14),2))),claw=bone('1c1418','0a0608'),hair=hair('0e0a10','2c2230'),braid=bands('140e16','4a3a3a',n=9,at=.8),leaf=lf,horn=bone('8a6a50','3a140a'),belt=bands('1a1210','7a6a5c',n=16,at=.88),leather2=lea,buckle=metal('8a4a30','2c100a',rust='b89a88'),cuff=lambda k:mix(bands('5a1e12','6a4640',n=3,at=.7)(k),rgb('1c0806')[None],sm(.45,.7,fbm(k.P*14,2))*.7),boot=lambda k:mix(bands('5a1812','140a08',n=3,at=.5)(k),rgb('8a7a6a')[None],sm(.04,.015,abs(((k.uv[:,0]*7)%1)-.5))*.6),cloak=cloak,hoof=bone('1c181c','080608'),glow='c0f0f0')
    m.over(flesh(m,('skin',),dk,lt,k=.4,trunk=False,legs=False));m.over(faced(m,p,s,('skin',),dk,lt,lips='1c0c1c',socket='0a0610',k=.8,age=.3));m.over(grade(m,.75));m.fine(head=2.);return m
@boss('charlgah')
def charlgah():
    m=Mould('charlgah',tris=2700,res=130);m.strict=1;m.hold('upperarm.*',(0,0,-8));m.hold('spine',(8,0,0));m.hold('head',(-6,0,0));r=rig(m);hy,S,E,W,H,w,u=r.hy,r.S,r.E,r.W,r.H,r.w,r.u;y=S[1];L=W[0]-E[0];x=r.T[0]
    m.skin(.03,3.,'body');torso(m,'shirt',waist=.84,w=1.0,deep=1.1,belly=.08,seat='shirt');m.ell('chest','shirt',(0,y-.02,-.12),(.34,.24,.28));m.ell('upperarm.*','skin',S+(.06,.0,-.02),(.23,.2,.21));arm(m,k=1.0)
    m.run('lowerleg.*','skin',[(x,.45,.05),(x,.14,.0)],[.14,.12]);m.run('upperleg.*','skin',[(x,.75,0),(x,.45,.05)],[.18,.14])
    for d in(-.075,.075):m.run('foot.*','skin',[(x+d*.5,.12,0),(x+d*1.1,.07,.12)],[.11,.085]);m.tube('foot.*','nail',[(x+d*1.1,.08,.14),(x+d*1.15,.06,.24),(x+d*1.15,.01,.27)],[.075,.06,.004],n=6,smooth=1)
    fingers(m,'skin','nail',k=1.15,n=3,long=1.0,cl=.7)
    # a boar's head thrust forward: heavy brow, long snout, jaws agape with tusks, pink ears
    C=H+(0,-.06,.2);m.skin(.02,1.3,'head');b='head';h=lambda a,b_,c:C+V(a,b_,c)
    m.cap(b,'skin',H+(0,-.05,-.1),C,.2,.18);m.ell(b,'skin',h(0,.02,.0),(.19,.19,.2));m.cap(b,'skin',h(0,.0,.08),h(0,-.12,.36),.135,.085);m.cap(b,'skin',h(.05,.09,.14),h(.14,.13,.06),.045,.04,both=True);m.ell(b,'skin',h(.12,-.07,.08),(.08,.1,.12),both=True)
    m.cap(b,'skin',h(0,-.17,.04),h(0,-.3,.24),.09,.05);m.cap(b,'maw',h(0,-.14,.12),h(0,-.225,.31),.07,.042,cut=True);m.ball(b,'snout',h(0,-.12,.44),(.1,.085,.03),look=(0,-.15,1),n=10);m.ball(b,'pit',h(.038,-.115,.462),(.024,.034,.015),look=(.1,-.1,1),both=True,n=6)
    m.ball(b,'eye',h(.105,.05,.175),(.03,.022,.02),look=(.5,0,1),both=True,n=6)
    m.tube(b,'tusk',[h(.06,-.27,.2),h(.13,-.26,.26),h(.15,-.16,.31),h(.12,-.06,.32)],[.028,.032,.024,.003],n=5,smooth=2,both=True);m.tube(b,'tusk',[h(.07,-.14,.34),h(.13,-.17,.37),h(.15,-.1,.4)],[.022,.022,.003],n=5,smooth=2,both=True)
    for x_ in(-.03,.03):m.tube(b,'tusk',[h(x_,-.28,.25),h(x_,-.2,.28)],[.016,.003],n=4,smooth=1)
    m.sheet(b,'ear',[[h(.11,.16,.06),h(.16,.14,.1),h(.19,.06,.02)],[h(.18,.28,.04),h(.25,.24,.08),h(.28,.14,.0)],[h(.34,.32,-.04),h(.35,.31,-.04),h(.35,.3,-.05)]],both=True,thick=.04,step=(4,3))
    # her great ruff of quills, fanned from the brow to the small of her back
    m.ell('chest','quillbase',(0,y+.17,-.12),(.3,.16,.24));R=np.random.RandomState(4)
    for at,w0,n,L_,b in(((0,y+.2,.3),(0,1,.1),9,.5,'head'),((0,y+.24,.12),(0,1,-.1),13,.75,'chest'),((0,y+.25,-.05),(0,1,-.45),15,.85,'chest'),((0,y+.16,-.24),(0,.8,-.8),15,.75,'chest'),((0,y-.02,-.36),(0,.35,-1),13,.6,'chest'),((0,y-.25,-.4),(0,-.25,-1),9,.45,'spine')):
        w0=nrm(V(*w0))
        for i in range(n):
            q=(i/(n-1)-.5)*2;a=q*1.35;d=nrm(w0*np.cos(a)+V(np.sin(a),0,0)+R.uniform(-.22,.22,3));o=V(*at)+V(q*.2,-abs(q)*.06,0)+R.uniform(-.09,.09,3)*V(1,1,1.3);l_=L_*(1-.25*abs(q))*R.uniform(.75,1.12);m.tube(b,'quill',[o,o+d*l_*.55,o+d*l_+V(R.uniform(-.03,.03),-.02,-.03)],[.022,.019,.004],n=3,smooth=1)
    # teal cloth sewn with red teeth: bodice, sleeves, a wide skirt, an apron
    shell(m,'upperarm.*','sleeve',S+(.3,0,0),S+(.13,0,0),.205,.22,step=(12,2),thick=.03,rim=lambda t:.8+.2*np.cos(t*2*PI));shell(m,'lowerarm.*','sleeve',E+(L*.75,0,0),E+(-.04,0,0),.225,.17,up=(0,1,0),step=(12,3),thick=.03,rim=lambda t:.75+.25*abs(np.cos(t*PI)))
    A=np.linspace(-PI,PI,17);m.sheet('hips','skirt',[[(np.sin(t)*a,yy,np.cos(t)*b_) for t in A] for yy,a,b_ in((hy+.2,.37,.37),(hy+.0,.46,.44),(.42,.56,.52),(.1,.66,.6))],thick=.03,step=(22,6));ring(m,'hips','sash',(0,hy+.2,.0),.385,.385,.035,seg=16)
    for q in(1,-1):m.sheet('hips','apron',[[(-.26,hy+.2,q*.33),(-.13,hy+.2,q*.39),(0,hy+.2,q*.41),(.13,hy+.2,q*.39),(.26,hy+.2,q*.33)],[(-.3,hy+.02,q*.38),(-.15,hy+.0,q*.455),(0,hy-.0,q*.475),(.15,hy+.0,q*.455),(.3,hy+.02,q*.38)],[(-.3,hy-.14,q*.41),(-.15,hy-.2,q*.5),(0,hy-.26,q*.53),(.15,hy-.2,q*.5),(.3,hy-.14,q*.41)]],thick=.025,step=(8,3),rim=lambda t:.55+.45*(1-abs(t-.5)*2))
    m.tube('hips','skin',[(0,hy+.18,-.36),(0,hy+.18,-.5),(.0,hy+.3,-.6),(.03,hy+.36,-.5),(.05,hy+.24,-.46),(.06,hy+.14,-.52)],[.03,.028,.025,.022,.018,.004],n=5,smooth=2)
    T_,Td,Rd='1a5c56','06201e','5c0c1c'
    def tealy(k,ripple=1.):q=fbm(k.P*V(5,5,5)+2,3);return mix(rgb(T_)[None]*1.15,rgb(Td)[None],sm(.35,.8,abs(np.sin(8*q+k.P[:,1]*9))*.3+.55*fbm(k.P*V(20,6,20))))
    def teeth(k,edge=.3,n=6,top=True):
        u_,v=k.uv.T;o=tealy(k);z=abs(((u_*n)%1)-.5)*2;d=1-v;o=mix(o,rgb(Rd)[None]*(.8+.5*fbm(k.P*20))[:,None],sm(-.03,.03,edge*(1-z)*.9-(d-.1)));o=mix(o,rgb('100c08')[None],sm(.11,.08,d));
        if top:o=mix(o,rgb('241408')[None],sm(.08,.05,v))
        return o
    def skirt(k):
        u_,v=k.uv.T;o=tealy(k)*(1.1-.45*v)[:,None];h=sm(.85,.865,v);st=sm(.2,.32,abs(((u_*34)%1)-.5));o=mix(o,mix(rgb('061412')[None],rgb('1c5a48')[None],st),h);z=abs(((u_*16)%1)-.5)*2;return mix(o,rgb(Rd)[None],sm(.0,.02,.05*(1-z)-abs(v-.36-.05*np.cos(u_*4*PI)))*.9)
    def shirt(k):
        P=k.P;X=abs(P[:,0])/w;Y=(P[:,1]-hy)/u;f=sm(-.05,.05,P[:,2]);o=skinned('946a5a','4a2820',k=.35)(k);inn=sm(.02,-.02,X-.62+.12*sm(.3,1.,Y));o2=tealy(k);z=abs(((Y*5)%1)-.5)*2;o2=mix(o2,rgb(Rd)[None],sm(-.03,.03,.3*(1-z)*.6-(.6-X-.06)));o2=mix(o2,rgb('160e08')[None],sm(.05,.03,abs(X-.6+.12*sm(.3,1.,Y))));o=mix(o,o2,inn*f*sm(.2,.24,Y+.1*X));b_=sm(.7,.6,X)*(1-f);return mix(o,quills(k),b_*.9)
    def quills(k):q=fbm(k.P*V(60,6,60),2);return mix(rgb('3c1c1c')[None],rgb('8a6a54')[None],sm(.4,.7,q))
    m.kind(eye='glow') if 0 else None
    m.coat('charlgah',skin=skinned('946a5a','4a2820',pores=30,k=.35),shirt=shirt,skirt=skirt,sleeve=lambda k:teeth(k,.42,7),apron=lambda k:teeth(k,.34,6,False),sash=flat('1a665c','0c3a34'),nail=bone('b09c88','4a3428'),snout=lambda k:mix(rgb('7a4a34')[None],rgb('4a2418')[None],sm(.5,.95,np.hypot(k.L[:,0],k.L[:,1]))),maw=flat('4a100c'),pit=flat('140606'),eye=lambda k:mix(rgb('120a06')[None],rgb('c08a3a')[None],sm(.75,.55,np.hypot(k.L[:,0]*.9,k.L[:,1]*.9))*sm(.2,.35,np.hypot(k.L[:,0],k.L[:,1]))),tusk=bone('b89c64','5a3a1c'),ear=lambda k:mix(skinned('7a4c40','4a2820')(k),rgb('a0606a')[None],sm(.4,.1,abs(k.uv[:,0]-.45))*sm(.95,.6,k.uv[:,1])*(k.N[:,2]>0)),quillbase=quills,quill=lambda k:mix(mix(rgb('4a2626')[None],rgb('94785c')[None],sm(.1,.6,k.uv[:,1])),rgb('1a100a')[None],sm(.72,.82,k.uv[:,1])))
    m.over(flesh(m,('skin',),'3c1c16','b89080',trunk=False,k=.6))
    def boar(k,col):
        P=k.P-C;X=abs(P[:,0]);g=k.m('skin')*(P[:,1]>-.45)*(P[:,2]>-.1)*(X<.3);D=rgb('341812');col=mix(col,rgb('5a3428')[None],g*sm(-.1,.3,P[:,2])*sm(.45,.7,fbm(k.P*V(40,14,14),2))*.6);col=mix(col,D[None],g*np.maximum.reduce([ln(X,P[:,1],[(.03,.05),(.1,.085),(.17,.13)],.018),sm(.06,.03,np.hypot(X-.1,(P[:,1]-.045)))*.8,ln(P[:,2],P[:,1],[(.18,.0),(.26,-.04),(.34,-.06)],.01),ln(P[:,2],P[:,1],[(.17,.04),(.25,-.0),(.33,-.03)],.01)])*.8);return col
    m.over(boar);m.over(grade(m,.8));m.fine(head=1.9);return m
