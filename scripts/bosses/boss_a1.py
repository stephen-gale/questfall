from mould import *
# The great dragons: Onyxia, Nefarian, the flights' elders, Malygos and the rest. One body: long and low on four crouched legs, a pleated keel of a throat, wings folded over it like a canopy; a head, tail and back for each
class Wyrm(Mould):
    def to(s,**d):
        """joints put at places (`wing1_`: a pair)"""
        for n in sorted(d,key=lambda n:s._deep(n)):
            q=s._nm(n);w=V(*d[n])-s.at_(q.replace('*','L'));s.shift({q:w})
    def _nm(s,n):return n[:-1]+'.*' if n[-1]=='_' else n
    def _deep(s,n):
        i=s.b(s._nm(n).replace('*','L'));k=0
        while i>=0:i=s.bones[i][2];k+=1
        return k
    def _w(s,part,v,al=None):
        if part[:4]!='mix:':return super()._w(part,v,al)
        a,b=part[4:-1].split('|');W=np.zeros((len(v),len(s.bones)));k=clip(al,0,1);n=lambda q:s.b(q+part[-1] if q[-1]=='.' else q);W[:,n(a)]+=1-k;W[:,n(b)]+=k;return W
    def tube(s,part,m,pts,r,n=8,cap=None,**k):
        super().tube(part,m,pts,r,n=n,cap=(np.ndim(r)==0 or r[-1]>.02) if cap is None else cap,**k)  # (what ends in a point is rooted in something: no lid under it)
    def horn(s,part,m,pts,r,n=6,both=False,smooth=2):
        r=r if np.ndim(r) else list(r*(1-np.linspace(0,1,len(pts))**1.6*.96));s.tube(part,m,pts,r,n=n,both=both,smooth=smooth)
    def spike(s,part,m,at,to,r,n=5,both=False,bend=0.,step=1):
        a=V(*at);d=V(*to)
        if n==4 and not bend:return s.tube(part,m,[a-d*.12,a+d],[r,.003],n=4,both=both,smooth=1)
        s.tube(part,m,[a-d*.12,a+d*.5+V(0,bend,0),a+d],[r,r*.62,.004],n=n,both=both,smooth=step)
    def fin(s,part,m,roots,tips,both=False,cut=.42,to=.8,step=(4,2)):
        """webs between spikes"""
        for i in range(len(roots)-1):
            a,b,c,d=map(lambda q:V(*q),(roots[i],roots[i+1],tips[i],tips[i+1]))
            s.sheet(part,m,[[a,b],[a+(c-a)*to*.5,b+(d-b)*to*.5],[a+(c-a)*to,b+(d-b)*to]],both=both,thick=.0014,step=step,rim=lambda u:1-cut*np.sin(PI*u)**.8)
    def ease(s,clip_,bones,k,path='rotation'):
        """a clip's turns of some joints made `k` of what they were (0: none), or its moves"""
        old=s.G.acc;N=s.G.g['nodes'];hit={}
        for a in s.G.g['animations']:
            if a['name'] not in clip_:continue
            for c in a['channels']:
                n=N[c['target']['node']]
                if c['target']['path']==path and n['name'].rstrip('LR').rstrip('.') in bones:hit[a['samplers'][c['sampler']]['output']]=n
        def acc(i):
            v=old(i)
            if i not in hit:return v
            n=hit[i]
            if path!='rotation':z=np.array(n.get('translation',[0,0,0]));return z+(v-z)*k
            q=Rot.from_quat(n.get('rotation',[0,0,0,1]));return(q*Rot.from_rotvec((q.inv()*Rot.from_quat(v)).as_rotvec()*k)).as_quat()
        s.G.acc=acc
    def swell(s,k,H,bones=('head','jaw')):
        """the head as big as it should be: all of it so far, `k` times about H"""
        H=V(*H)
        for g in s.groups:
            for q in g['l']:
                if q['part'] in bones:
                    for a in('c','a','b'):
                        if a in q:q[a]=H+(q[a]-H)*k
                    for a in('r','ra','rb'):
                        if a in q:q[a]=q[a]*k
        for h in s.hard:
            if h['part'] in bones:h['v']=H+(h['v']-H)*k
class At:
    """places on a head since swollen"""
    def __init__(s,H,k):s.H=V(*H);s.k=k
    def __add__(s,v):return s.H+V(*v)*s.k
    def __getitem__(s,i):return s.H[i]
