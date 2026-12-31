"""What flies, struts and waddles: chickens, parrots, owls, dragonhawks, moths, the phoenix, the kites..."""
from petkit import *
from petkit import _h
# ---- feathers
_plumage=plumage
def plumage(a,tip=None,n=11,**k):
    """the kit's body feathers, their rows broken up so none runs right round"""
    f=_plumage(a,tip,n,**k)
    def g(c):q=c.P*n*.75;return f(C(**{**c.__dict__,'P':c.P+1.5/n*(np.stack([noise(q),noise(q+31.7),noise(q+77.1)],-1)-.5)}))
    return g
def sized(f,at,k,shift):
    """a paint that goes by place, for a part since made k times as big (grow)"""
    at,t=V(*at),V(*shift);return lambda c,*o:f(C(**{**c.__dict__,'P':(c.P-at-t)/k+at}),*o)
def rows(*ls,edge=.3,fleck=None):
    """a wing's paint, u along its span, v from its leading edge back: rows of feathers, each over the next: (where it ends, how many, colour, colour of its tips)"""
    def f(c):
        u,v=c.uv[:,0],c.uv[:,1];o=None;up=c.N[:,1]
        for k in range(len(ls)-1,-1,-1):
            end,n,a,t=ls[k][:4];a,t=rgb(a),rgb(t);s0=ls[k-1][0] if k else 0.;s=u*n+(k%2)*.5;i=np.floor(s);fx=s-i-.5;h=_T[((i*37+k*91).astype(int))&4095] if False else np.sin(i*12.9+k*78.2)*.5+.5
            l=clip((v-s0*.8)/(end-s0*.8),0,1);rim=end+.02-(end-s0)*1.5*fx*fx*(1 if k<len(ls)-1 else 0);w=mix(a[None],t[None],sm(.25,.85,l+.12*(h-.5)))*(.82+.3*h)[:,None];w=w*(.93+.12*np.sin((v*60+abs(fx)*14)*2))[:,None]
            w=mix(w,w*edge,clip(sm(.33,.49,abs(fx))*.85+(sm(.04,.0,rim-v)*.6 if k<len(ls)-1 else 0),0,1));w=mix(w,clip(w*1.5+.06,0,1),sm(.09,.02,abs(fx))*.7)
            o=w if o is None else mix(o*(1-.45*sm(.07,0,v-rim))[:,None],w,(v<rim)*1.)
        if fleck is not None:o=mix(o,rgb(fleck)[None],sm(.58,.66,fbm(np.stack([u*22,v*16,u*0],-1),2))*sm(.45,.2,v)*.8)
        return o
    return f
def feather(p,part,m,a,b,w,side=(1,0,0),bend=0.,both=False,step=(2,4),thick=.012,blunt=.35,at=.55):
    """one flat feather from a to b, `w` half its width across `side`, `bend` how far its middle stands out, `blunt` how wide its tip"""
    a,b,s=V(*a),V(*b),V(*side);d=nrm(b-a);s=nrm(s-d*(s@d));n=np.cross(d,s);L=lambda q,k:[q-s*w*k,q,q+s*w*k]
    p.sheet(part,m,[L(a,.4),L(a+(b-a)*at*.6+n*bend*.8,.9),L(a+(b-a)*at*1.25+n*bend,1.),L(a+(b-a)*.93+n*bend*.25,blunt*1.5),L(b,blunt*.25)],both=both,thick=thick,step=step)
def grow(p,hard0,at,k,shift=(0,0,0),skins=1):
    """the last skin, and every hard piece since the `hard0`th, made k times as big about a place, and moved"""
    at,t=V(*at),V(*shift)
    for q in [q for g in p.groups[len(p.groups)-skins:] for q in g['l']]:
        for x in 'cab':
            if x in q:q[x]=at+(q[x]-at)*k+t
        for x in('r','ra','rb','soft'):
            if x in q:q[x]=q[x]*k
    for h in p.hard[hard0:]:h['v']=at+(h['v']-at)*k+t
def deep(p,g=1.3,sat=.12):
    """the whole coat's darks deepened and its colours made fuller (our light is flatter than WoW's)"""
    def f(c,o):o=clip(o,0,1)**g;m=o.mean(1,keepdims=True);return clip(m+(o-m)*(1+sat),0,1)
    p.over(f)
def zig(n,deep=.16):return lambda u:1-deep*abs((u*n)%1*2-1)**1.4
def wing(p,sh,el,wr,chord,n=11,hand=8,reach=.7,least=.42,fw=.05,flight='flight',cover='wing',arm='arm',spread=(4,74),root='chest',droop=0.,armr=(.05,.042,.034),back=0.,deep=.16,quillat=None):
    """a bird's wing, spread level: shoulder, elbow, wrist, how wide it is behind them (3), its feathers' count, and the hand's fan of long ones. Bones wing0*, wing1*, hand*"""
    sh,el,wr=V(*sh),V(*el),V(*wr);p.bone('wing0*',tuple(sh),root);p.bone('wing1*',tuple(el),'wing0*');p.bone('hand*',tuple(wr),'wing1*')
    L=curve(np.array([sh,el,wr]),2);C_=np.interp(np.linspace(0,1,len(L)),[0,.5,1],chord);t=np.linspace(0,1,len(L));F=[[tuple(q+V(back*(1-u)*k-0*k,(.03*np.sin(k*PI*.9)-droop*k),-c*k)) for q,c,u in zip(L,C_,t)] for k in(-.0,.33,.66,1.)]
    p.sheet('wing*+',cover,F,both=True,step=(2*n,4),rim=zig(n,deep),thick=.02,along='u')
    p.tube('wing*+',arm,[tuple(q) for q in L],[*np.interp(np.linspace(0,1,len(L)),[0,.5,1],armr)],7,both=True,smooth=2,flat=.62,up=(0,1,0))
    for i in range(hand):
        k=i/(hand-1);a=np.radians(spread[0]+(spread[1]-spread[0])*k);l=reach+(least-reach)*k**1.2;r=wr+V(-.03*k*2,-.004*i,-chord[2]*.42*k);d=V(np.cos(a),-.05-droop*.3,-np.sin(a));feather(p,'hand*',flight,r,r+d*l,fw,side=(np.sin(a),0,np.cos(a)),bend=.02,both=True,step=(2,3),blunt=.45,thick=.012)
    p.tube('hand*',arm,[tuple(wr+V(-.01,0,0)),tuple(wr+V(reach*.2,-.005,-.012)),tuple(wr+V(reach*.3,-.012,-.035))],[armr[2],armr[2]*.6,.006],6,both=True,smooth=2,flat=.55,up=(0,1,0))
def claws(p,part,at,toe=.1,r=.018,talon=.05,skin='leg',nail='claw',back=True,both=True,curl=.0,fan=26):
    """a bird's foot at the end of its shank: three toes and one behind, each with its nail"""
    at=V(*at)
    for a,l in((-fan,.9),(0,1.08),(fan,.9))+(((180,.7),) if back else()):
        a=np.radians(a);d=V(np.sin(a),0,np.cos(a));m=at+d*toe*l*.55+V(0,r*.5,0);e=at+d*toe*l+V(0,-curl*toe,0);p.tube(part,skin,[tuple(at),tuple(m),tuple(e)],[r*.95,r*.95,r*.72],6,both=both,smooth=1);p.tube(part,nail,[tuple(e-d*r*.3+V(0,r*.2,0)),tuple(e+d*talon*.55+V(0,-talon*(.05+curl*.6),0)),tuple(e+d*talon+V(0,-talon*(.12+curl*1.6)-r*.3,0))],[r*.75,r*.5,.0015],5,both=both,smooth=1,cap=False)
def flying(p,secs=1.05,run=.62,amp=34,mid=4,bob=.035,lean=10,tail=(),legs=('leg*',),body='body',head='head',wave_=None,hang=(-6,-14)):
    """a bird's two clips: hovering, and flying on"""
    def go(t,a,m,l,b):
        o=both(flap(t,'wing0*',a,m,'wing1*',a*.62,.75),{'wing1*':lambda s:(0,0,s*hang[0])},{'hand*':lambda s:(0,0,s*(hang[1]+a*.55*S(t-1.45)))},{body:(l,0,0,0,-b*S(t-.35),0),head:(-l*.75+3*S(t),0,0)})
        for i,q in enumerate(tail):o=both(o,{q:(-5*S(t-.8-i*.5)*(1+.3*i)-(l*.3 if l>5 else 0),0,0)})
        for q in legs:o=both(o,{q:lambda s:((12 if l>5 else 0)+6*S(t-.6),0,s*2*S(t))})
        return both(o,wave_(t)) if wave_ else o
    p.clip('Idle',secs*3,lambda t:both(go(3*t,amp,mid,0,bob),{head:(9+2*S(t),12*S(t),3*S(2*t))}),48);p.clip('Run',run*2,lambda t:go(2*t,amp*.95,mid+2,lean,bob*.7),32)

def _parrotbody(p):
    """the parrot's own (and the hawk owl's, who stands on it in WoW): the trunk, the legs, the ruff, the wings"""
    p.bone('body',(0,.5,0));p.bone('chest',(0,.54,.1),'body');p.bone('head',(0,.62,.27),'chest');p.bone('leg*',(.07,.4,-.05),'body');p.bone('shin*',(.09,.28,-.02),'leg*')
    p.skin(.03,1)
    p.ell('body','coat',(0,.52,.02),(.15,.15,.2),(-14,0,0));p.ell('chest','coat',(0,.55,.14),(.15,.148,.14));p.ell('chest','breast',(0,.47,.12),(.1,.09,.13));p.ell('body','coat',(0,.47,-.16),(.1,.095,.14),(-18,0,0));p.cap('body','coat',(0,.47,-.2),(0,.41,-.34),.075,.045)
    p.cap('chest','coat',(0,.57,.17),(0,.62,.29),.105,.09);p.cap('leg*','coat',(.065,.44,-.06),(.09,.3,-.03),.07,.045)
def _shanks(p):
    p.tube('shin*','leg',[(.09,.33,-.03),(.095,.24,-.035),(.1,.17,.0)],[.044,.034,.036],7,both=True,smooth=2);claws(p,'shin*',(.1,.165,.0),toe=.1,r=.027,talon=.095,curl=.3)
def _ruff(p,m='ruff',n=8,y=0,l=.19,w=.055):
    for j,(z,yy,r,ll) in enumerate(((.21,.6,.11,1.),(.07,.565,.135,1.15))):
        for i in range(n-j*2):
            a=np.radians(-105+210*(i+.5)/(n-j*2));d=V(np.sin(a),np.cos(a),0);b=V(0,yy+y,z)+d*r*V(1.05,.95,0);feather(p,'chest',m,b-V(0,0,-.03),b+d*l*ll*.42+V(0,-.02,-l*ll),w,side=np.cross(d,(0,0,1)),bend=.015,step=(2,2),thick=.014,at=.5)

def _fluff(p,m='ruff'):
    for a,b in(((.06,.42,.14),(.1,.33,.03)),((.13,.47,.06),(.17,.36,-.06)),((.09,.4,-.03),(.13,.27,-.13)),((.1,.46,-.16),(.12,.36,-.3))):feather(p,'body',m,a,b,.05,side=(.5,-.1,.7) if a[0]>.08 else (1,0,.3),step=(2,2),both=True)
def grounded(p,secs_run_only=False):
    """a walker's clips, each lifted wherever a foot would go through the ground"""
    pc=p.mesh();v=np.concatenate([x['v'] for x in pc]);W=np.concatenate([x['W'] for x in pc]);W=W/W.sum(1,keepdims=True);low=v[:,1]<.35;v,W=v[low],W[low];T=np.linspace(0,2*PI,49)
    def lowest(fn,t):
        got={}
        for b,r in fn(t).items():
            for bb,sd in((b[:-1]+'L',1),(b[:-1]+'R',-1)) if b[-1]=='*' else((b,0),):
                z=np.r_[np.array(r(sd) if callable(r) else r,float),np.zeros(6)][:6];got[bb]=got.get(bb,0)+(z*(1,-1,-1,-1,1,1) if sd<0 and not callable(r) else z)
        M=[];y=0
        for i,(b,q,k) in enumerate(p.bones):
            z=got.get(b,np.zeros(6));L=np.eye(4);L[:3,:3]=eul(z[:3]);L[:3,3]=q-(p.bones[k][1] if k>=0 else 0)+z[3:];M.append(M[k]@L if k>=0 else L);y=y+W[:,i]*(((v-q)@M[i][:3,:3].T)[:,1]+M[i][1,3])
        return y.min()
    def lift_(fn):
        d=np.array([max(0,-lowest(fn,t)) for t in T]);return lambda t:both(fn(t),{'root':(0,0,0,0,float(np.interp(t,T,d)),0)})
    p.clips=[(n,s,lift_(fn),k) for n,s,fn,k in p.clips]
@pet
def comp_parrot():
    p=Pet('comp_parrot',1150);p.lift=dict.fromkeys(('wing','flight','tail','under','ruff','crest'),1.25);_parrotbody(p);p.bone('tail',(0,.43,-.3),'body')
    p.skin(.012,.6)
    h0=len(p.hard);p.ell('head','head',(0,.66,.34),(.088,.092,.1));p.ell('head','head',(0,.62,.27),(.09,.09,.09));p.ell('head','cheek',(.045,.635,.37),(.05,.055,.058),both=True);p.ell('head','head',(.035,.705,.39),(.04,.022,.05),(0,0,-14),both=True);p.ell('head','cheek',(0,.6,.36),(.05,.045,.06))
    p.tube('head','beak',[(0,.675,.41),(0,.68,.46),(0,.65,.505),(0,.6,.515),(0,.565,.5)],[.046,.046,.037,.02,.003],8,smooth=2);p.tube('head','maw',[(0,.63,.41),(0,.615,.47),(0,.6,.5)],[.034,.026,.008],7,smooth=2);p.tube('head','beak2',[(0,.605,.4),(0,.578,.45),(0,.575,.49)],[.038,.034,.012],8,smooth=2)
    p.ball('head','eye',(.045,.678,.36),(.022,.022,.014),look=(.8,.12,.62),both=True,sit=.6,n=10)
    feather(p,'head','crest',(0,.735,.37),(0,.97,.32),.047,bend=-.035,step=(4,6),thick=.05,blunt=.8);feather(p,'head','crest',(0,.735,.33),(0,.93,.25),.042,bend=-.03,step=(4,5),thick=.045,blunt=.7)
    for x in(-1,1):
        for i in range(3):feather(p,'head','ruff',(x*(.07+.01*i),.66-.035*i,.3-.02*i),(x*(.13+.01*i),.65-.06*i,.17-.02*i),.034,side=(0,1,.2),bend=.0,step=(2,3))
    grow(p,h0,(0,.62,.27),1.16,(0,-.035,.02));_ruff(p);_fluff(p);_shanks(p)
    for i,x in enumerate((-2,2,-1,1,0)):
        k=abs(x);feather(p,'tail','tail',(x*.018,.43+.004*(2-k),-.3),(x*.052,.3+.012*(2-k),-.86+.07*k),.034,bend=.02,step=(2,5),blunt=.55,thick=.014)
    for x in(-2,-1,0,1,2):feather(p,'tail','under',(x*.02,.385,-.27),(x*.075,.24,-.54+.03*abs(x)),.026,step=(2,4),blunt=.3)
    wing(p,(.1,.59,.13),(.42,.64,.21),(.78,.6,.11),(.5,.58,.46),n=11,hand=8,reach=.82,least=.46,fw=.066,armr=(.05,.043,.034))
    def one(a,d,breast,wr,fl,crest,tail,under,face=None,beak='4a3a30',eye_='e07818',ring='e8d048',leg='6f7a66',head=None,arm=None):
        c=plumage(a,d,n=13);h=head or c;F=rgb(face) if face else None;f=h if not face else (lambda c:mix(h(c),flat(face,k=.25)(c),sm(.43,.36,np.linalg.norm((c.P-V(0,.64,.4))*(1,1,.9),axis=1)*3.2)*sm(.728,.705,c.P[:,1])))
        return dict(coat=c,breast=plumage(breast,d,n=12),head=f if face else h,cheek=f if face else h,ruff=quill(a,d,tip_at=.8),beak=_horny(beak),beak2=_horny(beak),maw='b02a20',eye=eye(eye_,size=.5,iris_at=.62,rim=ring),crest=quill(crest[0],crest[1],tip_at=.7),leg=bands(leg,mix(rgb(leg),V(.1,.12,.1),.55),9,.5,.2),claw=bone('4a4640','0c0c0c'),tail=quill(*tail),under=quill(*under),wing=wr,arm=arm or plumage(a,d,n=16),flight=lambda c:fl(c)*.86)
    p.coat('hyacinthmacaw',**one('1f5a9a','0a2450','1c5492',rows((.15,17,'1a4a84','3484bc'),(.25,15,'e4dc98','d8823a'),(.39,13,'1a4a90','2468b4'),(.52,12,'1f80c8','4cc4ee'),(1,11,'5a1078','8a28a8')),quill('2f9cdc','7a1c98',tip_at=.26,shaft='a860c4'),('2468a0','6cb8dc'),('1a4c80','2878a0'),('8a22a8','a83cc0'),beak='5a4430'))
    p.coat('greenwingmacaw',**one('cc2016','6c0c0a','c01c14',rows((.18,17,'c42016','8c100c'),(.29,15,'d03018','3a60b0'),(.41,13,'245c94','5c9cbc'),(.53,12,'1c5c84','1c7c90'),(1,11,'0e4450','246c5c')),quill('8cc4d0','10565a',tip_at=.26,shaft='88b890'),('c82818','8c1410'),('c42418','7c1410'),('2c78b8','3a98d0'),face='f2ece0',beak='3c3630',eye_='e0b020',ring='20160f'))
    p.coat('bloodparrot',**one('8c1414','1a0808','6c0f10',rows((.18,17,'7a1212','2a0a0a'),(.3,15,'a01c18','1c0c0c'),(.41,13,'300c0c','8a1c18'),(.52,12,'481210','8c8480'),(1,11,'20201f','4c524e')),quill('d8d0c8','2c3230',tip_at=.26,shaft='a8b0a8'),('7c1412','2a0808'),('7c1412','24100e'),('5c1210','2a1210'),beak='241f1e',eye_='c86018',ring='3a100c'))
    p.coat('cockatiel',**one('b4b4c4','4e4e60','d4d4de',rows((.16,17,'8c88a2','54506a'),(.29,15,'9c9cb0','5a5870'),(.41,13,'5c5c70','a4a4b0'),(.52,12,'5c6070','c8ccd4'),(1,11,'4c5058','b8bcc4')),quill('e6e6ec','5e646c',tip_at=.27,shaft='f0e4e8'),('b8b8c0','f4f4f4'),('8c8c90','5c5c60'),('e8341c','c0200f'),face='f4f4fa',beak='1a2034',eye_='38c8c8',ring='d8e8f0'))
    p.coat('senegal',**one('2c9a24','0f4410','2a9022',rows((.15,17,'258a20','0f4a12'),(.25,15,'3a6a28','1c2418'),(.39,13,'2c302c','5c605c'),(.52,12,'20241f','6c6c5c'),(1,11,'a8560c','dc8a14')),quill('3a3428','d07a12',tip_at=.24,shaft='e08a30'),('249020','3cb030'),('2a8a24','1c5c18'),('cc6a18','e88a24'),beak='28282c',eye_='e89018',ring='f07018'))
    p.coat('miniwing',**one('dcdcf0','8a88b8','e8ecf8',rows((.18,17,'f0f0f8','a8a0d0'),(.3,15,'e4e4f4','9088c4'),(.41,13,'8480b8','c4cce8'),(.52,12,'ccd8ec','7090c0'),(1,11,'101c54','1c3078'),fleck='3a3080'),quill('dcecf8','142868',tip_at=.26,shaft='3c58a0'),('dcdce8','ffffff'),('a8a8b8','7c7c90'),('4c4c94','2c2c70'),beak='2a2c48',eye_='4080d0',ring='c8d8f0'))
    def lines(c,o):
        o=shadeby(o,line(c,[(.02,.705,.45),(.05,.712,.4),(.088,.695,.35)],.007)*c.m('head','cheek'),.55);k=spot(c,(.018,.7,.485),.009)*c.m('beak');return shadeby(o,k,.7)
    p.over(lines);p.over(lambda c,o:tint(o,'f07a1c',spot(c,(.085,.63,.35),(.03,.04,.045))*c.m('head','cheek')*.9),['senegal']);p.over(lambda c,o:tint(o,'2a2874',sm(.6,.66,fbm(c.P*13,2))*c.m('coat','ruff','head')*.8),['miniwing'])
    deep(p,1.5);flying(p,.95,.6,36,-4,tail=('tail',));return p
