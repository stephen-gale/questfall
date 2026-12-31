from boss_e6 import *
# Great worms: Dreadscale and Acidmaw, jormungar of Icecrown, and Ouro of the sands
WORM={'dreadscale':dict(b='8c4c10',bd='34140a',s='54242c',bk='241c44',c='74a8b4',cd='1c4450',f='7078b8',fd='34386c',lip='6c3434',ey='ffc040',cr=1.),
 'acidmaw':dict(b='3c3a44',bd='16141c',s='4c2824',bk='143434',c='a89054',cd='4c3414',f='b0ac60',fd='54521c',lip='7c5c48',ey='a0f040',cr=1.6)}
def worm(name,q):
    m=Mould(name,like='jormungar',tris=1700,res=110);m.grain=3.4;s=m.skin;s(.03,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    # rings of a belly: a tail along the ground, a neck reared up in an S and leaning over what it means to eat
    R=[('tail1',(0,.3,-3.0),.12,.1),('tail1',(0,.33,-2.65),.25,.24),('tail1',(0,.4,-2.25),.34,.32),('tail1',(0,.44,-1.8),.4,.38),('tail0',(0,.47,-1.35),.45,.42),('tail0',(0,.5,-.9),.48,.45),('tail0',(0,.54,-.45),.5,.48),('sp0',(0,.62,-.02),.52,.52),('sp1',(0,.95,.3),.52,.5),('sp1',(0,1.35,.4),.5,.48),('sp2',(0,1.75,.32),.48,.46),('sp3',(0,2.12,.12),.45,.44),('sp4',(0,2.47,-.06),.43,.42),('neck',(0,2.8,-.04),.43,.4)]
    for b,p,w,h in R:m.ell(b,'body',p,(w,h,max(.24,h*.72)) if p[2]<-.2 else (w,.3,h*.95))
    for (b,p,w,h),(_,p2,w2,h2) in zip(R,R[1:]):m.cap(b,'body',p,p2,min(w,h)*.88,min(w2,h2)*.88)
    m.cap('neck','body',(0,2.8,-.04),(0,3.02,.3),.4,.36)
    # flank spines of horn, and the crest of quills from brow to tail
    path=np.array([p for _,p,_,_ in R]);nxt=nrm(np.gradient(path,axis=0))
    for i,(b,p,w,h) in enumerate(R[1:],1):
        p=V(*p);t=nxt[i];up=nrm(np.cross(t,(1,0,0)));up=up if (up[1]>0 if p[2]<-.2 else up[2]<0) else -up
        a=p+V(w*.86,0,0)+up*h*.12;k=.62+.5*w;T(b,'horn',[a-V(.08,0,0),a+V(.1*k,.02,0)+up*.04,a+V(.3*k,0,0)+up*.12*k-t*.05],[.13*k,.1*k,.003],n=5,sm_=1,both=True)
        n=3
        for j in range(n):
            o=p-t*.36*(j/n-.35)+up*h*.8
            for x in(-.09,.09):
                L=(.3+.13*((i*7+j*3+(x>0))%4))*(.75+.3*min(1.4,max(0,p[1]-1)))*q['cr']**.5;d=nrm(up*1.-t*.55*(1 if p[2]<-.2 else .75)+V(x*3.2,0,0));T(b,'quill',[o+V(x,0,0),o+V(x,0,0)+d*L*.45,o+V(x,0,0)+d*L],[.07,.062,.002],n=3)
    # the head: a wedge under a scaled hood, horned plates at its cheeks, a horned upper lip and a jutting underjaw
    H=V(0,3.05,.55);s(.02,.75,'head');m.ell('head','body',H+(0,.02,-.02),(.42,.34,.46));m.cap('head','body',H+(0,.06,.2),H+(0,.0,.72),.29,.17);m.ell('jaw','lip',H+(0,-.24,.25),(.27,.12,.42),(6,0,0))
    m.ell('head','pit',H+(0,-.14,.42),(.22,.08,.36),cut=True)
    m.sheet('head','hood',[[H+(-.36,.12,-.42),H+(-.18,.34,-.42),H+(0,.4,-.42),H+(.18,.34,-.42),H+(.36,.12,-.42)],[H+(-.42,.1,.05),H+(-.2,.36,.08),H+(0,.42,.1),H+(.2,.36,.08),H+(.42,.1,.05)],[H+(-.26,.06,.55),H+(-.12,.22,.62),H+(0,.26,.66),H+(.12,.22,.62),H+(.26,.06,.55)],[H+(-.1,.0,.86),H+(-.05,.08,.94),H+(0,.1,.98),H+(.05,.08,.94),H+(.1,.0,.86)]],step=(8,6),thick=.05)
    T('head','horn',[H+(.32,.02,-.02),H+(.44,.0,.34),H+(.36,-.05,.72),H+(.22,-.06,1.06)],[.14,.17,.12,.003],n=6,flat=.6,up=(0,1,0),sm_=2,both=True);T('head','horn',[H+(.36,.06,.08),H+(.52,.18,-.02),H+(.58,.34,-.12)],[.1,.07,.003],n=5,both=True);T('head','horn',[H+(.4,.0,.3),H+(.56,.08,.32),H+(.66,.18,.28)],[.08,.06,.003],n=5,both=True)
    T('head','horn',[H+(0,.06,.72),H+(0,.04,.98),H+(0,-.14,1.16)],[.16,.11,.003],n=6,sm_=2);T('jaw','horn',[H+(.12,-.26,.5),H+(.16,-.26,.8),H+(.1,-.04,1.02)],[.11,.09,.003],n=6,sm_=2,both=True);T('jaw','horn',[H+(.24,-.24,.3),H+(.34,-.2,.48),H+(.32,-.02,.6)],[.08,.065,.003],n=5,both=True)
    T('jaw','horn',[H+(.16,-.3,.12),H+(.22,-.5,.22),H+(.2,-.82,.16)],[.09,.075,.003],n=5,sm_=2,both=True);T('neck','horn',[(.36,2.86,.0),(.58,2.74,-.08),(.64,2.42,-.04)],[.13,.1,.003],n=6,sm_=2,both=True)
    for z in(.3,.5,.68):T('head','tooth',[H+(.17-.1*(z-.3),-.06,z),H+(.17-.1*(z-.3),-.2,z+.02)],[.035,.003],n=4,both=True);T('jaw','tooth',[H+(.16-.1*(z-.3),-.2,z+.05),H+(.15-.1*(z-.3),-.06,z+.07)],[.03,.003],n=4,both=True)
    m.ball('head','eye',H+(.25,.12,.42),(.065,.045,.045),look=(.8,.35,.6),sit=.45,both=True,n=8)
    b_,bd,sd_,bk,lp=(rgb(q[k]) for k in('b','bd','s','bk','lip'))
    J=np.array([p for _,p,_,_ in R]+[(0,3.05,.5),(0,3.05,1.3)]);G=np.gradient(J,axis=0);G=nrm(G);UP=np.cross(G,(1,0,0));L_=np.r_[0,np.cumsum(np.linalg.norm(np.diff(J,axis=0),axis=1))]
    UP=np.array([u if (u[1]>0 if j[2]<-.2 or j[1]>3 else u[2]<0) else -u for u,j in zip(UP,J)])
    def frame(P):
        best=np.full(len(P),1e9);ln=np.zeros(len(P));h=np.zeros(len(P))
        for i in range(len(J)-1):
            d=J[i+1]-J[i];t=clip(((P-J[i])@d)/(d@d),0,1);C=J[i]+t[:,None]*d;e=np.linalg.norm(P-C,axis=1);u=nrm(UP[i]*(1-t)[:,None]+UP[i+1]*t[:,None]);k=e<best;best=np.where(k,e,best);ln=np.where(k,L_[i]+t*(L_[i+1]-L_[i]),ln);h=np.where(k,((P-C)*u).sum(1)/(e+1e-6),h)
        return ln,h
    def body(c):
        P=c.P;ln,h=frame(P);n=fbm(P*4,3);k=ln*2.6;r_=abs(k-np.floor(k)-.5)*2;fine=fbm(np.stack([ln*3,P[:,0]*16,h*10],-1),2);o=mix(bd[None],b_[None]*1.1,sm(1,.35,r_)*(.4+.8*fine));o=mix(o,(b_*1.4+.03)[None],sm(.45,.55,r_)*sm(.7,.6,r_)*.5)
        w=.12*np.sin(k*PI*2);side=sm(-.42,-.3,h+w);o=mix(o,sd_[None]*(.55+.9*n)[:,None],side);o=mix(o,(sd_*.35)[None],sm(.05,.015,abs(h+w+.36)));o=mix(o,(sd_*1.7+.03)[None],sm(.05,.02,abs(h+w+.27))*.6)
        sc=cells(np.stack([ln*7,P[:,0]*11,h*7],-1)*V(1.4,1,1));back=sm(.32,.44,h+w*.8);o=mix(o,mix(bk[None]*.6,bk[None]*1.5,sm(.0,.3,sc)*(.35+.9*n)),back);return mix(o,(sd_*.3)[None],sm(.05,.015,abs(h+w*.8-.36)))
    horn=lambda c:mix(rgb(q['cd'])[None],rgb(q['c'])[None],sm(.0,.65,c.uv[:,1]+.35*(fbm(np.stack([c.uv[:,0]*9,c.uv[:,1]*3,c.uv[:,0]*0],-1),2)-.5)+.12*c.N[:,1]))*(1-.35*sm(.6,1,abs(c.uv[:,0]*2-1)))[:,None]
    m.coat(name,body=body,hood=lambda c:mix(bk[None]*.6,bk[None]*1.5,sm(.0,.3,cells(c.P*8))*(.5+.8*fbm(c.P*4))),lip=skinned(q['lip'],'240c0c',q['b'],k=.3),pit=flat('200608'),horn=horn,quill=ramp((0,q['fd']),(.45,q['f']),(1,'d8dcf0' if name=='dreadscale' else 'dcd8a0'),by='v'),tooth=bone('d8d0b0','6c5030'),eye=ember(q['ey']))
    m.kind(eye='glow');m.fine(head=1.9);return m
for n_,q_ in WORM.items():boss(n_)(lambda n=n_,q=q_:worm(n,q))
@boss('ourro')
def ouro():
    m=Mould('ourro',tris=1700,res=110);m.grain=3.6;s=m.skin;s(.03,1,'body');T=lambda b,p,P,r,n=6,sm_=1,**k:m.tube(b,p,P,r,n=n,smooth=sm_,**k)
    # a column of lapping plates out of the sand: orange before, violet behind, narrow at the neck under a crowned head
    C=[('hips',(0,.0,-.05),.78,.72),('seg_0',(0,.75,-.0),.72,.68),('seg_0',(0,1.35,.06),.66,.62),('seg_1',(0,1.85,.02),.58,.54),('seg_1',(0,2.25,-.08),.5,.47),('seg_2',(0,2.6,-.12),.45,.42),('seg_2',(0,2.95,-.06),.42,.4)]
    for (b,p,w,h),(_,p2,w2,h2) in zip(C,C[1:]):
        for t in(0,.5):c=V(*p)*(1-t)+V(*p2)*t;m.ell(b,'body',c,(w*(1-t)+w2*t,.34,h*(1-t)+h2*t))
    def ringp(b,y0,y1,w,d,z,pr,a0,a1,n,dip,out=.2):
        A=np.radians(np.linspace(a0,a1,n));m.sheet(b,pr,[[(np.sin(a)*w*(1+out*t),y0+(y1-y0)*t-(dip*max(0,1-abs(((np.degrees(a)+180)%360-180)/70 if a0>-91 and a1<200 and pr=='plateo' else ((np.degrees(a)-180)/80)))**1.2 if t>.4 else 0)*t,z+np.cos(a)*d*(1+out*t)) for a in A] for t in(0,.5,1)],step=(10,3),thick=.05)
    for b,y0,y1,w,d,z in(('hips',.78,-.12,.76,.74,-.02),('seg_0',1.42,.62,.7,.68,.03),('seg_0',1.9,1.22,.61,.6,.05),('seg_1',2.3,1.72,.54,.52,-.02),('seg_1',2.64,2.12,.47,.47,-.08),('seg_2',2.92,2.46,.43,.44,-.08)):
        ringp(b,y0,y1,w,d,z,'plateo',-82,82,9,.26 if y0<2 else .16);ringp(b,y0+.12,y1+.06,w*1.05,d*1.08,z,'platev',78,282,11,.14,.2)
    H=V(0,3.28,.22);s(.02,.8,'head');m.ell('head','red',H,(.5,.36,.48));m.cap('head','red',H+(0,.06,.25),H+(0,-.05,.72),.3,.17);m.ell('head','red',H+(.2,-.02,.3),(.2,.18,.24),both=True);m.ell('jaw','red',H+(0,-.27,.28),(.26,.12,.36));m.ell('head','pit',H+(0,-.17,.48),(.22,.07,.34),cut=True)
    # the crown of plates sweeping back, notched, its keel and brow
    m.sheet('head','crown',[[(np.sin(a)*w,H[1]+y+np.cos(a)*h*.9-.12,H[2]+z-(.2*abs(np.sin(a)))) for a in np.radians(np.linspace(-112,112,11))] for w,h,y,z in((.2,.22,.08,.62),(.42,.34,.12,.28),(.56,.44,.14,-.1),(.66,.52,.14,-.5))],step=(16,6),thick=.06,rim=lambda u:.82+.18*abs(np.cos(u*PI*4)))
    m.sheet('head','crown',[[(np.sin(a)*w,H[1]+y+np.cos(a)*h*.9-.14,H[2]+z) for a in np.radians(np.linspace(-100,100,9))] for w,h,y,z in((.5,.38,.08,-.36),(.6,.44,.06,-.6),(.62,.46,-.06,-.8))],step=(12,3),thick=.05,rim=lambda u:.8+.2*abs(np.cos(u*PI*3)))
    T('head','spur',[H+(0,.42,-.3),H+(0,.6,-.42),H+(0,.82,-.62)],[.16,.1,.003],n=5);T('head','beak',[H+(0,.06,.6),H+(0,.0,.86),H+(0,-.18,1.0)],[.2,.13,.004],n=6,sm_=2);T('jaw','beak',[H+(0,-.3,.5),H+(0,-.36,.74),H+(0,-.24,.92)],[.15,.11,.004],n=6,sm_=2);T('head','crown',[H+(.14,.2,.56),H+(.3,.24,.3),H+(.46,.26,-.02)],[.05,.08,.04],n=5,sm_=2,both=True)
    m.ball('head','eye',H+(.28,.05,.42),(.085,.05,.05),look=(.8,.15,.7),sit=.42,both=True,n=8)
    for z in(.42,.6,.76):T('head','tooth',[H+(.24-.22*(z-.42),-.1,z),H+(.24-.22*(z-.42),-.24,z+.02)],[.04,.003],n=4,both=True);T('jaw','tooth',[H+(.22-.22*(z-.42),-.24,z),H+(.2-.22*(z-.42),-.08,z+.03)],[.035,.003],n=4,both=True)
    # jointed feelers and gill plates, a row either side of its neck
    for b,at,k in(('head',(.42,3.12,.3),1.15),('seg_2',(.4,2.82,.16),1.),('seg_2',(.42,2.55,.14),.85)):
        a=V(*at);T(b,'arm',[a,a+V(.2,.02,.2)*k,a+V(.36,.12,.3)*k],[.055,.05,.05],n=5,both=True);T(b,'arm',[a+V(.33,.08,.28)*k,a+V(.46,.26,.5)*k,a+V(.5,.36,.72)*k],[.045,.065,.045],n=5,both=True);T(b,'spur',[a+V(.48,.32,.66)*k,a+V(.56,.46,.9)*k,a+V(.56,.52,1.12)*k],[.06,.04,.003],n=5,both=True)
    for b,y,z,w,k in(('seg_2',2.86,-.12,.44,1.),('seg_1',2.0,.02,.58,1.05)):
        m.sheet(b,'fin',[[(w-.03,y+.3*k,z+.12),(w+.02,y,z+.16),(w-.0,y-.32*k,z+.12)],[(w+.12,y+.36*k,z-.06),(w+.2,y,z-.08),(w+.14,y-.36*k,z-.06)],[(w+.16,y+.26*k,z-.3),(w+.26,y,z-.36),(w+.18,y-.26*k,z-.3)]],step=(5,4),thick=.05,both=True)
    for y,z in((.2,.75),(.0,-.75)):pass
    def seg(hi,mid,lo,line_):
        def f(c):
            u,v=c.uv.T;g=fbm(np.stack([u*22,v*2.5,v*0],-1),2);o=mix(rgb(lo)[None],rgb(mid)[None],sm(.05,.8,g*.7+.5*sm(0,.8,v)));o=mix(o,rgb(hi)[None],np.maximum(sm(.8,.9,v),np.maximum(sm(.035,.015,abs(u-.5)),sm(.02,.008,abs(abs(u-.5)-.3)))*sm(.3,.6,v))*line_);return mix(o,(rgb(lo)*.3)[None],np.maximum(sm(.97,1,v),sm(.96,1,abs(u*2-1))*.8))
        return f
    m.coat('ourro',body=ramp((-1,'1c0a14'),(1,'3c1a28')),plateo=seg('b0804c','a4501c','34120a',.9),platev=seg('8c2c58','54184c','1c0a34',.35),red=lambda c:mix(mix(rgb('4c0818')[None],rgb('a8202c')[None],sm(.2,.8,fbm(c.P*4,3)+.35*c.N[:,1])),rgb('d0503c')[None],sm(.55,.95,fbm(c.P*V(6,3,3)+3,2)+.3*c.N[:,1])*.6),
        crown=lambda c:mix(mix(rgb('c04030')[None],rgb('7c1430')[None],sm(.1,.7,c.uv[:,1]+.5*(fbm(c.P*4)-.5))),rgb('34082c')[None],np.maximum(sm(.75,1,c.uv[:,1]),sm(.03,.01,abs(((c.uv[:,0]*6)%1)-.5))*.7))*(.8+.4*fbm(c.P*9,2))[:,None],beak=blade('8c1c24','b03828','e08c60','f0b890',.6),pit=flat('140406'),spur=blade('c04c24','7c1418','f09048','1c0608'),arm=ramp((-1,'6c1010'),(.6,'c83c1c')),fin=lambda c:mix(mix(rgb('34101c')[None],rgb('8c2024')[None],sm(.2,.8,fbm(c.P*6))),rgb('d05c30')[None],np.maximum(sm(.8,.95,abs(c.uv[:,0]*2-1)),sm(.8,.93,c.uv[:,1]))),tooth=bone('e0c89c','7c4c20'),eye=ember('f0c020'))
    m.kind(eye='glow');m.fine(head=1.9);return m