def body(m,back='plates',tail='cone',thumb='hook',skirt=False,elbow='spikes',spots=0,keel=1.):
    m.to(hips=(0,1.72,-1.1),chest=(0,1.85,-.2),neck_0=(0,2.05,.95),neck_1=(0,2.3,1.45),neck_2=(0,2.45,1.9),neck_3=(0,2.52,2.25),head=(0,2.58,2.5),jaw=(0,2.42,2.62),
        upperarm_=(.62,1.85,.75),forearm_=(.88,1.02,.3),hand_=(.86,.36,.86),fingers_=(.86,.2,1.12),wing1_=(.58,2.4,.55),wing2_=(.88,3.1,-1.0),finger0_=(.62,4.2,1.25),finger1_=(.62,4.2,1.25),finger2_=(.62,4.2,1.25),finger3_=(.62,4.2,1.25),
        tail_0=(0,1.68,-1.2),tail_1=(0,1.52,-1.95),tail_2=(0,1.36,-2.65),tail_3=(0,1.25,-3.35),tail_4=(0,1.2,-4.0),tail_5=(0,1.2,-4.6),thigh_=(.6,1.5,-1.1),shin_=(.86,1.0,-.68),foot_=(.84,.42,-1.3),toe_=(.84,.2,-1.0))
    s=m.skin;s(.07,3.4,'body')
    m.ell('chest','skin',(0,1.85,.35),(.78,.76,.95));m.ell('chest','belly',(0,1.17,-.3),(.68,.6,1.0));m.ell('chest','skin',(0,1.95,-.45),(.76,.58,.9));m.ell('hips','skin',(0,1.74,-1.1),(.74,.68,.75))
    m.run('neck_+','skin',[(0,2.0,.7),(0,2.22,1.3),(0,2.42,1.9),(0,2.52,2.45)],[.62,.5,.4,.33])
    m.run('neck_+','belly',[(0,1.55,.95),(0,1.72,1.4),(0,1.98,1.85),(0,2.22,2.3)],[.72*keel,.6*keel,.42*keel,.24],flat=(1,0,0,.5))
    m.run('tail_+','skin',[(0,1.68,-1.35),(0,1.52,-2.0),(0,1.36,-2.7),(0,1.25,-3.4),(0,1.2,-4.1),(0,1.2,-4.8)],[.68,.57,.45,.34,.23,.13])
    m.ell('upperarm.*','skin',(.66,1.78,.68),(.33,.52,.42),(14,0,8));m.run('upperarm.*','skin',[(.74,1.55,.62),(.86,1.04,.32)],[.36,.27]);m.run('forearm.*','skin',[(.87,1.02,.3),(.87,.7,.55),(.86,.34,.92)],[.28,.28,.19])
    m.ell('thigh.*','skin',(.62,1.42,-1.08),(.36,.62,.55),(-10,0,6));m.run('thigh.*','skin',[(.76,1.2,-.95),(.88,.98,-.68)],[.42,.32]);m.run('shin.*','skin',[(.87,.98,-.68),(.86,.72,-.98),(.84,.42,-1.3)],[.31,.28,.2])
    for b,b2,z in(('hand.*','fingers.*',.92),('foot.*','toe.*',-1.28)):
        m.cap(b,'foot',(.85,.3,z),(.85,.17,z+.3),.17,.17)
        for i in range(3):
            x=.85+(i-1)*.17;w=(i-1)*.1;m.cap(b2,'foot',(x,.17,z+.25),(x+w*.6,.12,z+.5-abs(i-1)*.06),.105,.08)
    # the wings' great shoulders
    m.ell('wing1.*','arm',(.58,2.38,.48),(.3,.4,.42),(-20,0,12));m.run('wing1.*','arm',[(.62,2.5,.45),(.8,2.85,-.15),(.88,3.08,-.8)],[.32,.33,.24],flat=(1,0,0,.62));m.run('wing2.*','arm',[(.88,3.1,-.95),(.82,3.42,-.35),(.66,3.95,.85),(.62,4.2,1.25)],[.24,.21,.12,.13])
    for b,b2,z in(('hand.*','fingers.*',.92),('foot.*','toe.*',-1.28)):  # (claws, and one behind)
        for i in range(3):x=.85+(i-1)*.23;m.tube(b2,'claw',[(x,.14,z+.46),(x+(i-1)*.02,.17,z+.62),(x+(i-1)*.03,.0,z+.8)],[.075,.062,.006],n=5,smooth=2)
        m.tube(b,'claw',[(.8,.14,z-.12),(.8,.12,z-.25),(.8,.0,z-.33)],[.05,.04,.005],n=4,smooth=1)
    # the wings: a thumb, a long finger out and back, one inside it, skin between and to the flank
    W=V(.62,4.2,1.25);F1=[W,V(1.2,5.0,.1),V(2.45,4.7,-1.7),V(3.12,2.6,-3.1),V(2.85,.5,-3.7)];F2=[W,V(1.0,4.7,.05),V(1.65,4.0,-1.45),V(1.85,2.45,-2.45),V(1.75,1.2,-2.8)]
    F0=[W,V(1.35,4.75,1.55),V(2.35,4.45,1.95),V(3.05,3.65,2.2),V(3.4,2.6,2.3)] if thumb=='long' else[W,V(1.55,4.95,.85),V(2.85,4.55,.05),V(3.6,3.3,-.7),V(3.55,1.9,-1.1)]
    F3=[V(.7,3.95,.8),V(.88,3.35,-.5),V(.88,2.95,-1.15),V(.62,2.35,-1.6),V(.5,2.0,-1.9)]
    if skirt:  # (a second web, from the wing's elbow down over the haunch to half way along the tail)
        m.sheet('mix:hips|wing1.*','wing',[[(.45,2.45,-.2),(.7,2.75,-.5),(.92,3.05,-1.05)],[(.5,2.3,-1.0),(.85,2.45,-1.35),(1.05,2.65,-1.75)],[(.35,2.05,-2.0),(.62,2.05,-2.25),(.85,2.05,-2.55)],[(.1,1.72,-3.1),(.2,1.7,-3.2),(.3,1.68,-3.3)]],both=True,thick=.0014,step=(4,7),along='u',rim=lambda u:1-.06*abs(np.sin(u*9)))
    for q,b,r in((F0,'finger0.*',.085),(F1,'finger1.*',.1),(F2,'finger2.*',.085)):m.tube(b,'finger',q,[r*1.1,r*.9,r*.8,r*.85,.008],n=5,smooth=2)
    for A,B,pa,pb,e,cut,up in((F0,F1,'finger0.','finger1.*',.86,.3,.3),(F1,F2,'finger1.','finger2.*',.84,.34,.12),(F2,F3,'finger2.','wing2.*',.86,.3,.0)):
        g=lambda q,t:curve(np.array(q),None,41)[int(t*40)];L=[]
        for t in(.0,.25,.5,.75,1):a=g(A,t*e+.01);b=g(B,t*e+.01);L.append([a,(a+b)/2+V(.05,up*(1.-.6*t),0)*np.sin(PI*min(t*.8+.12,1)),b])
        m.sheet(f'mix:{pa}|{pb}','wing',L,both=True,thick=.0014,step=(6,7),along='u',rim=lambda u,c=cut:1-c*np.sin(PI*u)**.75-.03*abs(np.sin(u*17)))
    if thumb!='long':m.horn('finger0.*','arm',[(.62,4.15,1.25),(.66,4.5,1.42),(.72,4.62,1.62)],[.12,.1,.075]);m.horn('finger0.*','claw',[(.71,4.6,1.58),(.74,4.62,1.76),(.76,4.5,1.92)],[.08,.06,.006],n=5)
    for at,to in(((.95,3.12,-1.05),(.1,-.02,-.4)),((.95,3.45,-.55),(.12,.3,-.12)),((.92,2.6,-.35),(.14,.02,-.32))):m.spike('wing2.*' if at[1]>3 else 'wing1.*','claw2',at,to,.085,n=5)
    # the back
    top=lambda z,x=0:m.onto((x,1.6,z),(0,1,0))
    if back=='plates':
        for i,z in enumerate((2.35,2.12,1.88,1.62,1.35,1.08,.8,.5,.2,-.1,-.4,-.7)):
            y=top(z)[1];b='neck_2' if z>1.75 else 'neck_1' if z>1.2 else 'neck_0' if z>.7 else 'chest';w=.19+.05*min(i,6);h=.15 if i<8 else .1
            m.sheet(b,'plate',[[(-w,y-.1-w*.25,z+.1),(-w*.5,y+.0,z+.17),(0,y+.03,z+.2),(w*.5,y+.0,z+.17),(w,y-.1-w*.25,z+.1)],[(-w*.8,y+.0,z-.12),(-w*.4,y+h*.7,z-.14),(0,y+h+.02,z-.17),(w*.4,y+h*.7,z-.14),(w*.8,y+.0,z-.12)]],thick=.05,step=(4,2))
    else:
        zs=[(1.95,.55),(1.6,.5),(1.25,.45),(.85,.62),(.4,.5),(-.95,.55),(-1.45,.75),(-1.95,.6),(-2.45,.5),(-2.95,.36)];R=[];T=[]
        for z,h in zs:
            b='neck_2' if z>1.75 else 'neck_1' if z>1.2 else 'neck_0' if z>.7 else 'chest' if z>-.6 else 'hips' if z>-1.2 else 'tail_1' if z>-2 else 'tail_2' if z>-2.7 else 'tail_3';y=top(z)[1]-.05;p=V(0,y,z);t=V(0,y+h*.75,z-h*.7);m.spike(b,'spine',p,t-p,.06,n=5,bend=.05);R.append((b,p));T.append(t)
        for i in(0,1,2,3,5,6,7,8):m.fin(R[i][0],'fin',[R[i][1],R[i+1][1]],[T[i],T[i+1]],to=.85,cut=.3,step=(4,2))
    # tail's end
    if tail=='cone':
        E_=V(0,1.2,-4.85);m.ball('tail_5','cone',E_,(.13,.12,.3),n=8)
        for k,(z,n_,l,r) in enumerate(((.36,6,.3,.17),(.12,7,.38,.23),(-.14,7,.38,.2),(-.4,5,.36,.12))):
            for j in range(n_):a=(j+.5*(k%2))/n_*2*PI;d=V(np.cos(a),np.sin(a),0);m.spike('tail_5','cone',E_+d*r*.6+V(0,0,z),d*l*.62+V(0,0,-l*.8),.1,n=4)
        m.spike('tail_5','cone',E_+V(0,0,-.3),(0,0,-.4),.09,n=4)
    else:
        big=tail=='great';k=1.55 if big else 1.
        for y,l,z in((1.23,.95,-4.6),(1.18,.7,-4.4),(1.2,.62,-4.85)):m.tube('tail_5','spine',[(.03,y,z),(.03+l*.5*k,y+.05,z-.12),(.03+l*k,y-.02,z-.34*k)],[.08,.06,.004],n=5,smooth=2,both=True)
        m.fin('tail_5','fin',[(.04,1.18,-4.4),(.04,1.23,-4.6),(.04,1.2,-4.85)],[(.04+.7*k,1.18,-4.65),(.04+.95*k,1.23,-4.85),(.04+.62*k,1.2,-5.15)],both=True,to=.8,cut=.3,step=(4,2));m.spike('tail_5','spine',(0,1.22,-4.8),(0,.28,-.5),.07);m.spike('tail_5','spine',(0,1.22,-4.85),(0,-.02,-.6),.07)
    # elbows
    if elbow=='fin':
        q=[(.92,.98,.12),(.9,.78,.3),(.88,.58,.48)];t=[(1.05,1.1,-.4),(1.02,.68,-.35),(.95,.38,-.12)]
        for a,b in zip(q,t):m.spike('forearm.*','spine',a,V(*b)-V(*a),.06)
        m.fin('forearm.*','fin',q,t,both=False,to=.8)
    else:
        for a,b in(((.95,1.0,.22),(.12,.12,-.3)),((.97,.92,.24),(.16,-.02,-.34)),((.93,.84,.3),(.1,-.13,-.27))):m.spike('forearm.*','cone',a,b,.09,n=4)
    for z,x in((-.35,.42),(-.75,.44)):  # (a pair of flaps where the wings go in)
        p=top(z,x);m.spike('chest','plate',p,(.16,.16,-.35),.13,n=4,both=True)
    # the keel's rim of little hooks
    for y,z,b in((.98,.55,'chest'),(.86,.85,'chest'),(.93,1.13,'neck_0'),(1.08,1.38,'neck_0'),(1.27,1.6,'neck_1'),(1.48,1.82,'neck_1'),(1.7,2.02,'neck_2'),(1.9,2.2,'neck_2')):
        p=m.onto((0,1.95,z),V(0,y-1.95,(z-.9)*.45));m.spike(b,'hook',p,V(0,-.24,-.12 if z<1.2 else .02),.07,n=4)