def _horny(a):
    a=rgb(a);return lambda c:mix(a[None]*1.35,a[None]*.45,sm(.2,1,c.uv[:,1]))*(.75+.5*fbm(c.P*V(60,20,60)))[:,None]

def _raise(p,y):
    """the whole body moved up"""
    d=V(0,y,0);p.bones[1:]=[(n,q+d,k) for n,q,k in p.bones[1:]]
    for g in p.groups:
        for q in g['l']:
            for x in 'cab':
                if x in q:q[x]=q[x]+d
    for h in p.hard:h['v']=h['v']+d
@pet
def comp_hawkowl():
    p=Pet('comp_hawkowl',950);p.lift=dict.fromkeys(('wing','flight','tail','ruff','streamer','tuft'),1.25);_parrotbody(p);T=[(0,.43,-.27),(0,.24,-.42),(0,.06,-.54),(0,-.2,-.6)];p.chain('tail',T,'body')
    h0=len(p.hard);p.skin(.02,.7)
    p.ell('head','coat',(0,.65,.3),(.145,.135,.13));p.ell('head','face',(.05,.64,.385),(.07,.075,.06),both=True);p.ell('head','coat',(.05,.71,.375),(.065,.028,.05),(10,0,18),both=True);p.ell('head','face',(0,.59,.38),(.075,.05,.06))
    p.tube('head','beak',[(0,.672,.415),(0,.66,.475),(0,.61,.5),(0,.55,.48)],[.034,.044,.034,.004],8,smooth=2);p.tube('head','maw',[(0,.61,.41),(0,.58,.46)],[.034,.012],6,smooth=1);p.tube('head','beak',[(0,.585,.41),(0,.56,.45),(0,.555,.472)],[.034,.024,.008],7,smooth=1)
    p.ball('head','eye',(.055,.672,.38),(.03,.017,.014),look=(.42,.05,1),both=True,sit=.5,n=10)
    for i,(x,y,z,l) in enumerate(((.075,.83,.37,.018),(.12,.8,.36,.018),(.15,.75,.35,.016))):feather(p,'head','tuft',(.022+.01*i,.695,.445),(x*1.12,y+.03,z),.03,side=(1,-.6,0),bend=.03,both=True,step=(2,4),blunt=.2)
    for i,(x,y) in enumerate(((.13,.56),(.115,.51),(.09,.475),(.155,.6))):feather(p,'head','tuft',(.04+.012*(i%2),.645-.006*i,.44),(x*1.2,y-.035,.4),.03,side=(.6,.8,0),bend=-.035,both=True,step=(2,4),blunt=.2)
    grow(p,h0,(0,.62,.27),1.1,(0,-.02,.02));_ruff(p);_fluff(p);_shanks(p)
    for i,x in enumerate((-3,3,-2,2,-1,1,0)):
        k=abs(x);p.sheet('tail+','tail',[[(x*f+q*w,y+k*.012*(j>1)+k*.02*(j>2),z-.004*(3-k)) for q in(-1,0,1)] for j,(w,f,y,z) in enumerate(((.022,.014,.43,-.24),(.046,.045,.22,-.4),(.056,.08,0,-.52),(.018,.108,-.2,-.6)))],step=(2,5),thick=.014)
    for x,w,e in((.05,.018,-.56),(.085,.016,-.46)):p.sheet('tail+','streamer',[[(x*f+q*w*k,y,z) for q in(-1,0,1)] for k,f,y,z in((1,1,.4,-.3),(1,1.7,.18,-.47),(1,2.4,-.08,-.58),(.8,1.9,-.32,-.64),(.15,.4,e,-.62))],both=True,step=(2,8),thick=.01)
    wing(p,(.1,.59,.13),(.42,.64,.21),(.78,.6,.11),(.5,.58,.46),n=11,hand=8,reach=.86,least=.5,fw=.07,armr=(.05,.043,.034))
    a,d='34403e','0c1212';_raise(p,.56)
    p.coat('hawkowl',coat=plumage(a,d,n=13),breast=plumage('3c4846',d,n=11),face=plumage('2c3634','0c1010',n=17),ruff=quill('3a4644','1c2624',shaft='66746f'),beak=_beak2,maw='7c1c14',eye='f4f8f8',tuft=quill('e0e0dc','a8a8a4',shaft='ffffff'),leg=bands('4a6660','243430',9,.5,.2),claw=bone('8a8a84','141414'),tail=quill('2c3836','3c4a46',shaft='6c7c76',bars=('161e1c',7)),streamer=quill('8c8c88','e4e4e0',tip_at=.45,shaft='f4f4f4'),arm=plumage(a,d,n=16),wing=rows((.16,17,'3a4644','202a28'),(.29,15,'303a38','4a5854'),(.42,13,'222c2a','566460'),(1,11,'1e2624','36423e')),flight=quill('3c4a46','1e2826',tip_at=.35,shaft='56645e'))
    p.kind(eye='glow');deep(p,1.2);flying(p,1.0,.62,36,-4,wave_=lambda t:wave(t,'tail',3,5,.7,0));return p
def _beak2(c):
    v=c.uv[:,1];return mix(rgb('6c4420')[None],mix(rgb('e8c890')[None],rgb('4a2814')[None],sm(.6,1,v)),sm(0,.35,v))*(.8+.4*fbm(c.P*V(50,18,50)))[:,None]
@pet
def comp_tickbird():
    p=Pet('comp_tickbird',1700);p.lift=dict.fromkeys(('wing','flight','tail','ruff'),1.25);p.bone('body',(0,.5,0));p.bone('chest',(0,.54,.08),'body');p.bone('head',(0,.64,.2),'chest');p.bone('leg*',(.06,.4,.0),'body');p.bone('shin*',(.07,.3,.02),'leg*');T=[(0,.42,-.12),(0,.26,-.2),(0,.1,-.27),(0,-.16,-.31)];p.chain('tail',T,'body')
    p.skin(.028,1);p.ell('body','coat',(0,.49,.0),(.115,.145,.15),(-35,0,0));p.ell('chest','coat',(0,.55,.09),(.12,.125,.115));p.ell('chest','breast',(0,.49,.1),(.095,.11,.1));p.cap('body','coat',(0,.44,-.07),(0,.36,-.15),.085,.05);p.cap('chest','coat',(0,.6,.12),(0,.66,.21),.095,.082);p.cap('leg*','coat',(.055,.43,.02),(.075,.33,.04),.062,.042)
    p.skin(.012,.55);p.ell('head','face',(0,.685,.25),(.078,.08,.095));p.ell('head','face',(.035,.715,.3),(.036,.018,.05),(6,0,-16),both=True);p.ell('head','face',(0,.66,.29),(.055,.05,.06))
    p.tube('head','beak',[(0,.69,.3),(0,.694,.345),(0,.67,.385),(0,.628,.39),(0,.61,.38)],[.033,.034,.026,.012,.002],8,smooth=2);p.tube('head','beak',[(0,.645,.3),(0,.632,.345),(0,.632,.375)],[.03,.024,.006],7,smooth=1)
    p.ball('head','eye',(.045,.694,.28),(.017,.015,.01),look=(.75,.1,.66),both=True,sit=.55,n=10)
    for i in range(7):
        a=np.radians(-96+192*i/6);d=V(np.sin(a),np.cos(a),0);b=V(0,.665,.19)+d*.072;feather(p,'head','ruff',b,b+d*.075+V(0,.0,-.15),.045,side=np.cross(d,(0,0,1)),bend=.01,step=(2,3))
    for i in range(6):
        a=np.radians(-100+200*i/5);d=V(np.sin(a),np.cos(a),0);b=V(0,.59,.1)+d*.1;feather(p,'chest','ruff',b,b+d*.05+V(0,-.03,-.17),.055,side=np.cross(d,(0,0,1)),bend=.01,step=(2,2))
    for a,b in(((.06,.44,.13),(.1,.33,.05)),((.1,.46,.03),(.13,.33,-.03)),((.075,.38,-.02),(.1,.27,-.06))):feather(p,'body','ruff',a,b,.045,side=(.6,-.1,.6),step=(2,2),both=True)
    p.tube('shin*','leg',[(.075,.35,.05),(.08,.26,.07),(.08,.2,.06)],[.034,.03,.034],7,both=True,smooth=2);claws(p,'shin*',(.08,.2,.06),toe=.1,r=.027,talon=.06,curl=.35)
    for i,x in enumerate((-4,4,-3,3,-2,2,-1,1,0)):
        k=abs(x);p.sheet('tail+','tail',[[(x*f+q*w,y+k*k*.004*(j>1),z-.004*(4-k)-.01*k*(j>1)) for q in(-1,0,1)] for j,(w,f,y,z) in enumerate(((.02,.011,.42,-.1),(.036,.03,.24,-.18),(.042,.056,.02,-.26),(.015,.074,-.16,-.31)))],step=(2,4),thick=.014)
    wing(p,(.09,.6,.08),(.46,.64,.16),(.84,.6,.08),(.36,.42,.38),n=9,hand=6,reach=.52,least=.36,fw=.062,spread=(8,78),armr=(.05,.045,.036),deep=.2);_raise(p,.2)
    def one(a,d,face,wr,fl,tail,beak,leg,ruff,eye_):return dict(coat=plumage(a,d,n=11),breast=plumage(mix(rgb(a),rgb(d),.25),d,n=12),face=plumage(face[0],face[1],n=18),ruff=quill(*ruff,tip_at=.8),beak=_horny2(beak),eye=eye(eye_,size=.45,iris_at=.6),leg=bands(leg,mix(rgb(leg),V(.3,.12,.02),.45),10,.5,.25),claw=bone('5a4430','1c120c'),tail=quill(*tail),wing=wr,arm=plumage(ruff[0],d,n=14),flight=fl)
    p.coat('tickbird',**one('4a2610','1c0c04',('4c180c','1a0805'),rows((.2,14,'64381a','361a0a'),(.38,12,'5c3216','7c4c28'),(.56,10,'44210c','744622'),(1,9,'502a12','6c3e1e')),quill('5c3216','6c4020',tip_at=.5,shaft='8c5c34'),('5a3416','7c4c20'),'f0b01c','e09a20',('74441f','3a1c0a'),'e0901c'))
    p.coat('whitetickbird',**one('cfc0a2','8c7858',('e4d8c0','a89270'),rows((.2,14,'b8a484','8c7654'),(.38,12,'d4c6ac','a08a68'),(.56,10,'c4b494','e0d4bc'),(1,9,'ac9874','d8cab0')),quill('bcaa8a','dccfb6',tip_at=.5,shaft='a48c6c'),('b8a684','d8cbb2'),'f0b428','c08c34',('ece2d0','b8a484'),'f0a020'))
    deep(p,1.2);flying(p,.95,.6,30,-2,hang=(-4,-6),wave_=lambda t:wave(t,'tail',3,4,.6,0));return p
def _horny2(a):
    a=rgb(a);return lambda c:mix(a[None],a[None]*(.75,.5,.25),sm(.55,1,c.uv[:,1]))*(.8+.4*fbm(c.P*V(50,20,50)))[:,None]

