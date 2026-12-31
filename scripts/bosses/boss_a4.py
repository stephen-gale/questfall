from boss_a3 import *
# The drakes, on the wing: one body, a coat each; and the proto-drakes, on their knuckles
def club(m,part,mat,E_,ax,L,R,n=5):
    """a pine-cone of scales at a tail's end"""
    ax=nrm(V(*ax));u=nrm(np.cross(ax,(1,.05,0)));v=np.cross(ax,u);E_=V(*E_);m.tube(part,mat,[E_-ax*L*.1,E_+ax*L*.4,E_+ax*L],[R*.55,R*.8,.02],n=7,smooth=1)
    for k in range(n):
        t=.04+.8*k/n;r=R*(1.-.12*k)*(.75 if k==0 else 1);c=E_+ax*L*t;q=7 if k<n-1 else 5
        for j in range(q):a=(j+.5*(k%2))/q*2*PI;d=u*np.cos(a)+v*np.sin(a);m.tube(part,mat,[c+d*r*.35,c+d*r+ax*L*.2,c+d*r*.62+ax*L*.36],[R*.3,R*.42,.004],n=4,smooth=1,flat=.5,up=d)
def scutes(a,dark,rows=.21,only=None,z=(-1.2,.5)):
    """squared plates down the back"""
    h,d=rgb(a),rgb(dark)
    def f(c,col):
        P=c.P;k=c.m('skin')*sm(.25,.6,c.N[:,1]-.25*c.N[:,2])*sm(.36,.3,abs(P[:,0]))*sm(z[0],z[0]+.12,P[:,2])*sm(z[1],z[1]-.15,P[:,2]);t=(P@V(0,.45,.9))/rows;i=np.floor(t);x=P[:,0]/.17+.5*0;g=np.minimum(abs(t-np.round(t)),abs(x-np.round(x)-.0)*.8);e=sm(.04,.15,g);up=(t-i);return mix(col,mix(d[None],h[None]*(.55+.75*up)[:,None],e),k)
    return f
