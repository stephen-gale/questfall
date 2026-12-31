from boss_f0 import *
# Lady Vashj: six long arms, a head of black snakes, copper-gold all chased, a pale striped waist on a violet scaled tail
@boss('vashj')
def vashj():
    m=Mould('vashj',tris=2000,tex=1024,res=120);m.strict=1;s=m.skin;H=m.at_('head')
    m.hold('spine',(6,0,0));m.hold('head',(-4,0,0));m.hold('upperarm.*',(0,0,-22))
    T=[(0,1.2,-.02),(0,.98,.0),(0,.74,.05),(0,.5,.12),(0,.27,.1),(-.03,.17,-.12),(-.12,.15,-.4),(-.18,.14,-.72),(-.15,.125,-1.05),(-.02,.1,-1.45),(.2,.05,-2.0)];R=[.135,.175,.19,.185,.185,.19,.175,.155,.125,.08,.012]
    s(.03,2.4,'body')
    m.run('tail_+','tail',T,R)
    m.ell('chest','skin',(0,1.62,.0),(.17,.17,.115));m.ell('chest','skin',(.085,1.62,.1),(.075,.075,.07),both=True);m.cap('spine','skin',(0,1.5,0),(0,1.24,-.0),.125,.135,flat=(0,0,1,.8));m.ell('chest','skin',(.17,1.74,0),(.08,.055,.065),both=True)
    m.cap('chest','skin',(0,1.75,0),(0,1.93,.05),.062,.05)
    m.run('upperarm.*','skin',[(.2,1.75,.02),(.42,1.75,.02),(.62,1.75,.02)],[.058,.05,.04]);m.run('lowerarm.*','skin',[(.62,1.75,.02),(.78,1.75,.02),(1.02,1.75,.03)],[.042,.05,.03])
    A={0:[(.17,1.74,-.05),(.36,1.52,-.12),(.44,1.3,-.1),(.47,1.0,-.02)],1:[(.16,1.68,.02),(.3,1.42,.05),(.335,1.24,.07),(.3,.98,.2)]}
    for i in(0,1):
        a=A[i];m.bone(f'lowr{i}*',a[0],'chest');m.bone(f'elb{i}*',a[2],f'lowr{i}*');m.run(f'lowr{i}*','skin',a[:3],[.05,.044,.038]);m.run(f'elb{i}*','skin',[a[2],V(*a[2])*.6+V(*a[3])*.4,a[3]],[.04,.048,.028]);d=V(*a[3])-V(*a[2]);sway(m,f'lowr{i}*',(3,0,3),1,i*1.4);sway(m,f'elb{i}*',(-6,0,4),1,.8+i*1.4)
        hand(m,f'elb{i}*',a[3],d*V(1,1,.3)+V(.02,-.1,0),(-.5,0,.6) if i else(-.9,0,.3),1.0,claw='claw',webm='web',long=1.2)
    hand(m,'hand.*',(1.03,1.75,.03),(1,-.02,0),(0,-.2,1),1.0,claw='claw',webm='web',long=1.15)
    m.tube('hand.l','gold',[(1.36,1.74,.14),(1.44,1.74,.17),(1.52,1.73,.24)],[.034,.028,.002],n=6)
    # the head: a cold fine face
    s(.009,1.1,'head');h=H+V(0,.12,.03)
    m.ell('head','skin',h+(0,.05,-.01),(.105,.13,.125));m.ell('head','skin',h+(0,-.035,.055),(.075,.09,.07));m.ell('head','skin',h+(0,-.105,.085),(.032,.03,.03));m.ell('head','skin',h+(.05,-.015,.085),(.032,.024,.028),both=True)
    m.cap('head','skin',h+(0,.045,.112),h+(0,-.018,.142),.011,.015);m.ell('head','skin',h+(0,.075,.09),(.075,.03,.03));m.ell('head','lip',h+(0,-.055,.118),(.024,.008,.014));m.ell('head','lip',h+(0,-.071,.115),(.02,.008,.013));m.ell('head','skin',h+(.034,.036,.128),(.021,.012,.02),cut=True,both=True)
    m.cap('head','skin',h+(0,-.06,.0),h+(0,-.2,-.03),.05,.052)
    for q in(1,-1):m.ball('head','eye',h+(q*.034,.036,.101),(.02,.0115,.013),look=(q*.18,0,1),n=6)
    # the crest of her brow running back, ridged; the two sides of the crown
    for i in range(7):
        a=np.radians(35+i*23);m.tube('head','crest',[h+(0,.055+np.sin(a)*.14,.0+np.cos(a)*.13),h+(0,.06+np.sin(a)*.185,-.01+np.cos(a)*.165)],[.05,.012],n=4,smooth=1,cap=False,flat=.5,up=(np.cos(a)*0+0,-np.cos(a),np.sin(a)))
    m.sheet('head','crest',[[h+(x,.075+abs(x)*.35,.136-abs(x)*.35) for x in(-.085,-.04,0,.04,.085)],[h+(x*1.1,.15,.105-abs(x)*.5) for x in(-.085,-.04,0,.04,.085)],[h+(x*1.05,.2,0) for x in(-.085,-.04,0,.04,.085)],[h+(x*1.1,.15,-.12) for x in(-.085,-.04,0,.04,.085)],[h+(x*1.1,0,-.15) for x in(-.085,-.04,0,.04,.085)]],step=(4,6),thick=.03,bulge=.012)
    m.sheet('head','gold',[[h+(.084,.0,.075),h+(.066,.1,.1),h+(.046,.165,.06)],[h+(.12,.01,.02),h+(.12,.11,.03),h+(.07,.185,-.01)],[h+(.17,.04,-.05),h+(.2,.13,-.05),h+(.1,.21,-.09)],[h+(.23,.08,-.12),h+(.29,.185,-.15),h+(.12,.23,-.2)]],step=(5,5),thick=.024,both=True)
    m.sheet('head','gold',[[h+(-.11,.2,-.13),h+(0,.205,-.12),h+(.11,.2,-.13)],[h+(-.22,.15,-.16),h+(0,.13,-.19),h+(.22,.15,-.16)],[h+(-.12,.05,-.12),h+(0,.0,-.17),h+(.12,.05,-.12)]],step=(5,2),thick=.02)
    # snakes, each on a joint or two of its own
    S_=[((.09,.06,-.08),(.32,.05,-.08),(.55,.17,-.05),(.76,.2,.0),(.84,.03,.04),.7),((.08,.12,-.1),(.26,.27,-.24),(.46,.4,-.34),(.64,.36,-.36),(.68,.2,-.34),.3),((.08,.03,-.1),(.3,-.06,-.2),(.5,-.05,-.3),(.66,.04,-.34),(.78,.02,-.34),1.6),((.08,-.02,-.12),(.26,-.14,-.3),(.42,-.22,-.44),(.54,-.26,-.46),(.6,-.18,-.44),2.2),((.06,.0,-.13),(.17,-.14,-.34),(.26,-.32,-.46),(.36,-.45,-.5),(.48,-.47,-.5),2.9),((.1,.02,-.02),(.15,-.1,.09),(.12,-.27,.19),(.09,-.42,.23),(.12,-.52,.27),3.6)]
    for i,z in enumerate(S_):
        p=[h+V(*q) for q in z[:5]];n=f'sn{chr(97+i)}'
        for j in range(2):m.bone(f'{n}{j}*',p[2*j],'head' if not j else f'{n}0*');sway(m,f'{n}{j}*',((3,3,7) if i<5 else(5,0,3)) if j else(2,4,4),1+(i%2),z[5]+j*.9)
        e=p[4]-p[3];e=e/np.linalg.norm(e);m.tube(f'{n}*+','snake',[*p,p[4]+e*.03],[.04,.041,.038,.033,.024,.026],n=5,smooth=2,cap=False);m.ball(f'{n}1*','snake',p[4]+e*.05,(.037,.025,.058),look=e,n=6)
    for i,(p,k) in enumerate((([(0,.1,-.14),(.02,.3,-.34),(-.03,.42,-.42),(-.08,.36,-.5),(-.05,.24,-.52)],.3),([(.0,.0,-.15),(-.03,-.1,-.36),(.05,-.2,-.52),(-.02,-.32,-.56),(.02,-.42,-.6)],1.9))):
        p=[h+V(*q) for q in p];m.bone(f'sm{i}0','head' and p[0],'head');sway(m,f'sm{i}0',(4,4,3),1,k);e=nrm(p[4]-p[3]);m.tube(f'sm{i}0','snake',p,[.042,.041,.037,.032,.025],n=5,smooth=2,cap=False);m.ball(f'sm{i}0','snake',p[4]+e*.03,(.037,.025,.058),look=e,n=6)
    # what she wears
    cuff(m,'chest',h+(0,-.15,-.015),h+(0,-.175,-.02),.056,.058,'gold',n=8,rows=2);m.ball('chest','gem',h+(0,-.165,.042),(.014,.02,.012),n=4)
    m.ell  # (soft shapes above; her bodice lies over them)
    for q in(1,-1):
        c=V(q*.088,1.615,.128);m.sheet('chest','plum',[[c+(q*.075,.045,-.02),c+(0,.085,.02),c+(-q*.07,.03,.03)],[c+(q*.1,-.005,-.02),c+(0,.01,.086),c+(-q*.075,-.01,.045)],[c+(q*.085,-.07,-.05),c+(0,-.085,.022),c+(-q*.08,-.06,.02)]][::q],step=(4,4),thick=.02)
        m.tube('chest','gold',[c+(q*.082,.048,-.015),c+(q*.02,.088,.035),c+(-q*.05,.05,.05),c+(-q*.085,-.02,.05)],[.013,.019,.021,.018],n=5,smooth=2)
    m.plate('chest','gold',[(0,-.12),(.03,-.03),(.055,.03),(.02,.045),(0,.02),(-.02,.045),(-.055,.03),(-.03,-.03)],(0,1.57,.165),thick=.03);m.ball('chest','gem',(0,1.585,.18),(.013,.02,.01),n=6)
    m.tube('chest','gold',[(.17,1.58,.06),(.19,1.62,0),(.17,1.66,-.07),(.1,1.72,-.12),(0,1.735,-.125)],[.018,.02,.022,.03,.036],n=5,flat=.5,up=(0,0,1),both=True,smooth=2);m.tube('chest','gold',[(.18,1.56,.02),(.16,1.6,-.08),(.1,1.68,-.12),(0,1.7,-.125)],[.014,.016,.02,.03],n=5,flat=.5,both=True,smooth=2)
    # shoulders: a yellow stand-up collar and three long leaves out to the side
    leaf=lambda u:.55+.45*np.sin(PI*clip(u,0,1))**.7
    m.sheet('chest','leafy',[[(.12,1.84,.1),(.13,1.9,0),(.12,1.84,-.1)],[(.17,1.94,.12),(.19,2.0,0),(.17,1.92,-.12)],[(.21,2.06,.1),(.23,2.12,0),(.21,2.02,-.1)]],step=(4,2),thick=.02,both=True)
    for a,z,l,w in((.12,.07,.4,.14),(-.16,.02,.48,.15),(-.5,.05,.44,.13),(-.25,-.12,.4,.12)):
        d=V(np.cos(a),np.sin(a)-.1,z*1.2);o=V(.12,1.83,z*.6);n_=V(0,0,1)
        m.sheet('chest','leaf',[[o+(0,0,w*.9),o+(0,.05,0),o+(0,-.01,-w*.9)],[o+d*l*.5+(0,.02,w),o+d*l*.5+(0,.075,0),o+d*l*.5+(0,.0,-w)],[o+d*l+(0,.05,.006),o+d*l+(0,.052,0),o+d*l+(0,.05,-.006)]],step=(2,4),thick=.024,both=True)
    # armlets; one great bracer a side; the belt; the tail's band
    cuff(m,'upperarm.*',(.36,1.75,.02),(.5,1.75,.02),.074,.068,'gold',n=8,rows=2)
    for i,q in((0,(.34,1.545,-.115)),(1,(.265,1.49,.04))):a=A[i];d=nrm(V(*a[1])-V(*a[0]));cuff(m,f'lowr{i}*',V(*q)-d*.07,V(*q)+d*.06,.068,.063,'gold',n=8,rows=2)
    cuff(m,'lowerarm.r',(-.7,1.75,.02),(-.97,1.75,.03),.095,.055,'gold',n=9,flare=.006,rows=3,thick=.025)
    a=A[1];d=V(*a[3])-V(*a[2]);cuff(m,'elb1L',V(*a[2])+d*.2,V(*a[2])+d*.85,.095,.055,'gold',n=9,flare=.006,rows=3,thick=.025)
    cuff(m,'spine',(0,1.25,-.015),(0,1.205,-.02),.158,.172,'gold',n=14,rows=2,squash=.9,thick=.035)
    d=V(0,-.9,-.35);cuff(m,'tail_1',V(0,.52,.12)-d*.0,V(0,.36,.1),.232,.228,'gold',n=14,rows=2,flare=.012,thick=.04);m.tube('tail_1','gold',ring((0,.525,.12),(0,1,0),.24,n=15),.017,n=4,smooth=1);m.tube('tail_1','gold',ring((0,.355,.1),(0,1,0),.236,n=15),.017,n=4,smooth=1)
    # a pink gauzy overskirt, open at the front, long behind
    an=np.radians(np.linspace(38,322,9));bk=lambda a:sm(.45,-.95,np.cos(a));m.sheet('tail_0','gauze',[[(np.sin(a)*.155,1.22,np.cos(a)*.145-.02) for a in an],[(np.sin(a)*.22,1.1-.03*bk(a),np.cos(a)*.21-.02) for a in an],[(np.sin(a)*.25,1.0-.16*bk(a),np.cos(a)*.24-.01) for a in an],[(np.sin(a)*(.29-.05*bk(a)),.92-.38*bk(a),np.cos(a)*.25+.01*bk(a)) for a in an]],step=(18,4),thick=.012,rim=lambda u:.66+.12*abs(np.sin(u*25))**.6+.24*max(0,1-abs(u-.5)*5))
    # fins down the tail
    for i,(z,l,x) in enumerate(((-.36,.3,-.11),(-.66,.36,-.175),(-.98,.32,-.16),(-1.3,.22,-.075),(-1.58,.14,.03))):
        y=.15+.17*(1+z/2.2);b=f'tail_{3 if z>-.8 else 4 if z>-1.3 else 5}';m.sheet(b,'fin',[[(x,y-.03,z+.16*l/.3),(x,y+.02,z),(x,y-.02,z-.12*l/.3)],[(x,y+l*.4,z-.02),(x,y+l*.36,z-.1),(x,y+l*.2,z-.14)],[(x,y+l*.78,z-l*.55),(x,y+l*.72,z-l*.55),(x,y+l*.55,z-l*.5)]],step=(3,3),thick=.012);m.tube(b,'spine_',[(x,y-.02,z+.16*l/.3),(x,y+l*.4,z-.0),(x,y+l*.85,z-l*.8)],[.014,.011,.002],n=5,smooth=2)
    def GZ(c):
        u,v=c.uv.T;n=fbm(np.stack([u*40,v*2,u*0],-1),3);return mix(mix(rgb('7c4a68')[None],rgb('b78aa4')[None],sm(.3,.7,n)),rgb('c4a8b8')[None],sm(.7,1,v)*.6)
    def SN(c):
        u,v=c.uv.T;o=lattice(v*.75,u*.22,40,'16252b','2c434a','060a0e',c.P);return mix(o,rgb('4c5a5c')[None],sm(.42,.5,abs(u-.5))*.45*(c.uv[:,1]>0))
    m.coat('vashj',skin=skinned('8f9b9c','666c90',pores=60,k=.3),tail=flat('6d76a8'),claw=horn('4c4a66','8f93b4','17141f'),web=web('b0708c','8a93ae',n=1,base='c48aa4'),lip=flat('33124a'),eye=flat('ff5a90','ffd0e8',.3),crest=horn('26404a','16232c','4a7480'),snake=SN,gold=chased('8e420e','30100a','e89038',k=9),leafy=chased('a8701c','6a2c0c','ffd060',k=6),leaf=chased('a04c10','4a160a','f0a838',k=6),plum=cloth('5c1830','300a1c',fold=.3),gem=flat('2a2f6e','8a9ce0'),gauze=GZ,fin=web('8c5a78','5f6a92',n=3,base='a06a8a',edge='4a5080'),spine_=horn('8c98b8','5a628c'))
    m.kind(eye='glow');W=m
    def f(c,col):
        P=c.P;t=c.m('tail');k=c.m('skin');z=P[:,2]
        up=sm(.18,.3,P[:,1]);s_,an,off=way(P,T,lambda p,t:nrm(V(0,0,-1)-t*(-t[2])) if p[1]>.3 else nrm(V(0,1,-.3)-t*(V(0,1,-.3)@t)))
        x_=np.arctan2(np.sin(an),np.cos(an))*np.maximum(off,.05);L=lattice(s_,x_,24,'55608f','8f9cc0','2c3160',P);col=mix(col,L,t)
        b=bandsof(c,s_,'8590ad','34386a',1,9.,.55);fr=t*sm(1.75,2.1,abs(an))
        # the plates' own width is ragged like hair
        col=mix(col,b,fr);col=mix(col,rgb('9fb0b4')[None],t*sm(.3,.9,c.N[:,1])*(1-up)*.25)
        w=k*sm(1.56,1.5,P[:,1])*sm(1.2,1.25,P[:,1])*(abs(P[:,0])<.16);st=np.sin((abs(P[:,0])+.03*np.sin(P[:,1]*21))*85+1.2*np.sin(P[:,1]*14));col=mix(col,rgb('6f7cae')[None],w*sm(.1,.7,st)*.8)
        bk=k*sm(-.3,-.7,c.N[:,2])*sm(1.75,1.7,P[:,1])*(P[:,1]>1.25)*(abs(P[:,0])<.17);st=np.sin((abs(P[:,0])*1.4-.05*np.cos(P[:,1]*15))*60);col=mix(col,rgb('66769f')[None],bk*sm(.0,.6,st)*.8)
        hx=k*(1-c.m('tail'));arm=sm(.86,1.05,abs(P[:,0]))*(P[:,1]>1.6)+sm(1.25,1.02,P[:,1])*(abs(P[:,0])>.24);col=mix(col,rgb('8288b0')[None]*(.8+.4*fbm(P*30))[:,None],hx*clip(arm,0,1)*.6)
        e=h
        col=mix(col,rgb('8a1c58')[None],k*spot(c,e+(.046,.038,.1),(.042,.022,.05))*.85);col=mix(col,rgb('b03060')[None],k*line(c,[e+(.036,.02,.12),e+(.04,-.005,.115)],.004)*.8)
        col=mix(col,rgb('30505a')[None],k*sm(.075,.11,P[:,1]-e[1]-.15*abs(P[:,0]))*(z>e[2])*(P[:,1]>e[1])*.9);col=mix(col,rgb('d0dcd6')[None],k*line(c,[e+(0,.09,.14),e+(0,-.0,.15)],.012)*.5)
        return col
    m.over(f);m.fine(head=2.1,chest=1.15);return m