@pet
def comp_phoenix():
    p=Pet('comp_phoenix',1050);p.ao=.5;p.bone('body',(0,.5,0));p.bone('chest',(0,.55,.08),'body');p.bone('head',(0,.66,.2),'chest');p.bone('leg*',(.07,.4,.0),'body');p.bone('shin*',(.08,.3,.02),'leg*');T=[(0,.42,-.14),(0,.24,-.25),(0,.04,-.34),(0,-.14,-.38)];p.chain('tail',T,'body')
    p.skin(.028,1);p.ell('body','coat',(0,.5,-.02),(.115,.125,.17),(-35,0,0));p.ell('chest','coat',(0,.56,.08),(.12,.125,.12));p.cap('body','coat',(0,.45,-.08),(0,.35,-.18),.09,.06);p.cap('chest','coat',(0,.6,.12),(0,.68,.21),.095,.085);p.cap('leg*','coat',(.06,.43,.0),(.08,.32,.04),.06,.036)
    p.skin(.012,.6);p.ell('head','face',(0,.71,.25),(.088,.088,.11));p.ell('head','face',(.04,.748,.31),(.036,.02,.055),(8,0,-14),both=True);p.ell('head','face',(0,.68,.3),(.065,.055,.07))
    p.tube('head','beak',[(0,.722,.3),(0,.735,.38),(0,.7,.47),(0,.63,.5),(0,.59,.495)],[.05,.05,.036,.016,.002],9,smooth=2);p.tube('head','beak2',[(0,.655,.3),(0,.635,.38),(0,.625,.44)],[.044,.034,.006],8,smooth=2)
    p.ball('head','eye',(.05,.722,.3),(.024,.02,.013),look=(.8,.1,.6),both=True,sit=.5,n=10)
    p.tube('chest','collar',[(.1*np.sin(a),.635+.03*np.cos(a),.165-.05*np.cos(a)) for a in np.linspace(0,2*PI,13)],.026,6,smooth=1,flat=.6,cap=False)
    for x,y,z,l in((0,.79,.3,.15),(.045,.785,.3,.16),(.08,.765,.27,.17),(.095,.73,.24,.17),(.09,.695,.21,.15),(.03,.79,.24,.17),(.07,.76,.2,.16)):
        for q in((1,-1) if x else(1,)):feather(p,'head','crown',(x*q*.7,y-.04,z),(x*q*2.1,y+l*.55,z-l*.95),.026,side=(1,0,.3) if x<.05 else(.2,.6,.5),bend=.02,step=(2,3),blunt=.05)
    for i in range(6):
        a=np.radians(-100+200*i/5);d=V(np.sin(a),np.cos(a),0);b=V(0,.58,.06)+d*.1;feather(p,'chest','shag',b,b+d*.05+V(0,-.05,-.2),.055,side=np.cross(d,(0,0,1)),bend=.01,step=(2,2),blunt=.1)
    p.tube('shin*','leg',[(.08,.33,.05),(.085,.25,.07),(.085,.2,.05)],[.03,.026,.03],7,both=True,smooth=2);claws(p,'shin*',(.085,.2,.05),toe=.095,r=.023,talon=.07,curl=.5)
    for i,x in enumerate((-4,4,-3,3,-2,2,-1,1,0)):
        k=abs(x);p.sheet('tail+','tail',[[(x*f+q*w,y+k*k*.012*(j>1)*(j-1)/2,z-.004*(4-k)) for q in(-1,0,1)] for j,(w,f,y,z) in enumerate(((.022,.012,.42,-.12),(.045,.036,.23,-.24),(.056,.072,.0,-.33),(.008,.105,-.26,-.38)))],step=(2,4),thick=.014)
    for x in(-1,0,1):p.sheet('tail+','shag',[[(x*f+q*w,y,z) for q in(-1,0,1)] for w,f,y,z in((.03,.02,.45,-.13),(.045,.05,.3,-.24),(.03,.06,.14,-.31),(.008,.065,.05,-.33))],step=(2,4),thick=.014)
    wing(p,(.09,.62,.08),(.44,.66,.17),(.76,.62,.09),(.38,.44,.4),n=10,hand=7,reach=.6,least=.42,fw=.066,spread=(6,76),armr=(.05,.06,.045),deep=.2)
    feather(p,'wing1*','spur',(.45,.66,.17),(.45,.7,.3),.05,side=(1,0,0),both=True,step=(2,3),blunt=.02);feather(p,'hand*','spur',(.76,.62,.1),(.84,.65,.2),.04,side=(1,0,-.5),both=True,step=(2,3),blunt=.02)
    for x,z,h,a in((.05,.1,.42,.5),(-.07,-.02,.5,-.35),(.09,-.14,.36,.2),(0,-.08,.56,1.4)):
        d=V(np.cos(a),0,np.sin(a));p.sheet('body','lick',[[tuple(V(x,.58,z)+d*.15*q*w+V(q*q*0+.03*np.sin(y*14+x*30),y*h,-y*.12)) for q in(-1,0,1)] for y,w in((0,.7),(.35,1.1),(.7,.8),(1,.3))],step=(2,5),thick=.004)
    p.ball('body','aura',(0,.62,-.02),(.5,.5,.5),n=12);_raise(p,.24)
    hot=lambda c:mix(mix(rgb('ffee50')[None],rgb('ffc820')[None],sm(.35,.7,fbm(c.P*V(30,9,18),2))),rgb('ff6a08')[None],sm(.5,.64,cells(c.P*V(16,9,11),'near'))*.35)
    def band(c):v,u=c.uv[:,1],c.uv[:,0];z=abs((v*5)%1-.5)*2;return mix(mix(rgb('d8301c')[None],rgb('f0705c')[None],fbm(c.P*22)),rgb('6c1048')[None],sm(.16,.07,abs(z-(.5+.42*np.sin(u*2*PI)))))
    p.coat('phoenix',coat=hot,face=lambda c:mix(rgb('ffc828')[None],rgb('f87010')[None],sm(.3,.7,fbm(c.P*V(34,34,14),2))),beak=lambda c:mix(rgb('b82410')[None],rgb('701008')[None],sm(.4,1,c.uv[:,1]))*(.75+.5*fbm(c.P*26))[:,None],beak2=_grad('ffd840','f08018'),eye='fafff4',collar=band,crown=_grad('ffa010','d81c08',.35),shag=_grad('fff060','ff8c08',.7),leg=bands('e84418','ff9828',8,.5,.2),claw=_grad('b0200c','5c0a10'),tail=_flame,wing=rows((.12,12,'c03818','f09848'),(.36,12,'ff9418','ffd040'),(1,10,'f86008','ffbc28'),edge=.62),flight=quill('f86c08','ffc438',tip_at=.55,shaft='ffd040'),arm=band,spur=_grad('d83018','8c1030',.6),aura='a08038',lick=fade(_grad('ffc060','e88030'),side=.7,tip=.45))
    p.kind(**dict.fromkeys(('coat','face','beak','beak2','eye','crown','shag','leg','claw','tail','wing','flight','arm','spur','collar'),'glow'),aura='halo',lick='light');deep(p,1.6,.15);flying(p,1.0,.62,32,0,hang=(-3,-7),wave_=lambda t:wave(t,'tail',3,5,.6,0));return p
def barbs(a,b,n,streak=1.):
    """a soft fan of `n` feathers, streaked along them and dirtied, as an old wing is"""
    a,b=rgb(a),rgb(b)
    def f(c):
        u,v=c.uv.T;g=abs((u*n)%1-.5)*2;m=fbm(np.stack([u*n*3.1,v*2.2,u*0],-1),3);k=fbm(c.P*9+4,2);o=mix(a[None],b[None],clip(sm(.36,.68,m)*streak*.7+sm(.45,.7,k)*.45,0,1));return mix(o,b[None]*.45,sm(.84,1,g)*sm(.05,.4,v)*.75)
    return f
def _grad(a,b,at=.5,w=.35):a,b=rgb(a),rgb(b);return lambda c:mix(a[None],b[None],sm(at-w,at+w,c.uv[:,1]+.2*(fbm(c.P*20)-.5)))*(1-.35*sm(.5,1,abs(c.uv[:,0]*2-1)))[:,None]
def _flame(c):
    u,v=abs(c.uv[:,0]*2-1),c.uv[:,1];o=mix(mix(rgb('ffec50')[None],rgb('ff980c')[None],sm(.2,.5,v+u*.12)),rgb('dc2c08')[None],sm(.55,.75,v+u*.1));return mix(mix(o,rgb('6c0808')[None],sm(.72,1,u)*.7),rgb('ffc030')[None],sm(.14,.03,u)*sm(1,.8,v)*.9)
@pet
def comp_chicken():
    p=Pet('comp_chicken',2300);p.lift=dict.fromkeys(('tail','wing'),.9);p.bone('body',(0,.4,-.05));p.bone('neck',(0,.56,.08),'body');p.bone('head',(0,.84,.15),'neck');p.bone('leg*',(.11,.24,-.09),'body');p.bone('foot*',(.11,.06,-.09),'leg*');p.bone('tail',(0,.55,-.34),'body');p.bone('wing*',(.2,.56,.02),'body')
    p.skin(.045,1);p.ell('body','coat',(0,.44,-.03),(.215,.17,.26),(-12,0,0));p.ell('body','coat',(0,.5,.12),(.225,.15,.145));p.cap('neck','coat',(0,.52,.07),(0,.8,.13),.2,.105);p.cap('body','coat',(0,.46,-.18),(0,.55,-.37),.15,.085);p.cap('leg*','coat',(.085,.36,-.04),(.1,.19,-.08),.13,.075)
    h0=len(p.hard);p.skin(.015,.5);p.ell('head','neckf',(0,.82,.16),(.098,.115,.115));p.ell('head','neckf',(0,.73,.14),(.1,.08,.1));p.ell('head','face',(.045,.8,.24),(.06,.068,.062),both=True);p.ell('head','face',(.055,.845,.25),(.04,.022,.045),(6,0,-14),both=True)
    p.tube('head','beak',[(0,.815,.27),(0,.82,.33),(0,.79,.39),(0,.762,.405)],[.05,.047,.024,.003],8,smooth=2);p.tube('head','beak',[(0,.77,.28),(0,.758,.33),(0,.755,.365)],[.04,.03,.005],7,smooth=1)
    p.plate('head','comb',[(-.13,-.03),(.06,-.03),(.075,.03),(.1,.075),(.062,.065),(.05,.115),(.022,.08),(-.002,.14),(-.028,.085),(-.062,.13),(-.075,.075),(-.115,.095),(-.11,.045),(-.15,.045)],(0,.925,.2),(0,90,0),.036,bevel=.35)
    for x,y,z,l,w,m in((.07,.775,.27,.2,.04,'lobe'),):p.tube('head',m,[(x,y,z),(x*1.25,y-l*.45,z+.01),(x*1.4,y-l*.85,z+.005),(x*1.42,y-l,z)],[w*.45,w*.75,w,w*.3],7,both=True,flat=.45,up=(1,0,0),smooth=2)
    p.ball('head','eye',(.06,.822,.25),(.024,.024,.014),look=(.85,.08,.5),both=True,sit=.55,n=10)
    grow(p,h0,(0,.78,.17),.9,(0,.075,-.01));p.tube('leg*','leg',[(.1,.2,-.08),(.1,.11,-.09),(.1,.03,-.085)],[.03,.027,.032],7,both=True,smooth=2)
    for a,l,w in((-30,.23,.04),(0,.3,.044),(30,.23,.04),(180,.13,.03)):
        d=V(np.sin(np.radians(a)),0,np.cos(np.radians(a)));b=V(.1,.022,-.085);p.tube('foot*','leg',[tuple(b),tuple(b+d*l*.5+V(0,.004,0)),tuple(b+d*l*.8-V(0,.006,0))],[w*.8,w*.8,w*.6],6,both=True,smooth=1,flat=.6,up=(0,1,0));p.tube('foot*','claw',[tuple(b+d*l*.76),tuple(b+d*l*.92-V(0,.004,0)),tuple(b+d*(l+.03)-V(0,.018,0))],[w*.52,w*.36,.002],5,both=True,smooth=1,cap=False)
    fanat=lambda t,q,k,y=0:(np.sin(t)*q*.98,.56+y+np.cos(t)*q*.98,-.33-k*q)
    A=np.radians(np.linspace(-118,118,9))
    p.sheet('tail','tail',[[fanat(t,q,.55) for t in A] for q in(.03,.16,.3,.42)],step=(27,5),rim=lambda u:.92+.08*np.sin(u*9*2*PI-PI/2)-.05*(int(u*18)%2),thick=.03);p.sheet('tail','tail',[[fanat(t*.8,q,.35,.0) for t in A] for q in(.03,.12,.2,.27)],step=(18,4),rim=zig(9,.16),thick=.03)
    for k,(y,l,w) in enumerate(((0,1,1),(.035,.72,.8),(.06,.45,.6))):
        p.sheet('wing*','wing',[[(.215+.035*q*k*.5+.012*k,.6-.17*q*w+y,.1-.02*q) for q in(0,.5,1)],[(.27+.012*k,.63-.19*q*w+y,-.1*l) for q in(0,.5,1)],[(.29+.012*k,.68-.17*q*w+y,-.32*l) for q in(0,.5,1)],[(.3,.77-.1*q*w+y*.5,-.56*l) for q in(0,.5,1)]],both=True,step=(8,5),rim=lambda u:(1-.3*u)*(1-.09*(int(round(u*8))%2)),thick=.03,bulge=.03)
    def one(a,b,low,tail,neck):
        def body(c):w=mix(rgb(a)[None]*(.84+.3*fbm(c.P*V(16,5,16),2))[:,None],plumage(a,b,n=10)(c),.4);m=fbm(c.P*V(9,5,9),3);return mix(w,rgb(low)[None]*(.75+.5*m)[:,None],sm(.68,.24,c.P[:,1]+.4*(m-.5))*.85)
        return dict(coat=body,neckf=lambda c:rgb(neck)[None]*(.78+.4*fbm(c.P*V(40,8,40),2))[:,None],face=lambda c:mix(rgb('c8301a')[None],rgb('6c1408')[None],sm(.4,.7,fbm(c.P*26,2))),tail=barbs(tail[0],tail[1],9),wing=barbs(tail[0],mix(rgb(tail[1]),rgb(b),.4),5)) 
    red=dict(beak=_grad('f0dca0','a88c48',.75),comb=lambda c:mix(rgb('e8321a')[None],rgb('8c140c')[None],sm(.4,.7,fbm(c.P*V(18,8,18))))*(1+.3*sm(.96,1.04,c.P[:,1]))[:,None],lobe=_grad('c03414','f08a1c'),eye=eye('601408',white='200806',size=.55,iris_at=.7),leg=bands('d08838','985018',11,.45,.25),claw=_grad('f0dcb0','8c6438'))
    p.coat('westfallchicken',**red,**one('e6dfd0','b0a08a','8c6c50',('dedccf','a09c8c','ffffff'),'ebe5d8'));p.coat('anconachicken',**one('6c6a6c','2a2a2c','2c2a2a',('7a7a7c','3c3c40','b4b4b4'),'a4a4a4'))
    def lines(c,o):o=shadeby(o,line(c,[(.027,.921,.304),(.054,.929,.277),(.09,.914,.223)],.009)*c.m('face','neckf'),.6);return shadeby(o,line(c,[(.011,.86,.367),(.036,.857,.295),(.05,.853,.25)],.006)*c.m('beak'),.7)
    p.over(lines);deep(p,1.2)
    def idle(t):
        k=sm(.55,.9,S(t-1.2));return dict(neck=(4*S(t)+46*k,8*S(2*t)*(1-k),0),head=(28*k+10*S(6*t)*k,16*S(2*t+.6)*(1-k),6*S(3*t)*(1-k)),body=(12*k,0,0),tail=(4*S(2*t),0,0),**{'leg*':(-12*k,0,0),'wing*':lambda s:(0,s*-3*S(2*t),0)})
    p.clip('Idle',4.2,idle,48)
    p.clip('Run',.5,lambda t:both(walk2(t,arm=None,amp=34),{'foot*':lambda s:(-26*S(t+(0 if s>0 else PI))+(22*max(0,K(t+(0 if s>0 else PI)))),0,0),'root':(0,0,3*S(t),0,.02+.02*abs(S(t)),0),'neck':(8*S(2*t),0,0),'head':(-8*S(2*t),0,0),'tail':(6*S(2*t),0,0),'wing*':lambda s:(0,s*(-14-8*S(2*t)),s*(10+8*S(2*t)))}));grounded(p);return p
@pet
def comp_turkey():
    p=Pet('comp_turkey',1620);p.lift=dict.fromkeys(('tail','wing'),.8);p.bone('body',(0,.42,0));p.bone('neck',(0,.6,.18),'body');p.bone('head',(0,.76,.23),'neck');p.bone('leg*',(.1,.24,-.03),'body');p.bone('foot*',(.1,.05,-.05),'leg*');p.bone('tail',(0,.56,-.24),'body');p.bone('wing*',(.22,.58,.08),'body')
    p.skin(.045,1);p.ell('body','coat',(0,.46,-.02),(.235,.21,.275),(-10,0,0));p.ell('body','breast',(0,.47,.14),(.195,.2,.15));p.ell('body','coat',(0,.4,0),(.2,.15,.19));p.cap('neck','breast',(0,.56,.14),(0,.68,.21),.13,.075);p.cap('neck','neckf',(0,.66,.2),(0,.75,.225),.082,.058);p.cap('leg*','coat',(.1,.32,-.02),(.105,.2,-.035),.12,.06);p.ell('body','coat',(.13,.55,0),(.1,.09,.16),both=True)
    p.skin(.012,.45);p.ell('head','face',(0,.8,.245),(.068,.075,.08));p.ell('head','face',(0,.785,.29),(.045,.048,.05));p.ell('head','throat',(0,.735,.25),(.055,.05,.055));p.ell('head','face',(.035,.828,.28),(.024,.014,.035),(6,0,-10),both=True)
    p.tube('head','beak',[(0,.805,.32),(0,.808,.36),(0,.785,.4),(0,.762,.41)],[.034,.031,.017,.002],8,smooth=2);p.tube('head','beak',[(0,.772,.31),(0,.762,.35),(0,.758,.378)],[.028,.021,.004],7,smooth=1);p.ball('head','eye',(.04,.808,.28),(.016,.016,.01),look=(.85,.1,.5),both=True,sit=.5,n=10)
    p.tube('head','snood',[(.022,.77,.33),(.05,.72,.345),(.078,.64,.335),(.09,.57,.32)],[.01,.011,.012,.003],7,both=True,smooth=2,flat=.7);p.tube('head','snood2',[(.05,.755,.27),(.075,.69,.275),(.082,.63,.27),(.08,.6,.265)],[.018,.03,.034,.012],7,both=True,flat=.5,up=(1,0,0),smooth=2)
    for y,z,x in((.725,.305,.022),(.7,.295,.0),(.74,.28,.045)):p.ball('head','snood',(x,y,z),(.022,.026,.02),n=8,both=x>0)
    _raise(p,.055)
    p.tube('leg*','leg',[(.105,.27,-.035),(.108,.12,-.055),(.108,.035,-.045)],[.027,.022,.027],7,both=True,smooth=2)
    for a,l,w in((-32,.13,.022),(0,.17,.025),(32,.13,.022),(180,.09,.02)):
        d=V(np.sin(np.radians(a)),0,np.cos(np.radians(a)));b=V(.108,.019,-.045);p.tube('foot*','leg',[tuple(b),tuple(b+d*l*.5+V(0,.003,0)),tuple(b+d*l*.8-V(0,.004,0))],[w*.85,w*.85,w*.6],6,both=True,smooth=1,flat=.7,up=(0,1,0));p.tube('foot*','claw',[tuple(b+d*l*.76),tuple(b+d*(l+.03)-V(0,.014,0))],[w*.5,.002],5,both=True,smooth=2,cap=False)
    A=np.radians(np.linspace(-128,128,11));F=lambda t,q,k:(np.sin(t)*q*.95,.6+np.cos(t)*q,-.25-k*q+.05*np.cos(t)*q)
    p.sheet('tail','tail',[[F(t,q,.45) for t in A] for q in(.03,.15,.27,.385)],step=(34,6),rim=lambda u:1-.045*(1-abs(np.sin(u*17*PI))) ,thick=.03);p.sheet('tail','tail2',[[F(t*.75,q,.0) for t in A] for q in(.02,.08,.16,.22)],step=(18,3),rim=zig(9,.2),thick=.025)
    p.sheet('wing*','cover',[[(.235,.6,.17),(.27,.62,.04),(.265,.6,-.12),(.2,.57,-.26)],[(.275,.52,.17),(.325,.53,.03),(.315,.5,-.15),(.24,.48,-.3)],[(.285,.42,.14),(.34,.42,.0),(.33,.38,-.18),(.27,.38,-.34)]],both=True,step=(14,4),rim=zig(7,.14),thick=.05,bulge=.02)
    p.sheet('wing*','wing',[[(.25,.49,.13),(.3,.49,.0),(.295,.46,-.16),(.24,.46,-.29)],[(.29,.36,.08),(.335,.35,-.06),(.325,.32,-.22),(.28,.34,-.37)],[(.325,.2,.02),(.365,.16,-.14),(.365,.15,-.32),(.33,.2,-.5)]],both=True,step=(16,5),rim=zig(8,.035),thick=.03)
    def rim(c):
        u,v=c.uv[:,0],c.uv[:,1];o=barbs('4c4a4a','121010',17)(c);w=v+.03*np.sin(u*17*2*PI);o=mix(o,rgb('6c3414')[None],sm(.77,.83,w));o=mix(o,rgb('946030')[None]*(.8+.4*fbm(np.stack([u*60,v*8,u*0],-1),2))[:,None],sm(.84,.9,w));return mix(o,rgb('c09a60')[None],sm(.93,.97,w))
    def bar(c):
        u,v=c.uv[:,0]*8,c.uv[:,1];g=abs(u%1-.5)*2;o=mix(rgb('d0d0d4')[None],rgb('121214')[None],sm(-.1,.4,np.sin(v*7*2*PI+g*.5+fbm(c.P*14)*2.5)));return mix(o,rgb('101010')[None],np.maximum(sm(.82,.96,g),sm(.12,.02,v)))
    bl=lambda c:mix(plumage('2a2a2c','0a0a0b',n=9)(c),rgb('6c6c72')[None],sm(.55,.72,fbm(c.P*V(26,7,12),2))*.55)
    p.coat('plumpturkey',coat=bl,breast=sized(lambda c:mix(bl(c),scales('5e6228','14140a',n=44,lit=.4)(c),sm(.15,.1,abs(c.P[:,0]))*sm(.3,.38,c.P[:,1])*sm(.72,.64,c.P[:,1])*sm(.1,.2,c.P[:,2])),(0,0,0),1,(0,.055,0)),neckf=scales('2a2a2e','0a0a0a',n=26),throat=skinned('c84030','6c1810',pores=40),face=lambda c:mix(rgb('3c84b4')[None],rgb('1a4870')[None],sm(.4,.65,fbm(c.P*34,2))),beak=_grad('f0d880','c09030',.7),snood=_grad('d82c14','ec6018',.7),snood2=_grad('d83c18','f08018'),eye=eye('201008',size=.6),leg=bands('dc8838','a05820',11,.45,.25),claw=_grad('f4d8a0','a87848'),tail=rim,tail2=barbs('3c3838','141212',9),cover=barbs('54545a','141416',7),wing=bar)
    p.over(sized(lambda c,o:shadeby(o,line(c,[(.008,.778,.41),(.025,.782,.35),(.035,.785,.31)],.005)*c.m('beak'),.7),(0,0,0),1,(0,.055,0)));deep(p,1.15)
    def idle(t):
        g=sm(.3,.9,S(t));return dict(body=(-4*g,0,1.5*S(2*t)),neck=(5*S(2*t)-8*g,6*S(t+.5),0),head=(8*g+5*S(8*t)*g,20*S(2*t),5*S(3*t)),tail=(-3+7*g+1.5*S(12*t)*g,0,0),**{'wing*':lambda s:(0,0,s*(5*g+2*S(12*t)*g)),'leg*':(4*g,0,-1.5*S(2*t))})
    p.clip('Idle',4.6,idle,60)
    p.clip('Run',.56,lambda t:both(walk2(t,arm=None,amp=30),{'foot*':lambda s:(-24*S(t+(0 if s>0 else PI))+(20*max(0,K(t+(0 if s>0 else PI)))),0,0),'root':(0,0,4*S(t),0,.012+.018*abs(S(t)),0),'neck':(9*S(2*t),0,0),'head':(-9*S(2*t),0,0),'tail':(5*S(2*t),0,3*S(t)),'wing*':lambda s:(0,0,s*(6+5*S(2*t)))}));grounded(p);return p

