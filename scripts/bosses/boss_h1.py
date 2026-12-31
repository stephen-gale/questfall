from boss_h0 import *
# Ulduar's keepers: Thorim, Hodir, Loken (the Halls of Lightning's): giants of men in the titans' dress
@boss('thorim')
def thorim():
    m=Mould('thorim',tris=2700,tex=1024,res=120);m.strict=1;m.shift({'head':(0,-.02,.03),'upperarm.*':(.03,0,0),'upperleg.*':(-.04,0,0)});m.hold('upperarm.*',(0,0,-14));r=rig(m);w=r.w;S,E,W,A,G,H=r.S,r.E,r.W,r.A,r.G,r.H;q=hung(m,54)
    m.skin(.035,3.,'body');torso(m,'mail',w=.98,waist=.68,deep=1.08,seat='mail');arm(m,'skin',1.02);l=legs(m,'skin','boot',.98,1.05,top=.25);shoe(m,'boot',1.12,toe=.32,w=.135);m.cap('chest','skin',(0,1.9,0),H+(0,.12,.05),.17,.15)
    m.skin(.012,.9,'hands');fingers(m,'skin',None,k=1.08,long=1.0,curl=1.1)
    s=.47;C=H+(0,.23,.085);p=face(m,C,s,'skin',jaw=1.12,brow=.9,nose=.95,ear=None,eyes='eye',eye_r=.95)
    # hair: parted, falling to the collar, loose locks before; the winged band
    m.skin(.02,.7,'hair');m.ell('head','hair',p(0,.2,-.1),V(.36,.35,.4)*s);m.ell('head','hair',p(0,-.1,-.24),V(.33,.36,.24)*s);m.ell('head','hair',p(.12,.36,.14),V(.17,.1,.18)*s,(20,0,-30),both=True)
    for x,z,l_,o in((.32,.12,.72,.16),(.36,-.02,.8,.2),(.33,-.16,.8,.2),(.2,-.34,.8,.08)):lock(m,'head','lock',[p(x*.8,.22,z*1.05),p(x+.05,-.05,z),p(x+.06+o*.5,-.3,z+.05),p(x+o*.9,-l_+.12,z+.1),p(x+o*.6,-l_,z+.15)],.09*s,both=True,up=(1,0,.3),n=3)
    lock(m,'head','lock',[p(.06,.44,.28),p(.2,.36,.34),p(.3,.16,.3),p(.345,-.05,.24),p(.33,-.3,.28)],.075*s,both=True,n=3)
    round_(m,'head','band',[(lambda a:p(0,.24-.07*np.cos(np.radians(a)),0)[1],.365*s,.44*s),(lambda a:p(0,.155-.07*np.cos(np.radians(a))-.03*np.exp(-(a/14)**2),0)[1],.37*s,.44*s)],step=(16,1),thick=.02,at=(0,p(0,0,-.03)[2]))
    m.sheet('head','wing',[[p(.33,.24,.24),p(.36,.02,.1)],[p(.42,.36,.12),p(.45,.1,-.02)],[p(.46,.52,.02),p(.5,.2,-.12)],[p(.43,.76,-.04),p(.5,.42,-.16)]],both=True,thick=.05,step=(3,6),rim=lambda u:1-.35*u)
    for P_ in([p(.4,.02,.26),p(.42,.14,.2),p(.455,.12,.16),p(.46,.26,.12),p(.5,.24,.06),p(.485,.5,.0)],):m.tube('head','bolt',P_,[.012,.017,.016,.016,.015,.002],n=4,smooth=1,both=True,cap=False)
    # the great collar, the two stoles, a baldric and its buckle
    Y=lambda a:-np.cos(np.radians(a));cz=(0,.02)
    round_(m,'chest','collar',[(lambda a:1.99+.075*Y(a),.17,.17),(lambda a:2.04+.09*Y(a),.27,.27),(lambda a:2.06+.1*Y(a),.4,.37),(lambda a:1.95+.09*Y(a),.415,.4)],step=(20,3),thick=.03,at=cz,two=True);hoop(m,'chest','silver',lambda a:2.065+.1*Y(a),.405,.378,.018,at=cz);hoop(m,'chest','silver',lambda a:1.955+.085*Y(a),.42,.402,.016,at=cz)
    m.sheet('chest','stole',[[(.18,1.95,.36),(.29,1.98,.31),(.40,2.0,.22)],[(.165,1.72,.43),(.285,1.72,.43),(.40,1.72,.36)],[(.165,1.4,.44),(.285,1.4,.445),(.405,1.4,.40)],[(.175,1.1,.45),(.30,1.1,.46),(.425,1.1,.42)],[(.185,.86,.44),(.315,.85,.45),(.445,.86,.42)]],both=True,step=(2,8),thick=.03)
    B=[(-.36,1.86,.27),(-.2,1.8,.35),(0,1.66,.4),(.16,1.53,.38),(.34,1.42,.26)];n_=V(.6,.8,0);m.sheet('chest','strap',[[V(*b)+n_*.062 for b in B],[V(*b)-n_*.062 for b in B]],thick=.035,step=(9,1))
    m.sheet('chest','strap',[[(.38,1.93,-.24),(.2,1.76,-.36),(0,1.62,-.38),(-.2,1.5,-.35),(-.36,1.42,-.25)],[(.3,1.99,-.24),(.13,1.83,-.35),(-.06,1.7,-.37),(-.25,1.59,-.33),(-.4,1.52,-.23)]][::-1],thick=.035,step=(9,1))
    for a,b in(((-.13,-.1),(.13,-.1)),((.13,-.1),(.13,.1)),((.13,.1),(-.13,.1)),((-.13,.1),(-.13,-.1))):R_=eul((-8,0,-37));m.tube('chest','silver',[V(.03,1.67,.425)+R_@V(*a,0),V(.03,1.67,.425)+R_@V(*b,0)],.026,n=4,smooth=1)
    m.tube('chest','silver',[V(.03,1.67,.44)+eul((-8,0,-37))@V(-.12,0,0),V(.03,1.67,.45)+eul((-8,0,-37))@V(.14,0,0)],[.014,.012],n=4,smooth=1)
    # the girdle: leather between bands of plate that rise round the stone
    f=bump(26,.075);round_(m,'spine','blue',[(lambda a:1.53+f(a),.335,.31),(lambda a:1.44+f(a)*.8,.385,.36),(1.33,.375,.35),(lambda a:1.23-f(a)*.8,.4,.375),(lambda a:1.13-f(a),.385,.36)],step=(20,4),thick=.035)
    for y,rr in((lambda a:1.435+f(a)*.7,.395),(lambda a:1.225-f(a)*.7,.408)):hoop(m,'spine','silver',y,rr,rr*.935,.018)
    m.ball('spine','orb',(0,1.33,.355),(.088,.088,.04),look=(0,0,1),n=9);m.tube('spine','silver',[(np.sin(a)*.1,1.33+np.cos(a)*.1,.365) for a in np.linspace(0,2*PI,13)],.017,n=4,smooth=1,cap=False)
    # hips: studded strips before and behind, lapped plates at the sides, a skirt of mail
    round_(m,'hips','hem',[(1.2,.37,.34),(1.0,.47,.40),(lambda a:.80-.09*(abs(np.cos(np.radians(a)))**8)+.025*np.cos(np.radians(a*9)),.51,.43)],step=(18,2),thick=.03)
    for z in(1,-1):
        for i,x in enumerate((-.225,-.075,.075,.225)):
            one(m,lambda:m.sheet('hips','strip',[[(x*.8+d*.068,1.17,z*(.385-abs(x)*.25)) for d in(-1,0,1)],[(x*.95+d*.072,1.0,z*(.445-abs(x)*.3)) for d in(-1,0,1)],[(x*1.12+d*.075,.82,z*(.47-abs(x)*.3)) for d in(-1,0,1)]],step=(2,4),thick=.03),way=(0,0,z));m.ball('hips','stud',(x*1.1,.865,z*(.48-abs(x)*.3)),(.03,.03,.018),look=(0,0,z),n=4)
    for y,o in((1.16,0),(1.04,.02)):round_(m,'hips','plate',[(y,.39+o,.36+o),(y-.08,.46+o*1.5,.40+o),(lambda a,y=y:y-.17-.03*np.cos(np.radians((a-90)*2)),.485+o*1.5,.41+o)],a0=52,a1=128,step=(5,2),n=9,both=True)
    # shoulders: a round plate with a light in it over two lapped ones
    for i,(x0,x1,y0,y1,d) in enumerate(((-.04,.27,-.08,.16,.29),(-.12,.25,.1,.21,.30))):
        if i==0:R=[[q(x,y,z) for y,z in((-.14,-d*.9),(-.0,-d),(.07,-d*.5),(.09,0),(.07,d*.5),(-.0,d),(-.14,d*.9))] for x,y_ in((.1,0),)]
        T_=lambda x,y,k:[q(x,y+.02-.2*abs(t)**2.2,t*d*k) for t in np.linspace(-1,1,7)]
        m.sheet('upperarm.*','plate',([T_(.02,.17,.95),T_(.17,.14,1.02),T_(.27,.03,1.),T_(.3,-.07,.95)] if i==0 else[T_(-.13,.17,.8),T_(-.02,.235,.95),T_(.12,.215,.98),T_(.22,.09,.9)]),both=True,step=(6,3),thick=.04)
    m.sheet('upperarm.*','plate',[[q(.12,.02-.2*abs(t)**2.2,t*.27) for t in np.linspace(-1,1,7)],[q(.25,-.07-.2*abs(t)**2.2,t*.28) for t in np.linspace(-1,1,7)],[q(.27,-.17-.18*abs(t)**2.2,t*.26) for t in np.linspace(-1,1,7)]],both=True,step=(6,2),thick=.035)
    m.ball('upperarm.*','orb',q(.09,.21,.06),(.155,.13,.05),look=tuple(q(.09+.55,.215+.8,.05+.25)-q(.09,.215,.05)),both=True,n=8)
    # arms: a tooled band, a bracer flared at both ends, its light
    x=E[0]-.13;one(m,lambda:shell(m,'upperarm.*','strap',(x-.055,S[1],S[2]+.01),(x+.055,S[1],S[2]+.01),.152,.146,up=(0,1,0),both=True,step=(10,1),thick=.02))
    a,b=E[0]+.09,W[0]-.03;one(m,lambda:shell(m,'lowerarm.*','cuff',(a,E[1],E[2]+.01),(b,E[1],E[2]+.01),.185,.16,mid=.158,up=(0,1,0),both=True,step=(12,3),thick=.035))
    for x_,rr in((a,.19),(b,.165)):armring(m,'lowerarm.*','silver',x_,rr,.021,wave=lambda t:.022*np.cos(t*2))
    m.ball('lowerarm.*','orb',((a+b)/2,E[1]+.165,E[2]+.01),(.06,.072,.025),look=(0,1,0),both=True,n=7)
    # boots: a wide cup over the knee with its light, a ribbed calf, bands at the ankle
    X=l.x;round_(m,'lowerleg.*','boota',[(lambda t:.89+.04*np.cos(np.radians(t)),.215,.225),(.72,.19,.205),(.57,.19,.215),(lambda t:.45-.05*np.cos(np.radians(t)),.18,.19)],at=(X,.01),step=(12,3),n=13,both=True,thick=.04,edge=True)
    for y,rx,rz,q_ in((lambda t:.89+.04*np.cos(np.radians(t)),.22,.23,.02),(lambda t:.45-.05*np.cos(np.radians(t)),.185,.198,.019)):hoop(m,'lowerleg.*','silver',y,rx,rz,q_,at=(X,.01 if q_>.016 else -.015),seg=12,both=True)
    m.ball('lowerleg.*','orb',(X,.69,.215),(.095,.105,.04),look=(0,0,1),both=True,n=8);m.tube('lowerleg.*','silver',[(X,.72,-.235),(X,.6,-.235),(X,.44,-.2)],[.014,.024,.012],n=4,smooth=1,both=True)
    m.sheet('foot.*','boota',[[(X-.13,.19,.1),(X,.21,.17),(X+.13,.19,.1)],[(X-.15,.12,.2),(X,.17,.29),(X+.15,.12,.2)],[(X-.13,.07,.33),(X,.12,.43),(X+.14,.07,.32)]],both=True,step=(6,3),thick=.03);m.tube('foot.*','silver',[(X-.15,.12,.17),(X,.185,.25),(X+.16,.12,.17)],.016,n=4,smooth=2,both=True)
    # his hammer: a dome of blue light in a dark ring of runes, curled horns of metal above the grip, a blue drop at its foot
    gx,gy,gz=-G[0],G[1],G[2];Z=lambda *a:[(gx,gy,gz+z) for z in a];J=dict(smooth=1)
    m.tube('handslot.r','haft',Z(-.42,.6),[.036,.036],n=7,**J);m.tube('handslot.r','stone',Z(.5,.62,.68,.76,.92),[.05,.10,.13,.235,.25],n=12,**J);m.tube('handslot.r','rune',Z(.76,.77,.9,.91),[.24,.268,.268,.24],n=12,**J)
    m.tube('handslot.r','dome',Z(.88,.96,1.04,1.1,1.125),[.245,.228,.17,.085,.004],n=12,**J)
    for i in range(6):t=i*PI/3;c_,s_=np.cos(t),np.sin(t);m.tube('handslot.r','silver',[(gx+c_*.255,gy+s_*.255,gz+.72),(gx+c_*.275,gy+s_*.275,gz+.83),(gx+c_*.25,gy+s_*.25,gz+.95)],[.02,.03,.012],n=4,**J)
    for z in(.42,-.12,-.3):m.tube('handslot.r','stone',Z(z-.035,z,z+.035),[.045,.068,.045],n=7,**J)
    for d in(1,-1):
        for z,k in((.34,1),(-.2,-1)):m.tube('handslot.r','stone',[(gx,gy+d*.03,gz+z),(gx,gy+d*.1,gz+z+.02*k),(gx,gy+d*.145,gz+z+.08*k),(gx,gy+d*.1,gz+z+.12*k)],[.03,.03,.026,.006],n=4,smooth=1)
    m.tube('handslot.r','orb',Z(-.4,-.47,-.56),[.03,.05,.003],n=6,**J)
    BL,SV,DK,RD='38465e','a8b0ba','0c1018','5a2014'
    m.kind(orb='glow',eye='glow',bolt='glow')
    m.coat('thorim',skin=skinned('8e7e60','4a3c28',pores=30,k=.45),mail=scales('28324c','080a14',n=34,lit=.5),hem=scales('28324c','080a14',n=30,lit=.5),boot=skinned('2a2634','0e0c14'),boota=plated('38425c','4a5468','10121e',wu=0,wv=.02,k=.6),hair=hair('745648','b49a88'),lock=strands('8e6c5c','3a241c','c8aa98',5),
        band=plated('2c3e56','5a7088','0a1220',wu=0,wv=.2),wing=quill('24384e','0c1a28',shaft='5a88a0'),bolt=flat('80f0ff','d0ffff'),eye=flat('b0ffff','60e0ff'),orb=orb(),collar=cloth('4a180e','1e0806',fold=.5),silver=metal('8a929e','2a2e38',k=.6),blue=banded_([(.08,ridge('8a929e','30343e')),(.27,metal('38465e','141a28')),(.31,ridge('8a929e','30343e')),(.71,leather('4a3212','1c1206')),(.75,ridge('8a929e','30343e')),(.92,metal('38465e','141a28')),(1,ridge('8a929e','30343e'))]),
        stole=worked('4a2016','98a0a8','18100e',scroll='a89890',foot=.13,k=3,side=.2),strap=tribal_('4e2e12','1a0e06','7a5426'),strip=strap_('54300f','90989e','180c04'),stud=metal('b8bcc0','4a4e54'),plate=plated('3c4a66','98a2ae','0c1220',wu=.05,wv=.17,k=.55),cuff=plated('4a3214','8a929e','1a1006',wu=0,wv=.04,k=.7),haft=leather('3a2412','140a04'),stone=metal('2a2830','0c0a10',k=.6),dome=lambda c:mix(rgb('1c6a90')[None],rgb('58c4e0')[None],clip(sm(.35,.7,fbm(c.P*14,3))*.7+.5*sm(.2,1,c.N[:,2]),0,1)),rune=lambda c:(lambda a,z:mix(rgb('2e2c30')[None]*(.7+.6*fbm(c.P*30,2))[:,None],rgb('58d8f0')[None],sm(.5,.8,np.maximum.reduce([ln((a%1),z,q,.09) for q in([(.2,.2),(.5,.8),(.8,.3)],[(.5,.2),(.5,.55)])]))))(np.arctan2(c.P[:,1]-gy,c.P[:,0]-gx)/PI*5,(c.P[:,2]-gz-.76)/.15))
    m.over(flesh(m,('skin',),'3a2a1c','c8bc98',k=.7,trunk=False));m.over(faced(m,p,s,('skin',),'2c1c14','c4b490',lips='7a4a3a',socket='1c4454',brows='5a3826',age=.8))
    def ov(c,col):
        P=c.P;ax=abs(P[:,0]);an=np.arctan2(P[:,1]-S[1],P[:,2]-S[2])
        col=torn(c,col,'skin',ax,S[0]+.16,1,'5a1c12',.07,ang=an);col=torn(c,col,'skin',ax,E[0]+.06,-1,'5a1c12',.06,ang=an);col=torn(c,col,'skin',ax,W[0]-.0,1,'5a1c12',.055,ang=an)
        col=torn(c,col,'skin',P[:,1],.86,1,'54180f',.08,ang=np.arctan2(ax-l.x,P[:,2]),n=8)
        k=c.m('mail')*(P[:,1]>1.62)*sm(1.70,1.72,P[:,1]+.06*sm(.0,.3,abs(ax))*0);n=fbm(P*9,3);col=mix(col,rgb('3a4866')[None]*(.7+.6*n)[:,None],k);col=mix(col,rgb(SV)[None],c.m('mail')*sm(.018,.008,abs(P[:,1]-1.70)));col=mix(col,rgb('0a0c14')[None],c.m('mail')*sm(.012,.004,abs(P[:,1]-1.675)))   # breastplate over the mail
        b=c.m('skin')*spot(c,p(0,.02,.36),V(.36,.1,.2)*s);col=mix(col,rgb('28485a')[None]*(.8+.4*n)[:,None],b*.75)                              # blue paint over his eyes
        k=c.m('boot')*(P[:,1]<.45)
        for y_ in(.32,.215):e=abs(P[:,1]-y_-.03*np.cos(np.arctan2(ax-l.x,P[:,2])));col=mix(col,rgb('0a0810')[None],k*sm(.034,.024,e));col=mix(col,rgb('7c8490')[None]*(.7+.6*n)[:,None],k*sm(.02,.014,e))
        for z in(1,-1):d=ln(ax-l.x,P[:,1],[(z*.035,.42),(z*.075,.37),(z*.045,.365),(z*.085,.3)],.012)*(c.N[:,2]>.1)*k;col=mix(col,rgb('7a8494')[None],d)
        for at,rr in((((0,1.33,.42)),.16),((l.x,.69,.28),.15),(tuple(q(.12,.27,.07)),.14),(((a+b_)/2 if False else (E[0]+W[0])/2+.03,E[1]+.2,E[2]),.11)):col=lit(c,col,at,rr,'2890b0',.45)
        return col*(.55+.5*sm(.0,1.1,P[:,1]))[:,None]
    m.over(ov);count_(m);m.fine(head=1.9,hands=.8);return m
