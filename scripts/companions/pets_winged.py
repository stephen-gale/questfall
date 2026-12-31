"""What flies, struts and waddles: chickens, parrots, owls, dragonhawks, moths, the phoenix, the kites..."""
from petkit import *
# ---- feathers
def rows(*ls,edge=.3,fleck=None):
    """a wing's paint, u along its span, v from its leading edge back: rows of feathers, each over the next: (where it ends, how many, colour, colour of its tips)"""
    def f(c):
        u,v=c.uv[:,0],c.uv[:,1];o=None;up=c.N[:,1]
        for k in range(len(ls)-1,-1,-1):
            end,n,a,t=ls[k][:4];a,t=rgb(a),rgb(t);s0=ls[k-1][0] if k else 0.;s=u*n+(k%2)*.5;i=np.floor(s);fx=s-i-.5;h=_T[((i*37+k*91).astype(int))&4095] if False else np.sin(i*12.9+k*78.2)*.5+.5
            l=clip((v-s0*.8)/(end-s0*.8),0,1);rim=end+.02-(end-s0)*1.5*fx*fx*(1 if k<len(ls)-1 else 0);w=mix(a[None],t[None],sm(.25,.85,l+.12*(h-.5)))*(.82+.3*h)[:,None];w=w*(.93+.12*np.sin((v*60+abs(fx)*14)*2))[:,None]
            w=mix(w,w*edge,clip(sm(.33,.49,abs(fx))*.85+(sm(.05,.0,rim-v)*.8 if k<len(ls)-1 else 0),0,1));w=mix(w,clip(w*1.5+.06,0,1),sm(.09,.02,abs(fx))*.7)
            o=w if o is None else mix(o*(1-.45*sm(.07,0,v-rim))[:,None],w,(v<rim)*1.)
        if fleck is not None:o=mix(o,rgb(fleck)[None],sm(.58,.66,fbm(np.stack([u*22,v*16,u*0],-1),2))*sm(.45,.2,v)*.8)
        return o
    return f
def feather(p,part,m,a,b,w,side=(1,0,0),bend=0.,both=False,step=(2,4),thick=.012,blunt=.35,at=.55):
    """one flat feather from a to b, `w` half its width across `side`, `bend` how far its middle stands out, `blunt` how wide its tip"""
    a,b,s=V(*a),V(*b),V(*side);d=nrm(b-a);s=nrm(s-d*(s@d));n=np.cross(d,s);L=lambda q,k:[q-s*w*k,q,q+s*w*k]
    p.sheet(part,m,[L(a,.4),L(a+(b-a)*at*.6+n*bend*.8,.9),L(a+(b-a)*at*1.25+n*bend,1.),L(a+(b-a)*.93+n*bend*.25,blunt*1.5),L(b,blunt*.25)],both=both,thick=thick,step=step)
def zig(n,deep=.16):return lambda u:1-deep*abs((u*n)%1*2-1)**1.4
def wing(p,sh,el,wr,chord,n=11,hand=8,reach=.7,least=.42,fw=.05,flight='flight',cover='wing',arm='arm',spread=(4,74),root='chest',droop=0.,armr=(.05,.042,.034),back=0.,deep=.16,quillat=None):
    """a bird's wing, spread level: shoulder, elbow, wrist, how wide it is behind them (3), its feathers' count, and the hand's fan of long ones. Bones wing0*, wing1*, hand*"""
    sh,el,wr=V(*sh),V(*el),V(*wr);p.bone('wing0*',tuple(sh),root);p.bone('wing1*',tuple(el),'wing0*');p.bone('hand*',tuple(wr),'wing1*')
    L=curve(np.array([sh,el,wr]),2);C_=np.interp(np.linspace(0,1,len(L)),[0,.5,1],chord);t=np.linspace(0,1,len(L));F=[[tuple(q+V(back*(1-u)*k-0*k,(.03*np.sin(k*PI*.9)-droop*k),-c*k)) for q,c,u in zip(L,C_,t)] for k in(-.0,.33,.66,1.)]
    p.sheet('wing*+',cover,F,both=True,step=(2*n,5),rim=zig(n,deep),thick=.02,along='u')
    p.tube('wing*+',arm,[tuple(q) for q in L],[*np.interp(np.linspace(0,1,len(L)),[0,.5,1],armr)],7,both=True,smooth=2,flat=.62,up=(0,1,0))
    for i in range(hand):
        k=i/(hand-1);a=np.radians(spread[0]+(spread[1]-spread[0])*k);l=reach+(least-reach)*k**1.2;r=wr+V(-.03*k*2,-.004*i,-chord[2]*.42*k);d=V(np.cos(a),-.05-droop*.3,-np.sin(a));feather(p,'hand*',flight,r,r+d*l,fw,side=(np.sin(a),0,np.cos(a)),bend=.02,both=True,step=(2,4),blunt=.45,thick=.012)
    p.tube('hand*',arm,[tuple(wr+V(-.01,0,0)),tuple(wr+V(reach*.2,-.005,-.012)),tuple(wr+V(reach*.42,-.012,-.035))],[armr[2],armr[2]*.75,.006],6,both=True,smooth=2,flat=.55,up=(0,1,0))
