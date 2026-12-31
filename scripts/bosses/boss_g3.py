from boss_g1 import *
# ---- people of our own sculpting: a figure on any KayKit rig, a face, hair, wings
def figure(m,sex='f',mats=None,b=1.,legs=True,hands=True,neck=True,res=None):
    """trunk and limbs run together over the rig's own joints. `mats`: a paint each for torso waist hips neck upperarm lowerarm hand upperleg lowerleg foot (the rest `skin`); `b` how heavy"""
    P=lambda k:(mats or{}).get(k,(mats or{}).get('all','skin'));A=m.at_;S,E1,W,HD=A('upperarm.l'),A('lowerarm.l'),A('wrist.l'),A('head');Hp,Ch=A('hips'),A('chest');f=sex=='f';w=S[0]*1.0;h=S[1]-Hp[1];zc=S[2]
    sy=S[1];m.ell('chest',P('torso'),(0,sy-.12*h,zc),(w*(.8 if f else 1.02)*b,h*.3,w*(.56 if f else .74)*b));m.cap('chest',P('torso'),(-w*.7,sy-.02*h,zc),(w*.7,sy-.02*h,zc),w*.3*b,w*.3*b)
    if f:m.ell('chest',P('torso'),(w*.4,sy-.25*h,zc+w*.45*b),(w*.38*b,w*.38*b,w*.38*b),both=True)
    else:m.ell('chest',P('torso'),(w*.48,sy-.18*h,zc+w*.42*b),(w*.5*b,h*.17,w*.32*b),(0,0,-6),both=True);m.ell('chest',P('torso'),(w*.62,sy-.26*h,zc-w*.3*b),(w*.4*b,h*.24,w*.34*b),both=True)
    m.ell('spine',P('waist'),(0,Hp[1]+h*.36,zc),(w*(.56 if f else .82)*b,h*.3,w*(.42 if f else .6)*b));m.ell('hips',P('hips'),(0,Hp[1]+h*.02,zc),(w*(.8 if f else .84)*b,h*.22,w*(.6 if f else .62)*b))
    if neck:m.cap('chest',P('neck'),(0,sy,zc-.01),(0,HD[1]+.06,HD[2]),w*(.26 if f else .42)*b,w*(.22 if f else .36)*b)
    r=w*(.27 if f else .4)*b;m.run('upperarm.*',P('upperarm'),[S,S+(E1-S)*.45,E1],[r*1.12,r*.95,r*.74]);m.run('lowerarm.*',P('lowerarm'),[E1,E1+(W-E1)*.35,W],[r*.74,r*.8,r*.52])
    if hands:hand(m,P('hand'),W,r*.62,f)
    if legs:
        L,K,F=A('upperleg.l'),A('lowerleg.l'),A('foot.l');q=w*(.42 if f else .46)*b;m.run('upperleg.*',P('upperleg'),[L+V(.01,0,0),L+(K-L)*.45+V(.015,0,.01),K],[q*1.05,q*.9,q*.64]);m.run('lowerleg.*',P('lowerleg'),[K,K+(F-K)*.35-V(0,0,.02),F],[q*.64,q*.72,q*.42])
        m.cap('foot.*',P('foot'),F+V(0,-.05,-.01),F+V(.01,-.09,.14),q*.42,q*.4);m.ell('toes.*',P('foot'),(F[0]+.01,.045 if F[1]<.35 else F[1]-.09,F[2]+.2),(q*.42,.045,q*.5))
def hand(m,p,W,r,f=True,curl=.6,b='hand.*',n=4):
    """a closed-ish hand: palm, fingers bent over, a thumb"""
    W=V(*W);l=r*2.6;m.ell(b,p,W+V(l*.55,0,0),(l*.62,r*.5,r*.95))
    for i in range(n):z=(i-(n-1)/2)*r*.52;m.run(b,p,[W+V(l*1.0,0,z),W+V(l*1.45,-r*.25,z*1.05),W+V(l*1.6,-r*1.0*curl-.0,z*1.05)],[r*.3,r*.28,r*.22])
    m.run(b,p,[W+V(l*.3,-r*.1,r*.8),W+V(l*.75,-r*.5,r*1.35),W+V(l*1.05,-r*.8,r*1.2)],[r*.32,r*.28,r*.22])