def flight(m,arm=1.):
    """a drake hanging on its wings: neck arched, legs dangling, tail curled under"""
    m.to(hips=(0,1.42,-.62),chest=(0,1.9,-.05),neck_0=(0,2.25,.38),neck_1=(0,2.52,.68),neck_2=(0,2.7,1.0),neck_3=(0,2.74,1.32),head=(0,2.66,1.6),jaw=(0,2.55,1.66),
        upperarm_=(.38,2.0,.36),forearm_=(.5,1.5,.2),hand_=(.46,1.18,.62),fingers_=(.44,1.02,.74),wing1_=(.3,2.35,.0),wing2_=(.9,2.72,-.42),finger0_=(1.42,3.5,.22),finger1_=(1.42,3.5,.22),finger2_=(1.42,3.5,.22),finger3_=(1.42,3.5,.22),
        tail_0=(0,1.38,-.95),tail_1=(0,1.0,-1.25),tail_2=(0,.66,-1.6),tail_3=(0,.42,-2.05),tail_4=(0,.36,-2.55),tail_5=(0,.46,-3.0),thigh_=(.3,1.38,-.62),shin_=(.44,1.05,-.22),foot_=(.44,.66,-.55),toe_=(.44,.48,-.44))
    s=m.skin;s(.045,3.,'body')
    m.ell('chest','skin',(0,2.0,.1),(.42,.46,.5),(-20,0,0));m.ell('chest','belly',(0,1.72,.12),(.3,.36,.46),(-20,0,0));m.ell('chest','skin',(0,1.78,-.3),(.38,.4,.46),(-25,0,0));m.ell('hips','skin',(0,1.45,-.68),(.38,.4,.44));m.ell('hips','belly',(0,1.34,-.38),(.26,.28,.42),(-25,0,0))
    m.run('neck_+','skin',[(0,2.18,.25),(0,2.5,.62),(0,2.7,1.0),(0,2.74,1.4)],[.36,.29,.24,.21]);m.run('neck_+','belly',[(0,1.98,.4),(0,2.3,.74),(0,2.52,1.06),(0,2.6,1.36)],[.32,.25,.2,.15],flat=(1,0,0,.62))
    m.run('tail_+','skin',[(0,1.4,-.9),(0,1.0,-1.28),(0,.66,-1.65),(0,.43,-2.1),(0,.36,-2.6),(0,.46,-3.05)],[.33,.25,.19,.14,.1,.08])
    m.ell('upperarm.*','skin',(.38,1.95,.34),(.18,.3,.24));m.run('upperarm.*','skin',[(.42,1.8,.3),(.5,1.52,.2)],[.18,.14]);m.run('forearm.*','skin',[(.5,1.5,.2),(.48,1.34,.4),(.46,1.16,.62)],[.14,.14,.1])
    m.ell('thigh.*','skin',(.33,1.32,-.52),(.21,.36,.32),(-25,0,0));m.run('thigh.*','skin',[(.38,1.2,-.42),(.44,1.04,-.22)],[.2,.15]);m.run('shin.*','skin',[(.44,1.03,-.22),(.44,.84,-.4),(.44,.66,-.56)],[.15,.13,.1])
    m.ell('wing1.*','arm',(.34,2.3,.0),(.2,.24,.26));m.run('wing1.*','arm',[(.36,2.32,.0),(.65,2.5,-.2),(.88,2.7,-.4)],[.2,.19,.16],flat=(0,1,-.4,.8));m.run('wing2.*','arm',[(.9,2.72,-.42),(1.15,3.05,-.15),(1.42,3.5,.22)],[.16,.13,.09])
    for b,b2,c,d in(('hand.*','fingers.*',V(.45,1.14,.66),nrm(V(0,-.75,.6))),('foot.*','toe.*',V(.44,.62,-.54),nrm(V(0,-.85,.5)))):
        m.cap(b,'foot',c,c+d*.2,.105,.12)
        for i in(-1,0,1):x=V(.11*i,0,0);m.cap(b2,'foot',c+d*.2+x*.8,c+d*.36+x*1.3+V(0,0,.05),.07,.055)
    for b,b2,c,d in(('hand.*','fingers.*',V(.45,1.14,.66),nrm(V(0,-.75,.6))),('foot.*','toe.*',V(.44,.62,-.54),nrm(V(0,-.85,.5)))):
        for i in(-1,0,1):x=V(.14*i,0,0);e=c+d*.36+x*1.1;m.tube(b2,'claw',[e,e+d*.12+V(0,0,.07),e+V(.02*i,-.3,.02)],[.055,.048,.004],n=5,both=False,smooth=1)
        m.tube(b,'claw',[c+V(0,-.02,-.08),c+V(0,-.08,-.18),c+V(0,-.24,-.18)],[.045,.04,.004],n=4,smooth=1)
        for i in range(3):m.spike(b,'cone',c+V(.06*(i-1),.05,.03),V(.05*(i-1),-.02,.14),.04,n=4)
    W=V(1.42,3.5,.22);F0=[W,V(2.3,3.95,.28),V(3.3,3.62,.12),V(3.95,2.75,-.12),V(4.25,2.05,-.3)];F1=[W,V(2.1,3.68,-.25),V(2.9,3.05,-.8),V(3.25,2.25,-1.12),V(3.35,1.6,-1.3)];F2=[W,V(1.75,3.45,-.4),V(2.05,2.75,-1.0),V(2.1,2.05,-1.35),V(2.05,1.55,-1.5)];F3=[V(1.3,3.3,.05),V(1.08,2.95,-.3),V(.88,2.65,-.6),V(.55,2.15,-.95),V(.3,1.8,-1.05)]
    for q,b,r in((F0,'finger0.*',.062),(F1,'finger1.*',.055),(F2,'finger2.*',.05)):m.tube(b,'finger',q,[r*1.15,r,r*.85,r*.7,.006],n=5,smooth=2,both=False)
    g=lambda q,t:curve(np.array(q),None,41)[int(min(t,1)*40)]
    for A,B,pa,pb,e,cut,up in((F0,F1,'finger0.','finger1.*',.93,.24,.12),(F1,F2,'finger1.','finger2.*',.92,.28,.08),(F2,F3,'finger2.','wing2.*',.95,.25,.0)):
        L=[]
        for t in(.0,.25,.5,.75,1):a=g(A,t*e+.01);b=g(B,t*e+.01);L.append([a,(a+b)/2+V(0,up,0)*np.sin(PI*min(t*.8+.12,1)),b])
        m.sheet(f'mix:{pa}|{pb}','wing',L,both=True,thick=.0014,step=(9,7),along='u',rim=lambda u,c=cut:1-c*np.sin(PI*u)**.8-.05*abs(np.sin(u*23)+.5*np.sin(u*41)))
    m.tube('wing2.*','claw',[W+V(0,-.02,.02),W+V(.02,.12,.12),W+V(.05,.06,.3)],[.06,.05,.004],n=5,smooth=2)
    for b,at,to in(('wing2.*',(.92,2.7,-.48),(.1,-.1,-.26)),('wing2.*',(1.05,2.92,-.3),(.12,-.06,-.2)),('wing1.*',(.66,2.42,-.3),(.05,-.18,-.2))):m.spike(b,'claw2',at,to,.05,n=5)