def tribal_(a,dark,lite):
    """a tooled strap: a wave down it between two stitched edges"""
    a,d,l=map(rgb,(a,dark,lite))
    def f(c):
        u,v=c.uv.T;U,W_=(u,v);g=fbm(c.P/c.S*30,2);o=a[None]*(.7+.6*g)[:,None];x=(W_-.5)*2;w=abs(x-.4*np.sin(U*PI*9));o=mix(o,d[None],sm(.3,.1,w)*.8);o=mix(o,l[None],sm(.14,.05,abs(w-.36))*.5);e=abs(x);o=mix(o,d[None],sm(.7,.76,e)*sm(.88,.82,e));return mix(o,l[None]*.9,sm(.86,.92,e)*.7)
    return f
def strap_(a,edge,dark):
    """one strip of a war-skirt: leather tooled with a twist, bound in metal"""
    a,e_,d=map(rgb,(a,edge,dark))
    def f(c):
        u,v=c.uv.T;U=abs(u*2-1);g=fbm(c.P/c.S*30,2);o=a[None]*(.65+.7*g)[:,None];w=np.minimum(abs((u*2-1)-.35*np.sin(v*PI*4)),abs((u*2-1)+.35*np.sin(v*PI*4)));o=mix(o,d[None],sm(.2,.05,w)*.7*(v<.8));b=np.maximum(sm(.7,.76,U),sm(.93,.955,v));o=mix(o,d[None]*.5,np.maximum(sm(.6,.7,U),sm(.9,.93,v)));return mix(o,e_[None]*(.6+.6*g)[:,None],b)
    return f