@pet
def comp_penguin():
    p=Pet('comp_penguin',2700);p.lift=dict.fromkeys(('plume','tail'),.7);p.bone('body',(0,.3,-.02));p.bone('chest',(0,.5,.0),'body');p.bone('head',(0,.72,.06),'chest');p.bone('jaw',(0,.8,.16),'head');p.bone('wing*',(.19,.6,-.0),'chest');p.bone('wingt*',(.29,.36,-.02),'wing*');p.bone('leg*',(.12,.14,.0));T=[(0,.14,-.26),(0,.07,-.38),(0,.05,-.5),(0,.1,-.6)];p.chain('tail',T,'body')
    p.skin(.035,1);p.ell('body','coat',(0,.31,-.03),(.265,.255,.275));p.ell('body','coat',(0,.29,.05),(.24,.235,.23));p.ell('chest','coat',(0,.5,-.01),(.215,.19,.21));p.cap('chest','coat',(0,.56,.0),(0,.72,.06),.17,.115);p.cap('body','coat',(0,.24,-.16),(0,.1,-.33),.15,.06);p.ell('leg*','thigh',(.125,.13,.03),(.125,.11,.14))
    h0=len(p.hard);p.skin(.014,.62);p.ell('head','head',(0,.86,.09),(.125,.13,.14));p.ell('head','head',(0,.79,.06),(.13,.1,.13));p.ell('head','head',(0,.89,-.02),(.105,.09,.11));p.ell('head','head',(.06,.95,.14),(.05,.028,.07),(10,0,-20),both=True);p.ell('head','head',(0,.76,.15),(.095,.07,.08))
    p.ell('head','beak',(0,.9,.21),(.06,.05,.08),(14,0,0));p.ell('head','beak',(0,.872,.272),(.088,.04,.055),(-6,0,0));p.ell('head','beak',(0,.862,.318),(.055,.036,.03));p.ell('head','beak',(.075,.86,.25),(.026,.022,.04),both=True);p.brick('head','maw',(0,.822,.27),(.074,.022,.09),(10,0,0),soft=.015,cut=True)
    p.skin(.012,.16);p.ell('jaw','beak',(0,.79,.245),(.066,.027,.075),(-12,0,0));p.ell('jaw','beak',(0,.77,.215),(.06,.045,.055))
    p.ell('jaw','maw',(0,.812,.255),(.052,.016,.055),(-8,0,0))
    p.ball('head','eye',(.085,.905,.15),(.055,.055,.03),look=(.9,.06,.42),both=True,sit=.62,n=16)
    P=lambda a,m,b,w,sd=(0,1,.2),mm='plume':p.sheet('head',mm,[[tuple(V(*q)+V(*sd)*k*ww) for k in(-1,0,1)] for q,ww in((a,w*.7),(m,w),((V(*m)*.45+V(*b)*.55),w*.75),(b,.004))],both=True,step=(2,6),thick=.035)
    P((.075,.97,.08),(.09,.99,-.1),(.1,.955,-.33),.05);P((.105,.93,.04),(.14,.93,-.12),(.17,.86,-.3),.055,(.2,1,.1),'plume2');P((.11,.87,.0),(.13,.85,-.12),(.13,.76,-.27),.05);P((.115,.93,.09),(.155,.86,.03),(.18,.75,-.07),.04,(.1,.6,.8),'plume2')
    P((.115,.86,.13),(.15,.72,.17),(.125,.5,.22),.042,(.15,.1,1),'plume2');P((.12,.88,.09),(.155,.79,.09),(.16,.68,.08),.032,(.1,.1,1),'plume2')
    Z=((0,.74,.05),1.13,(0,-.01,0));grow(p,h0,*Z,skins=2);p.skin(.02,.4);p.cap('wing*','wing',(.18,.6,-.01),(.26,.46,-.03),.075,.08,flat=(.85,.35,0,.5));p.cap('wing*','wing',(.26,.46,-.03),(.31,.33,-.05),.08,.062,flat=(.85,.35,0,.45));p.cap('wingt*','wing',(.31,.33,-.05),(.35,.27,-.1),.058,.03,flat=(.7,.6,0,.45))
    for z in(.0,.045):p.cap('wingt*','wing',(.32,.32,-.04-z),(.365,.285,-.12-z),.028,.012)
    for i,(x,z,h) in enumerate(((0,-.68,.16),(.11,-.63,.12),(.2,-.52,.1))):
        n=1 if not i else 0
        p.sheet('tail+','tail',[[(x*f+q*w,y,zz) for q in(-1,0,1)] for f,w,y,zz in((.45,.05,.15,-.28),(.7,.04,.075,-.4),(.85,.022,.04,-.38+z*.18),(1.1,.075,.05+h*.4,z+.06),(1.25,.004,h,z))],both=not n,step=(2,8),thick=.03)
    p.skin(.012,.2)
    for x,a in((.13,0),(.075,-10),(.19,14)):
        d=nrm(V(np.sin(np.radians(a)),0,1));p.cap('leg*','foot',(.13+(x-.13)*.3,.045,.02),tuple(V(x,.034,.03)+d*.13),.045,.034,both=False);p.tube('leg*','claw',[tuple(V(x,.045,.03)+d*.145),tuple(V(x,.04,.03)+d*.19),tuple(V(x,.006,.03)+d*.215)],[.02,.016,.002],6,both=True,smooth=2,cap=False)
    def body(back,mid,white,shade,hood):
        B,W=plumage(back,mid,n=8),plumage(white,shade,n=8)
        def f(c):
            q=c.P;e=((q[:,0])/(.225+.05*(fbm(q*V(12,16,12),2)-.5)))**2+((q[:,1]-.3)/.36)**2;w=sm(1.1,.86,e)*sm(.0,.05,q[:,2]);o=mix(B(c)*(1-.3*sm(.35,.1,q[:,1]))[:,None],W(c)*(1-.28*sm(.42,.12,q[:,1]))[:,None],w);return mix(o,rgb(hood)[None]*(.7+.5*fbm(q*V(20,12,20)))[:,None],sm(.6,.68,q[:,1])*(1-w))
        return f
    teal=eye('18a0a4','061416',white='f0f0f0',size=.46,iris_at=.74,rim='141414');G=lambda a,b,at=.4:_grad(a,b,at)
    base=dict(beak=lambda c:mix(rgb('b86820')[None],rgb('703010')[None],sm(.35,.7,fbm(c.P*V(14,14,8),2))*.8+.0*c.P[:,0]),maw='5c0c08',eye=teal,foot=skinned('3a2c30','14101a'),claw=bone('4a3438','120c0e'),wing=plumage('363340','14131c',n=11),tail=_grad('1c1a20','a48c1c',.62,.16))
    p.coat('pengu',**base,coat=body('2c2a34','100f18','d0cec8','84809c','2e2a28'),thigh=plumage('b8b8cc','6c6c88',n=12),head=sized(lambda c:mix(mix(rgb('3a3230')[None],rgb('1c1716')[None],sm(.3,.7,fbm(c.P*V(30,8,30)))),rgb('7c8478')[None],sm(.88,.96,c.P[:,1])*sm(-.02,.1,c.P[:,2])*.9),*Z),plume=_grad('3c2614','6a501c',.6),plume2=_grad('3c2c18','b09018',.4))
    p.coat('mrchilly',**{**base,'wing':plumage('453d32','1a1511',n=11),'beak':lambda c:mix(rgb('c88a30')[None],rgb('7c4a14')[None],sm(.35,.7,fbm(c.P*V(14,14,8),2))*.8)},coat=body('40382c','17130e','cfc6ae','7c7460','2c2523'),thigh=plumage('a8a294','5c564c',n=12),head=sized(lambda c:mix(mix(rgb('362c2a')[None],rgb('181210')[None],sm(.3,.7,fbm(c.P*V(30,8,30)))),rgb('d0c6ac')[None]*(.8+.35*fbm(c.P*V(30,12,20),2))[:,None],np.maximum(sm(-.01,.08,c.P[:,2]+.06*(fbm(c.P*20)-.5))*sm(.74,.79,c.P[:,1]+.1*c.P[:,0]),0)*(1-sm(.03,.015,abs(c.P[:,0]))*sm(.93,.95,c.P[:,1]))),*Z),plume=_grad('3c2c22','80604a',.6),plume2=_grad('5c4a3a','94785c',.5)) 
    def lines(c,o):
        o=shadeby(o,line(c,[(.022,.905,.3),(.03,.915,.27)],.009)*c.m('beak'),.85);o=shadeby(o,line(c,[(0,.86,.36),(.05,.86,.34),(.085,.853,.28),(.1,.85,.21)],.005)*c.m('beak'),.35);return shadeby(o,line(c,[(.05,.955,.21),(.1,.97,.17),(.13,.94,.1)],.009)*c.m('head'),.6)
    p.over(sized(lines,*Z));deep(p,1.2,-.05)
    def idle(t):
        g=sm(.5,.95,S(t));return both(dict(body=(1.5*S(2*t),0,2.5*S(t)),head=(-5+6*S(2*t),16*S(t+.8),7*S(t)),jaw=(3+9*g*max(0,S(9*t)),0,0)),{'wing*':lambda s:(0,s*4*S(2*t),s*(6+3*S(2*t)+26*g*(.6+.4*S(8*t)))),'wingt*':lambda s:(0,0,s*(4+10*g*S(8*t-.7)))},wave(t,'tail',3,6,.6),wave(2*t,'tail',3,3,.5,0))
    p.clip('Idle',4.4,idle,60)
    p.clip('Run',.66,lambda t:both({'root':(0,5*S(t),9*S(t),0,.01+.02*abs(K(t)),0),'leg*':lambda s:(-22*S(t+(0 if s>0 else PI))-8,0,0,0,.05*max(0,K(t+(0 if s>0 else PI))),0),'head':(4*S(2*t),-5*S(t),-6*S(t)),'wing*':lambda s:(0,0,s*(26+9*S(2*t))),'wingt*':lambda s:(0,0,s*(12+9*S(2*t-.8))),'jaw':(6+4*S(2*t),0,0)},wave(t,'tail',3,11,.6)));grounded(p);return p
@pet
def comp_egbert():
    p=Pet('comp_egbert',3000);p.lift=dict.fromkeys(('plume',),1.);p.bone('body',(0,.42,0));p.bone('neck',(0,.52,.2),'body');p.bone('neck2',(0,.64,.28),'neck');p.bone('head',(0,.83,.265),'neck2');p.bone('jaw',(0,.83,.39),'head');p.bone('leg*',(.17,.38,-.05),'body');p.bone('foot*',(.27,.13,-.06),'leg*');p.bone('tail',(0,.52,-.2),'body')
    p.skin(.012,.9);p.ell('body','shell',(0,.38,.0),(.205,.255,.225),(14,0,0));p.ell('body','shell',(0,.47,.05),(.165,.18,.175),(14,0,0));p.ell('body','hole',(0,.605,.2),(.085,.1,.075),(20,0,0),cut=True)
    p.skin(.015,.5);p.cap('neck','neck',(0,.48,.16),(0,.6,.27),.045,.036);p.cap('neck2','neck',(0,.6,.27),(0,.81,.29),.036,.045)
    h0=len(p.hard);p.skin(.016,.85);p.ell('head','head',(0,.79,.22),(.165,.115,.16),(-6,0,0));p.ell('head','head',(0,.78,.12),(.14,.09,.11));p.ell('head','lid',(.085,.89,.215),(.078,.07,.08),(0,0,-12),both=True)
    p.skin(.018,1.);p.ell('head','beak',(0,.83,.42),(.14,.085,.11),(6,0,0));p.ell('head','beak',(0,.845,.53),(.125,.085,.1),(14,0,0));p.ell('head','beak',(0,.785,.605),(.11,.085,.045),(14,0,0));p.ell('head','beak',(.09,.775,.43),(.045,.03,.09),both=True);p.brick('head','maw',(0,.74,.5),(.125,.03,.15),(-4,0,0),soft=.015,cut=True)
    p.skin(.014,.45);p.ell('jaw','beak',(0,.72,.44),(.115,.04,.1),(6,0,0));p.ell('jaw','beak',(0,.715,.52),(.095,.03,.07),(8,0,0));p.ell('jaw','tongue',(0,.748,.49),(.07,.018,.09),(6,0,0))
    p.tube('head','cuff',[(.158*np.sin(a),.79+.115*np.cos(a),.335-.03*np.cos(a)) for a in np.linspace(0,2*PI,17)],.03,7,smooth=1,flat=.8,cap=False)
    Z=((0,.76,.25),.92,(0,.075,.015));grow(p,h0,*Z,skins=3);p.skin(.018,.9);p.ell('leg*','feather',(.2,.35,-.05),(.075,.12,.105),(0,0,-10));p.cap('leg*','feather',(.215,.33,-.06),(.255,.2,-.09),.075,.04);p.cap('foot*','foot',(.262,.2,-.09),(.285,.07,-.05),.034,.045)
    for x,z,q in((.285,.36,.056),(.215,.24,.05),(.375,.26,.05)):p.cap('foot*','foot',(.29,.058,-.02),(x,.052,z*.62),.058,q);p.cap('foot*','foot',(x,.05,z*.62),(x+(x-.285)*.15,.022,z),q,.02)
    p.cap('foot*','foot',(.285,.055,-.02),(.3,.03,-.17),.05,.025)
    for i in range(9):
        a=i/9*2*PI+.2;b=V(.088*np.sin(a),.612+.03*np.cos(a),.2-.085*np.cos(a));n=nrm(V(np.sin(a),.75,-np.cos(a)*.7+.25));t_=np.cross(n,nrm(b-V(0,.61,.2)));t_=nrm(V(np.cos(a),0,np.sin(a)));w=.026+.012*(i%3);b=b-n*.022
        p.sheet('body','shell2',[[tuple(b-t_*w),tuple(b),tuple(b+t_*w)],[tuple(b-t_*w*.5+n*.04),tuple(b+n*.045),tuple(b+t_*w*.55+n*.04)],[tuple(b+n*(.055+.022*(i%2))+t_*.006)]*3],step=(2,3),thick=.02)
    for a,l,b in((-34,.3,(0,.53,-.2)),(-10,.36,(0,.545,-.19)),(14,.34,(0,.54,-.2)),(38,.27,(0,.52,-.2))):
        a=np.radians(a);d=nrm(V(np.sin(a),.34+.25*np.cos(a),-.9));feather(p,'tail','plume',tuple(V(*b)-d*.05),tuple(V(*b)+d*l),.036,side=(np.cos(a),0,np.sin(a)),bend=-.02,step=(4,6),thick=.018,blunt=.4)
    h0=len(p.hard)
    for x,y,dx,dy,l in((0,.86,.05,.35,.22),(.1,.82,.35,.05,.23),(-.1,.83,-.35,.12,.23),(.11,.76,.3,-.45,.21),(-.11,.76,-.32,-.4,.21)):d=nrm(V(dx,dy,-.9));feather(p,'head','plume',tuple(V(x,y,.09)-d*.02),tuple(V(x,y,.07)+d*l),.028,side=(.6,.8,0) if x else(1,0,0),bend=.015,step=(2,5),thick=.016,blunt=.35)
    grow(p,h0,*Z,skins=0);p.over(_egg);p.over(sized(_eghead,*Z))
    p.coat('egbert',shell=lambda c:mix(rgb('e8dcc8')[None],rgb('b8a894')[None],sm(.35,.75,fbm(c.P*6)))*(1-.25*sm(.35,.15,c.P[:,1]))[:,None],shell2=lambda c:mix(rgb('f0e8d8')[None],rgb('c8b8a4')[None],fbm(c.P*30)),hole='2c1410',neck=scales('8c4418','4a1c0a',n=26),head=plumage('b02c14','4c0c08',n=17,way=(0,-.3,-1)),lid=skinned('704a62','3a2438',k=.6),beak=sized(lambda c:mix(mix(rgb('74206c')[None],rgb('3c1050')[None],sm(.86,.72,c.P[:,1]+.12*(fbm(c.P*9)-.5))),rgb('9c3c88')[None],sm(.45,.75,fbm(c.P*V(8,8,3)+4))*.5*sm(.78,.88,c.P[:,1])),*Z),maw='4a0c10',tongue='c02c3c',cuff=skinned('4c2a48','241226'),feather=plumage('8c2414','300806',n=17),foot=lambda c:mix(rgb('4c2060')[None],rgb('1c0a28')[None],sm(.3,.72,fbm(c.P*V(16,16,5)))),plume=quill('a02414','30288c',tip_at=.48,shaft='5c3c98'))
    deep(p,1.2,0)
    def idle(t):
        g=sm(.4,.9,S(t));return dict(body=(3*S(2*t),0,3*S(t)),neck=(5*S(2*t+.6),6*S(t),0),neck2=(-4*S(2*t),0,0),head=(-9-6*g+4*S(2*t),20*S(t+.9)*(1-g),6*S(t)),jaw=(4+17*g*max(0,S(7*t)),0,0),tail=(6*S(2*t),10*S(4*t)*g,0),**{'leg*':lambda s:(-3*S(2*t),0,-3*S(t)),'foot*':(0,0,0)})
    p.clip('Idle',4.2,idle,60)
    p.clip('Run',.62,lambda t:both({'leg*':lambda s:(30*S(t+(0 if s>0 else PI)),0,0),'foot*':lambda s:(-24*S(t+(0 if s>0 else PI))+16*max(0,K(t+(0 if s>0 else PI))),0,0)},{'root':(5,0,7*S(t),0,.02+.035*abs(S(t)),0),'neck':(9*S(2*t),0,-4*S(t)),'head':(-10*S(2*t)-3,0,-4*S(t)),'jaw':(9+6*S(2*t),0,0),'tail':(12*S(2*t),0,0)}));grounded(p);return p