def head(m,H,nose=True,teeth=1.,snout=0.,share=1.5):
    """the skull they share: a long wedge, a heavy brow, teeth to behind the eye"""
    s=m.skin;s(.03,share,'head')
    m.ell('head','skin',H+(0,.05,.1),(.28,.27,.42));m.ell('head','skin',H+(.17,-.08,.12),(.16,.2,.32),both=True);m.cap('head','skin',H+(0,.0,.35),H+(0,-.05,.98+snout),.235,.17);m.ell('head','skin',H+(.085,.06,1.06+snout),(.08,.07,.1),both=True)
    m.ell('head','skin',H+(.175,.175,.44),(.085,.05,.25),(12,10,-16),both=True);m.ell('head','skin',H+(.15,-.13,.78),(.08,.06,.26),(5,-8,0),both=True);m.ell('head','skin',H+(.215,.08,.46),(.05,.06,.09),cut=True,both=True)
    s(.03,.6,'jaw');m.cap('jaw','skin',H+(0,-.19,.1),H+(0,-.27,.86+snout),.18,.12);m.ell('jaw','skin',H+(0,-.3,.93+snout),(.105,.09,.13));m.ell('jaw','maw',H+(0,-.17,.7),(.09,.05,.42),(8,0,0))
    m.ball('head','eye',H+(.195,.085,.47),(.088,.052,.05),look=(.86,.12,.5),both=True,n=8)
    for z,l in((.98,.11),(.84,.08),(.7,.1),(.55,.08),(.4,.11),(.26,.09)):
        x=.155+(.98-z)*.09;y=-.15+.05*sm(.6,.25,z);z+=snout*sm(.3,1,z);m.tube('head','tooth',[H+(x,y+.03,z),H+(x+.01,y-l*teeth,z+.02)],[.035,.004],n=4,both=True,smooth=1)
    for z,l in((.95,.1),(.8,.08),(.62,.08)):z+=snout;m.tube('jaw','tooth',[H+(.09+(.95-z)*.1,-.25+(.95-z)*.12,z),H+(.12+(.95-z)*.1,-.25+(.95-z)*.12+l*teeth,z+.03)],[.032,.004],n=4,both=True,smooth=1)
    for x in(.05,):m.tube('head','tooth',[H+(x,-.12,1.12+snout),H+(x,-.24,1.14+snout)],[.03,.004],n=4,both=True,smooth=1)