@boss('emberstrife','firemawe','ebonrocc','flamegorr','saviana','tenebron','shadron','vesperon','somnus','epochhunter')
def drake():
    m=Wyrm('emberstrife',like='drake',tris=3500,res=150);m.strict=1
    flight(m)
    for i,z in enumerate((1.3,1.1,.9,.7,.5,.3)):  # (plates on the neck)
        y=m.onto((0,1.9,z),(0,1,0))[1];b='neck_3' if z>1.2 else 'neck_2' if z>.95 else 'neck_1' if z>.6 else 'neck_0';w=.1+.012*i;m.sheet(b,'plate',[[(-w,y-.06,z+.08),(0,y+.015,z+.13),(w,y-.06,z+.08)],[(-w*.7,y+.02,z-.08),(0,y+.1,z-.12),(w*.7,y+.02,z-.08)]],thick=.03,step=(4,2))
    club(m,'tail_5','cone',(0,.44,-2.95),(0,.28,-1),.72,.15)
    H=V(0,2.66,1.6);head(m,H)
    m.horn('head','horn',[H+(0,.24,.02),H+(0,.62,-.2),H+(0,1.0,-.34)],[.1,.07,.005]);m.horn('head','horn',[H+(0,.27,.24),H+(0,.48,.16),H+(0,.68,.06)],[.07,.05,.005],n=5);m.horn('head','horn',[H+(0,.08,.95),H+(0,.22,1.02),H+(0,.36,.98)],[.07,.05,.005],n=5)
    m.horn('head','horn',[H+(.18,.15,-.08),H+(.27,.28,-.42),H+(.33,.5,-.72)],[.075,.055,.005],n=5,both=True);m.horn('head','horn',[H+(.22,-.02,-.12),H+(.34,.0,-.36),H+(.42,.06,-.6)],[.065,.05,.005],n=5,both=True);m.spike('jaw','horn',H+(.07,-.32,.84),(.05,-.14,.1),.045,both=True,n=4)
    KS=[]
    def coat(n,a,edge,patch,rim,mid,dark,arm,band,foot,plate,wing,thin,rib,finger,cone,horn='a08c60',eyec='c88a08',claw='26262a',at=.55,maw='8a4a1c'):
        p=pleats(rim,mid,dark,40);m.coat(n,skin=hide(a,mix(rgb(edge),rgb(a),.45),patch,at,n=74),belly=p,arm=armskin(arm,band,edge,16),foot=scales(foot,rgb(foot)*.3,n=26,lit=.4),plate=scales(plate,rgb(plate)*.3,n=12,lit=.4),horn=bone(horn,rgb(horn)*.35,rings=5),claw=bone(claw,'08080a'),claw2=tipped('1c1a1c','c8c4bc',.5),finger=tipped(finger,'1a1816',.92),wing=wingskin(wing,thin,rib,.6),tooth=bone('d8cda8','6a5638'),maw=flat(maw,'2a0a06'),eye=eye(eyec,'140800',size=.4,slit=.35,iris_at=.95,core=clip(rgb(eyec)*1.3,0,1),rim='140800'),cone=lambda c,k=rgb(cone):mix((k*.28)[None],k[None]*(.8+.4*fbm(c.P*6))[:,None],np.minimum(sm(.12,.5,c.uv[:,1]),sm(.0,.12,abs(((c.uv[:,0]*4)%1)-.5)+.03))))
        m.over(under(p),[n]);m.over(scutes(plate,rgb(edge)*.8),[n])
    for n,sk,wg,th in(('emberstrife','2c141c','7a3010','a04a1a'),('firemawe','2a1218','7c3412','a65020'),('ebonrocc','20141a','6a2c12','904018'),('flamegorr','32121a','843010','ac4a18'),('saviana','42141a','7a2a10','a04018')):
        coat(n,sk,'0e060a','4a1c22' if n!='saviana' else '6a2018','b0641c','a07634','3a1a0a','2a1210','a03412','a8561c','8c4418',wg,th,'1e0c08','180c0a','c08838',horn='b89c60')
    for n,sk,wg in(('tenebron','2c1652','34167a'),('shadron','28144c','301470'),('vesperon','301450','3c1674')):coat(n,sk,'0c061c','3c2264','5c4c6c','6a5a70','1c1230','1c1c58','2c50b0','343264','24408c',wg,'5428a8','0e0a30','14102c','34306c',horn='4a3c6c',eyec='b060e0',claw='141420',maw='7a48a0')
    coat('somnus','1c6424','0a2a10','3c8a38','a8601c','8c6430','3c2410','1c6028','8c6a18','8a6420','8a6218','8c481a','b0682a','1a4418','1c5c24','b88838',horn='b0905c')
    coat('epochhunter','242a2e','0c0e10','343c40','2a4a50','1c2a2e','080c0e','262a2e','343c3e','30383a','1c2022','14201f','243638','0c1012','242a2c','8cb8bc',horn='343638',eyec='70d8e0',claw='1a1a1c',maw='50a0a8')
    def bolts(c,col):
        P=c.P*1.7;n=abs(fbm(P*2.6+3,3)-.5);h=c.P[:,1];z=c.P[:,2];w=np.maximum.reduce([c.m('belly')*.8,c.m('skin')*sm(-1.2,-1.5,z),c.m('skin')*sm(1.1,.9,h),c.m('foot'),c.m('wing')*sm(.75,.3,c.uv[:,1])*.8,c.m('finger')*sm(.4,.2,c.uv[:,1]),c.m('skin')*spot(c,H+(.2,.05,.35),(.2,.16,.35))]);l=w*sm(.028,.006,n)*sm(.38,.55,fbm(P*1.8+20,2));return tint(tint(col,'187080',w*sm(.09,.01,n)*.45),'c4f4f8',l)
    m.over(bolts,['epochhunter'])
    def bridle(c,col):  # (squared scales down brow and nose)
        k=c.m('skin')*spot(c,H+(0,.2,.35),(.16,.2,.62))*sm(.3,.7,c.N[:,1]);t=c.P[:,2]/.09;g=np.minimum(abs(t-np.round(t)),abs(c.P[:,0]/.1-np.round(c.P[:,0]/.1)));return shadeby(col,k*sm(.12,.03,g),.6)
    m.over(bridle);m.kind(eye='glow');m.hold('head',(16,0,0));m.hold('neck_3',(9,0,0));face(m,H,k=.74);m.fine(head=2.6,jaw=2.2);return m