def _egg(c,o):
    P=c.P;m=c.m('shell');cl=cells(np.stack([np.arctan2(P[:,0],P[:,2])*2.6,P[:,1]*10,P[:,0]*0],-1),'near');o=mix(o,rgb('8c8490')[None],sm(.41,.35,cl)*m*.75*sm(.66,.6,P[:,1]))
    r=line(c,[(.05,.6,.24),(.085,.55,.225),(.075,.5,.235),(.11,.45,.21)],.006)+line(c,[(.095,.62,.17),(.14,.59,.12),(.15,.54,.13),(.175,.51,.07)],.005)+line(c,[(.03,.66,.1),(.05,.65,.03),(.1,.62,.02)],.005)+line(c,[(.085,.55,.225),(.12,.54,.2)],.004);o=mix(o,rgb('2c1c18')[None],clip(r,0,1)*m)
    a=np.arctan2(P[:,1]-.36,P[:,2]+.05);e=np.hypot(P[:,1]-.36,(P[:,2]+.05))-(.125+.035*np.sin(a*9)*np.sin(a*4+1)+.012*np.sin(a*23));o=mix(o,rgb('300c08')[None],sm(.012,-.004,e)*m*sm(.1,.13,abs(P[:,0])))
    return o
def _eghead(c,o):
    o=shadeby(o,spot(c,(.045,.9,.5),(.014,.016,.022))*c.m('beak'),.8);o=shadeby(o,line(c,[(.09,.79,.6),(.13,.8,.5),(.15,.79,.4)],.005)*c.m('beak'),.35);return shadeby(o,line(c,[(.14,.865,.27),(.1,.86,.302),(.05,.865,.29)],.007)*c.m('lid'),.75)
@pet
def comp_moth():
    p=Pet('comp_moth',1900);p.lift=dict.fromkeys(('wing','hindw','comb','tuft'),1.15);p.bone('body',(0,.6,.02));p.bone('head',(0,.62,.2),'body');p.bone('tail',(0,.56,-.1),'body');p.bone('horn*',(.05,.68,.28),'head');p.bone('wing*',(.08,.66,.07),'body');p.bone('hind*',(.08,.62,-.05),'body');p.bone('legA*',(.06,.52,.14),'body');p.bone('legB*',(.07,.5,.04),'body');p.bone('legC*',(.06,.5,-.06),'body')
    p.skin(.022,1);p.ell('body','coat',(0,.62,.07),(.125,.125,.15));p.ell('body','coat',(0,.66,.02),(.1,.1,.12));p.ell('body','ventral',(0,.55,.08),(.09,.08,.12));p.cap('tail','stripe',(0,.58,-.06),(0,.5,-.26),.105,.075);p.cap('tail','stripe',(0,.5,-.26),(0,.42,-.42),.075,.012)
    p.skin(.012,.55);p.ell('head','face',(0,.612,.265),(.088,.08,.09));p.ell('head','face',(0,.59,.33),(.05,.04,.05));p.ell('head','face',(.03,.6,.315),(.05,.042,.045),both=True);p.ell('head','coat',(0,.675,.235),(.092,.058,.085),(14,0,0));p.ell('head','coat',(.075,.635,.215),(.04,.06,.06),both=True);p.ell('head','chin',(0,.545,.29),(.05,.035,.045))
    p.tube('head','dark',[(0,.555,.32),(0,.53,.35),(0,.475,.35)],[.036,.026,.002],6,smooth=2)
    p.tube('head','dark',[(0,.665,.32),(0,.7,.39),(0,.76,.45)],[.036,.024,.002],7,smooth=2);p.ball('head','eye',(.06,.62,.29),(.03,.034,.018),look=(.86,.03,.5),both=True,sit=.6,n=12)
    p.tube('horn*','dark',[(.05,.69,.28),(.09,.76,.27),(.15,.84,.22)],[.027,.022,.006],7,both=True,smooth=2)
    for i in range(7):
        k=i/6;a=V(.075,.735,.265)*(1-k)+V(.27,.95,.13)*k;d=nrm(V(.2,.22,-.135));n=nrm(V(-.55,.35,-.35));w=.115*np.sin((k*.75+.2)*PI)
        for q in(1,-1):feather(p,'horn*','comb',tuple(a),tuple(a+n*q*w+d*w*.75),.017,side=d,both=True,step=(2,2),blunt=.1,thick=.014)
    p.tube('horn*','comb',[(.08,.74,.262),(.18,.85,.2),(.31,.99,.105)],[.012,.012,.003],5,both=True,smooth=2)
    for j,(z,y,l) in enumerate(((.17,.72,.12),(.08,.745,.15),(-.02,.72,.15))):
        for i in range(4):
            a=np.radians(-70+140*i/3);d=V(np.sin(a),np.cos(a),0);b=V(0,y-.1,z)+d*V(.105,.095,0);feather(p,'body','tuft',tuple(b),tuple(b+d*l*.45+V(0,0,-l)),.038,side=np.cross(d,(0,0,1)),step=(2,2),blunt=.05,thick=.014)
    for n,x,z,k in(('legA*',.06,.15,.05),('legB*',.075,.05,.0),('legC*',.065,-.05,-.08)):
        p.tube(n,'legc',[(x,.52,z),(x+.09,.45,z+k*.5),(x+.105,.33,z+k)],[.022,.024,.015],6,both=True,smooth=2);p.tube(n,'legc',[(x+.105,.34,z+k),(x+.07,.24,z+k*1.5+.01),(x+.03,.145,z+k*2)],[.02,.015,.01],6,both=True,smooth=1);p.tube(n,'legc',[(x+.03,.15,z+k*2),(x+.0,.13,z+k*2+.03),(x-.02,.15,z+k*2+.055)],[.012,.01,.001],5,both=True,smooth=1,cap=False)
    sc=lambda n,d:lambda u:(1-d*(.5+.5*np.cos(u*n*2*PI))-.12*abs(u*2-1)**3)
    p.sheet('wing*','wing',[[(.07,.67,.1),(.08,.67,.07),(.07,.665,.04)],[(.3,.72,.24),(.32,.73,.11),(.28,.7,-.02)],[(.62,.74,.36),(.66,.76,.13),(.56,.72,-.08)],[(.92,.72,.4),(.95,.74,.15),(.78,.7,-.14)]],both=True,step=(12,6),rim=sc(6,.07),thick=.016)
    p.sheet('hind*','hindw',[[(.07,.63,.0),(.08,.63,-.03),(.06,.62,-.07)],[(.27,.64,.0),(.27,.64,-.14),(.2,.62,-.22)],[(.52,.63,-.02),(.52,.64,-.25),(.36,.61,-.4)],[(.74,.6,-.1),(.68,.61,-.4),(.44,.58,-.6)]],both=True,step=(10,5),rim=sc(5,.08),thick=.016)
    def one(a,d,face,ink,rib,cellc,edge,vein,spots=None):
        def w(c):
            u,v=c.uv.T;P=np.stack([u*4.2,v*3.6+.3*abs(u-.5),u*0+.3],-1);e=cells(P);m=fbm(np.stack([u*9,v*5,u*0],-1),3);o=mix(rgb(rib)[None],rgb(cellc)[None],sm(.3,.55,v+.25*(m-.5)));o=o*(.72+.55*m)[:,None];o=mix(o,rgb(edge)[None]*(.75+.5*m)[:,None],np.maximum(sm(.84,.93,v),sm(.88,.98,abs(u*2-1))));o=mix(o,rgb(vein)[None],sm(.1,.03,e)*sm(.38,.5,v)*.85);ray=abs(np.sin(u*13*PI*.5));o=mix(o,rgb(vein)[None]*.8,sm(.14,.03,ray)*sm(.62,.4,v)*.55)
            if spots:o=mix(o,rgb(spots)[None],sm(.53,.58,fbm(np.stack([u*5,v*6,u*0+3],-1),2))*sm(.25,.4,v)*.85)
            return o
        F=lambda x,y:fur(x,y,k=.75,fine=26,way=(0,-.1,1));return dict(coat=F(a,d),ventral=F(face,d),stripe=lambda c:mix(F(a,d)(c),F(ink,'0a0a14')(c),sm(.3,.7,np.sin(c.P[:,2]*62+c.P[:,1]*30))*.7),face=lambda c:mix(rgb(face)[None]*(.85+.25*fbm(c.P*V(40,40,14)))[:,None],rgb(a)[None],clip(sm(.3,.21,c.P[:,2])+.5*(fbm(c.P*V(50,50,12))-.5),0,1)),chin=F(ink,'05050a'),dark=_grad(ink,'0c0a18'),eye=eye('242438','05050a',size=.6,iris_at=.62,rim='05050a'),comb=quill(a,d,tip_at=.8),tuft=quill(a,d,tip_at=.75),legc=lambda c:mix(rgb(ink)[None],rgb('08080e')[None],sm(.35,.65,fbm(c.P*28))),wing=w,hindw=w)
    p.coat('bluemoth',**one('5a68b4','222a5c','ece8ee','20185c','2c58a4','40183c','1c586c','3c869c'));p.coat('redmoth',**one('b0564c','54201c','f0e4d8','380c18','6c3468','144420','54305c','2c7434'));p.coat('whitemoth',**one('c8c8c2','74746e','e8e8e2','26221e','9c9c98','8c8c88','6c6c68','c4c4c0','343434'));p.coat('yellowmoth',**one('d8b45c','7c5a1c','f6eecc','30200e','9c8e60','1a3c70','3c5c6c','7494a0'))
    p.over(lambda c,o:shadeby(o,line(c,[(.0,.585,.35),(.03,.58,.345),(.055,.565,.32)],.006)*c.m('face'),.7));deep(p,1.25,0)
    def fly(t,a,l):
        o={'wing*':lambda s:(4*K(t),0,s*(-6+a*S(t))),'hind*':lambda s:(4*K(t-.4),0,s*(-9+a*.9*S(t-.4))),'body':(l,0,0,0,-.03*S(t-.3),0),'tail':(6*S(t-1),0,0),'horn*':lambda s:(5*S(t-.5),0,s*4*S(t)),'head':(-l*.6,0,0)}
        for i,n in enumerate(('legA*','legB*','legC*')):o[n]=(lambda i:lambda s:(7*S(t-.8-i*.4)+(14 if l>5 else 0),0,s*3*S(t-.5)))(i)
        return o
    p.clip('Idle',2.4,lambda t:both(fly(3*t,34,0),dict(head=(5*S(2*t),12*S(t),0))),54);p.clip('Run',.9,lambda t:fly(2*t,38,10),36);return p