def beard(m,H,m_='beard',n=((0,.55),(.05,.42),(-.05,.45)),z=.92):
    for x,l in n:m.tube('jaw',m_,[H+(x,-.36,z),H+(x*1.5,-.42-l*.5,z+.06),H+(x*1.2,-.42-l*1.25,z-.05)],[.085,.075,.006],n=5,smooth=2,flat=.7)
def pleats(rim,mid,dark,n=30):
    """a throat of pleats, hot at its rim"""
    r,a,d=rgb(rim),rgb(mid),rgb(dark)
    def f(c):
        P=c.P;t=P@V(0,.42,.9);w=fbm(P*2.2,2);k=.5+.5*np.sin(t*n+w*4+P[:,1]*2.5);low=sm(.15,-.75,c.N[:,1])*sm(-.3,.4,P[:,2]);o=mix(a[None]*(.75+.4*w)[:,None],r[None],low*.8);o=mix(o,d[None],sm(.5,.0,k)*.42*(.2+.9*w));return o*(1+.22*sm(.6,.95,k))[:,None]
    return f
def hide(a,edge,patch=None,at=.52,n=74):
    """fine scales; long locks of a second colour over the haunches and shoulders"""
    q0=scales(a,edge,n=n,lit=.3);a_=rgb(a);q=lambda c:mix(q0(C(**{**c.__dict__,'P':c.P*V(1.1,1.35,.72)})),a_[None],.38);h=rgb(patch) if patch else None
    def f(c):
        o=q(c);P=c.P;l=fbm(P*V(5.5,1.3,5.5)+3,3);o=o*(.72+.6*l)[:,None]
        if h is not None:o=mix(o,h[None]*(.7+.7*l)[:,None],sm(at,at+.22,fbm(P*V(9,1.6,5)+11,3)*.75+.25*fbm(P*1.4+3,2))*.7)
        return o
    return f