def tunicked(face,dark,bands):
    """white cloth in folds, coloured bands towards its foot: [(from, to, colour)...] shares down it"""
    a,d=rgb(face),rgb(dark)
    def f(c):
        u,v=c.uv.T;q=np.sin(u*46+2.2*np.sin(v*3+u*9))*.5+.5;g=fbm(c.P/c.S*V(9,3,9),3);o=mix(a[None],d[None],clip(sm(.55,.0,q)*(.25+.5*v)+.55*sm(.62,.3,g),0,1)*.75)
        for x,y,h in bands:o=mix(o,rgb(h)[None]*(.75+.4*q)[:,None],sm(x-.008,x+.008,v)*sm(y+.008,y-.008,v));o=mix(o,o*.35,sm(.014,.004,abs(v-x)))
        return o
    return f
def studded(a,edge,dark,n=8,rows=(.5,),r=.1,lines=()):
    """leather bound at both edges, a row or two of round studs with light on them"""
    a,e_,d=map(rgb,(a,edge,dark))
    def f(c):
        u,v=c.uv.T;g=fbm(c.P/c.S*24,3);o=a[None]*(.65+.7*g)[:,None];o=mix(o,d[None],sm(.62,.75,fbm(c.P/c.S*V(12,40,12)+3,2))*.5)
        for y in lines:o=mix(o,d[None]*.4,sm(.035,.012,abs(v-y)))
        for y in rows:
            q=np.hypot(((u*n)%1-.5)*1.4,(v-y));o=mix(o,d[None]*.3,sm(r*1.55,r*1.2,q));o=mix(o,e_[None]*(1.25-1.6*sm(-.02,r,(v-y)+.02))[:,None],sm(r*1.1,r*.9,q))
        b=np.minimum(v,1-v);o=mix(o,d[None]*.4,sm(.17,.13,b));return mix(o,e_[None]*(.55+.5*g)[:,None],sm(.12,.1,b))
    return f