def proto(m,razor):
    m.ease(['Run','Bite','Idle'],['wing2','finger0','finger1','finger2','finger3'],.45)  # (its wings' tips keep out of the ground)
    m.to(hips=(0,1.4,-.7),chest=(0,1.55,.1),neck_0=(0,1.6,.75),neck_1=(0,1.5,1.05),neck_2=(0,1.38,1.32),neck_3=(0,1.3,1.55),head=(0,1.26,1.75),jaw=(0,1.08,1.78),upperarm_=(.3,1.2,.85),forearm_=(.36,1.02,.95),hand_=(.36,.92,1.1),fingers_=(.36,.86,1.18),
        wing1_=(.42,1.8,.45),wing2_=(1.55,2.02,.05),finger0_=(1.9,.3,.8),finger1_=(1.9,.3,.8),finger2_=(1.9,.3,.8),finger3_=(1.9,.3,.8),tail_0=(0,1.4,-1.15),tail_1=(0,1.45,-1.65),tail_2=(0,1.4,-2.1),tail_3=(0,1.24,-2.55),tail_4=(0,1.02,-2.95),tail_5=(0,.82,-3.3),
        thigh_=(.44,1.3,-.65),shin_=(.62,.8,-.25),foot_=(.62,.42,-.78),toe_=(.62,.14,-.55))
    s=m.skin;s(.055,3.,'body')
    m.ell('chest','skin',(0,1.62,.35),(.5,.52,.7),(-8,0,0));m.ell('chest','skin',(0,1.6,-.25),(.48,.48,.7));m.ell('hips','skin',(0,1.42,-.8),(.44,.45,.5));m.ell('chest','belly',(0,1.32,.05),(.36,.4,.9))
    m.run('neck_+','skin',[(0,1.62,.8),(0,1.5,1.15),(0,1.35,1.5),(0,1.28,1.72)],[.42,.36,.3,.27]);m.run('neck_+','belly',[(0,1.38,.8),(0,1.28,1.15),(0,1.16,1.5)],[.36,.3,.22],flat=(1,0,0,.7))
    m.run('tail_+','skin',[(0,1.4,-1.05),(0,1.45,-1.6),(0,1.4,-2.1),(0,1.24,-2.55),(0,1.02,-2.95),(0,.78,-3.4)],[.4,.31,.23,.17,.11,.05])
    m.ell('thigh.*','skin',(.44,1.2,-.6),(.26,.45,.4),(-18,0,8));m.run('thigh.*','skin',[(.55,1.0,-.45),(.62,.8,-.28)],[.28,.21]);m.run('shin.*','skin',[(.62,.8,-.28),(.62,.6,-.55),(.62,.38,-.78)],[.21,.19,.15]);m.cap('foot.*','foot',(.62,.34,-.78),(.62,.16,-.45),.15,.17)
    for i in(-1,0,1):m.cap('toe.*','foot',(.62+.13*i,.15,-.4),(.62+.2*i,.1,-.12),.1,.075)
    m.ell('wing1.*','arm',(.45,1.78,.42),(.3,.3,.36));m.run('wing1.*','arm',[(.5,1.82,.42),(1.05,2.02,.25),(1.55,2.03,.05)],[.27,.22,.22]);m.run('wing2.*','arm',[(1.56,2.02,.05),(1.72,1.3,.38),(1.88,.34,.8)],[.23,.23,.16]);m.cap('upperarm.*','skin',(.3,1.2,.85),(.36,1.02,.95),.09,.07);m.cap('forearm.*','skin',(.36,1.02,.95),(.36,.9,1.12),.07,.05)
    for i in(-1,0,1):m.tube('toe.*','claw',[(.62+.2*i,.12,-.14),(.62+.22*i,.12,.02),(.62+.23*i,.0,.14)],[.075,.06,.004],n=5,smooth=1);m.spike('fingers.*','claw',(.36+.04*i,.9,1.12),(.02*i,-.12,.08),.028,n=4)
    m.spike('foot.*','claw',(.62,.18,-.85),(0,-.14,-.18),.05,n=4)
    W=V(1.9,.28,.82);F0=[W,V(2.2,.22,1.35),V(2.5,.14,1.75),V(2.78,.06,2.1),V(2.95,.03,2.4)];F1=[W,V(2.5,.34,.45),V(2.95,.26,-.25),V(3.2,.12,-1.0),V(3.25,.04,-1.75)];F2=[W,V(2.15,.45,.2),V(2.3,.34,-.6),V(2.25,.16,-1.4),V(2.0,.05,-2.0)];F3=[V(1.8,.85,.55),V(1.6,1.7,.05),V(1.2,1.85,-.2),V(.75,1.72,-.6),V(.4,1.5,-1.0)]
    for q,b,r in((F0,'finger0.*',.13),(F1,'finger1.*',.12),(F2,'finger2.*',.1)):m.tube(b,'finger',q,[r*.9,r*1.15,r*1.0,r*.8,.006],n=5,smooth=2,flat=.6,up=(0,1,0))
    g=lambda q,t:curve(np.array(q),None,41)[int(min(t,1)*40)]
    for A,B,pa,pb,e,ea,cut,up in((F0,F1,'finger0.','finger1.*',.9,.55,.3,.1),(F1,F2,'finger1.','finger2.*',.92,.92,.25,.16),(F2,F3,'finger2.','wing2.*',.95,.95,.18,.1)):
        L=[]
        for t in(.0,.25,.5,.75,1):a=g(A,t*ea+.01);b=g(B,t*e+.01);L.append([a,(a+b)/2+V(0,up,0)*np.sin(PI*min(t*.8+.12,1)),b])
        m.sheet(f'mix:{pa}|{pb}','wing',L,both=True,thick=.0014,step=(8,7),along='u',rim=lambda u,c=cut:1-c*np.sin(PI*u)**.8-.05*abs(np.sin(u*19)))
    m.tube('wing2.*','horn',[(1.58,2.0,.0),(1.72,2.12,-.18),(1.85,2.1,-.5)],[.17,.12,.005],n=6,smooth=2)
    H=V(0,1.26,1.75);head(m,H,share=1.6)
    m.ell('jaw','skin',H+(0,-.32,.4),(.29,.19,.56),(6,0,0));m.ell('head','skin',H+(0,.1,.72),(.25,.16,.46),(6,0,0));m.ell('head','skin',H+(0,.05,.1),(.34,.3,.4))
    for i in range(9):  # (a ruff of quills round the jaw)
        a=np.radians(-62+i*18);d=V(np.cos(a),np.sin(a),0);l=.62+.2*(i%2);m.spike('head','quill',H+(.27*d[0],.27*d[1]-.03,-.0),(l*d[0]*.95,l*d[1]*.75,-l*.85),.075,both=True,n=4)
    for at,to in((H+(.15,.24,.25),(.12,.2,-.26)),(H+(.1,.28,.05),(.06,.24,-.34)),(H+(.08,.2,.66),(.03,.14,-.1))):m.spike('head','horn',at,to,.055,both=True,n=4)
    return H