def wingskin(a,thin,rib,low=.6):
    """its skin: veins fanning out, light from beneath, dark on top, worn along its rim"""
    q=membrane(a,rib,mix(rgb(a),rgb(rib),.6),n=1,thin=thin)
    def f(c):o=q(c);u,v=c.uv.T;w=fbm(np.stack([u*9,v*2.2,u*0+7],-1),3);o=o*(.7+.65*w)[:,None];o=o*(1+(low-1)*sm(-.2,.5,c.N[:,1]))[:,None];return mix(o,rgb(rib)[None],(sm(.09,.0,u)+sm(.91,1,u))*.55)
    return f
def armskin(a,band,dark,n=9):
    """the wing's arm: soft folds, bands across where it bends"""
    a,b,d=rgb(a),rgb(band),rgb(dark)
    def f(c):
        P=c.P;w=fbm(P*3+5,3);t=P@V(0,.75,.65);k=.5+.5*np.sin(t*n*2.+w*2);o=mix(d[None],a[None],sm(.15,.6,w));near=sm(-.45,.1,P[:,2])*sm(4.0,3.5,P[:,1])*sm(-.75,-.2,c.N[:,2]+.45*c.N[:,0]*np.sign(P[:,0]));return mix(o,b[None]*(.55+.6*k)[:,None],near*(.2+.75*sm(.15,.6,k)))*(.8+.35*sm(.3,.7,fbm(P*V(2,9,2))))[:,None]
    return f
def tipped(a,tip,at=.6):
    q=bone(a,a);t=rgb(tip);a=rgb(a);return lambda c:mix(a[None]*(.75+.5*fbm(c.P*V(9,9,9)/c.S*4))[:,None],t[None],sm(at-.22,at+.12,c.uv[:,1]))
def tricol(a,b,c_,at=.45):
    """a spine: dark at its root, hot, pale at its tip"""
    a,b,d=rgb(a),rgb(b),rgb(c_)
    def f(c):v=c.uv[:,1]+.1*(fbm(c.P*6)-.5);o=mix(a[None]*np.ones((len(v),3)),b[None],sm(at-.3,at,v));return mix(o,d[None],sm(at,1.-.3*(1-at),v))*(.8+.35*fbm(c.P*V(14,14,14)))[:,None]
    return f
def under(paint):
    """the belly's paint, all along beneath him, tail to throat"""
    def f(c,col):
        P=c.P;k=c.m('skin');z=P[:,2];m=sm(-.38,-.72,c.N[:,1])*k*sm(.45,.32,abs(P[:,0]))*(P[:,2]<-1.2);col=mix(col,paint(c),m)
        q=P.copy();q[:,0]=abs(q[:,0])
        for at,rr in(((.66,1.75,.62),(.62,.72,.56)),((.62,1.5,-1.08),(.62,.82,.68))):  # (haunch and shoulder drawn round)
            d=np.linalg.norm((q-V(*at))/V(*rr),axis=1);col=col*(1-.5*k*sm(.13,.0,abs(d-1.02))*(q[:,0]>.35)*(P[:,1]>.95))[:,None]
        return col
    return f
