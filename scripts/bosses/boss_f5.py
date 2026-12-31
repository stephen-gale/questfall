from boss_f0 import *
# The hydras: Aku'mai and Gahz'ranka, three heads on finned necks, two bowed legs before and a long tail dragged behind
@boss('akumei','gahzranka')
def hydra():
    m=Mould('akumei',tris=3700,tex=1024,res=120);m.strict=1;s=m.skin
    m.shift({'neck_1':(0,.25,-.25),'upperarm.*':(.3,.12,.1),'forearm.*':(.2,.08,.0),'hand.*':(.08,-.08,.12)})
    TR=[(0,1.45,.62),(0,1.15,.2),(0,.86,-.45),(0,.62,-1.1),(0,.45,-1.75),(0,.3,-2.45),(0,.17,-3.35)]
    MN=[(0,1.45,.45),(0,1.85,.62),(0,2.25,.72),(0,2.65,.86),(0,2.98,1.12)];SN=[(.3,1.45,.72),(.62,1.78,1.0),(.76,2.12,1.08),(.74,2.45,1.24)]
    s(.09,1.9,'body');m.ell('chest','skin',(0,1.12,.42),(.66,.76,.6),(-20,0,0));m.ell('chest','skin',(0,.95,.0),(.68,.7,.62));m.ell('hips','skin',(0,.76,-.55),(.62,.68,.7));m.run('tail_+','skin',TR[3:],[.52,.4,.27,.03],flat=(0,1,0,.85));m.ell('neck_0','skin',(0,1.5,.6),(.46,.42,.4))
    m.ell('upperarm.*','skin',(.62,1.0,.5),(.34,.42,.36));m.cap('upperarm.*','skin',(.7,1.0,.52),(1.06,.74,.52),.3,.22);m.cap('forearm.*','skin',(1.06,.74,.52),(1.16,.2,.72),.21,.15);paw(m,'hand.*','skin','claw',(1.18,0,.9),.46,fwd=(.18,0,1),h=.55)
    s(.035,1.1,'neck');m.run('neck_+','skin',MN,[.34,.28,.25,.23,.2])
    def head(n,j,c,k,yaw):
        W=lambda x,y,z:V(*c)+eul((0,yaw,0))@(V(x,y,z)*k)
        L=lambda a:tuple(eul((0,yaw,0))@(V(*a)*k))
        s(.018,.75,'head');m.ell(n,'skin',W(0,.03,.0),(.2*k,.17*k,.22*k));m.cap(n,'skin',W(0,.06,.1),W(0,.02,.45),.18*k,.125*k,flat=(0,1,0,.6));m.ell(n,'skin',W(.05,.05,.52),(.045*k,.035*k,.05*k));m.ell(n,'skin',W(-.05,.05,.52),(.045*k,.035*k,.05*k))
        for x in(1,-1):m.cap(n,'skin',W(x*.09,.13,.24),W(x*.17,.13,.02),.03*k,.05*k)
        m.cap(j,'skin',W(0,-.16,.0),W(0,-.36,.34),.16*k,.1*k,flat=(0,1,.5,.55));m.ell(j,'skin',W(0,-.12,-.03),(.18*k,.15*k,.16*k));m.ell(n,'maw',W(0,-.13,.24),(.135*k,.085*k,.27*k),(22,yaw,0),cut=True)
        m.ball(n,'throat',W(0,-.1,.06),(.12*k,.075*k,.1*k),n=6);m.tube(j,'tongue',[W(0,-.17,.08),W(0,-.25,.24),W(0,-.29,.37)],[.06*k,.05*k,.01*k],n=5,flat=.4,up=(0,1,0),smooth=1)
        for x in(1,-1):
            m.ball(n,'eye',W(x*.155,.085,.16),(.034*k,.028*k,.034*k),look=L((x*.9,.15,.5)),n=6)
            for i,z in enumerate((.5,.38,.26,.14)):spike(m,n,W(x*(.075+.2*(.55-z)),-.03,z),L((x*.01,-.1-.03*(i==0),.01)),.021*k,'tooth',n=3,smooth=1)
            for z,y in((.34,-.3),(.25,-.255),(.16,-.2)):spike(m,j,W(x*(.07+.17*(.42-z)),y,z),L((x*.01,.09,.02)),.019*k,'tooth',n=3,smooth=1)
            # the frill behind the jaw: three spines, orange skin between
            fin(m,n,[W(x*.13,.14,-.08),W(x*.17,.03,-.1),W(x*.14,-.1,-.1)],[W(x*.32,.38,-.4),W(x*.54,.06,-.4),W(x*.42,-.3,-.34)],r=.024*k,step=2)
        spike(m,n,W(0,.17,.02),L((0,.13,-.3)),.045*k,'spike',n=5);spike(m,n,W(0,-.0,.53),L((0,.1,.06)),.03*k,'spike',n=4,smooth=1)
    head('head','jaw',(0,3.12,1.32),1.12,0)
    def sidefins(b,p,t,x,w,h,back=(0,0,-1)):
        """a pair of spines standing out from a neck with skin between them and the neck"""
        p=V(*p);o=V(x,0,0);t=nrm(V(*t));k=V(*back);a=p+o*w*.75+k*w*.35;tip=p+o*(w+h)+k*h*.55+t*h*.3
        m.sheet(b,'fin',[[a-t*h*.62,a-t*h*.1,a+t*h*.12],[a-t*h*.36+o*h*.3+k*h*.2,(a+tip)/2-t*h*.12,(a+tip)/2],[tip-t*h*.12-o*h*.1,tip-t*.04*h,tip]],step=(2,2),thick=.001);m.tube(b,'spike',[a+t*h*.1-o*.03,(a+tip)/2+t*h*.06,tip],[.034,.024,.002],n=4,smooth=1,cap=False)
    for i,(b,p,w,h) in enumerate((('neck_1',(0,1.88,.6),.27,.5),('neck_2',(0,2.18,.68),.25,.62),('neck_3',(0,2.48,.78),.23,.68),('neck_4',(0,2.8,.96),.2,.62))):
        for x in(1,-1):sidefins(b,p,(0,1,.2),x,w,h,(0,.05,-1))
        q=V(*p)+(0,.02,-w*1.0);spike(m,b,q,(0,.02,-.26),.04,'spike',n=4,smooth=1);m.sheet(b,'fin',[[q+(0,.02,.05),q+(0,-.26,.0)],[q+(0,.02,-.11),q+(0,-.2,-.05)],[q+(0,.02,-.24),q+(0,-.05,-.2)]],step=(2,2),thick=.001)
    # the two side necks, on joints of their own
    for i,q in enumerate((1,-1)):
        n='n'+'lr'[i];P=[(q*x,y,z) for x,y,z in SN];m.chain(n,P,'neck_0');hb='hd'+'lr'[i];jb='jw'+'lr'[i];c=(q*.74,2.6,1.4);m.bone(hb,c,n+'2');m.bone(jb,(q*.74,2.5,1.4),hb)
        for z,b in enumerate((n+'0',n+'1',n+'2')):sway(m,b,(3.5,4,2.5),1,.8*z+i*2.1)
        sway(m,hb,(5,6,0),1,2.4+i*2.1);sway(m,jb,(7,0,0),2,i*1.7)
        s(.035,.8,'neck');m.run(n+'+','skin',P,[.25,.2,.175,.155]);head(hb,jb,c,.86,q*12)
        for b,k,w,h in((n+'0',1,.2,.38),(n+'1',1.6,.18,.42),(n+'2',2.2,.17,.42),(n+'2',2.8,.15,.36)):
            j=min(int(k),2);p=V(*P[j])*(1-(k-j))+V(*P[j+1])*(k-j)
            for x in(1,-1):sidefins(b,p,(0,1,.25),x,w,h,(0,.05,-1))
    # the back's three great fins, then small thorned ones in pairs down the tail
    for b,z,y,h in(('chest',.14,1.62,.85),('chest',-.25,1.46,.95),('hips',-.66,1.24,.8),('tail_0',-1.05,1.0,.55)):
        spike(m,b,(0,y-.06,z),(0,h*.55,-h*1.05),.05,'spike',n=5,smooth=1);m.sheet(b,'fin',[[(0,y-.05,z),(0,y-.16,z-.2),(0,y-.3,z-.42)],[(0,y+h*.22,z-h*.45),(0,y+h*.05,z-h*.62),(0,y-.16,z-h*.8)],[(0,y+h*.46,z-h*.98),(0,y+h*.28,z-h*.98),(0,y+.0,z-h*1.0)]],step=(2,3),thick=.001)
    for i,z in enumerate((-1.3,-1.55,-1.8,-2.05,-2.3,-2.55,-2.8,-3.02)):
        t=(z+1.1)/-2.25;y=.62-.42*t+(.5*(1-t)+.02)*.82;h=.42*(1-.5*t);b='tail_%d'%(1 if z>-1.8 else 2 if z>-2.4 else 3)
        for x in(1,-1):
            w=.17*(1-t)+.015;q=V(x*w,y-.03,z);tp=q+(x*h*.35,h*.55,-h*.95);m.sheet(b,'fin',[[q+(0,0,.02),q+(0,-.03,-h*.7)],[(q+tp)/2,(q+tp)/2+(0,-h*.2,-h*.2)],[tp,tp+(0,-.02,-.0)]],step=(1,2),thick=.001);m.tube(b,'spike',[q+(0,-.02,.03),(q+tp)/2+(0,.02,0),tp],[.032,.022,.002],n=4,smooth=1,cap=False)
    def paints(back,backl,edge,belly,bellyd,mid,leg,finc,finb,sp,spt):
        def f(c,col):
            P=c.P;k=c.m('skin');X=P*V(1,1,1);x=np.abs(P[:,0:1])*V(1,0,0)+P*V(0,1,1);leg_=sm(.62,.8,x[:,0])*sm(1.25,1.0,P[:,1])*(P[:,2]>.05)
            R=[way(x,TR,(0,1,.4)),way(x,MN,(0,.2,-1)),way(x,SN,(0,.2,-1))];d=np.array([R[0][2]-.42*sm(.35,-1.4,P[:,2])-.1,R[1][2]+.02,R[2][2]+.02]);i=d.argmin(0);S=np.choose(i,[r[0] for r in R]);A=np.choose(i,[r[1] for r in R]);r=np.choose(i,[r[2] for r in R]);body=i==0;hm=lambda c_,q,w:sm(-.1,.03,x[:,2]-c_[2]+.35*(c_[1]-P[:,1]))*(P[:,1]>c_[1]-.62*q)*(P[:,1]<c_[1]+.45*q)*(abs(x[:,0]-c_[0])<w)*(1.);h1=hm((0,3.12,1.32),1.1,.36);h2=hm((.74,2.6,1.4),.86,.34);hd=np.maximum(h1,h2)*(P[:,2]>1.1);jawy=np.where(h1>h2,3.12-.15-.5*(P[:,2]-1.32),2.6-.13-.5*(P[:,2]-1.4))
            n=fbm(P*5,3);L=np.where(body[:,None],lattice(S,A*np.maximum(r,.12),7.5,back,backl,edge,P),lattice(S,A*np.maximum(r,.12),10.5,back,backl,edge,P));wv=.12*np.sin(S*17)+.05*np.sin(S*41);lim=np.where(body,1.15,1.45)+wv;bk=sm(.09,-.09,abs(A)-lim);rim=sm(.16,.02,abs(abs(A)-lim-.03))
            z=(S*np.where(body,4.2,6.5)+.5*np.cos(A)*0-.55*np.where(body,1.,.6)*np.minimum(abs(P[:,0]-np.where(i==2,np.sign(P[:,0])*.7,0)),.8))%1;ch=sm(.05,.35,P[:,2])*body*(P[:,1]<1.75)*(abs(P[:,0])<.75);z=np.where(ch>.5,(P[:,1]*2.3-abs(P[:,0])*.9)%1,z);st=fbm(P*V(26,5,26),2);B=rgb(belly)[None]*(.66+.35*st+.35*n)[:,None];B=mix(B,rgb(mid)[None],np.where(body,sm(.6,.3,abs(P[:,0])+.1*np.sin(P[:,1]*9))*sm(-.2,.5,P[:,2]),.0)*.85);front=np.maximum(sm(1.7,2.15,abs(A)),ch*sm(.6,.45,abs(P[:,0])));lp=np.maximum(sm(.78,.99,z),sm(.09,0,z))*np.where(body,front,sm(1.6,1.85,abs(A)));B=mix(B,rgb(bellyd)[None],lp*.85);B=mix(B,rgb('fff2d4')[None]*.8,sm(.5,.72,z)*sm(.78,.7,z)*front*.35)
            o=mix(B,L,bk);o=mix(o,rgb(edge)[None],rim*.75);G=mix(rgb(belly)[None]*.95,rgb(leg)[None],sm(1.05,.25,P[:,1]));e=cells(P*V(1,1,1)*8.5);G=G*(.62+.55*n+.2*sm(0,.2,e))[:,None];G=mix(G,rgb(bellyd)[None],sm(.12,.02,e)*.5);o=mix(o,G,leg_)
            H=mix(rgb(back)[None],rgb(backl)[None],sm(.35,.65,fbm(P*9)));e=cells(P*13);H=mix(H,rgb(edge)[None],sm(.16,.03,e)*.8);H=mix(H,B,sm(.02,-.08,P[:,1]-jawy)*sm(.25,-.35,c.N[:,1])*.9);o=mix(o,H,sm(.35,.7,hd));return mix(col,o,k)
        m.over(f,only=[nm]);return dict(skin=flat(back),fin=web(finc,sp,edge=edge,base=finb,n=1,at=.5),spike=horn(sp,edge,spt),claw=horn('4a4438','20140c','d8d4c8'),maw=flat('4a0c0c','260406'),throat=flat('3a0606'),tongue=flat('a03a34'),tooth=bone('f0e6cc','a08058'),eye=eye('ffc030','1a0a00',size=.7))
    nm='akumei';m.coat('akumei',**paints('3c5450','7e988c','16201e','9c7c50','4a2e18','7a7068','8a4a1c','c2491a','5a1608','6e8078','c8d0bc'))
    nm='gahzranka';m.coat('gahzranka',**paints('1c6a10','4eb01e','0c2c06','c0ae4a','6a5a1a','a8a83c','9a6420','5a7c22','2a4a0e','2a7a14','b0c860'))
    m.lift.update(fin=.8);m.fine(head=1.7,neck=1.15);return m