def guards(m,mat,H):
    """plate on wings and brow"""
    for b,at,rot,sz in(('wing1.*',(.85,2.16,.36),(-8,0,16),(.3,.045,.25)),('wing1.*',(1.3,2.24,.18),(-8,0,5),(.24,.045,.22)),('wing2.*',(1.76,1.62,.2),(20,0,-78),(.26,.045,.2)),('wing2.*',(1.92,1.02,.48),(20,0,-78),(.28,.045,.19))):m.box(b,mat,at,sz,rot,taper=(.86,.86),bevel=.35)
    m.sheet('head',mat,[[H+(-.17,.16,1.0),H+(0,.2,1.05),H+(.17,.16,1.0)],[H+(-.2,.24,.6),H+(0,.3,.62),H+(.2,.24,.6)],[H+(-.3,.24,.05),H+(0,.42,.0),H+(.3,.24,.05)]],thick=.05,step=(6,5))
def slabs(m,mat,zs,w0=.3,h=.1):
    """great overlapping plates down back and tail"""
    for i,z in enumerate(zs):
        y=m.onto((0,1.2,z),(0,1,0))[1];b='neck_2' if z>1.2 else 'neck_1' if z>.95 else 'neck_0' if z>.7 else 'chest' if z>-.55 else 'hips' if z>-1.1 else 'tail_1' if z>-1.8 else 'tail_2' if z>-2.3 else 'tail_3' if z>-2.75 else 'tail_4';k=clip(1-.25*max(0,-z-.7),.25,1)*(1 if z<.8 else .8);w=w0*k
        m.sheet(b,mat,[[(-w,y-.2*k,z+.13),(-w*.55,y-.02,z+.17),(0,y+.02,z+.19),(w*.55,y-.02,z+.17),(w,y-.2*k,z+.13)],[(-w*.92,y-.12*k,z-.14),(-w*.5,y+h*.8*k,z-.17),(0,y+h*1.2*k,z-.21),(w*.5,y+h*.8*k,z-.17),(w*.92,y-.12*k,z-.14)]],thick=.05,step=(5,2))