def face(m,H,only=None,lip='2a1010',lid='140808',k=1.16):
    m.swell(k,H);H=At(H,k);m.hold('jaw',(-7,0,0))
    def f(c,col):
        k=c.m('skin')*(c.P[:,2]>H[2]-.3);l=line(c,[H+(.17,-.17,1.05),H+(.2,-.16,.7),H+(.27,-.1,.4),H+(.32,-.04,.18)],.03);col=tint(col,lip,l*k*.9);col=tint(col,lid,k*np.maximum(spot(c,H+(.22,.08,.47),(.1,.085,.14)),0)*.8);col=tint(col,lip,k*spot(c,H+(.1,.07,1.14),(.03,.025,.05)))
        inn=k*sm(-.35,-.7,c.N[:,1])*(c.P[:,1]>H[1]-.24)*(c.P[:,2]>H[2]+.2)*sm(.2,.13,abs(c.P[:,0]));return tint(col,'2c0c0c',inn*.9)
    m.over(f,only)
MAW=flat('5a1c18','2a0808')
def bumps(m,h,only=None):
    """smooth pebbles on shoulder and haunch"""
    h=rgb(h)
    def f(c,col):
        P=c.P;q=P.copy();q[:,0]=abs(q[:,0]);k=c.m('skin');w=np.maximum(sm(.36,.24,np.linalg.norm((q-V(.98,1.72,.72))/V(1.6,1,.8),axis=1)),sm(.42,.3,np.linalg.norm((q-V(1.02,1.62,-1.15))/V(1.6,1.1,.85),axis=1)));e=cells(q*V(.6,6,6)+V(3.3,0,0));return mix(mix(col,(h*.3)[None],k*w*.3),h[None]*(.75+.5*sm(.05,.4,e))[:,None],k*w*sm(.1,.2,e))
    m.over(f,only)
def runes(m,h,only=None,blue='1450a0'):
    """claw-marks of light on shoulder, haunch, forearm and shin"""
    def f(c,col):
        q=c.P.copy();q[:,0]=abs(q[:,0]);k=c.m('skin')*(q[:,0]>.45)
        for y,z,z_,a in((1.75,.72,.27,.2),(1.65,-1.12,.33,.15),(.72,.5,.19,.6),(.75,-.98,.2,-.5)):
            u=(q[:,2]-z)/z_;v=(q[:,1]-y)/z_;u,v=u*np.cos(a)-v*np.sin(a),u*np.sin(a)+v*np.cos(a)
            for i in(-1,0,1):
                x=u-i*(.42+.22*v)-.12*v*v;w=.17*sm(1.0-.3*abs(i),.2,abs(v-.05));g=k*(abs(v)<1.1);col=tint(col,blue,g*sm(w+.16,w,abs(x))*(w>.01)*.75);col=tint(col,h,g*sm(w+.03,w-.05,abs(x))*(w>.03))
        return col
    m.over(f,only)
@boss('onyxea')
def onyxea():
    m=Wyrm('onyxea',like='onyxea',tris=4000,res=150);m.strict=1;body(m,'fin','fan','long',elbow='fin',keel=1.06);H=V(0,2.58,2.5);head(m,H)
    m.horn('head','horn',[H+(.17,.2,.3),H+(.36,.27,.02),H+(.56,.1,-.04),H+(.68,-.05,.3),H+(.8,-.03,.75),H+(1.0,.12,1.08)],[.12,.17,.165,.125,.075,.006],n=7,both=True)
    m.spike('head','horn',H+(0,.09,.98),(0,.2,.12),.075);[m.spike('jaw','horn',H+(.06,-.4,.9-.2*i),(.03,-.13,.05),.04,both=True,n=4) for i in range(3)]
    R=[H+(0,.27,.28),H+(0,.3,.1),H+(0,.27,-.1),H+(0,.2,-.3),H+(0,.08,-.48)];T=[H+(0,.78,.4),H+(0,1.12,.12),H+(0,1.02,-.38),H+(0,.7,-.78),H+(0,.36,-.98)]
    for a,b in zip(R,T):m.spike('head','spine',a,b-a,.065,bend=.02)
    m.fin('head','fin',R,T,to=.82,cut=.28)
    R=[H+(.26,.12,-.08),H+(.28,.0,-.1),H+(.27,-.12,-.08),H+(.2,-.24,.0)];T=[H+(.62,.36,-.62),H+(.85,.05,-.72),H+(.72,-.22,-.62),H+(.42,-.45,-.4)]
    for a,b in zip(R,T):m.spike('head','spine',a,b-a,.055,both=True,bend=.03)
    m.fin('head','fin',R,T,both=True,to=.72,cut=.35)
    p=pleats('a03c22','8c6236','4a1c14');m.coat('onyxea',skin=hide('221a20','0a070a','3a2270',.5),belly=p,arm=armskin('2a181a','6e2a1a','0c0809'),foot=skinned('54301c','20100c',pores=30),plate=flat('3e2a74','20143c'),spine=tipped('4a2f96','a684dc',.55),fin=membrane('6e2c1c','3c140e',n=1,thin='96482a'),horn=bone('6e6c96','2c2a48',rings=5),claw=bone('2c2430','0a080a'),claw2=bone('d8d4dc','3a3040'),hook=bone('2c1c20','60281c'),finger=tipped('1c1218','9a6cd4',.88),wing=wingskin('4c2494','7a48c0','1c0c38',.5),tooth=bone('d8cda8','6a5638'),maw=MAW,eye=eye('c88a08','140800',size=.5,slit=.35,iris_at=.95,core='e8b828',rim='140800'),cone=flat('4a2f96'))
    m.kind(eye='glow');m.over(under(p));face(m,H);m.fine(head=2.,jaw=1.6);return m