def claws(p,part,at,toe=.1,r=.018,talon=.05,skin='leg',nail='claw',back=True,both=True,curl=.0,fan=26):
    """a bird's foot at the end of its shank: three toes and one behind, each with its nail"""
    at=V(*at)
    for a,l in((-fan,.9),(0,1.08),(fan,.9))+(((180,.7),) if back else()):
        a=np.radians(a);d=V(np.sin(a),0,np.cos(a));m=at+d*toe*l*.55+V(0,r*.5,0);e=at+d*toe*l+V(0,-curl*toe,0);p.tube(part,skin,[tuple(at),tuple(m),tuple(e)],[r*.95,r*.95,r*.72],6,both=both,smooth=1);p.tube(part,nail,[tuple(e-d*r*.3+V(0,r*.2,0)),tuple(e+d*talon*.55+V(0,-talon*(.05+curl*.6),0)),tuple(e+d*talon+V(0,-talon*(.12+curl*1.6)-r*.3,0))],[r*.75,r*.5,.0015],5,both=both,smooth=1,cap=False)
def flying(p,secs=1.05,run=.62,amp=34,mid=4,bob=.035,lean=10,tail=(),legs=('leg*',),body='body',head='head',wave_=None):
    """a bird's two clips: hovering, and flying on"""
    def go(t,a,m,l,b):
        o=both(flap(t,'wing0*',a,m,'wing1*',a*.62,.75),{'hand*':lambda s:(0,0,s*(a*.55*S(t-1.45)))},{body:(l,0,0,0,-b*S(t-.35),0),head:(-l*.75+3*S(t),0,0)})
        for i,q in enumerate(tail):o=both(o,{q:(-5*S(t-.8-i*.5)*(1+.3*i)-(l*.3 if l>5 else 0),0,0)})
        for q in legs:o=both(o,{q:lambda s:((12 if l>5 else 0)+6*S(t-.6),0,s*2*S(t))})
        return both(o,wave_(t)) if wave_ else o
    p.clip('Idle',secs*3,lambda t:both(go(3*t,amp,mid,0,bob),{head:(2*S(t),12*S(t),3*S(2*t))}),48);p.clip('Run',run*2,lambda t:go(2*t,amp*.95,mid+2,lean,bob*.7),32)

def _parrotbody(p):
    """the parrot's own (and the hawk owl's, who stands on it in WoW): the trunk, the legs, the ruff, the wings"""
    p.bone('body',(0,.5,0));p.bone('chest',(0,.54,.1),'body');p.bone('head',(0,.62,.27),'chest');p.bone('leg*',(.07,.4,-.05),'body');p.bone('shin*',(.09,.28,-.02),'leg*')
    p.skin(.03,1)
    p.ell('body','coat',(0,.52,.02),(.135,.135,.2),(-14,0,0));p.ell('chest','coat',(0,.55,.14),(.13,.13,.13));p.ell('chest','breast',(0,.47,.12),(.1,.09,.13));p.ell('body','coat',(0,.47,-.16),(.1,.095,.14),(-18,0,0));p.cap('body','coat',(0,.47,-.2),(0,.41,-.34),.075,.045)
    p.cap('chest','coat',(0,.57,.17),(0,.62,.29),.105,.09);p.cap('leg*','coat',(.065,.44,-.06),(.09,.3,-.03),.07,.045)
def _shanks(p):
    p.tube('shin*','leg',[(.09,.33,-.03),(.095,.24,-.035),(.1,.17,.0)],[.036,.027,.028],7,both=True,smooth=2);claws(p,'shin*',(.1,.165,.0),toe=.085,r=.021,talon=.075,curl=.3)