@boss('hodir')
def hodir():
    m=Mould('hodir',tris=2900,tex=1024,res=120);m.strict=1;m.shift({'head':(0,-.03,.05),'upperarm.*':(.02,0,0),'upperleg.*':(-.05,0,0)});m.hold('upperarm.*',(0,0,-10));r=rig(m);w=r.w;S,E,W,A,G,H=r.S,r.E,r.W,r.A,r.G,r.H;q=hung(m,54);R=lambda v:V(-v[0],v[1],v[2])
    m.skin(.035,3.,'body');torso(m,'skin',w=.98,waist=.66,deep=1.1,seat='dark',pec=1.1);arm(m,'skin',1.06,delt=1.1);l=legs(m,'skin','boot',.98,1.,top=.26);shoe(m,'boot',1.12,toe=.3,w=.125);m.cap('chest','skin',(0,1.9,.02),H+(0,.12,.05),.18,.15)
    m.skin(.012,.9,'hands');fingers(m,'skin',None,k=1.05,long=.95,curl=1.2)
    s=.45;C=H+(0,.2,.1);p=face(m,C,s,'skin',jaw=1.15,brow=1.1,nose=1.05,ear=None,eyes='eye',eye_r=1.05);X=l.x
    # a bare crown, a knot of hair bound upright, its tail behind; the moustache and beard, three bound plaits; two great falls of hair on his chest
    m.skin(.018,.7,'hair');m.ell('head','hair',p(0,-.02,-.3),V(.28,.36,.16)*s);m.ell('head','beard',p(0,-.43,.27),V(.19,.16,.17)*s);m.ell('head','beard',p(0,-.6,.31),V(.12,.13,.1)*s)
    m.cap('head','beard',p(.03,-.225,.43),p(.19,-.33,.33),.055*s,.05*s,both=True);m.cap('head','beard',p(.2,-.32,.3),p(.3,-.06,.12),.07*s,.05*s,both=True)
    m.tube('head','lock',[p(0,.42,-.16),p(0,.6,-.2),p(0,.75,-.24),p(0,.78,-.42),p(0,.66,-.66),p(0,.4,-.84)],[.12*s,.1*s,.115*s,.1*s,.07*s,.004],n=6,smooth=2);m.tube('head','band',[p(0,.55,-.19),p(0,.63,-.21)],[.125*s,.125*s],n=7,smooth=1)
    for a,b_,k_ in(((.27,.16,.06),(.46,-.86,.52),.11),((.33,.1,-.08),(.62,-.78,.36),.105),((.33,-.02,-.2),(.74,-.62,.22),.09)):
        a,b_=V(*a),V(*b_);lock(m,'head','lock',[p(*a),p(*(a*.62+b_*.38+V(.05,.09,.04))),p(*b_),p(*(b_*V(.86,1,1)+V(0,-.42,.05)))],k_*s,both=True,n=4,flat=.7,up=(1,0,.3),tip=.55)
    for x,y in((.50,-1.18),):m.tube('head','band',[p(x,y+.06,.55),p(x,y-.02,.555)],[.12*s,.12*s],n=6,smooth=1,both=True);m.tube('head','lock',[p(x,y-.02,.555),p(x+.01,y-.16,.56),p(x,y-.42,.55)],[.09*s,.115*s,.004],n=5,smooth=1,both=True)
    for x,y0,y1,b in((0,-.68,-1.3,False),(.17,-.42,-1.0,True)):plait(m,'head','beardp',[p(x,y0,.36),p(x*1.25,(y0+y1)/2,.5),p(x*1.3,y1,.52)],.062*s,'band',at=(.3,.8),both=b,n=5)
    # right shoulder: a slab of black iron, ice growing out of it
    T=lambda x,y,k:[R(q(x,y+.03-.23*abs(t)**2.4,t*k)) for t in np.linspace(-1,1,7)]
    m.sheet('upperarm.r','iron',[T(-.21,.25,.25),T(-.08,.31,.33),T(.1,.25,.35),T(.24,.1,.31),T(.27,-.02,.25)],step=(8,4),thick=.055)
    for x,y,z,L in((-.02,.33,.02,.27),(.12,.27,.14,.24),(.12,.27,-.13,.25),(.24,.12,.02,.27),(.0,.27,-.2,.16),(.21,.13,.2,.15)):
        a=R(q(x,y-.05,z));d=nrm(a-R(q(-.02,-.1,0)));m.tube('upperarm.r','ice',[a,a+d*L*.35,a+d*L],[.05,.062,.003],n=4,smooth=1)
    m.tube('upperarm.r','ironb',[R(q(-.16,.28,.12)),R(q(-.17,.4,.14))],[.03,.004],n=4,smooth=1)
    # right arm: a leather bracer ringed in iron; left: a great flared gauntlet, spikes at its knuckles
    a,b=E[0]+.1,W[0]-.03;one(m,lambda:shell(m,'lowerarm.r','brace',(-a,E[1],E[2]+.01),(-b,E[1],E[2]+.01),.2,.17,up=(0,1,0),step=(12,1),thick=.03))
    for x,rr in((-a,.205),(-b,.175)):armring(m,'lowerarm.r','ironb',x,rr,.028,n=4,seg=10,wave=lambda t:.012*np.cos(t*3))
    c0=lambda x,rr,up,fl=1.:[(x+up*max(0,np.cos(t)),E[1]+np.cos(t)*rr*(1+.25*max(0,np.cos(t))*fl),E[2]+.01+np.sin(t)*rr) for t in np.linspace(-PI,PI,13)]
    m.sheet('lowerarm.l','iron',[c0(E[0]-.02,.215,-.3,1.3),c0(E[0]+.12,.195,-.12,.8),c0(W[0]-.12,.165,0,.2)],step=(12,3),thick=.03)
    one(m,lambda:m.sheet('lowerarm.l','iron',[c0(W[0]-.2,.2,0,0),c0(W[0]-.02,.185,0,0)],step=(12,1),thick=.04));armring(m,'lowerarm.l','ironb',W[0]-.2,.2,.024,n=4,seg=12);armring(m,'lowerarm.l','ironb',W[0]-.02,.187,.022,n=4,seg=12)
    m.sheet('hand.l','iron',[[A+V(-.06,.06,z*.8) for z in(-.17,-.09,0,.09,.17)],[A+V(.08,.125-.3*z*z,z) for z in(-.17,-.09,0,.09,.17)],[A+V(.2,.075-.3*z*z,z) for z in(-.15,-.08,0,.08,.15)]],step=(4,2),thick=.035)
    for z in(-.1,0,.1):m.tube('hand.l','ironb',[A+V(.12,.1,z),A+V(.2,.22,z*1.15)],[.032,.003],n=4,smooth=1)
    # the girdle of leather behind, plates at the sides, the great iron skull before
    round_(m,'spine','belt',[(1.55,.40,.36),(1.36,.405,.37),(lambda a:1.17-.03*np.cos(np.radians(a*2)),.42,.385)],step=(16,1),thick=.05)
    for y,rr in((1.555,.405),(1.17,.425)):hoop(m,'spine','ironb',y,rr,rr*.915,.03,n=4,seg=16)
    m.ball('spine','gem',(.11,1.4,-.375),(.055,.062,.025),look=(.3,0,-1),both=True,n=4)
    for i,a in enumerate((44,60,76)):
        t=np.radians(a);o=V(np.sin(t),0,np.cos(t)*.92);u=V(np.cos(t),0,-np.sin(t));k=.43+.012*(2-i);m.sheet('spine','iron',[[o*k+u*x+V(0,1.62-.05*i-abs(x)*.5,0) for x in(-.075,0,.075)],[o*(k+.05)+u*x+V(0,1.36,0) for x in(-.09,0,.09)],[o*(k+.03)+u*x+V(0,1.10+.04*i+abs(x)*.6,0) for x in(-.075,0,.075)]],both=True,step=(2,3),thick=.03)
    z0=.415;D=[(1.68,(.0,.10,.17),(.0,-.01,-.05)),(1.6,(.0,.12,.235),(.065,.055,-.03)),(1.51,(.0,.13,.255),(.075,.085,-.02)),(1.45,(.0,.12,.255),(.09,.0,-.01)),(1.37,(.0,.12,.24),(.10,.055,-.03)),(1.28,(.0,.12,.215),(.05,.05,-.02)),(1.15,(.0,.11,.2),(.04,.045,-.02)),(1.04,(.0,.12,.19),(.07,.05,-.02))]
    m.sheet('spine','skull',[[(sg*xs[i],y,z0+zs[i]) for sg,i in((-1,2),(-1,1),(1,0),(1,1),(1,2))] for y,xs,zs in D],step=(8,10),thick=.04)
    for x in(.05,.12):m.tube('spine','ironb',[(x,1.285,z0+.07),(x*1.02,1.2,z0+.085)],[.026,.003],n=4,smooth=1,both=True);m.tube('spine','ironb',[(x*1.3,1.07,z0+.06),(x*1.25,1.18,z0+.09)],[.03,.003],n=4,smooth=1,both=True)
    m.ball('spine','cold',(.105,1.45,z0+.035),(.055,.035,.03),rot=(0,0,-14),both=True,n=7);m.sheet('spine','mouth',[[(-.09,1.29,z0+.072),(-.045,1.33,z0+.08),(0,1.3,z0+.085),(.045,1.34,z0+.08),(.09,1.28,z0+.072)],[(-.08,1.13,z0+.07),(-.04,1.1,z0+.08),(0,1.12,z0+.085),(.04,1.09,z0+.08),(.08,1.14,z0+.07)]],step=(8,1),thick=.012)
    # hips: mail over red cloth and fur; a square plate each side, before and behind, ragged leather under
    round_(m,'hips','hem',[(1.2,.41,.37),(1.0,.54,.42),(lambda a:.76+.02*np.cos(np.radians(a*7)),.57,.45)],step=(18,2),thick=.03)
    for z in(1,-1):
        m.sheet('hips','rag',[[(x*.8,1.15,z*(.40-abs(x)*.1)) for x in(-.2,0,.2)],[(x,.9,z*(.49-abs(x)*.1)) for x in(-.2,0,.2)],[(x*1.05,.60,z*(.49-abs(x)*.1)) for x in(-.2,0,.2)]],step=(9,3),thick=.02,rim=lambda u:.9+.1*abs(np.sin(u*PI*3.5))**.4)
        one(m,lambda:m.sheet('hips','trim',[[(x*.86,1.12,z*(.47-abs(x)*.15)) for x in(-.2,0,.2)],[(x,.98,z*(.525-abs(x)*.15)) for x in(-.2,0,.2)],[(x*1.03,.85-.05*(x==0),z*(.51-abs(x)*.15)) for x in(-.2,0,.2)]],step=(4,2),thick=.05),way=(0,0,z))
    one(m,lambda:m.sheet('hips','trim',[[(.47,1.13,z) for z in(-.17,0,.17)],[(.59,1.0,z*1.05) for z in(-.17,0,.17)],[(.60,.87-.03*(z==0),z*1.05) for z in(-.17,0,.17)]],both=True,step=(4,2),thick=.05),way=(1,0,0))
    # knees and shins of blue steel, boots
    round_(m,'lowerleg.*','knee',[(.86,.19,.21),(.80,.205,.235),(.67,.2,.25),(.55,.19,.235),(lambda t:.44+.05*(abs(t)/90)**2,.2,.24)],a0=-105,a1=105,at=(X,.02),step=(8,5),n=11,both=True,thick=.04)
    round_(m,'lowerleg.*','shin',[(.47,.17,.2),(.34,.165,.205),(lambda t:.21-.03*np.cos(np.radians(t)),.18,.22)],a0=-80,a1=80,at=(X,.0),step=(6,2),n=9,both=True,thick=.035)
    round_(m,'foot.*','ruff',[(.23,.165,.19),(.15,.185,.21)],at=(X,.0),step=(10,1),n=11,both=True,thick=.04)
    m.ell('toes.*','toe',(X+.01,.08,.25),(.165,.1,.17),both=True)
    # his hammer: a heavy square head of dark sea-green iron with a pale gem in each face, a second ring behind it, spikes of ice
    gx,gy,gz=-G[0],G[1],G[2];Z=lambda *a:[(gx,gy,gz+z) for z in a];J=dict(smooth=1)
    m.tube('handslot.r','haft',Z(-.4,.3),[.038,.038],n=7,**J);m.tube('handslot.r','sea',Z(.25,.36,.44,.6),[.042,.075,.055,.12],n=8,**J);m.tube('handslot.r','sea',Z(-.52,-.5,-.4,-.32),[.05,.08,.05,.042],n=8,**J)
    m.box('handslot.r','sea',(gx,gy,gz+.92),(.2,.2,.2),bevel=.22)
    for z,r_ in((1.1,.215),(.76,.215),(.62,.185)):m.box('handslot.r','searim',(gx,gy,gz+z),(r_,r_,.035),bevel=.3)
    for dx,dy in((1,0),(-1,0),(0,1),(0,-1)):
        m.ball('handslot.r','ice',(gx+dx*.205,gy+dy*.205,gz+.93),(.095,.095,.05),look=(dx,dy,0),n=4);m.tube('handslot.r','ice',[(gx+dx*.17,gy+dy*.17,gz+.69),(gx+dx*.27,gy+dy*.27,gz+.7),(gx+dx*.42,gy+dy*.42,gz+.74)],[.045,.05,.003],n=4,**J)
    for dx,dy in((1,1),(-1,1),(1,-1),(-1,-1)):m.tube('handslot.r','ice',[(gx+dx*.15,gy+dy*.15,gz+1.05),(gx+dx*.29,gy+dy*.29,gz+1.16)],[.05,.003],n=4,**J);m.tube('handslot.r','ice',[(gx+dx*.12,gy+dy*.12,gz+.62),(gx+dx*.24,gy+dy*.24,gz+.58)],[.04,.003],n=4,**J)
    m.ball('handslot.r','ice',(gx,gy,gz+1.13),(.09,.09,.05),look=(0,0,1),n=4)
    IR,TR,DK='2c3246','5a6884','0c0e18'
    m.kind(eye='glow',cold='glow',mouth='glow',gem='glow')
    ic=lambda c:mix(rgb('4a86b8')[None],rgb('c8ecff')[None],clip(sm(.35,.7,fbm(c.P*V(16,16,16),3))+.5*sm(.0,.8,c.N[:,1]),0,1))
    m.coat('hodir',skin=skinned('465e74','2c3250',pores=70,k=.2),dark=leather('241c18','0c0808'),boot=leather('2c241e','0e0a0a'),hair=hair('54402f','7c6250'),lock=strands('644a3a','281a12','947460',5),beard=hair('a89878','d8cca8',n=70),beardp=strands('a08860','4a3420','d8c89c',4),band=leather('241610','0c0604'),eye=flat('d8f4ff','a0dcff'),cold=flat('60d0ff','b0f0ff'),mouth=flat('d8ffff','90e8ff'),gem=flat('5ab8f0','b0e8ff'),ice=ic,sea=metal('2a4248','0a1418',k=.7),searim=metal('3e5c62','142026',k=.5),
        iron=plated(IR,TR,DK,wu=.05,wv=.09,k=.7),ironb=metal('40485e','141826',k=.6),trim=xtrim('323a50','7484a0','0c0e18'),brace=studded('4a3018','7c86a0','160e08',n=7,rows=(.5,),r=.13,lines=(.3,.7)),belt=studded('46301c','5a6480','140c08',n=11,rows=(.8,),r=.06,lines=(.2,.65)),
        hem=layered_(('1e2234','0a0a14'),('5a2014','260a08'),('3c342e','16110e')),rag=leather('2a2620','0c0a08'),knee=banded_([(.14,metal('2a3048','0e101c')),(.74,metal('3c4a6a','181e34')),(1,metal('2e3850','10141f'))]),shin=plated('34405c','66789a',DK,wu=.12,wv=.12,k=.6),ruff=hair('3c342c','6a5e50'),toe=metal('443f58','1a182c',k=.5),skull=metal('2a3246','080c18',k=.9),haft=leather('2e2014','0e0806'))
    m.over(flesh(m,('skin',),'2a2448','9cc8dc',k=.85));m.over(faced(m,p,s,('skin',),'26284a','a8d0e0',lips='4a5a80',socket='2c5880',brows='6a4430',age=1.))
    def ov(c,col):
        P=c.P;ax=abs(P[:,0]);n=fbm(P*8,3);g=c.m('skin');col=mix(col,col*rgb('9a80b8')[None]*1.4,g*(.75*sm(1.75,1.35,P[:,1])*(ax<.6)+.7*sm(E[0]-.1,W[0],ax)+.5*sm(0,-.5,c.N[:,1])))
        k=c.m('skull');D_=lambda x,y,a,b:np.exp(-((ax-x)/a)**2-((P[:,1]-y)/b)**2)
        col=mix(col,rgb('080a14')[None],k*np.maximum.reduce([sm(.4,.8,D_(.115,1.45,.085,.06)),sm(.35,.8,D_(0,1.21,.16,.12)),sm(.5,.9,D_(.0,1.37,.03,.045)),ln(ax,P[:,1],[(.19,1.38),(.16,1.28),(.17,1.12)],.012)*.8]));col=clip(col+rgb('2a88c8')[None]*(k*(1.0*D_(.115,1.45,.075,.055)+1.0*D_(0,1.2,.12,.12)))[:,None],0,1)
        b=c.m('boot')*(c.N[:,2]<.45)                                              # behind his legs: strap, chain, red cloth, grey fur, strap
        for a_,b_,h in((.60,.70,'4a3018'),(.52,.60,'1e2234'),(.43,.52,'5a2014'),(.33,.43,'4a4440'),(.27,.33,'4a3018'),(.13,.27,'403a38')):q_=sm(a_-.008,a_+.008,P[:,1]+.012*np.sin(P[:,0]*60))*sm(b_+.008,b_-.008,P[:,1]+.012*np.sin(P[:,0]*60));col=mix(col,rgb(h)[None]*(.6+.9*fbm(P*V(40,14,40),2))[:,None],b*q_);col=mix(col,col*.3,b*sm(.012,.004,abs(P[:,1]-a_)))
        col=lit(c,col,(0,1.25,.62),.22,'2070a8',.4);return col*(.58+.47*sm(.0,1.2,P[:,1]))[:,None]
    m.over(ov);count_(m);m.fine(head=1.9,hands=.8);return m