def face(m,C,k,sex='f',p='skin',b='head',ears=None,eyes='eye',nose=1.,jaw=1.,brow=1.,melt=.1):
    """a head facing +Z, middle at C, `k` half its height; ears: None, 'elf', 'round'. Say m.skin(.01,share,'head') first; paint it with facepaint()"""
    f=sex=='f';T=lambda *a:V(*C)+V(*a)*k;e=lambda c,r,rot=(0,0,0),both=False,cut=False:m.ell(b,p,T(*c),V(*r)*k,rot,both=both,cut=cut)
    e((0,.3,-.12),(.7,.7,.8));e((0,.02,.12),(.6 if f else .64,.62,.62));e((0,-.42*jaw,.22),(.42 if f else .54,.36,.44));e((0,-.68*jaw,.42),(.17 if f else .28,.15,.18))
    e((.36,-.08,.44),(.17,.16,.18),both=True);e((0,.24,.56),(.44,.1*brow,.13*brow*(.6 if f else 1)));e((.27,.06,.68),(.17,.1,.12),(0,18,0),True,True)
    n_=nose*(.68 if f else 1);e((0,-.02,.7),(.075*n_,.22,.1*n_));e((0,-.18,.78),(.1*n_,.075*n_,.12*n_));e((0,-.45,.62),(.17,.05,.08));e((0,-.53,.6),(.14,.05,.08))
    if eyes:m.ball(b,eyes,T(.26,.04,.55),V(.13,.11,.1)*k,look=(.16,0,1),both=True,n=8)
    if ears=='elf':m.sheet(b,p,[[T(.62,.18,.1),T(.66,.02,.02),T(.6,-.16,.08)],[T(1.05,.5,-.2),T(1.02,.28,-.28),T(.86,.06,-.12)],[T(1.4,1.05,-.5),T(1.4,1.03,-.51),T(1.39,1.02,-.5)]],both=True,thick=.09*k,step=(4,5))
    elif ears:e((.68,-.02,-.05),(.09,.2,.14),both=True)
    return T
def facepaint(m,T,k,only=None,lips='7a3038',lid='1a1014',brow='20140c',p='skin',shade=.5,brow_y=.3,cheeks=None,mask=None):
    """lips, lids, brows, hollows: laid on over a face"""
    def f(c,o):
        q=c.m(p)
        if not q.any():return o
        w=k;L=lambda pts,t:line(c,[T(*a) for a in pts],t*w)
        o=mix(o,o*.45,spot(c,T(.27,.05,.66),(.24*w,.15*w,.25*w))*q*shade)
        if mask:o=mix(o,rgb(mask)[None],np.maximum(spot(c,T(.28,.08,.6),(.34*w,.2*w,.4*w)),L([(0,.12,.7),(.3,.18,.6)],.1))*q*.9)
        o=mix(o,rgb(lid)[None],L([(.13,.03,.7),(.2,.13,.7),(.3,.15,.67),(.41,.1,.58)],.03)*q);o=mix(o,rgb(brow)[None],L([(.1,brow_y-.08,.72),(.24,brow_y,.7),(.44,brow_y+.02,.56)],.045)*q*.9)
        o=mix(o,rgb(lips)[None],spot(c,T(0,-.49,.66),(.2*w,.085*w,.2*w),soft=.3)*q*.9);o=mix(o,rgb(lid)[None],L([(0,-.485,.7),(.17,-.475,.62)],.014)*q*.8);o=mix(o,o*.4,spot(c,T(.05,-.24,.86),(.035*w,.03*w,.06*w))*q);o=mix(o,o*.72,spot(c,T(.42,-.32,.4),(.2*w,.22*w,.3*w))*q*.6)
        return mix(o,o*1.22,spot(c,T(0,-.1,.82),(.05*w,.25*w,.1*w),False)*q*.6)
    m.over(f,only)
def flame(m,b,at,h,w,p='flame',n=2,lean=(0,0,0)):
    """light burning upward: crossed leaves of it"""
    at=V(*at)
    for i in range(n):
        a=i*PI/n+.3;x=V(np.cos(a),0,np.sin(a));m.sheet(b,p,[[at-x*w*.45,at,at+x*w*.45],[at-x*w*.6+V(0,h*.35,0),at+V(0,h*.35,0),at+x*w*.6+V(0,h*.35,0)],[at-x*w*.35+V(0,h*.7,0)+V(*lean)*.6,at+V(0,h*.7,0)+V(*lean)*.6,at+x*w*.35+V(0,h*.7,0)+V(*lean)*.6],[at-x*w*.05+V(0,h,0)+V(*lean),at+V(0,h,0)+V(*lean),at+x*w*.05+V(0,h,0)+V(*lean)]],step=(4,6),thick=.001)