@boss('timelost')
def timelost():
    m=Wyrm('timelost',like='protodrake',tris=3700,res=150);m.strict=1;H=proto(m,False);slabs(m,'plate',(1.1,.85,.6,.32,.02,-.28,-.58,-.9,-1.25,-1.6,-1.95,-2.3,-2.65))
    guards(m,'plate',H)
    m.ball('chest','bony',(0,2.2,.52),(.17,.14,.2),n=8);m.horn('chest','horn',[(0,2.28,.5),(0,2.5,.46),(.0,2.62,.34)],[.08,.06,.005],n=5);m.horn('chest','horn',[(.12,2.24,.6),(.26,2.36,.66),(.25,2.52,.56)],[.06,.05,.005],n=5,both=True)
    p=coarse('86805a','3a2c38',20);k=dict(skin=hide('5e430e','2c1e08','86661a',.5,n=60),belly=p,arm=armskin('4a3a12','6a5216','201808',9),foot=skinned('5a420e','221806',pores=30),plate=scales('38341e','100e08',n=8,lit=.5),finger=lambda c:mix(rgb('5e4712')[None],rgb('2c2a1a')[None],np.maximum(sm(.35,.75,fbm(c.P*V(3,3,3)))*.8,sm(.7,.95,c.uv[:,1]))),wing=wingskin('6a4022','965a30','2c180e',.6),quill=bone('2a2416','100c06'),horn=bone('5c5846','1c1810',rings=4),bony=bone('54444c','1c141c'),claw=bone('28261e','0a0a08'),tooth=bone('b8f0d8','5cb8a0'),maw=flat('30b090','0c5048'),eye=eye('30d0a8','0c5848',size=.2,slit=1.,iris_at=1.1,core='d0fff0',rim='106050'))
    m.coat('timelost',**k);m.over(under(p))
    def rosettes(c,col):q=c.m('arm','finger');e=abs(((fbm(c.P*V(2.6,2.6,2.6)+8,2)*7)%1)-.5);return tint(col,'a8841c',q*sm(.13,.05,e)*.65)
    m.over(rosettes);m.kind(eye='glow');face(m,H,k=.95,lip='1c1408');m.fine(head=2.2,jaw=1.8);return m