@pet
def comp_dragonhawk():
    p=Pet('comp_dragonhawk',1500);p.lift=dict.fromkeys(('web','leafy','fin','crest'),1.1);B=[(0,1.06,.0),(0,.91,-.11),(0,.72,-.21),(0,.52,-.31),(0,.35,-.44),(0,.25,-.61),(0,.21,-.8)]
    p.bone('chest',(0,1.04,.02));p.chain('spine',B,'chest');p.bone('neck',(0,1.08,.08),'chest');p.bone('head',(0,1.13,.18),'neck');p.bone('jaw',(0,1.1,.22),'head');p.bone('wing0*',(.07,1.03,.04),'chest');p.bone('wing1*',(.32,1.06,.12),'wing0*');p.bone('tip*',(.6,1.0,.06),'wing1*');p.bone('pad0*',(.03,.3,-.5),'spine4');p.bone('pad1*',(.22,.14,-.72),'pad0*')
    p.skin(.025,1);p.ell('chest','coat',(0,1.04,.02),(.095,.12,.1));p.ell('chest','coat',(.07,1.04,.05),(.05,.055,.05),both=True);p.run('spine+','coat',B,[.1,.086,.07,.055,.042,.029,.01]);p.cap('neck','coat',(0,1.07,.05),(0,1.14,.18),.075,.06)
    p.skin(.01,.5);p.ell('head','head',(0,1.16,.23),(.07,.066,.085));p.ell('head','head',(0,1.15,.29),(.045,.045,.06));p.ell('head','head',(.036,1.195,.27),(.03,.018,.055),(8,0,-14),both=True)
    p.tube('head','beak',[(0,1.165,.31),(0,1.17,.37),(0,1.14,.42),(0,1.09,.425)],[.042,.036,.02,.002],8,smooth=2);p.tube('jaw','beak',[(0,1.115,.29),(0,1.1,.34),(0,1.095,.37)],[.034,.024,.004],7,smooth=1);p.ball('head','eye',(.04,1.17,.28),(.019,.015,.01),look=(.8,.15,.6),both=True,sit=.5,n=10)
    feather(p,'head','crest',(.035,1.2,.22),(.19,1.34,.16),.03,side=(-.5,.6,.6),both=True,bend=.015,step=(2,4),blunt=.05,at=.5);p.tube('head','horn',[(.045,1.19,.18),(.1,1.23,.08),(.13,1.32,-.02)],[.018,.014,.002],6,both=True,smooth=2)
    for x,z,l in((.03,.3,.2),(.055,.25,.24),(.065,.2,.2)):p.tube('jaw','horn' if z==.25 else 'beard',[(x,1.1,z),(x*1.5,1.1-l*.5,z+.03),(x*1.7,1.1-l,z)],[.013,.012,.002],5,both=True,smooth=2,flat=.6)
    for i,(y,z,l) in enumerate(((1.17,.12,.07),(1.17,.04,.1),(1.12,-.05,.11),(1.03,-.12,.11),(.92,-.17,.1),(.8,-.22,.08),(.68,-.265,.06))):feather(p,'chest' if i<4 else f'spine{i-3}','fin2',(0,y-.05,z+.03),(0,y+l*.42,z-l),.05,side=(0,.6,.8) if i<2 else(0,1,.3),step=(2,2),blunt=.05,thick=.018)
    S0,W=V(.07,1.03,.05),V(.34,1.08,.14);F=[V(1.02,1.12,.2),V(1.0,.96,.0),V(.84,.84,-.2),(V(.62,.78,-.34)),V(.33,.8,-.34)];M=[V(.62,1.13,.21),V(.64,1.03,.05),V(.56,.95,-.1),V(.45,.9,-.18),V(.3,.92,-.16)]
    p.tube('wing0*','arm',[tuple(S0),tuple(S0*.5+W*.5+V(0,-.02,0)),tuple(W)],[.042,.03,.03],7,both=True,smooth=2)
    for i,(a,m) in enumerate(zip(F,M)):p.tube('wing1*','finger',[tuple(W),tuple(m+V(0,.012,0)),tuple(m*.35+a*.65+V(0,.0,0)),tuple(a+V(.05,-.05,0)*(i<3))],[.024,.018,.014 if i in(0,3) else .017,.001],6,both=True,smooth=2)
    cut=lambda i:i*.25
    lob=lambda u:.86-.12*abs(np.cos(u*4*PI))**.6-.05*(int(round(u*16))%2)
    p.sheet('wing1*','web',[[tuple(W+(m-W)*.05) for m in M],[tuple(m) for m in M],[tuple(m*.42+a*.58) for m,a in zip(M,F)],[tuple(a) for a in F]],both=True,step=(16,5),rim=lob,thick=.014)
    p.sheet('wing0*','web2',[[tuple(S0+V(0,.0,-.0)),tuple(S0*.5+W*.5),tuple(W)],[(.09,.93,-.04),(.22,.94,-.07),(.33,.98,-.04)],[(.1,.84,-.1),(.19,.82,-.18),(.3,.86,-.2)]],both=True,step=(8,4),rim=zig(4,.16),thick=.014)
    p.tube('wing1*','finger',[tuple(W),(.39,1.2,.18),(.36,1.3,.14),(.42,1.4,.12)],[.024,.018,.014,.001],6,both=True,smooth=2);p.sheet('wing1*','fin2',[[tuple(W+V(.02,.0,0)),(.4,1.19,.18),(.385,1.33,.14)],[(.46,1.1,.15),(.49,1.18,.16),(.44,1.3,.13)]],both=True,step=(8,2),rim=zig(4,.4),thick=.012)
    def leaf(part,m,pts,w,sd=(1,0,0),both_=True,st=(2,9)):
        k=len(pts);p.sheet(part,m,[[tuple(V(*q)+nrm(V(*sd))*j*w[i]) for j in(-1,0,1)] for i,q in enumerate(pts)],both=both_,step=st,thick=.016)
    leaf('pad*+','leafy',[(.02,.32,-.46),(.12,.22,-.62),(.26,.12,-.76),(.42,.06,-.88),(.56,.02,-1.0)],[.016,.035,.07,.085,.015],(.5,.1,.85))
    leaf('spine4','leafy',[(.03,.36,-.38),(.12,.28,-.42),(.2,.19,-.44),(.25,.1,-.43)],[.012,.06,.065,.006],(.2,.5,.85),True,(2,5));p.sheet('spine+','fin',[[(q*.03,.25,-.62) for q in(-1,-.5,0,.5,1)],[(q*.13,.22,-.76) for q in(-1,-.5,0,.5,1)],[(q*.21,.2,-.92-.05*(1-abs(q))) for q in(-1,-.5,0,.5,1)]],step=(12,4),rim=zig(6,.3),thick=.014,along='u') if False else p.sheet('spine5','fin',[[(q*.03,.25,-.62) for q in(-1,-.5,0,.5,1)],[(q*.13,.22,-.76) for q in(-1,-.5,0,.5,1)],[(q*.21,.2,-.92-.05*(1-abs(q))) for q in(-1,-.5,0,.5,1)]],step=(12,4),rim=zig(6,.3),thick=.014)
    p.sheet('spine4','fin2',[[(0,.44,-.34),(0,.35,-.44),(0,.28,-.56),(0,.25,-.68)],[(0,.5,-.4),(0,.44,-.53),(0,.37,-.65),(0,.27,-.74)]],step=(12,2),rim=zig(6,.45),thick=.014)
    def one(back,lit,dark,belly,rib,w0,w1,w2,tip,beak='d8d0dc',eye_='40d8b0',fin=None):
        def coat(c):
            q=c.P;l=(q[:,1]-q[:,2])*17;r_=abs(l%1-.5)*2;g=nrm(np.c_[q[:,0],q[:,1]*0,q[:,2]*0])[:,0]*0+c.N[:,2]*.75-c.N[:,1]*.35;b=sm(.3,.55,g)*sm(1.16,1.06,q[:,1]);o=mix(rgb(back)[None],rgb(lit)[None],sm(.45,.7,fbm(q*V(9,5,5)))*.7+.3*sm(.2,.8,c.N[:,1]));o=mix(o,rgb(dark)[None],sm(.72,.95,abs((l*.6)%1-.5)*2)*.6)
            z=mix(rgb(belly)[None]*(.85+.35*(1-r_))[:,None],rgb(rib)[None],sm(.8,.95,abs((l+abs(q[:,0])*9)%1-.5)*2));return mix(o,z,b)
        def web(c):
            u,v=c.uv.T;P=np.stack([u*8,v*7,u*0],-1);m=fbm(P,3);k=cells(np.stack([u*9,v*6,u*0],-1),'near');o=mix(mix(rgb(w0)[None],rgb(w1)[None],sm(.15,.5,v)),rgb(w2)[None],sm(.42,.68,v+.35*(m-.5)));o=o*(1.15-.55*sm(.15,.6,k)*sm(.3,.6,v))[:,None];o=mix(o,rgb(dark)[None],sm(.72,.98,abs(u*8%1-.5)*2)*sm(.75,.3,v)*.5);return mix(o,rgb(dark)[None],sm(.94,1,v)*.5)
        return dict(coat=coat,head=lambda c:mix(rgb(back)[None],rgb(dark)[None],sm(.4,.7,fbm(c.P*26,2))),beak=_grad(beak,back,.75),eye=eye(eye_,size=.3,iris_at=.8),crest=_grad(back,tip,.35),horn=_grad(back,dark),beard=_grad(back,tip,.35),fin2=_grad(fin or back,dark,.8),arm=_grad(back,lit),finger=_grad(back,tip,.78,.14),web=web,web2=web,leafy=lambda c:mix(mix(rgb(dark)[None],rgb(w1)[None],sm(.05,.4,c.uv[:,1])),rgb(w2)[None]*(.75+.5*fbm(c.P*22))[:,None],sm(.5,.78,c.uv[:,1]+.1*(1-abs(c.uv[:,0]*2-1))))*(1-.4*sm(.12,.03,abs(c.uv[:,0]-.5)))[:,None],fin=_grad(w1,w2,.5))
    p.coat('bluedragonhawk',**one('683cac','a48cd0','24124c','a830a4','501468','74409c','34348c','1c8c64','a4e8e0',fin='3440a8'))
    p.coat('goldendragonhawk',**one('b85418','e09434','5c1c08','c8641c','782c0c','a04010','b8480c','a85c10','f0a83c',beak='f0dca8',eye_='f0d040',fin='c84c10'))
    p.coat('reddragonhawk',**one('8c5868','c4a0a4','481824','a07c8c','503444','a03840','8c2028','b03424','e8a884',beak='e8dcd0',eye_='e8c040',fin='a83030'))
    p.coat('silverdragonhawk',**one('3c545c','8ca4a4','141e24','4c5c70','1c2834','3c5058','243c40','34584c','a8d0c8',beak='d8d4c4',eye_='e89838',fin='344c50'))
    deep(p,1.2,0)
    def fly(t,a,l,sw):
        o=both({'wing0*':lambda s:(0,0,s*(6+a*.6*S(t))),'wing1*':lambda s:(4*K(t),0,s*(3+a*.7*S(t-.7))),'chest':(l,0,0,0,-.045*S(t-.4),0),'neck':(-l*.4,0,0),'head':(-l*.5+4*S(t-.4),0,0),'jaw':(3+3*S(t),0,0)},wave(t,'spine',6,5 if sw<1 else 7,.75,0),{'spine0':(-l*.2,0,0)})
        return both(o,wave(t,'pad*',2,9,.9,0,at=-3))
    p.clip('Idle',3.4,lambda t:both(fly(2*t,34,0,0),{'head':(0,12*S(t),4*S(t))},wave(t,'spine',6,4,.7,1)),48);p.clip('Run',1.3,lambda t:both(fly(2*t,38,26,1),wave(t,'spine',6,5,.7,1)),36);return p
@pet
def comp_firefly():
    p=Pet('comp_firefly',1500);p.lift=dict(wing=1.2);p.bone('body',(0,.72,.02));p.bone('head',(0,.7,.17),'body');p.bone('tail',(0,.66,-.12),'body')
    for n,at in(('wingA*',(.04,.79,-.08)),('wingB*',(.07,.73,-.06)),('ant*',(.04,.78,.26)),('legA*',(.08,.68,.12)),('legB*',(.09,.66,.03)),('legC*',(.06,.64,-.05))):p.bone(n,at,'head' if n[0]=='a' else 'body')
    p.skin(.012,1);p.ell('body','shell',(0,.74,.05),(.105,.075,.13),(-8,0,0));p.ell('body','shell',(0,.765,-.06),(.085,.06,.085));p.ell('body','under',(0,.68,.02),(.075,.06,.12));p.brick('body','seam',(0,.8,-.0),(.004,.05,.12),soft=.002,cut=True)
    p.skin(.01,.6);p.ell('head','under',(0,.69,.2),(.075,.065,.07));p.ell('head','shell',(0,.745,.2),(.055,.04,.075));p.ell('head','under',(0,.625,.24),(.035,.03,.03))
    p.ball('head','eye',(.055,.705,.245),(.046,.082,.05),(0,0,52),both=True,n=14);p.tube('head','claw',[(.022,.63,.26),(.035,.585,.28),(.008,.555,.29)],[.014,.012,.002],6,both=True,smooth=2)
    p.tube('ant*','leg',[(.035,.755,.24),(.05,.85,.3),(.07,.875,.42),(.055,.83,.5)],[.014,.018,.012,.002],6,both=True,smooth=2)
    p.tube('tail','rib',[(0,.7,-.1),(0,.655,-.15),(0,.6,-.175)],[.045,.055,.075],9,smooth=3);p.lathe('tail','glow',[(0,.0),(.03,.055),(.105,.24),(.125,.33),(.1,.415),(.055,.45),(0,.455)],c=(0,.15,-.12),rot=(9,0,0),n=8,crease=24)
    p.ball('tail','halo',(0,.38,-.15),(.27,.32,.27),n=12)
    for n,x,z,o,k in(('legA*',.07,.12,(.17,.77,.2),(.33,.7,.3)),('legB*',.08,.04,(.24,.76,.08),(.42,.63,.14)),('legC*',.06,-.04,(.16,.64,-.05),(.24,.46,-.02))):
        a=V(x,.68 if n!='legC*' else .65,z);o,k=V(*o),V(*k);p.tube(n,'leg',[tuple(a),tuple(a*.4+o*.6+V(0,.03,0)),tuple(o)],[.018,.026,.018],6,both=True,smooth=2);p.tube(n,'leg',[tuple(o),tuple(o*.5+k*.5+V(0,.02,0)),tuple(k)],[.021,.024,.012],6,both=True,smooth=2);p.tube(n,'claw',[tuple(k),tuple(k+V(.035,-.025,.02)),tuple(k+V(.02,-.085,.03))],[.013,.011,.001],5,both=True,smooth=2,cap=False)
    def wing_(part,a,b,w,sd):
        a,b,sd=V(*a),V(*b),nrm(V(*sd));p.sheet(part,'wing',[[tuple(a+(b-a)*t+sd*w*q*k) for q in(-1,0,1)] for t,k in((0,.12),(.25,.3),(.55,.85),(.82,1.),(1,.42))],both=True,step=(6,9),thick=.012)
    wing_('wingA*',(.035,.79,-.07),(.34,1.27,-.3),.085,(.8,-.45,.2));wing_('wingB*',(.06,.74,-.05),(.6,.62,-.14),.075,(.1,.55,.8))
    def lace(c):
        u,v=c.uv.T;e=cells(np.stack([u*3.2,v*11,u*0],-1));o=mix(rgb('a89ca4')[None],rgb('e8dc28')[None]*(.75+.5*fbm(c.P*28))[:,None],sm(.36,.56,v)*sm(.92,.86,v)*sm(.98,.72,abs(u*2-1)));o=mix(o,rgb('8c8468')[None],sm(.86,.92,v));vein=np.maximum(sm(.12,.03,e)*sm(.3,.45,v),sm(.16,.05,abs((u*4)%1-.5))*sm(.5,.35,v));return mix(mix(o,rgb('2c2030')[None],vein*.85),rgb('241c20')[None],sm(.84,.97,abs(u*2-1)))
    blue=lambda c:mix(mix(rgb('2c4c84')[None],rgb('0c1430')[None],sm(.38,.65,fbm(c.P*17,3))),rgb('a4c8e8')[None],sm(.35,.95,c.N[:,1])*sm(.35,.7,fbm(c.P*V(14,14,7)+5))*.75)
    p.coat('firefly',shell=blue,under=lambda c:mix(rgb('1c2444')[None],rgb('060810')[None],fbm(c.P*16)),seam='05060c',eye=lambda c:mix(mix(rgb('fff040')[None],rgb('d8a008')[None],sm(.2,-.9,c.L[:,1])),rgb('8c5c04')[None],sm(.6,1.,abs(c.L[:,0]*.7-c.L[:,1]*.2))*.35),leg=lambda c:mix(mix(rgb('34508c')[None],rgb('101a3c')[None],sm(.4,.6,fbm(c.P*26,2))),rgb('080a14')[None],np.maximum(sm(.12,.0,c.uv[:,1]),sm(.88,1,c.uv[:,1]))*.8),claw=_grad('1c2440','040408'),rib=bands('b0784c','3c2014',4,.5,.2),glow=lambda c:mix(mix(rgb('fffff0')[None],rgb('ffdc20')[None],sm(.17,.31,c.P[:,1])),rgb('f08408')[None],sm(.3,.5,c.P[:,1]+.04*(fbm(c.P*14)-.5)))*(.88+.12*np.cos(np.arctan2(c.N[:,0],c.N[:,2])*8))[:,None],halo='3c2404',wing=lace)
    p.kind(glow='glow',halo='halo');p.over(lambda c,o:np.where((c.m('halo')+c.m('glow')>.5)[:,None],o,clip(o,0,1)**1.2))
    def fly(t,l,n):
        b=lambda s:0
        o={'wingA*':lambda s:(0,s*6*K(n*t),s*(2+24*S(n*t))),'wingB*':lambda s:(0,s*6*K(n*t+1),s*(6-26*S(n*t+.6))),'body':(l,0,0,0,.035*S(t),0),'tail':(-l*.6+7*S(t-.8),0,4*S(2*t)),'head':(-l*.5+3*S(2*t),0,0)}
        for i,q in enumerate(('legA*','legB*','legC*')):o[q]=(lambda i:lambda s:(5*S(2*t-i*.8),0,s*(5*S(2*t-i*.6)-(12 if l else 0))))(i)
        o['ant*']=lambda s:(7*S(2*t+s*.6),0,s*3*S(3*t));return o
    p.clip('Idle',2.6,lambda t:both(fly(t,0,12),{'head':(0,14*S(t),6*S(2*t)),'body':(0,5*S(t),0)}),108);p.clip('Run',1.2,lambda t:fly(t,16,6),54);return p