def edged(ground,rim,w=.06,ink=.3):
    """a panel with a raised metal rim round it (a sheet's or plate's uv)"""
    g=ground if callable(ground) else flat(ground);r=metal(rim);R=rgb(rim)
    def f(c):
        o=g(c);e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(c.uv[:,1],1-c.uv[:,1]));o=o*(1-.65*sm(w*1.7,w,e))[:,None];return mix(o,r(c)*(.75+.6*sm(w,.0,abs(e-w*.45)*2))[:,None],sm(w*1.02,w*.9,e))
    return f
def batwing(a,b,rib,holes=.6):
    """old wing leather: creased across, veined, holed near its rim"""
    a,b,r=rgb(a),rgb(b),rgb(rib)
    def f(c):
        u,v=c.uv.T;n=fbm(np.stack([u*9,v*22,u*0],-1),3);o=mix(a[None],b[None],sm(.3,.7,n));w=abs(fbm(np.stack([u*7,v*13,u*0+5],-1),2)-.5);o=mix(o,r[None],sm(.03,.0,w)*.7);o=o*(.75+.4*sm(.0,.5,v))[:,None];z=abs(fbm(np.stack([u*13,v*9,u*0+9],-1),2));return mix(o,r[None]*.35,sm(.7,.74,z)*sm(.55,.8,v)*holes)
    return f