@boss('nefarion')
def nefarion():
    m=Wyrm('nefarion',like='nefarion',tris=3900,res=150);m.strict=1;body(m,'fin','great','long',elbow='fin',keel=1.05);H=V(0,2.58,2.5);head(m,H)
    m.horn('head','horn',[H+(.2,.17,.2),H+(.38,.16,-.06),H+(.52,-.04,-.14),H+(.56,-.27,.1),H+(.52,-.34,.5),H+(.52,-.24,.85),H+(.62,-.1,1.08)],[.12,.15,.155,.145,.12,.08,.006],n=7,both=True)
    m.spike('head','spine',H+(0,.09,.96),(0,.33,.1),.085);m.spike('jaw','spine',H+(.08,-.3,.88),(.12,-.06,.3),.06,both=True,n=4)
    for x in(.08,):  # (the braided whiskers, each ringed)
        m.tube('jaw','braid',[H+(x,-.36,.92),H+(x*1.4,-.62,1.0),H+(x*1.7,-.95,.96),H+(x*1.7,-1.2,1.0)],[.07,.055,.05,.004],n=5,smooth=2,both=True);m.tube('jaw','horn',[H+(x*1.5,-.68,1.0),H+(x*1.62,-.84,.98)],.066,n=6,both=True,smooth=1);m.tube('jaw','braid',[H+(x*2.2,-.3,.72),H+(x*3,-.6,.78),H+(x*3,-.95,.72)],[.055,.045,.004],n=4,smooth=1,both=True)
    R=[H+(0,.28,.2),H+(0,.27,-.05),H+(0,.22,-.25),H+(0,.12,-.45)];T=[H+(0,1.3,-.45),H+(0,.85,-.8),H+(0,.55,-1.0),H+(0,.25,-1.1)]
    for a,b,w in zip(R,T,(.1,.07,.06,.05)):m.spike('head','spine',a,b-a,w,bend=.05)
    m.fin('head','fin',R,T,to=.72,cut=.3)
    R=[H+(.27,.1,-.12),H+(.28,-.03,-.12),H+(.24,-.18,-.05),H+(.16,-.26,.05)];T=[H+(.8,.2,-1.1),H+(.75,-.12,-1.0),H+(.6,-.5,-.75),H+(.4,-.7,-.35)]
    for a,b,w in zip(R,T,(.085,.07,.06,.05)):m.spike('head','spine',a,b-a,w,both=True,bend=.05)
    m.fin('head','fin',R,T,both=True,to=.6,cut=.35)
    p=pleats('5a3230','6e6248','241414');m.coat('nefarion',skin=hide('2a1a18','0a0606','5a2a14',.58),belly=p,arm=armskin('241c2a','a04810','0a080c'),foot=skinned('4c2818','1a0c0a',pores=30),plate=flat('5e5238','2c2418'),spine=tricol('241014','c04808','f0c040'),fin=membrane('4a3028','1c1010',n=1,thin='6a4434'),horn=bone('d2c69c','6e5c34',rings=6),braid=skinned('2c2434','100c14'),claw=bone('2c2430','0a080a'),claw2=bone('d8d4dc','3a3040'),hook=bone('241a1c','3a2020'),finger=tricol('1a1216','b05010','f0c848',.86),wing=wingskin('5c4830','806848','141008',.42),tooth=bone('d8cda8','6a5638'),maw=MAW,eye=eye('e04808','200400',size=.35,slit=.4,iris_at=.95,core='ff9028',rim='140400'),cone=flat('4a2f96'))
    m.kind(eye='glow');m.over(under(p));face(m,H,lip='140a0a');m.fine(head=2.,jaw=1.6);return m