@pet
def comp_batling():
    p=Pet('comp_batling',1300);p.lift=dict.fromkeys(('web','mane'),1.);p.bone('body',(0,.55,-.05));p.bone('chest',(0,.58,.08),'body');p.bone('head',(0,.52,.22),'chest');p.bone('jaw',(0,.47,.27),'head');p.bone('arm*',(.13,.56,.12),'chest');p.bone('hand*',(.26,.46,.26),'arm*');p.bone('leg*',(.09,.4,-.12),'body');p.bone('foot*',(.13,.24,-.06),'leg*');p.bone('wing0*',(.1,.64,-.02),'chest');p.bone('wing1*',(.46,.74,-.02),'wing0*');p.bone('wing2*',(.82,.88,.02),'wing1*')
    p.skin(.026,1);p.ell('body','coat',(0,.56,-.06),(.14,.15,.17),(-18,0,0));p.ell('chest','coat',(0,.58,.08),(.145,.13,.13));p.ell('body','coat',(0,.44,-.16),(.095,.11,.1));p.ell('chest','mane',(0,.655,.02),(.1,.095,.17),(-6,0,0));p.ell('chest','mane',(0,.6,.17),(.105,.09,.08));p.cap('chest','mane',(0,.55,.2),(0,.42,.2),.075,.03);p.tube('body','mane',[(0,.4,-.22),(0,.33,-.27),(0,.27,-.27)],[.035,.024,.003],6,smooth=1)
    p.cap('arm*','coat',(.12,.57,.12),(.27,.48,.24),.058,.04);p.cap('hand*','coat',(.27,.48,.24),(.33,.44,.4),.036,.034);p.cap('leg*','coat',(.08,.43,-.13),(.14,.26,-.06),.072,.042);p.cap('foot*','coat',(.14,.26,-.06),(.14,.14,-.09),.036,.03);p.ell('foot*','coat',(.145,.115,-.055),(.045,.026,.055))
    for part,c,d in(('hand*',(.34,.435,.43),(.15,-.35,1)),('foot*',(.145,.105,-.01),(0,-.3,1))):
        for a in(-1,0,1):v=nrm(V(*d)+V(a*.55,0,0));c_=V(*c)+V(a*.028,0,0);p.tube(part,'claw',[tuple(c_-v*.02),tuple(c_+v*.05+V(0,.012,0)),tuple(c_+v*.095-V(0,.028,0))],[.017,.013,.001],6,both=True,smooth=2,cap=False)
    h0=len(p.hard);p.skin(.01,.8);p.ell('head','face',(0,.53,.28),(.088,.082,.085));p.ell('head','face',(.04,.555,.33),(.032,.018,.03),(12,0,-22),both=True);p.ell('head','snout',(0,.515,.35),(.05,.04,.045));p.ell('head','nose',(0,.545,.38),(.032,.034,.018),(-24,0,0));p.brick('head','maw',(0,.468,.35),(.05,.03,.07),(8,0,0),soft=.015,cut=True)
    p.skin(.01,.25);p.ell('jaw','snout',(0,.425,.32),(.05,.022,.06),(16,0,0));p.ell('jaw','maw',(0,.442,.33),(.035,.012,.045),(16,0,0))
    for x,y,z,l,q in((.032,.487,.385,-.055,'head'),(.012,.487,.392,-.026,'head'),(.034,.435,.375,.045,'jaw'),(.012,.432,.385,.024,'jaw')):p.tube(q,'tooth',[(x,y,z),(x,y+l*.6,z+.004),(x,y+l,z-.004)],[.009,.007,.001],5,both=True,smooth=1)
    p.ball('head','eye',(.045,.555,.34),(.017,.012,.01),look=(.55,.05,.85),both=True,sit=.45,n=9)
    Z=((0,.55,.2),1.2,(0,-.01,.02));p.sheet('head','ear',[[(.045,.58,.29),(.08,.575,.255),(.09,.53,.23)],[(.075,.66,.27),(.12,.65,.235),(.13,.59,.21)],[(.125,.78,.2),(.13,.78,.198),(.133,.775,.196)]],both=True,thick=.022,bulge=-.022,step=(5,5));grow(p,h0,*Z,skins=2)
    for i in range(7):a=np.radians(-105+210*i/6);d=V(np.sin(a),np.cos(a),0);b=V(0,.54,.22)+d*.085;feather(p,'head','mane',tuple(b+V(0,0,.03)),tuple(b+d*.055+V(0,-.03,-.13)),.04,side=np.cross(d,(0,0,1)),step=(2,2),blunt=.05)
    for i in range(5):z=.13-.09*i;y=(.72,.745,.73,.69,.62)[i];feather(p,'chest' if i<3 else 'body','mane',(0,y-.06,z+.03),(0,y+.02,z-.13),.055,side=(1,0,0),step=(2,2),blunt=.05);feather(p,'chest' if i<3 else 'body','mane',(.05,y-.07,z+.02),(.085,y-.03,z-.13),.05,side=(1,-.6,0),step=(2,2),blunt=.05,both=True)
    A,Bq,W,H=V(.1,.64,-.02),V(.46,.74,-.0),V(.82,.88,.03),V(.98,1.1,.02)
    p.tube('wing0*','bone_',[tuple(A),tuple(A*.5+Bq*.5+V(0,.01,.02)),tuple(Bq)],[.035,.026,.024],7,both=True,smooth=2);p.tube('wing1*','bone_',[tuple(Bq),tuple(Bq*.5+W*.5+V(0,.0,.02)),tuple(W)],[.024,.018,.018],7,both=True,smooth=2);p.tube('wing2*','bone_',[tuple(W),(.94,1.0,.03)],[.018,.017],6,both=True)
    p.tube('wing2*','hook',[(.93,.98,.03),(.99,1.1,.02),(.95,1.2,.0),(.84,1.22,-.02)],[.02,.026,.018,.001],7,both=True,smooth=2)
    T2,T3,T4=V(.76,.78,-.38),V(.44,.5,-.44),V(.16,.32,-.32)
    p.tube('wing1*','bone_',[tuple(W),tuple(W*.5+T2*.5+V(0,.03,0)),tuple(T2)],[.014,.013,.012],6,both=True,smooth=2);p.tube('wing1*','bone_',[tuple(Bq),tuple(Bq*.5+T3*.5+V(.03,.03,0)),tuple(T3)],[.018,.014,.013],6,both=True,smooth=2)
    for t,d in((T2,V(.02,.04,-.14)),(T3,V(.06,-.03,-.13))):p.tube('wing1*','hook',[tuple(t-d*.15),tuple(t+d*.6),tuple(t+d*1.05+V(0,-.05,0)),tuple(t+d*.95+V(0,-.12,0))],[.017,.02,.014,.001],6,both=True,smooth=2)
    tat=lambda u:1-.1*(1-abs(u*2-1)**2)-.09*abs(np.sin(u*17))
    p.sheet('wing2*','web',[[tuple(W),(.9,.96,.03),(.96,1.05,.02)],[(.8,.84,-.14),(.87,.92,-.1),(.93,1.02,-.05)],[tuple(T2),(.8,.86,-.24),(.9,1.0,-.09)]],both=True,step=(6,5),rim=tat,thick=.012) if False else None
    p.sheet('wing1*','web',[[tuple(W+V(.0,0,0)),(.88,.94,.025),(.95,1.04,.02)],[(.79,.83,-.18),(.85,.92,-.11),(.94,1.03,-.02)],[tuple(T2),(.8,.88,-.22),(.91,1.0,-.05)]],both=True,step=(6,4),rim=tat,thick=.012)
    p.sheet('wing1*','web',[[tuple(Bq),tuple(Bq*.5+W*.5+V(0,0,.015)),tuple(W)],[tuple(Bq*.5+T3*.5+V(.03,.03,0)),(.62,.73,-.2),tuple(W*.5+T2*.5+V(0,.03,0))],[tuple(T3),(.6,.63,-.42),tuple(T2)]],both=True,step=(10,5),rim=tat,thick=.012,bulge=.03)
    p.sheet('wing0*','web',[[tuple(A),tuple(A*.5+Bq*.5+V(0,.01,.01)),tuple(Bq)],[(.09,.48,-.16),(.27,.58,-.2),tuple(Bq*.5+T3*.5+V(.03,.03,0))],[tuple(T4),(.3,.4,-.4),tuple(T3)]],both=True,step=(10,5),rim=tat,thick=.012,bulge=.03)
    web=membrane('74160f','240606',edge='300a08',n=2,thin='a02416');sk=lambda c:mix(skinned('5c3c58','24121e',k=.6)(c),rgb('8c7484')[None],sm(.5,.95,c.N[:,1])*.35);mn=lambda c:mix(rgb('3c382e')[None],rgb('0e0c0a')[None],sm(.4,.62,fbm(c.P*V(44,44,9),2)))
    p.coat('vampiricbatling',coat=sk,mane=mn,face=sized(lambda c:mix(sk(c),mn(c),sm(.27,.22,c.P[:,2])),*Z),snout=skinned('dca898','8c4c40',k=.7,pores=40),nose=skinned('d8968c','8c4840',pores=40),maw='3c0808',tooth=bone('f4ecd8','c0a884'),eye=eye('90e838',size=.25,iris_at=.9),ear=lambda c:mix(rgb('54344c')[None],rgb('1c0c18')[None],sm(.45,.2,abs(c.uv[:,0]-.5))*(c.N[:,2]>0)*.8),claw=lambda c:mix(rgb('2c2826')[None],rgb('ece8e0')[None],sm(.3,.75,c.uv[:,1])),hook=lambda c:mix(rgb('241e1e')[None],rgb('9c948c')[None],sm(.3,.7,fbm(c.P*V(30,30,30))*.6+.4*c.uv[:,1])),bone_=lambda c:mix(rgb('40182c')[None],rgb('1c0a14')[None],fbm(c.P*22)),web=lambda c:web(c)*(.7+.6*fbm(c.P*7,3))[:,None])
    p.over(sized(lambda c,o:shadeby(o,line(c,[(.012,.55,.4),(.012,.54,.4)],.009)*c.m('nose'),.85),*Z));p.over(sized(lambda c,o:shadeby(o,line(c,[(.015,.565,.365),(.035,.575,.35),(.07,.59,.31)],.007)*c.m('face'),.7),*Z));deep(p,1.2,0)
    def fly(t,a,l):return {'wing0*':lambda s:(0,0,s*(-14+a*S(t))),'wing1*':lambda s:(0,s*-6*K(t),s*(-4+a*.6*S(t-.8))),'wing2*':lambda s:(0,0,s*(a*.4*S(t-1.4))),'body':(l,0,0,0,-.045*S(t-.4),0),'head':(-l*.8+4*S(t),0,0),'arm*':lambda s:(6*S(t-.6)+(18 if l else 0),0,s*4*S(t)),'hand*':lambda s:(-8*S(t-1)-6,0,0),'leg*':lambda s:(8*S(t-.8)+(30 if l else 0),0,0),'foot*':lambda s:(8*S(t-1.4),0,0),'jaw':(4+4*S(t),0,0)}
    p.clip('Idle',2.8,lambda t:both(fly(3*t,36,0),{'head':(0,14*S(t),7*S(2*t)),'jaw':(9*max(0,S(6*t))*sm(.3,.8,S(t)),0,0)}),54);p.clip('Run',1.0,lambda t:fly(2*t,40,14),32);return p

def _lattice(a,b,n=9,line_='1c1014'):
    """painted cloth or hide in diamonds, each with its own shade"""
    a,b,l=rgb(a),rgb(b),rgb(line_)
    def f(c):
        q=c.P*n;t=np.arctan2(c.N[:,0],c.N[:,1])*1.1;x,y=t+q[:,2],t-q[:,2];k=_h(np.stack([np.floor(x),np.floor(y),x*0],-1).astype(int));e=np.minimum(abs(x-np.round(x)),abs(y-np.round(y)));o=mix(a[None],b[None],k*.8)*(.8+.4*fbm(c.P*30,2))[:,None];return mix(o,l[None],sm(.1,.03,e)*.9)
    return f
def _pole(a='8c6840',b='3c2818'):return lambda c:mix(wood(a,b,n=9)(c),rgb('241814')[None],sm(.2,.5,np.sin(c.uv[:,1]*30)-.45)*.75)
@pet
def comp_dragonkite():
    p=Pet('comp_dragonkite',900);p.lift=dict.fromkeys(('sail','frill','saw'),1.1);p.bone('body',(0,.42,0));p.bone('neck',(0,.45,.2),'body');p.bone('head',(0,.48,.28),'neck');p.bone('jaw',(0,.44,.32),'head');p.bone('rear',(0,.42,-.12),'body');p.bone('wing0*',(.07,.5,.08),'body');p.bone('wing1*',(.42,.83,.05),'wing0*');p.bone('leg*',(.08,.38,.1),'body');p.bone('paw*',(.16,.32,.12),'leg*');p.bone('hind*',(.07,.38,-.2),'rear');p.bone('hpaw*',(.13,.32,-.23),'hind*')
    T=[(0,.43,-.3),(0,.46,-.48),(0,.52,-.66),(0,.59,-.84),(0,.66,-1.02),(0,.71,-1.2),(0,.73,-1.38),(0,.72,-1.56)];p.chain('tail',T,'rear')
    for part,a,b,q,w in(('body',(0,.43,.17),(0,.425,.02),.082,.096),('body',(0,.425,.0),(0,.42,-.13),.098,.09),('rear',(0,.42,-.15),(0,.425,-.3),.088,.05),('neck',(0,.435,.19),(0,.47,.29),.07,.062)):p.tube(part,'hide',[a,tuple(V(*a)*.5+V(*b)*.5),b],[q,(q+w)*.53,w],10,smooth=1)
    for part,z,y,q in(('body',.18,.432,.07),('body',.01,.425,.088),('rear',-.14,.42,.08)):p.tube(part,'linen',[(0,y,z+.03),(0,y,z-.03)],[q,q],10,cap=False,smooth=1)
    for part,z,q in(('body',.155,.092),('body',.03,.104),('body',-.015,.106),('body',-.115,.1),('rear',-.165,.094),('rear',-.27,.066)):p.tube(part,'pole',[(q*np.sin(a),.424+q*np.cos(a)*1.02,z) for a in np.linspace(0,2*PI,9)],.009,4,smooth=1,cap=False)
    p.skin(.012,1);p.ell('head','hide',(0,.5,.33),(.068,.06,.08));p.ell('head','hide',(0,.51,.42),(.05,.036,.085),(-4,0,0));p.ell('head','hide',(0,.515,.49),(.042,.034,.035));p.ell('head','hide',(.036,.545,.37),(.028,.02,.05),(6,0,-14),both=True);p.brick('head','maw',(0,.468,.45),(.05,.022,.1),(4,0,0),soft=.01,cut=True)
    p.skin(.01,.45);p.ell('jaw','hide',(0,.425,.36),(.05,.026,.065),(14,0,0));p.ell('jaw','hide',(0,.405,.44),(.038,.02,.055),(10,0,0));p.ell('jaw','maw',(0,.43,.4),(.034,.012,.075),(12,0,0))
    for q,y,l,zz in(('head',.482,-.042,((.036,.5),(.04,.465),(.043,.43),(.045,.395),(.014,.518))),('jaw',.424,.04,((.028,.478),(.034,.445),(.038,.41)))):
        for x,z in zz:p.tube(q,'tooth',[(x,y-(.012 if q=='jaw' and z>.46 else 0),z),(x,y+l,z+.004)],[.009,.001],5,both=True,smooth=1)
    p.ball('head','eye',(.045,.532,.385),(.016,.014,.01),look=(.85,.25,.4),both=True,sit=.4,n=9);p.tube('head','horn',[(0,.535,.485),(0,.575,.49),(0,.61,.47)],[.02,.013,.001],6,smooth=2)
    p.sheet('head','horn',[[(.045,.52,.47),(.055,.475,.44)],[(.072,.53,.38),(.078,.45,.37)],[(.095,.56,.3),(.09,.47,.3)],[(.13,.6,.2),(.128,.585,.2)]],both=True,step=(3,5),thick=.022,bulge=.01);p.sheet('jaw','horn',[[(.04,.42,.42),(.045,.39,.41)],[(.07,.425,.33),(.07,.375,.33)],[(.11,.41,.24),(.108,.4,.24)]],both=True,step=(2,4),thick=.02)
    def frill(part,c,axis,q0,q1,a0,a1,n,lean):
        A=np.radians(np.linspace(a0,a1,n+1));w=lambda a,q,k:(np.sin(a)*q,c[1]+np.cos(a)*q,c[2]-lean*k);p.sheet(part,'frill',[[w(a,q0,0) for a in A],[w(a,(q0+q1)/2,.5) for a in A],[w(a,q1,1) for a in A]],step=(2*n,2),rim=lambda u:1-.3*(1-abs((u*n)%1*2-1)),thick=.014)
        for a in A:p.tube(part,'spine',[w(a,q0,-.0),w(a,q1*.6+q0*.4,.55),w(a,q1+.02,1.05)],[.009,.007,.001],4,smooth=1,cap=False)
    frill('neck',(0,.46,.25),0,.06,.17,-78,78,6,.09);frill('body',(0,.42,.14),0,.08,.2,112,248,6,.12)
    for up,low,x,y,z,m in(('leg*','paw*',.08,.38,.1,1),('hind*','hpaw*',.07,.38,-.2,-1)):
        p.box(up,'lamp',(x+.035,y-.02,z+.0),(.034,.038,.034),(20,0,38),taper=(.75,.75),bevel=.1,both=True);p.box(low,'lamp',(x+.085,y-.075,z+.025),(.03,.04,.03),(-25,0,20),taper=(1.2,1.2),bevel=.1,both=True);p.box(low,'lamp',(x+.09,y-.115,z+.06),(.032,.02,.036),(0,14,0),taper=(.7,.8),bevel=.15,both=True)
        for a in(-.022,0,.022):p.tube(low,'horn',[(x+.09+a,y-.118,z+.09),(x+.093+a*1.3,y-.112,z+.12),(x+.095+a*1.5,y-.135,z+.15)],[.012,.009,.001],5,both=True,smooth=1,cap=False)
    S0,W,E=V(.07,.5,.08),V(.42,.83,.05),V(.86,.76,-.1);F2,F3=V(.7,.62,-.3),V(.46,.55,-.34);R=V(.1,.46,-.16)
    p.tube('wing0*','pole',[tuple(S0-(W-S0)*.08),tuple(S0*.5+W*.5+V(.01,.01,0)),tuple(W+(W-S0)*.08)],[.021,.018,.016],6,both=True,smooth=2);p.tube('wing1*','pole',[tuple(W-(E-W)*.12+V(0,.0,.0)),tuple(W*.5+E*.5+V(0,.045,.01)),tuple(E)],[.016,.014,.01],6,both=True,smooth=2)
    for a,b in((W,F2),(W,F3)):p.tube('wing1*','pole',[tuple(a),tuple(a*.5+b*.5+V(.015,.05,-.01)),tuple(b)],[.012,.01,.007],6,both=True,smooth=2)
    for a,d in((E,V(.16,-.1,-.1)),(F2,V(.07,-.1,-.1)),(F3,V(.03,-.1,-.08))):p.tube('wing1*','horn',[tuple(a-d*.1),tuple(a+d*.5+V(0,.012,0)),tuple(a+d)],[.013,.01,.001],5,both=True,smooth=1)
    sc=lambda u:1-.17*(1-abs(u*2-1)**2)-.03*abs(np.sin(u*15))
    p.sheet('wing1*','sail',[[tuple(W),tuple(W*.5+E*.5+V(0,.04,.01)),tuple(E)],[tuple(W*.6+F2*.4+V(.01,.04,0)),(.64,.74,-.13),tuple(E*.62+F2*.38)],[tuple(F2),tuple(F2*.5+E*.5),tuple(E+V(.01,-.02,-.01))]],both=True,step=(8,5),rim=sc,thick=.01)
    p.sheet('wing1*','sail',[[tuple(W),tuple(W+V(.02,-.02,-.02)),tuple(W+V(.03,-.02,-.03))],[tuple(W*.5+F3*.5+V(.01,.04,0)),(.52,.75,-.17),tuple(W*.5+F2*.5+V(.015,.05,0))],[tuple(F3),tuple(F2*.5+F3*.5),tuple(F2)]],both=True,step=(6,5),rim=sc,thick=.01)
    p.sheet('wing0*','sail',[[tuple(S0),tuple(S0*.5+W*.5),tuple(W)],[tuple(S0*.5+R*.5),(.24,.6,-.1),tuple(W*.5+F3*.5+V(0,.03,0))],[tuple(R),tuple(R*.5+F3*.5+V(0,-.02,0)),tuple(F3)]],both=True,step=(8,6),rim=sc,thick=.01)
    p.tube('tail+','scaly',T,[.044,.045,.04,.035,.029,.023,.016,.005],7,smooth=2);U=np.array(T);p.sheet('tail+','saw',[[tuple(q+V(0,.02,0)) for q in U],[tuple(q+V(0,.115-.09*(i/7)**1.3,-.035)) for i,q in enumerate(U)]],step=(33,2),rim=lambda u:.3+.7*((u*22)%1<.25),thick=.016,along='u')
    hide=_lattice('5c4048','3c2430',n=15);wal=lambda c:mix(hide(c),mix(rgb('b85c18')[None],rgb('5c2408')[None],sm(.3,.8,abs((c.P[:,2]*24)%1-.5)*2)),sm(.1,-.15,c.N[:,1]))
    p.coat('dragonkite',hide=wal,scaly=lambda c:mix(hide(c),rgb('9c4c18')[None],sm(-.3,-.7,c.N[:,1])*.8),linen=cloth('b8b4b0','6c7088'),pole=_pole(),maw='4c100c',tooth=bone('f0ecdc','b8ac90'),eye=eye('f0b018',slit=.35,size=.55,iris_at=.9),horn=_grad('2c5cc0','2c2884',.55),frill=lambda c:mix(mix(rgb('c06418')[None],rgb('70300c')[None],sm(.35,.75,fbm(c.P*18,2))),rgb('481c10')[None],sm(.85,1,c.uv[:,1])),spine=_grad('6c2450','a03c9c',.4),lamp=lambda c:mix(rgb('74505c')[None],rgb('281820')[None],np.maximum(sm(.16,.05,np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(c.uv[:,1],1-c.uv[:,1]))),sm(.1,.03,np.minimum(abs(c.uv[:,0]-c.uv[:,1]),abs(c.uv[:,0]+c.uv[:,1]-1)))))*(.8+.4*fbm(c.P*30,2))[:,None],saw=lambda c:mix(rgb('c86818')[None],rgb('6c2c54')[None],np.maximum(sm(.75,1,c.uv[:,1]),sm(.12,.04,abs((c.uv[:,0]*22)%1-.12))))*(.75+.5*fbm(c.P*24,2))[:,None],
        sail=lambda c:mix(mix(rgb('34208c')[None],rgb('1a1048')[None],sm(.3,.7,fbm(c.P*7,3))),rgb('9c9cb4')[None],sm(.13,.09,cells(np.stack([c.uv[:,0]*4,c.uv[:,1]*4,c.P[:,0]*0+2],-1),'near'))*sm(.35,.5,c.uv[:,1])*.85)*(1-.4*sm(.88,1,c.uv[:,1]))[:,None])
    p.over(lambda c,o:shadeby(o,line(c,[(.018,.535,.5),(.02,.53,.51)],.008)*c.m('hide'),.8));deep(p,1.12,.1)
    def fly(t,a,l,k):return both({'root':(0,3*S(t),5*S(t+.6)),'body':(l,0,0,.0,.035*S(2*t),0),'neck':(5*S(2*t),6*S(t),0),'head':(-l*.6+5*S(2*t-.5),6*S(t-.4),0),'jaw':(4+6*S(2*t),0,0),'rear':(5*S(2*t-1),4*S(t-1),0),'wing0*':lambda s:(0,0,s*(-8+a*S(k*t))),'wing1*':lambda s:(0,0,s*(-6+a*.7*S(k*t-.8)))},{q:(lambda i:lambda s:(9*S(2*t-i*.7+s*.5)+(16 if l else 0),0,s*6*S(2*t+i)))(i) for i,q in enumerate(('leg*','paw*','hind*','hpaw*'))},wave(t,'tail',7,6,.75),wave(2*t,'tail',7,2.2,.9,0))
    p.clip('Idle',3.6,lambda t:fly(t,12,0,2),48);p.clip('Run',1.8,lambda t:fly(t,24,10,2),40);return p