SP=[[(.45,.5),(.5,.36),(.72,.36),(.82,.55),(.62,.74),(.3,.68),(.22,.42),(.4,.2),(.75,.14)]]
@boss('lanathel')
def lanathel():
    m=Mould('lanathel',tris=2300,tex=1024,res=120);m.shift({'head':(0,.03,.02)})
    pose(m,{'hips':((0,1,0),(0,0,1)),'spine':((0,1,0),(0,0,1)),'chest':((0,1,0),(0,0,1)),'head':((0,1,.05),(0,0,1)),'upperarm.*':(.3,-.95,.02),'lowerarm.*':((.12,-.96,.2),(-1,0,0)),'hand.*':((.05,-.97,.2),(-1,0,0))})
    m.skin(.03,1.6,'body');figure(m,'f',dict(torso='skin',lowerarm='glove',hand='glove'),b=.92,legs=False);C=V(0,2.29,.075);k=.19
    m.skin(.012,.8,'head');T=face(m,C,k,'f',ears='elf');facepaint(m,T,k,lips='1c343e',lid='141018',brow='1c2024',mask='2a2834')
    # bodice, laced with silver; the gloves' points
    for x in(1,-1):
        m.sheet('chest','bodice',[[(x*.0,1.98,.17),(x*.1,2.01,.17),(x*.2,1.98,.1),(x*.225,1.94,-.02)],[(x*.0,1.86,.18),(x*.1,1.86,.245),(x*.19,1.85,.14),(x*.215,1.82,-.03)],[(x*.0,1.72,.15),(x*.09,1.7,.18),(x*.16,1.7,.11),(x*.18,1.7,-.02)]],step=(8,6),thick=.03)
    m.sheet('chest','brown',[[(.22,1.94,-.03),(0,1.98,-.15),(-.22,1.94,-.03)],[(.2,1.8,-.03),(0,1.78,-.16),(-.2,1.8,-.03)],[(.13,1.62,-.05),(0,1.58,-.13),(-.13,1.62,-.05)]],step=(8,5),thick=.03)
    m.tube('chest','silver',[(-.18,1.7,.03),(-.09,1.69,.185),(0,1.71,.16),(.09,1.69,.185),(.18,1.7,.03)],.014,4,smooth=2)
    m.lathe('lowerarm.*','glove2',[(.055,-.02),(.07,0),(.09,.07),(.1,.12)],(.66,1.95,-.005),(0,0,90),8);
    for a in(.2,.7):o=V(0,np.cos(a*2*PI),np.sin(a*2*PI));m.tube('lowerarm.*','silver',[V(.6,1.95,0)+o*.085,V(.53,1.95,0)+o*.105,V(.46,1.95,0)+o*.115],[.03,.022,.003],4,smooth=1)
    # skirt: red, slung low, bound with silver; a long apron before and behind with its row of green stones
    pr=[(.5,.03),(.39,.35),(.3,.75),(.275,1.12),(.25,1.3),(.19,1.45)];m.chain('gown',[(0,1.25,0),(0,.75,-.02),(0,.03,-.05)],'hips');m.sway('gown0',(2.5,0,1.5),1,.3);m.sway('gown1',(4,3,3),1,1.2)
    A=np.linspace(0,2*PI,13);m.sheet('gown+','red',[[(np.sin(a)*r,y+.05*np.sin(a)*(y>1.4),np.cos(a)*r*(.82 if y>1 else 1.)-(.24*(1-y/.75)**1.3*(1-np.cos(a))*.5 if y<.75 else 0)) for a in A] for r,y in pr[::-1]],step=(18,8),thick=.02)
    m.tube('hips','silver',[(np.sin(a)*.25,1.27+.05*np.sin(a),np.cos(a)*.215) for a in np.linspace(0,2*PI,11)],.022,4,smooth=1,cap=False);m.tube('hips','red',[(np.sin(a)*.235,1.36+.06*np.sin(a),np.cos(a)*.2) for a in np.linspace(0,2*PI,11)],.035,5,smooth=1,cap=False)
    fr=[(1.44,.13,.2),(1.15,.19,.25),(.72,.17,.33),(.38,.03,.42)];m.sheet('gown+','apron',[[(x*w,y,z-abs(x)*.04) for x in(-1,-.5,0,.5,1)] for y,w,z in fr],step=(6,8),thick=.035);m.sheet('gown+','apron2',[[(x*w,y,-z*1.02-.27*max(0,1-y/.75)-.0+abs(x)*.04) for x in(1,.5,0,-.5,-1)] for y,w,z in fr],step=(6,8),thick=.035)
    for i,(y,z,s) in enumerate(((1.44,.225,.055),(1.2,.265,.045),(.98,.305,.042),(.76,.345,.038),(.55,.4,.034))):gem(m,'gown0' if y>.75 else 'gown1',(0,y,z),(0,.18,1),s,long=1.7,p='fel',q='silver')
    # hair: a long dark tail over her right shoulder, ringed, a stone at its end
    m.skin(.02,.6,'hair');m.ell('head','hair',T(0,.42,-.25),(.75*k,.72*k,.78*k));m.run('head','hair',[T(-.4,.1,-.5),T(-.75,-.5,-.1),(-.13,2.05,.14),(-.13,1.88,.235)],[.08,.075,.07,.06]);m.run('chest','hair',[(-.13,1.9,.23),(-.12,1.75,.235),(-.1,1.58,.215)],[.06,.052,.045]);m.run('spine','hair',[(-.1,1.58,.215),(-.08,1.35,.24),(-.06,1.12,.28)],[.045,.045,.006])
    ring_=lambda c,r:m.tube('chest','silver',[V(*c)+V(np.cos(a)*r,0,np.sin(a)*r) for a in np.linspace(0,2*PI,9)],.016,4,smooth=1,cap=False);ring_((-.115,1.7,.23),.055);m.tube('chest','red',[(-.12,1.8,.235),(-.12,1.75,.235)],.066,6,smooth=1);gem(m,'chest',(-.2,1.55,.27),(0,0,1),.045,long=2.4,p='fel',q='silver')
    # crown: two horns bent in over her brow, a stone between, silver by her cheeks
    m.tube('head','silver',[T(.62,-.35,.3),T(.7,.1,.35),T(.62,.6,.38),T(.6,1.05,.3),T(.32,1.35,.4)],[.012,.03,.036,.03,.004],5,both=True);m.tube('head','silver',[T(.4,-.02,.66),T(.3,.36,.7),T(0,.2,.86)],[.01,.026,.022],4,both=True);m.tube('head','dark',[T(.35,.75,.2),T(.42,1.2,.05),T(.2,1.5,.2)],[.04,.03,.004],5,both=True);gem(m,'head',T(0,.62,.72),(0,.35,1),.04,long=2.,p='fel',q='silver')
    # the high collar: five blades of dark red framed in silver, a great stone behind her head, one at her breast
    AA=np.linspace(-2.75,2.75,23);top=lambda a:2.52+.0*a+(.42*np.exp(-(a/.28)**2)+.26*np.exp(-((abs(a)-.85)/.25)**2)+.2*np.exp(-((abs(a)-1.75)/.3)**2))*1.-.42*sm(1.3,2.5,abs(a))
    R=lambda a,r,y:(np.sin(a)*r,y,-np.cos(a)*r*.72-.02);rt=lambda a:.47+.12*np.exp(-((abs(a)-1.6)/.4)**2)-.12*sm(2.1,2.75,abs(a))
    lo=[R(a,.2,2.03-.1*sm(2,2.75,abs(a))) for a in AA];mi=[R(a,.31+.02*np.cos(a*2),(2.05+top(a))/2-.06*sm(2,2.75,abs(a))) for a in AA];hi=[R(a,rt(a),top(a)) for a in AA]
    m.sheet('chest','collar',[lo,mi,hi],step=(44,4),thick=.035);m.tube('chest','silver',hi,.024,4,smooth=1);m.tube('chest','silver',lo,.02,4,smooth=1)
    for s_ in(1,-1):m.tube('chest','silver',[R(s_*1.75,rt(1.75),top(1.75)),R(s_*1.65,.6,2.9),R(s_*1.5,.8,2.78)],[.035,.03,.003],4,smooth=2)
    gem(m,'chest',(0,2.7,-.31),(0,.1,1),.085,long=1.7,p='fel',q='silver');gem(m,'chest',(0,2.7,-.37),(0,.1,-1),.085,long=1.7,p='fel',q='silver');gem(m,'chest',(0,1.98,.21),(0,.15,1),.07,long=1.5,p='fel',q='silver');flame(m,'chest',(0,2.85,-.3),.5,.32,'felfire')
    # her wings, hung like a cloak: a pillar crowned with fire, four long fingers, a blade with its stone at each finger's end
    m.bone('wtip*',(.62,1.95,-.3),'wing.*'.replace('.*','.l') if 0 else 'root');m.bones=[(q[0],q[1],m.b('wing.'+q[0][-1].lower()) if q[0][:4]=='wtip' else q[2]) for q in m.bones];m.sway('wtip*',(2.5,0,3),1,.8)
    F=[((.42,2.62,-.22),(.36,1.9,-.34),(.32,1.24,-.36)),((.5,2.66,-.2),(.6,1.92,-.42),(.58,1.1,-.46)),((.58,2.68,-.16),(.86,1.94,-.38),(.86,1.12,-.44)),((.66,2.66,-.1),(1.1,2.02,-.18),(1.14,1.22,-.22))]
    m.sheet('wing.*','web',[[a for a,_,_ in F],[V(*a)*.5+V(*b)*.5+V(0,0,.05) for a,b,_ in F],[b for _,b,_ in F]],step=(9,6),thick=.012,both=True)
    m.sheet('wtip*','web2',[[b for _,b,_ in F],[V(*b)*.5+V(*c)*.5+V(0,0,.05) for _,b,c in F],[V(*c)+V(0,-.02,0) for _,_,c in F]],step=(12,6),thick=.012,rim=lambda u:.86+.14*abs(np.cos(u*3*PI)),both=True)
    for i,(a,b,c) in enumerate(F):
        a,b,c=map(lambda q:V(*q)-V(0,0,.015),(a,b,c));m.tube('wing.*','wbone',[a,a*.6+b*.4,b],[.045,.034,.042],6,smooth=1,both=True);m.tube('wtip*','wbone',[b,b*.5+c*.5,c],[.044,.03,.026],6,smooth=1,both=True);m.tube('wtip*','wbone',[b,b+V(.0,.0,-.07)],[.035,.012],4,smooth=1,both=True)
        o=nrm(V(c[0]*.35,0,-1)) if i<3 else nrm(V(.9,0,-.5));x=nrm(np.cross((0,1,0),o));m.tube('wtip*','silver',[c+V(0,.28,0)+o*.04,c+V(0,.06,0)+o*.04,c+V(0,-.12,0)+o*.03,c+V(0,-.36,0)+x*.02,c+V(0,-.62,0)+x*.09],[.004,.075,.07,.045,.003],6,.5,up=tuple(o),smooth=1,both=True)
        for s_ in(1,-1):m.tube('wtip*','silver',[c+x*s_*.05+o*.03,c+x*s_*.12+V(0,.1,0)+o*.03,c+x*s_*.08+V(0,.17,0)+o*.03,c+x*s_*.05+V(0,.12,0)+o*.04],[.026,.024,.018,.004],4,smooth=1,both=True)
        gem(m,'wtip*',c+o*.075+V(0,-.02,0),o,.042,long=2.,p='fel',q=None,both=True)
    m.tube('wing.*','wbone',[(.08,1.9,-.14),(.25,1.85,-.28),(.4,2.1,-.32),(.46,2.45,-.26),(.48,2.72,-.2)],[.05,.05,.055,.06,.07],7,both=True);m.tube('wing.*','wbone',[(.34,2.6,-.2),(.52,2.7,-.18),(.72,2.62,-.12)],[.05,.08,.05],6,both=True,smooth=2)
    m.lathe('wing.*','silver',[(.07,-.06),(.1,-.02),(.17,.05),(.12,.07),(.08,.06)],(.48,2.78,-.2),n=6,crease=20,both=True);gem(m,'wing.*',(.48,2.84,-.2),(0,1,0),.085,up=(0,0,1),long=1.2,p='fel',q=None,deep=.9,both=True)
    for x,z,l in((.42,.02,1),(-.3,-.05,.8),(.02,-.36,.8),(.05,.32,.7)):m.tube('wing.*','silver',[(.48+x*.25,2.81,-.2+z*.25),(.48+x*.6*l,2.86,-.2+z*.6),(.48+x*l,2.79,-.2+z)],[.05,.035,.003],4,.6,up=(0,1,0),smooth=1,both=True)
    for s_ in(1,-1):flame(m,'wing.l' if s_>0 else 'wing.r',(s_*.48,2.88,-.2),.55,.42,'felfire')
    leather='4e2016'
    m.coat('lanathel',skin=skinned('6c8890','3c5058',k=.35,pores=20),glove=cloth('34201a','160c0a',fold=.4),glove2=cloth('3c241c','180e0a'),bodice=curls(cloth(leather,'240c08',fold=.4),'8a9490',[[(x*.5+(.5 if 0 else 0),y) for x,y in l] for l in SP]+[[(0,.95),(.4,.8),(1,.95)]],.03,mirror=False),brown=cloth('3e241a','1a0e0a',fold=.6),silver=metal('66706a','2a2622'),
      red=redskirt('6e1418','2a0608','868e8c'),apron=edged(curls(cloth('43241a','1c0c08'),'8a918c',[[(.1,.2),(.5,.16),(.62,.27),(.3,.32)],[(.12,.42),(.55,.38),(.6,.48),(.25,.52)],[(.1,.62),(.5,.58),(.5,.67)]],.012),'868e8c',.05),apron2=edged(curls(cloth('43241a','1c0c08'),'8a918c',[[(0,.2),(.4,.28),(.2,.4)],[(0,.5),(.5,.55),(.2,.68)]],.014),'868e8c',.05),
      hair=strands('241612','0c0606'),dark=flat('1c1418'),fel=cut_stone('6aa800','e4ff60'),collar=curls(cloth('54221a','260c08',fold=.4),'8f9995',[[(.2,.3),(.28,.55),(.36,.4),(.3,.25)],[(.55,.25),(.62,.55),(.72,.6),(.72,.35),(.62,.35)],[(.9,.3),(.95,.6)]],.02),felfire=fade(fire('2a5a02','4a7010','0c2402'),tip=.5),web=batwing('4c6670','688690','2c3a44'),web2=batwing('4c6670','5c7680','2c3a44'),wbone=bonewhite('56666e','242c34'),eye=eye('7ab8b8','0c1418',size=.3,iris_at=.8,rim='5a7078'))
    m.kind(fel='glow',felfire='light');m.fine(head=2.2);return m