def xtrim(a,edge,dark):
    """a square plate, its raised edge and two bars bowed away from each other across it"""
    p=plated(a,edge,dark,wu=.09,wv=.12,k=.6);e_,d=rgb(edge),rgb(dark)
    def f(c):o=p(c);u,v=c.uv.T;q=abs(abs(u-.5)-(.12+.9*(v-.3)**2*np.where(v>.3,1,.3)));o=mix(o,d[None]*.6,sm(.09,.05,q)*.9);return mix(o,e_[None]*(.75+.4*(1-v))[:,None],sm(.04,.025,q)*sm(.06,.1,v))
    return f
def layered_(mail,red,fur):
    """a war-skirt: scales, then ragged red cloth, then fur at its foot"""
    A,B,C_=scales(*mail,n=26,lit=.7),cloth(*red,fold=.6),hair(*fur)
    def f(c):
        u,v=c.uv.T;z=.03*np.sin(u*70)+.02*np.sin(u*31+1);o=A(c);o=mix(o,B(c),sm(.60,.63,v+z));o=mix(o,C_(c),sm(.78,.81,v-z));return mix(o,o*.35,np.maximum(sm(.03,.01,abs(v+z-.615)),sm(.03,.01,abs(v-z-.795))))
    return f
def jewelled(a,edge,dark,gems,n=8,r=.3):
    """a band of black metal with carved scrolls and stones: `gems` colours in turn round it"""
    a,e_,d=map(rgb,(a,edge,dark));G_=[rgb(g) for g in gems]
    def f(c):
        u,v=c.uv.T;U=u*n;i=np.floor(U).astype(int);x,y=U-i-.5,v-.5;g=fbm(c.P/c.S*40,2);o=a[None]*(.6+.8*g)[:,None];w=curls(U*1.,v*1.1);o=mix(o,e_[None],w*.55);q=np.hypot(x*1.1,y*.95);o=mix(o,d[None]*.3,sm(r*1.35,r*1.1,q))
        for k,h in enumerate(G_):o=mix(o,h[None]*(1.5-1.7*q/r-1.2*y)[:,None],sm(r,r*.85,q)*(i%len(G_)==k))
        b=np.minimum(v,1-v);o=mix(o,d[None]*.4,sm(.16,.12,b));return clip(mix(o,e_[None]*(.7+.5*g)[:,None],sm(.11,.08,b)),0,1)
    return f