@boss('valithria','vaelastrass','sartharion','eregos','eranikus','vyragosa','aeonus')
def elder():
    """the elders of the flights: a horn on the nose, a great pair swept back, a goat's beard, plates down the neck"""
    m=Wyrm('valithria',like='valithria',tris=3900,res=150);m.strict=1;m.ease(['Sleep'],['hips'],.42,'translation');m.ease(['Sleep'],['wing1','wing2'],.1);m.ease(['Sleep'],['neck_0'],.6);body(m);H=V(0,2.58,2.5);head(m,H)
    m.horn('head','horn',[H+(0,.08,.92),H+(0,.3,1.0),H+(0,.52,1.0)],[.1,.07,.005]);m.horn('head','horn',[H+(.15,.17,.12),H+(.22,.42,-.18),H+(.33,.72,-.52),H+(.52,1.08,-.85)],[.12,.1,.07,.005],n=7,both=True)
    for at,to,r in((H+(0,.24,.4),(0,.27,-.1),.05),(H+(0,.28,.18),(0,.42,-.2),.06),(H+(0,.26,-.04),(0,.52,-.36),.065)):m.spike('head','spine',at,to,r,bend=.03)
    for at,to in((H+(.13,.22,-.2),(.06,.3,-.42)),(H+(.2,.1,-.3),(.12,.12,-.4))):m.spike('head','spine',at,to,.055,both=True)
    beard(m,H,n=((0,.62),(.05,.45),(-.05,.5)))
    def coat(n,a,edge,patch,rim,mid,dark,arm,band,foot,plate,spine,wing,thin,rib,finger,cone,horn='9c9078',eyec='c88a08',beard_='7c7656',bump=None,claw='22241e',at=.52):
        p=pleats(rim,mid,dark);m.coat(n,skin=hide(a,edge,patch,at),belly=p,arm=armskin(arm,band,edge),foot=skinned(foot,rgb(foot)*.4,pores=30),plate=scales(plate,rgb(plate)*.35,n=9,lit=.4),spine=tipped(rgb(plate)*.8,spine,.35),horn=bone(horn,'3c3426',rings=8),beard=fur(beard_,rgb(beard_)*.45,way=(0,1,0),k=.8),claw=bone('34343a','08080a'),claw2=tipped('1c1a1c','d8d8d4',.5),hook=bone('241c16',rgb(rim)*.5),finger=tipped(finger,'20201e',.9),wing=wingskin(wing,thin,rib,.5),tooth=bone('d8cda8','6a5638'),maw=MAW,eye=eye(eyec,'140800',size=.4,slit=.35,iris_at=.95,core=clip(rgb(eyec)*1.3,0,1),rim='140800'),cone=tipped(rgb(cone)*.55,cone,.5))
        m.over(under(p),[n])
        if bump:bumps(m,bump,[n])
    coat('valithria','2c6420','123010','5a8a20','b06a14','8a6a30','3c2410','3a6a18','9a6a14','5e6420','5e3a16','c86a18','5a7018','94922a','2c3c0c','34581c','a85c14',bump='b0641c')
    coat('eranikus','2a6420','102c10','5a8a22','b0661a','86663a','3c2410','3a6818','9a6414','5e6024','583416','c0661a','587016','a0822a','2c3a0c','34581c','a0581a',bump='a85c1e',horn='948a74')
    coat('vaelastrass','7c340e','32100a','9c5c1c','b89858','98946e','403c28','8c300c','241c10','7a7248','443820','b8682a','7c7458','b4ac90','443a28','743010','c08048',bump='b07c30')
    coat('sartharion','38101a','140508','4c1a1e','b85c10','a86c1c','4a1c08','3a120e','a03c0c','985614','a04c12','c86414','8a4410','b8701c','301006','28100c','b8641c',horn='a89c70',beard_='7c6a40')
    coat('eregos','14566c','082430','2c7a84','b48c60','a09880','443c30','186878','a08048','7c7050','84683c','b8904c','7c7660','b0ac98','1c5468','146478','b08c58',horn='9c9688',bump='b07c58')
    coat('vyragosa','145468','082430','286c7c','b08464','a09c88','443c34','186474','987848','7a7054','866840','b08a4c','7c7660','b4b09c','1c5468','14606e','b08458',horn='8c8678',bump='a87458',beard_='807e70')
    coat('aeonus','20262a','0a0c0e','30383c','2a4a50','1c2a2e','080c0e','262829','343a3c','26282a','1e2022','b8dce0','16201f','2a3c3e','0c1012','202426','a4d8dc',horn='34363a',eyec='70d8e0',beard_='2c2e30',claw='18181a')
    def bolts(c,col):  # (Aeonus: light forking through him)
        P=c.P;q=P*V(1,1,1);n=abs(fbm(q*2.6+3,3)-.5);g=abs(fbm(q*5+9,2)-.5);k=c.m('belly','skin','wing','finger','foot');z=P[:,2];h=P[:,1]
        where=np.maximum.reduce([c.m('belly')*.9,c.m('skin')*sm(-1.6,-2.1,z),c.m('skin')*sm(.85,.6,h),c.m('foot'),c.m('finger')*sm(.55,.35,c.uv[:,1]),c.m('wing')*sm(.5,.15,c.uv[:,1])*.7,c.m('skin')*spot(c,V(.24,2.72,3.0),(.16,.16,.3))])
        l=where*sm(.028,.006,n)*sm(.35,.55,fbm(P*1.8+20,2));l2=where*sm(.02,.004,g)*sm(.45,.6,fbm(P*2.5+30,2));w=np.maximum(l,l2);halo=where*sm(.09,.01,n)*.5;col=tint(col,'187080',halo);return tint(col,'c4f4f8',w)
    m.over(bolts,['aeonus'])
    m.kind(eye='glow');face(m,H);m.fine(head=2.,jaw=1.6);return m