def strands(a,d,n=40):
    a,d=rgb(a),rgb(d)
    def f(c):q=c.P/c.S;w=fbm(np.stack([np.arctan2(q[:,0],q[:,2]+.02)*n*.25,q[:,1]*5,q[:,0]*n],-1),3);return mix(d[None],a[None]*1.5,sm(.3,.72,w))
    return f
def redskirt(a,d,s,n=30,seams=6):
    """a red gown: deep folds, seams of silver down it and long silver points up from its hem"""
    A,D,S_=rgb(a),rgb(d),rgb(s)
    def f(c):
        u,v=c.uv.T;g=fbm(c.P/c.S*V(30,8,30),2);w=.5+.5*np.sin(u*2*PI*9+3*fbm(c.P/c.S*5));o=mix(D[None],A[None],clip(.25+.7*w,0,1))*(.7+.6*g)[:,None]
        x=u*n;i=np.floor(x);z=abs(x-i-.5)*3.2;h=.07+.14*petkit._h(np.stack([i,i*0,i*0],-1).astype(int));t=(v-(1-h))/h;o=mix(o,S_[None]*(.7+.5*g)[:,None],sm(.0,.12,t*.9-z)*(t>0));o=mix(o,S_[None],sm(.972,.98,v))
        return mix(o,S_[None]*.8,sm(.007,.004,abs((u*seams)%1-.5)/seams)*sm(.25,.35,v)) if seams else o
    return f