@boss('loken')
def loken():
    m=Mould('loken',tris=3000,tex=1024,res=120);m.strict=1;m.shift({'head':(0,-.02,.05),'upperleg.*':(.02,0,0)});m.hold('upperarm.*',(0,0,-14));r=rig(m);w=r.w;S,E,W,A,G,H=r.S,r.E,r.W,r.A,r.G,r.H;q=hung(m,54);X=r.T[0]
    m.skin(.03,3.,'body');torso(m,'robe',w=.98,waist=.66,deep=1.1,seat='robe',pec=1.05);arm(m,'skin',1.08);l=legs(m,'skin','skin',1.05,1.1,top=.21);shoe(m,'skin',1.12,toe=.26,w=.12)
    m.cap('chest','skin',(0,r.cy+.12,.03),H+(0,.12,.05),.17,.14);m.ell('chest','skin',(0,r.cy+.13,.17),(.13,.14,.1))
    m.skin(.012,.9,'hands');fingers(m,'skin',None,k=1.1,long=1.0,curl=1.2);toes5(m,'skin',1.15,z=.33,x0=X)
    s=.43;C=H+(0,.21,.09);p=face(m,C,s,'skin',jaw=1.1,brow=1.1,nose=1.0,ear=None,eyes='eye',eye_r=.9)
    # hair combed back from a white band, falling to the shoulders and out over them; a full short beard
    m.skin(.018,.7,'hair');m.ell('head','hair',p(0,.2,-.04),V(.35,.35,.415)*s);m.ell('head','hair',p(0,-.15,-.27),V(.33,.36,.22)*s);m.ell('head','beard',p(0,-.43,.25),V(.19,.17,.17)*s);m.ell('head','beard',p(0,-.58,.28),V(.10,.15,.09)*s)
    m.cap('head','beard',p(.03,-.215,.425),p(.15,-.33,.36),.045*s,.04*s,both=True);m.cap('head','beard',p(.19,-.34,.28),p(.31,-.05,.12),.06*s,.05*s,both=True)
    for x,z,y,o in((.33,.14,-.72,.2),(.37,-.02,-.8,.34),(.33,-.2,-.86,.34),(.18,-.36,-.9,.14),(.3,.22,-.5,.16)):lock(m,'head','lock',[p(x*.75,.3,z*1.05),p(x+.04,.0,z),p(x+.05,-.36,z-.02),p(x+o,y,z-.02)],.115*s,both=True,up=(1,0,.3),n=4,flat=.6)
    round_(m,'head','band',[(lambda a:p(0,.30-.02*np.cos(np.radians(a)),0)[1],.35*s,.44*s),(lambda a:p(0,.205-.02*np.cos(np.radians(a)),0)[1],.36*s,.45*s)],step=(14,1),thick=.022,at=(0,p(0,0,-.03)[2]));m.ball('head','dark',p(0,.245,.43),(.02,.024,.012),look=(0,0,1),n=5)
    # beads at his throat
    for i in range(9):a=np.radians((i-4)*17);m.ball('chest','bead' if i%4 else 'red',(np.sin(a)*.17,1.90-.13*np.cos(a),.085+.2*np.cos(a)),(.022,.022,.018),look=(np.sin(a),0,np.cos(a)),n=4)
    # the tunic's skirt; the stole down his front and its loop across his back
    round_(m,'hips','hem',[(1.2,.33,.30),(1.02,.42,.36),(.82,.47,.40),(lambda a:.66-.03*np.cos(np.radians(a*2))+.012*np.cos(np.radians(a*9)),.50,.42)],step=(20,3),thick=.03)
    m.sheet('chest','stole',[[(.12,1.86,.24),(.25,1.89,.19),(.37,1.87,.10)],[(.12,1.68,.33),(.26,1.68,.35),(.385,1.68,.27)],[(.125,1.32,.36),(.265,1.32,.38),(.395,1.32,.33)],[(.145,1.0,.40),(.30,1.0,.425),(.44,1.0,.38)],[(.16,.74,.43),(.33,.72,.46),(.485,.74,.42)]],both=True,step=(4,8),thick=.025)
    m.sheet('chest','loop',[[(x,1.90-.05*(1-(x/.36)**2),-.14-.09*(1-(x/.36)**2)) for x in(-.36,-.24,-.12,0,.12,.24,.36)],[(x*1.03,1.86-.17*(1-(x/.36)**2),-.2-.1*(1-(x/.36)**2)) for x in(-.36,-.24,-.12,0,.12,.24,.36)],[(x*1.05,1.80-.27*(1-(x/.36)**2),-.23-.10*(1-(x/.36)**2)) for x in(-.36,-.24,-.12,0,.12,.24,.36)]],step=(10,3),thick=.03)
    m.sheet('chest','stole',[[(.12,1.86,.24),(.25,1.89,.19),(.37,1.87,.10)],[(.14,1.93,.05),(.26,1.95,.04),(.38,1.92,.03)],[(.16,1.88,-.16),(.27,1.89,-.15),(.37,1.89,-.13)]],both=True,step=(4,3),thick=.025)
    round_(m,'spine','belt',[(1.28,.325,.31),(1.21,.335,.32),(1.13,.33,.315)],step=(18,1),thick=.04);m.ball('spine','red',(0,1.205,.345),(.055,.055,.025),look=(0,0,1),n=8)
    # two lapped shoulder plates, each side, pointed at the foot
    T=lambda x,y,k,dr=.2:[q(x,y+.02-dr*abs(t)**2.2,t*k) for t in np.linspace(-1,1,7)]
    m.sheet('upperarm.*','pad',[T(-.12,.20,.2),T(.0,.25,.24),T(.12,.20,.255),T(.2,.09,.23)],both=True,step=(8,3),thick=.045,rim=lambda u:.94+.06*(1-abs(u*2-1)))
    m.sheet('upperarm.*','pad',[T(.10,.13,.24),T(.2,.04,.25),T(.25,-.06,.23)],both=True,step=(8,2),thick=.04,rim=lambda u:.9+.1*(1-abs(u*2-1)))
    # bracers of fur between bands of black metal and stones
    a,b=E[0]+.02,W[0]-.0;one(m,lambda:shell(m,'lowerarm.*','fur',(a,E[1],E[2]),(b,E[1],E[2]),.158,.15,mid=.162,up=(0,1,0),both=True,step=(12,2),thick=.02))
    for x,rr in((a,.168),(b-.04,.16)):shell(m,'lowerarm.*','jewel',(x-.03,E[1],E[2]),(x+.05,E[1],E[2]),rr,rr*.97,up=(0,1,0),both=True,step=(12,1),thick=.03)
    # knee guards, sandals
    round_(m,'lowerleg.*','knee',[(.75,.17,.21),(.66,.185,.235),(.55,.18,.23),(lambda t:.44+.07*(abs(t)/85)**1.3,.165,.215)],a0=-80,a1=80,at=(X,.02),step=(8,4),n=11,both=True,thick=.04)
    m.sheet('foot.*','sole',[[(X+x_*np.sin(t),y,z_+zr*np.cos(t)) for t in np.linspace(-PI,PI,15)] for y,x_,zr,z_ in((.075,.17,.31,.1),(.0,.175,.315,.1))],both=True,step=(14,1),thick=.04)
    for k,(x,z,h) in enumerate(((G[0]-.06,A[2]+.03,'green'),)):m.ball('hand.r',h,(-(A[0]+.1),A[1]+.055,A[2]-.03),(.035,.035,.025),look=(0,1,0),n=5);m.ball('hand.r','red',(-(A[0]+.13),A[1]+.03,A[2]+.06),(.028,.028,.022),look=(0,1,0),n=5)
    WH,GR,TE='b8b4ac','6e6458','2a5560'
    st=worked(WH,'3a6880','183038',scroll='6aa0b0',k=7)
    def stole(c):
        u,v=c.uv.T;g=fbm(c.P/c.S*V(30,8,30),2);fo=np.sin(u*30+np.sin(v*5))*.5+.5;o=rgb('b4b0a8')[None]*(.72+.3*fo)[:,None];e=np.minimum(u,1-u);x=(e-.13)/.115;V_=v*16;w=abs(x-.55*np.sin(V_*PI));r_=np.hypot(x+.4*np.sign(np.cos(V_*PI)),((V_)%1-.5)*1.2);b=sm(.262,.25,e);z=rgb('264654')[None]*(.7+.6*g)[:,None];z=mix(z,rgb('6494a0')[None],np.maximum(sm(.3,.12,w),sm(.14,.06,abs(r_-.4)))*.85);z=mix(z,rgb('16303c')[None],np.maximum(sm(.03,.012,e),sm(.02,.008,abs(e-.232))));return mix(o,z,b)
    def loop(c):
        u,v=c.uv.T;V_=u*18;x=(v-.84)/.13;w=abs(x-.55*np.sin(V_*PI));fo=np.sin(v*26+2*np.sin(u*PI))*.5+.5;o=rgb('b0a99e')[None]*(.68+.34*fo)[:,None];z=mix(rgb('264654')[None],rgb('6494a0')[None],sm(.3,.12,w)*.85);o=mix(o,z,np.maximum(sm(.7,.715,v),sm(.13,.11,v)));return mix(o,rgb('16303c')[None],np.maximum(sm(.02,.008,abs(v-.71)),sm(.02,.008,abs(v-.12))))
    def knee(c):
        u,v=c.uv.T;o=plated('a89a88','c4b6a2','4a3a2e',wu=.09,wv=.1,k=.4)(c);x=abs(u-.5)*2;f=sm(.62,.56,x)*sm(.2,.24,v)*sm(.74,.7,v+.2*x);o=mix(o,rgb('2c4654')[None]*(.7+.6*fbm(c.P*20,2))[:,None],f);o=mix(o,rgb('2a1e18')[None],sm(.05,.02,abs(x-.6))*sm(.17,.2,v)*sm(.8,.76,v+.2*x))
        L=[ln(x,v,k_,wd) for k_,wd in(([(0,.28),(0,.62)],.05),([(0,.62),(.2,.58),(.24,.4),(.14,.32)],.045),([(.24,.52),(.42,.5),(.46,.34),(.36,.3)],.04))];d=np.maximum.reduce(L);o=mix(o,rgb('241a16')[None],sm(.15,.5,d));return mix(o,rgb('b8aa98')[None]*(1.15-.4*v)[:,None],sm(.55,.9,d))
    def pad(c):
        u,v=c.uv.T;o=plated('a2927e','bcae9c','4a3a2e',wu=.07,wv=.12,k=.45)(c);x=abs(u-.5)*2;f=sm(.62,.55,x+.25*v)*sm(.16,.2,v)*sm(.72,.67,v+.1*x);w=curls(u*4,v*1.5);b=rgb('2c4858')[None]*(.7+.6*fbm(c.P*20,2))[:,None];b=mix(b,rgb('14202a')[None],curls(u*4+.05,v*1.5+.06)*.6);b=mix(b,rgb('8a8070')[None],w*.85);o=mix(o,rgb('2e2219')[None],sm(.0,.4,sm(.68,.6,x+.25*v)*sm(.12,.17,v)*sm(.77,.71,v+.1*x)));return mix(o,b,f)
    m.coat('loken',skin=skinned('b8944c','7a541c',pores=70,k=.14),robe=cloth('b0a89c','6a6058',fold=.7),hem=tunicked('b4aca0','766a60',((.80,.93,'2c5a68'),(.94,1.01,'5a1812'))),hair=hair('80561c','b88a3c',n=70),lock=strands('8a5e1e','3c220a','c49440',5),beard=hair('8a6630','d0ac68',n=70),eye=flat('d8d0b0','6a5a30'),band=tunicked('c0bab0','8a847c',()),dark=flat('1c141c','3a3040'),bead=metal('2e2624','0a0808'),red=metal('a83428','380a08',k=.4),green=metal('1e6a34','06200e',k=.4),
        stole=stole,loop=loop,belt=jewelled('2e2a18','6a5c34','120a06',('2a5a24','8a6a1c'),n=14,r=.26),pad=pad,fur=hair('5e5238','948660',n=80),jewel=jewelled('16121a','5a5466','08060a',('b03c24',),n=8,r=.3),knee=knee,sole=leather('5a3416','241206'))
    m.over(flesh(m,('skin',),'6a3e10','dcc078',k=.7,trunk=False));m.over(faced(m,p,s,('skin',),'5a3410','dcc484',lips='7a4c28',socket='4a2c10',brows='a07c38',age=1.1))
    def ov(c,col):
        P=c.P;ax=abs(P[:,0]);n=fbm(P*V(30,30,30),2);g=c.m('skin');an=np.arctan2(P[:,1]-S[1],P[:,2]-S[2]);lg=np.arctan2(ax-X,P[:,2]);B=rgb('4c2a10')[None]*(.65+.7*n)[:,None];y=P[:,1]
        # wraps: straps crossing up his legs and arms
        z=y/.21;w=np.minimum(abs(((z+lg/PI)%1)-.5),abs(((z-lg/PI)%1)-.5))/.5;k=g*(y<.72)*(y>.2);k2=np.maximum(sm(.27,.22,w),np.maximum(sm(.045,.035,abs(y-.23)),sm(.035,.03,abs(y-.70))));col=mix(col,col*.4,k*np.maximum(sm(.36,.27,w),sm(.06,.045,abs(y-.23))));col=mix(col,B,k*k2)
        t=(ax-S[0])/(E[0]-S[0]);w=np.minimum(abs(((t*1.5+an/PI/2*1.)%1)-.5),abs(((t*1.5-an/PI/2+.3)%1)-.5))/.5;k=g*(t>.05)*(t<.93)*(abs(y-S[1])<.3);col=mix(col,col*.4,k*sm(.36,.27,w));col=mix(col,B,k*sm(.26,.21,w))
        f=g*(y<.2);x=ax-X;w=np.minimum(abs(P[:,2]-.24+.4*abs(x)),np.minimum(abs(x-.9*(P[:,2]-.02))+9*(P[:,2]>.25),abs(x+.9*(P[:,2]-.02))+9*(P[:,2]>.25)));col=mix(col,col*.45,f*sm(.045,.03,w));col=mix(col,B,f*sm(.03,.024,w))
        k=c.m('robe')*(P[:,2]>.05)*sm(-.012,.012,y-1.60-1.7*ax);col=mix(col,rgb('9a7236')[None]*(.75+.4*sm(-.3,.7,c.N[:,1]))[:,None],k);col=mix(col,rgb('4a2408')[None],k*np.maximum(sm(.02,.006,ax),sm(.03,.01,abs(y-1.84+.25*ax)))*.8);col=mix(col,rgb('6a6058')[None],c.m('robe')*(P[:,2]>.05)*(y>1.5)*sm(.025,.01,abs(y-1.59-1.7*ax)))
        k=c.m('robe')*(y<1.58+1.7*ax);q_=np.sin(P[:,0]*14)*.12+y;o=np.sin((q_+.35*ax*0-.5*np.sqrt(np.maximum(0,.09-P[:,0]**2)))*60)*.5+.5;col=mix(col,col*.72,k*(P[:,2]>.05)*(y>1.35)*sm(.6,.95,o)*.8)
        col=mix(col,rgb('4a2408')[None],g*(P[:,2]>.05)*(ax<.2)*np.maximum(ln(ax,y,[(0,1.9),(0,1.6)],.014),ln(ax,y,[(.02,1.83),(.12,1.86)],.012))*.6)
        return clip(col*(.68+.34*sm(.0,1.2,y))[:,None],0,1)
    m.over(ov);count_(m);m.fine(head=1.9,hands=.8);return m