def _ruff(p,m='ruff',n=9,y=0,l=.15,w=.042):
    for j,(z,yy,r,ll) in enumerate(((.2,.6,.1,1.),(.09,.57,.115,1.15),(-.04,.545,.115,1.1))):
        for i in range(n-j*2):
            a=np.radians(-105+210*(i+.5)/(n-j*2));d=V(np.sin(a),np.cos(a),0);b=V(0,yy+y,z)+d*r*V(1.05,.95,0);feather(p,'chest',m,b-V(0,0,-.03),b+d*l*ll*.42+V(0,-.02,-l*ll),w,side=np.cross(d,(0,0,1)),bend=.012,step=(2,3),thick=.014,at=.5)

@pet
def comp_parrot():
    p=Pet('comp_parrot',2100);_parrotbody(p);p.bone('tail',(0,.43,-.3),'body')
    p.skin(.012,.6)
    p.ell('head','head',(0,.66,.34),(.088,.092,.1));p.ell('head','head',(0,.62,.27),(.09,.09,.09));p.ell('head','cheek',(.045,.635,.37),(.05,.055,.058),both=True);p.ell('head','head',(.035,.705,.39),(.04,.022,.05),(0,0,-14),both=True);p.ell('head','cheek',(0,.6,.36),(.05,.045,.06))
    p.tube('head','beak',[(0,.678,.41),(0,.688,.47),(0,.66,.525),(0,.6,.535),(0,.56,.515)],[.05,.052,.042,.022,.003],9,smooth=3);p.tube('head','maw',[(0,.63,.41),(0,.615,.47),(0,.6,.5)],[.034,.026,.008],7,smooth=2);p.tube('head','beak2',[(0,.605,.4),(0,.578,.45),(0,.575,.49)],[.038,.034,.012],8,smooth=2)
    p.ball('head','eye',(.045,.678,.36),(.022,.022,.014),look=(.8,.12,.62),both=True,sit=.6,n=12)
    feather(p,'head','crest',(0,.735,.37),(0,.955,.3),.042,bend=-.035,step=(4,6),thick=.022,blunt=.8);feather(p,'head','crest',(0,.735,.33),(0,.9,.24),.036,bend=-.03,step=(4,5),thick=.02,blunt=.7)
    for x in(-1,1):
        for i in range(3):feather(p,'head','ruff',(x*(.07+.01*i),.66-.035*i,.3-.02*i),(x*(.13+.01*i),.65-.06*i,.17-.02*i),.034,side=(0,1,.2),bend=.0,step=(2,3))
    _ruff(p);_shanks(p)
    for i,x in enumerate((-2,2,-1,1,0)):
        k=abs(x);feather(p,'tail','tail',(x*.018,.43+.004*(2-k),-.3),(x*.052,.3+.012*(2-k),-.86+.07*k),.034,bend=.02,step=(2,5),blunt=.55,thick=.014)
    for x in(-2,-1,0,1,2):feather(p,'tail','under',(x*.02,.385,-.27),(x*.075,.24,-.54+.03*abs(x)),.026,step=(2,4),blunt=.3)
    wing(p,(.1,.59,.13),(.46,.64,.17),(.86,.6,.1),(.44,.45,.36),n=11,hand=8,reach=.74,least=.42,fw=.052)
    def one(a,d,breast,wr,fl,crest,tail,under,face=None,beak='4a3a30',eye_='e07818',ring='e8d048',leg='6f7a66',head=None,arm=None):
        c=plumage(a,d,n=13);h=head or c;F=rgb(face) if face else None;f=h if not face else (lambda c:mix(h(c),flat(face,k=.25)(c),sm(.43,.36,np.linalg.norm((c.P-V(0,.64,.4))*(1,1,.9),axis=1)*3.2)*sm(.728,.705,c.P[:,1])))
        return dict(coat=c,breast=plumage(breast,d,n=12),head=f if face else h,cheek=f if face else h,ruff=quill(a,d,tip_at=.8),beak=_horny(beak),beak2=_horny(beak),maw='b02a20',eye=eye(eye_,size=.5,iris_at=.62,rim=ring),crest=quill(crest[0],crest[1],tip_at=.7),leg=bands(leg,mix(rgb(leg),V(.1,.12,.1),.55),9,.5,.2),claw=bone('4a4640','0c0c0c'),tail=quill(*tail),under=quill(*under),wing=wr,arm=arm or plumage(a,d,n=16),flight=fl)
    p.coat('hyacinthmacaw',**one('2060b4','0c2a62','1c56a6',rows((.2,16,'1c4c96','3a8ad0'),(.33,14,'e4dc98','d8823a'),(.52,12,'1a4a90','2468b4'),(.68,11,'1f80c8','4cc4ee'),(1,11,'7c1a9c','a838c4')),quill('2f9cdc','9426b2',tip_at=.17),('2470ba','8cd4f4'),('1a4c80','2878a0'),('8a22a8','a83cc0'),beak='5a4430'))
    p.coat('greenwingmacaw',**one('cc2016','6c0c0a','c01c14',rows((.24,16,'c42016','8c100c'),(.36,14,'d03018','3a60b0'),(.54,12,'2a78c4','a8dcf0'),(.7,11,'2070b0','1c98b8'),(1,11,'146a78','2f9c78')),quill('9cd8e8','1c7a72',tip_at=.18,shaft='c8e8b0'),('c82818','8c1410'),('c42418','7c1410'),('2c78b8','3a98d0'),face='f2ece0',beak='3c3630',eye_='e0b020',ring='20160f'))
    p.coat('bloodparrot',**one('8c1414','1a0808','6c0f10',rows((.24,16,'7a1212','2a0a0a'),(.38,14,'a01c18','1c0c0c'),(.54,12,'300c0c','8a1c18'),(.66,11,'5a1614','d8d0c8'),(1,11,'20201f','4c524e')),quill('d8d0c8','2c3230',tip_at=.18,shaft='a8b0a8'),('7c1412','2a0808'),('7c1412','24100e'),('5c1210','2a1210'),beak='241f1e',eye_='c86018',ring='3a100c'))
    p.coat('cockatiel',**one('b4b4c4','4e4e60','d4d4de',rows((.22,16,'8c88a2','54506a'),(.36,14,'c8c8d6','5a5870'),(.54,12,'6c6c80','e0e0e8'),(.68,11,'5c6070','c8ccd4'),(1,11,'4c5058','b8bcc4')),quill('e6e6ec','5e646c',tip_at=.2,shaft='f0e4e8'),('b8b8c0','f4f4f4'),('8c8c90','5c5c60'),('e8341c','c0200f'),face='f4f4fa',beak='1a2034',eye_='38c8c8',ring='d8e8f0'))
    p.coat('senegal',**one('2c9a24','0f4410','2a9022',rows((.2,16,'258a20','0f4a12'),(.32,14,'3a6a28','1c2418'),(.52,12,'3a3e3a','8a908a'),(.66,11,'20241f','6c6c5c'),(1,11,'b4520e','e8841c')),quill('3a3428','da701a',tip_at=.16,shaft='f8b04c'),('249020','3cb030'),('2a8a24','1c5c18'),('cc6a18','e88a24'),beak='28282c',eye_='e89018',ring='f07018'))
    p.coat('miniwing',**one('dcdcf0','8a88b8','e8ecf8',rows((.24,16,'f0f0f8','a8a0d0'),(.4,13,'e4e4f4','9088c4'),(.54,12,'30306c','b8c0e8'),(.68,11,'e8f0fa','a0d0f0'),(1,11,'16286e','2844a0'),fleck='3a3080'),quill('dcecf8','1a3488',tip_at=.17,shaft='4c70c8'),('dcdce8','ffffff'),('a8a8b8','7c7c90'),('4c4c94','2c2c70'),beak='2a2c48',eye_='4080d0',ring='c8d8f0'))
    def lines(c,o):
        o=shadeby(o,line(c,[(.02,.705,.45),(.05,.712,.4),(.088,.695,.35)],.007)*c.m('head','cheek'),.55);k=spot(c,(.018,.7,.485),.009)*c.m('beak');return shadeby(o,k,.7)
    p.over(lines);p.over(lambda c,o:tint(o,'f07a1c',spot(c,(.085,.63,.35),(.03,.04,.045))*c.m('head','cheek')*.9),['senegal']);p.over(lambda c,o:tint(o,'2a2874',sm(.6,.66,fbm(c.P*13,2))*c.m('coat','ruff','head')*.8),['miniwing'])
    flying(p,.95,.6,36,2,tail=('tail',));return p
def _horny(a):
    a=rgb(a);return lambda c:mix(a[None]*1.35,a[None]*.45,sm(.2,1,c.uv[:,1]))*(.75+.5*fbm(c.P*V(60,20,60)))[:,None]