@boss('razorscale')
def razorscale():
    m=Wyrm('razorscale',like='razorscale',tris=3500,res=150);m.strict=1;H=proto(m,True);slabs(m,'steel',(1.35,1.1,.85,.6,.32,.02,-.28,-.58,-.9,-1.25,-1.6,-1.95,-2.3,-2.65),.36,.12)
    # plate riveted on her wings and brow
    guards(m,'steel',H)
    m.spike('wing2.*','steel',(1.6,2.05,.0),(.3,.25,-.5),.14,n=4)
    for x in(.28,):m.spike('head','steel',H+(x,.2,.1),(.18,.12,-.5),.09,both=True,n=4)
    p=coarse('42444c','14161c',20);st=metal('2a2434','0c0a12',k=.5,rivets=5)
    m.coat('razorscale',skin=hide('34343c','0e0e14','46424e',.5,n=44),belly=p,arm=armskin('342c3e','3c3a48','0e0c14',9),foot=skinned('22202c','0a0a10',pores=30),plate=st,steel=st,finger=metal('2a2432','0c0a12',k=.5),wing=lambda c,q=wingskin('1c4256','286078','2a1c34',.6):shadeby(q(c),sm(.06,.02,abs(((c.uv[:,1]*7+.5*np.sin(c.uv[:,0]*3))%1)-.5)),.45),quill=bone('26222e','0c0a10'),horn=bone('3c3448','14101c',rings=4),claw=bone('1c1a22','08080c'),tooth=bone('b8f0f4','5cb0b8'),maw=flat('38b8c0','0c5058'),eye=eye('40d0e0','0c5868',size=.2,slit=1.,iris_at=1.1,core='d8ffff',rim='106070'))
    m.over(under(p))
    def veins(c,col):
        q=c.P;n=abs(fbm(q*3.6+3,3)-.5);w=c.m('skin','belly')*np.maximum.reduce([sm(-1.2,-1.6,q[:,2])*.9,sm(.9,1.2,q[:,2]),spot(c,(.55,1.0,-.5),(.35,.6,.45)),spot(c,(.42,1.6,.2),(.3,.3,.5))]);l=w*sm(.026,.006,n)*sm(.4,.55,fbm(q*2+20,2));col=tint(tint(col,'146070',w*sm(.09,.01,n)*.5),'90f0f4',l)
        for x,z in((.85,.36),):  # (a rune on each wing's plate)
            d=np.hypot(abs(q[:,0])-x,(q[:,2]-z));r=c.m('steel')*(q[:,1]>1.9);col=tint(col,'70f0f4',r*np.maximum(sm(.028,.014,abs(d-.12))*(q[:,2]>z-.06),line(c,[(x-.1,2.2,z-.14),(x,2.2,z+.05),(x+.1,2.2,z-.14)],.02)))
        return col
    m.over(veins);m.kind(eye='glow');face(m,H,k=.95,lip='0c0c12');m.fine(head=2.2,jaw=1.8);return m