@pet
def comp_tuskarrkite():
    p=Pet('comp_tuskarrkite',300);p.lift=dict.fromkeys(('green','blue','red','fin','tail','tag'),1.1);p.bone('body',(0,1.0,0));p.bone('rear',(0,1.0,-.18),'body');p.bone('fan',(0,1.0,-.34),'rear');p.bone('tagA*',(.14,.93,.1),'body');p.bone('tagB*',(.13,.93,-.06),'body');p.bone('tagC*',(.09,.95,-.22),'rear')
    Y=1.0;L=lambda part,m,prof,z,n=6,sq=(1,1),cr=20:p.lathe(part,m,prof,c=(0,Y,z),rot=(90,0,0),n=n,crease=cr,squash=sq)
    L('body','panel',[(.125,.0),(.172,.045),(.178,.13),(.165,.19)],.17,8);L('body','mask',[(.165,.19),(.15,.215),(.085,.2),(.075,.15),(.0,.14)],.17,8)
    for z,q in((.165,.176),(.36,.168)):p.tube('body','pole',[(q*np.sin(a),Y+q*np.cos(a),z) for a in np.linspace(0,2*PI,9)],.013,4,smooth=1,cap=False)
    for i in range(8):a=(i+.5)*PI/4;p.tube('body','pole',[(q*np.sin(a),Y+q*np.cos(a),z) for q,z in((.17,.2),(.165,.05),(.15,-.1),(.105,-.24),(.04,-.36))],[.013,.013,.012,.011,.009],4,smooth=1)
    L('body','core',[(.0,.0),(.06,.05),(.13,.2),(.145,.38),(.12,.44)],-.27,8)
    for part,z,q,h in(('body',.03,.172,.085),('body',-.115,.156,.07)):
        L(part,'shield',[(q-.012,0),(q,.012),(q+.004,h-.012),(q-.006,h)],z,8)
        for k in(0,h):p.tube(part,'pole',[((q+.004)*np.sin(a),Y+(q+.004)*np.cos(a),z+k) for a in np.linspace(0,2*PI,9)],.011,4,smooth=1,cap=False)
    fin=lambda part,m,a,b,c,st=(5,5),th=.02,both_=False,bu=0:p.sheet(part,m,[a,b,c],step=st,thick=th,both=both_,bulge=bu)
    fin('body','fin',[(0,Y+.15,.13),(0,Y+.17,.07),(0,Y+.15,.02)],[(0,Y+.25,.09),(0,Y+.26,.045),(0,Y+.24,.005)],[(0,Y+.42,-.0),(0,Y+.42,-.004),(0,Y+.41,-.01)]);fin('body','fin',[(0,Y+.14,-.04),(0,Y+.15,-.08),(0,Y+.13,-.12)],[(0,Y+.2,-.07),(0,Y+.21,-.1),(0,Y+.19,-.13)],[(0,Y+.33,-.13),(0,Y+.33,-.135),(0,Y+.32,-.14)])
    fin('body','fin2',[(.04,Y-.15,.13),(.05,Y-.16,.07),(.04,Y-.15,.02)],[(.06,Y-.25,.09),(.065,Y-.26,.045),(.06,Y-.23,.0)],[(.05,Y-.36,.0),(.05,Y-.36,-.005),(.05,Y-.35,-.01)],both_=True);fin('body','fin2',[(.03,Y-.13,-.05),(.03,Y-.14,-.08),(.03,Y-.12,-.12)],[(.045,Y-.19,-.08),(.045,Y-.2,-.1),(.045,Y-.18,-.14)],[(.04,Y-.29,-.14),(.04,Y-.29,-.145),(.04,Y-.28,-.15)],both_=True)
    for x in(-1,1):p.sheet('fan','fin2',[[(0,Y+.035*k*1.0,-.33) for k in(-1,0,1)],[(x*.02,Y+.09*k-.02,-.42) for k in(-1,0,1)],[(x*.035,Y+.17*k-.04,-.5) for k in(-1,0,1)],[(x*.05,Y+.26*k-.06,-.57-.04*abs(k)) for k in(-1,0,1)]],step=(8,5),rim=lambda u:1-.42*(1-abs(u*2-1)**1.3),thick=.018)
    for part,x,z,w,l in(('tagA*',.15,.115,.032,.17),('tagA*',.17,.045,.022,.12),('tagB*',.145,-.06,.032,.19),('tagC*',.1,-.2,.026,.15)):p.sheet(part,'tag',[[(x-.01,Y-.07,z+w*k) for k in(-1,0,1)],[(x+.02,Y-.07-l*.5,z+w*k+.006) for k in(-1,0,1)],[(x+.022,Y-.07-l,z+w*k*1.05-.004) for k in(-1,0,1)]],both=True,step=(2,3),thick=.012)
    for i in range(8):
        a=(i+.5)*PI/4
        for z in(.2,.33):q=.172;p.box('body','peg',(q*np.sin(a)*1.03,Y+q*np.cos(a)*1.03,z),(.012,.01,.012),(0,0,-np.degrees(a)),bevel=.2)
    def streamer(n,pts,ws,parent,k):
        p.chain(n,pts,parent);Q=curve(np.array(pts),4);p.tube(n+'+','rope',pts,[.012]*(len(pts)-1)+[.004],4,smooth=2);m=len(ws);D=np.linspace(0,len(Q)-1.01,m+1)
        for i in range(m):
            a,b=(Q[int(x)]*(1-x%1)+Q[min(int(x)+1,len(Q)-1)]*(x%1) for x in D[i:i+2]);d=nrm(b-a);sd=nrm(np.cross(d,(1,0,0)));sd=nrm(sd*np.cos(i*1.9)+np.cross(d,sd)*np.sin(i*1.9)*.75);w=ws[i];g=nrm(np.cross(d,sd));bone_=f'{n}{min(int((D[i]+D[i+1])/2/4),len(pts)-2)}'
            p.sheet(bone_,('green','blue','red')[(i+k)%3],[[tuple(a-sd*.008),tuple(a+sd*.012)],[tuple(a*.72+b*.28-sd*w*.55),tuple(a*.72+b*.28+sd*w*1.25+g*w*.25)],[tuple(a*.4+b*.6-sd*w*.3),tuple(a*.4+b*.6+sd*w*.45-g*w*.15)],[tuple(b-sd*w*.5+d*w*.1),tuple(b+sd*w*.75)]],step=(2,4),thick=.014)
    streamer('main',[(0,Y+.02,-.38),(0,Y+.1,-.58),(0,Y+.17,-.8),(0,Y+.21,-1.02),(0,Y+.26,-1.24),(0,Y+.28,-1.46),(0,Y+.27,-1.66)],[.085,.1,.075,.085,.09,.065,.07,.07,.05,.055],'fan',2)
    streamer('top',[(0,Y+.41,.0),(0,Y+.55,-.07),(0,Y+.7,-.16),(0,Y+.84,-.27),(0,Y+.97,-.4)],[.045,.055,.04,.045,.045,.032,.035],'body',2);streamer('low',[(0,Y-.33,-.02),(0,Y-.46,-.12),(0,Y-.6,-.22),(0,Y-.75,-.32),(0,Y-.9,-.4)],[.04,.05,.04,.045,.045,.035,.035],'body',1);streamer('wee',[(0,Y+.31,-.14),(0,Y+.38,-.24),(0,Y+.43,-.36),(0,Y+.45,-.5)],[.025,.03,.024,.026,.02],'rear',0)
    def panel(c):
        a=np.arctan2(c.N[:,0],c.P[:,1]-Y);an=abs(np.arctan2(c.P[:,0],c.P[:,1]-Y));v=(c.P[:,2]-.17)/.19;m=fbm(c.P*20,3);hid=mix(rgb('5c4634')[None],rgb('241a16')[None],sm(.3,.7,m));sky=mix(rgb('a4c0c8')[None],rgb('6c8c9c')[None],sm(.35,.7,m));o=np.where((an<.4)[:,None],mix(rgb('8c6844')[None],rgb('4c3424')[None],m),np.where((an<1.2)[:,None],sky,hid))
        r_=np.hypot((an-.82)*.165,(v-.5)*.19);o=mix(o,rgb('c02c1c')[None],sm(.052,.046,r_)*sm(.022,.028,r_));o=mix(o,rgb('e8dcc4')[None],sm(.026,.022,r_));o=mix(o,rgb('201410')[None],sm(.012,.008,r_));o=mix(o,rgb('181010')[None],np.maximum(sm(.05,.02,abs(an-1.2)),sm(.05,.02,abs(an-.4)))*.8);st=(abs(an-1.27)<.05)*(np.sin(v*50)>.2);o=mix(o,rgb('d8c8a0')[None],st*.8);sw=line(c,[(0,Y+.2,.2),(.03,Y+.2,.23),(.0,Y+.2,.26),(.02,Y+.2,.29),(0,Y+.2,.32)],.008);return mix(o,rgb('c8a870')[None],sw*(an<.4)*.9)
    def shield(c):
        an=np.arctan2(c.P[:,0],c.P[:,1]-Y);q=np.stack([an*3.2,c.P[:,2]*34,an*0],-1);r_=np.floor(q[:,1]);x=q[:,0]*1.6+(r_%2)*.5;fx=x-np.floor(x)-.5;fy=q[:,1]-r_;k=_h(np.stack([np.floor(x),r_,r_*0],-1).astype(int));col=np.where((k<.4)[:,None],rgb('8cb4c4')[None],np.where((k<.65)[:,None],rgb('9c3c28')[None],rgb('5c5450')[None]));return mix(col*(.75+.45*fy)[:,None],rgb('1c1614')[None],np.maximum(sm(.36,.48,abs(fx)),sm(-.1,.06,(1-fy)*-1+.95-1.2*fx*fx-.0*fy)*0+sm(.16,.03,fy)))
    def cloth_(a,b,t):return lambda c:mix(mix(rgb(a)[None],rgb(b)[None],sm(.35,.7,fbm(c.P*13,3))),rgb(t)[None],np.maximum(sm(.12,.05,abs(np.sin(c.uv[:,1]*9+c.uv[:,0]*4)*.5)),sm(.8,.98,abs(c.uv[:,0]*2-1)))*.45)
    p.coat('tuskarrkite',panel=panel,mask=lambda c:mix(mix(rgb('5c4028')[None],rgb('c8a468')[None],sm(.45,.7,fbm(c.P*24,2))),rgb('f4e8b8')[None],sm(.095,.08,np.hypot(c.P[:,0],c.P[:,1]-Y))),pole=_pole('b08c5c','6c4c2c'),core=lambda c:mix(rgb('4c3c30')[None],rgb('1c1512')[None],sm(.3,.7,fbm(c.P*16))),shield=shield,peg='e4d4ac',rope='9c6c44',
        fin=lambda c:mix(mix(rgb('9cc0cc')[None],rgb('5c8090')[None],sm(.3,.7,fbm(c.P*24,2))),rgb('b8341c')[None],sm(.24,.16,abs(c.uv[:,0]-.5)+.12*c.uv[:,1])*sm(.02,.12,c.uv[:,1]))*(1-.55*sm(.8,1,abs(c.uv[:,0]*2-1)))[:,None],fin2=lambda c:mix(rgb('5c5a5c')[None],rgb('241c1c')[None],sm(.3,.75,fbm(c.P*V(22,8,22),2)+.12*np.sin(c.uv[:,0]*28)))*(1-.4*sm(.85,1,c.uv[:,1]))[:,None],
        tag=lambda c:mix(rgb('f0e4c4')[None],rgb('a89468')[None],np.maximum(sm(.25,.0,c.uv[:,1]),sm(.55,.75,fbm(c.P*26)))*.8),green=cloth_('74b444','3c7424','d0e088'),blue=cloth_('2c74c4','1c3c84','8cc8e8'),red=cloth_('c4442c','7c2014','eca070'))
    deep(p,1.15,0)
    def fly(t,l,k):return both({'root':(0,5*S(t),6*S(t+.7)),'body':(l+3*S(2*t),0,0,0,.04*S(t),0),'rear':(0,5*S(k*t-.5),0),'fan':(0,15*S(k*t-1),0),'tagA*':lambda s:(7*S(3*t),0,s*(8+9*S(3*t+s))),'tagB*':lambda s:(8*S(3*t-.7),0,s*(8+9*S(3*t-.6+s))),'tagC*':lambda s:(8*S(3*t-1.4),0,s*(8+9*S(3*t-1.2+s)))},wave(k*t,'main',6,8,.9,1),wave(t,'main',6,2.5,.9,0),wave(k*t,'top',4,10,.8,2,at=1),wave(t,'top',4,4,.9,0),wave(k*t,'low',4,10,.8,2),wave(t,'low',4,4,.9,0,at=2),wave(k*t,'wee',3,12,.8,1,at=2))
    p.clip('Idle',3.4,lambda t:fly(t,0,2),48);p.clip('Run',1.6,lambda t:fly(t,-6,2),36);return p
