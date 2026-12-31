from mould import *
# Silithid beetles and reavers. Words shared by every insect of Ahn'Qiraj: glossy chitin, thighs like fringed plates, scythes for shins
def ramp(*stops,by='y',streak=.18,n=26,edge=None):
    """chitin: colours by how far a face looks up (`by='y'`, -1..1) or along it (`by='v'`, 0..1), grained along its length, a dark rim"""
    X=[s[0] for s in stops];K=np.array([rgb(s[1]) for s in stops])
    def f(c):
        t=c.N[:,1]+.35*(fbm(c.P/c.S*7,2)-.5) if by=='y' else c.uv[:,0]*2-1+.5*(fbm(c.P/c.S*9,2)-.5) if by=='u' else c.uv[:,1]+.12*(fbm(c.P/c.S*9,2)-.5);o=np.stack([np.interp(t,X,K[:,i]) for i in range(3)],-1)
        g=fbm(np.stack([c.uv[:,0]*n,c.uv[:,1]*3,c.P[:,0]*2/c.S],-1),2);o=o*(1-streak+2*streak*g)[:,None]
        return o if edge is None else mix(o,rgb(edge)[None],sm(.86,1.,abs(c.uv[:,0]*2-1))*.8)
    return f
def blade(root,mid,lit,tip=None,ridge=.75):
    """a scythe: dark, its ridge catching the light, coloured at the root"""
    r,m_,l=rgb(root),rgb(mid),rgb(lit);t=m_*.6 if tip is None else rgb(tip)
    def f(c):
        u,v=abs(c.uv[:,0]*2-1),c.uv[:,1];g=fbm(np.stack([u*9,v*4,v*0],-1),2);o=mix(m_[None],r[None],sm(.3,.0,v+.1*g));o=mix(o,l[None],sm(.55,.1,u+.3*(g-.5))*sm(.05,.3,v)*sm(1.02,.6,v)*ridge);o=mix(o,t[None],sm(.7,1.,v)*.8);return o*(1-.45*sm(.7,1,u))[:,None]
    return f
def ember(a,core=None):
    """a small bright eye: no white, no pupil"""
    a=rgb(a);k=clip(a*1.15+.12,0,1) if core is None else rgb(core);return lambda c:mix(a[None]*.8,k[None],sm(.6,1.1,c.L[:,2]))
def ribbed(a,d,n,way=(0,1,0),seam=True):
    """a belly in bands, dark between, a seam down its middle"""
    a,d=rgb(a),rgb(d);w=V(*way)
    def f(c):
        s=(c.P@w)/c.S*n;k=abs(s-np.floor(s)-.5)*2;g=fbm(c.P/c.S*V(4,30,30),2);o=mix(d[None],a[None],(sm(1,.55,k)*(.45+.75*g))*sm(.0,.25,k+.1));o=mix(o,(a*1.35+.03)[None],sm(.5,.62,k)*sm(.75,.64,k)*.5)
        if seam:o=mix(o,(d*.6)[None],sm(.05,.015,abs(c.P[:,0])/c.S)*.7)
        return o
    return f
def arcs(rows,n=9,a0=100):
    """a shell's rows, front to back: each (z of its top, height of its top, half width, height of its foot, how far back its foot lies, how pointed)"""
    o=[]
    for z,t,w,b,l,p in rows:
        r=[]
        for a in np.radians(np.linspace(a0,-a0,n)):q=max(np.cos(a),0);r.append((w*np.sin(a),b+(t-b)*(q**p if np.cos(a)>0 else np.cos(a)*.6),z+l*(1-np.cos(a))))
        o.append(r)
    return o
def leg(m,part,shin,a,k,tip,w=.3,spikes=5,sw=.13,m1='thigh',m2='shin',m3='spike',bow=.22,first=.3,sl=.22):
    """a thigh from a to k, a plate on edge with thorns under it, and a scythe from k to its tip"""
    a,k,tip=V(*a),V(*k),V(*tip);out=nrm((k-a)*(1,0,1));side=nrm(np.cross((0,1,0),out));d=nrm(k-a);up=nrm(V(0,1,0)-d*d[1])
    m.tube(part,m1,[a-d*.05*w,a+(k-a)*.3-up*w*.12,a+(k-a)*.72-up*w*.1,k-up*w*.05,k+d*w*.25],[w*.5,w*.95,w,w*.62,w*.3],n=8,flat=.5,up=side,smooth=2)
    for i in range(spikes):
        t=first+(.95-first)*i/max(1,spikes-1);p=a+(k-a)*t-up*w*(.9 if .25<t<.8 else .66);m.tube(part,m3,[p+up*w*.25,p+up*.02,p-up*sl*(1 if 0<i<spikes-1 else .7)+d*sl*.35*(t-.5)*2],[sl*.42,sl*.34,.004],n=5,smooth=1)
    o2=nrm((tip-k)*(1,0,1));L=np.linalg.norm(tip-k)
    m.tube(shin,m2,[k-up*w*.35-d*w*.25,k+up*w*.3+d*w*.1,k+(tip-k)*.35+(up*.6+o2*.5)*bow*L*.8,k+(tip-k)*.7+o2*bow*L*.35,tip],[sw*1.0,sw*1.35,sw*1.1,sw*.7,.005],n=6,flat=.55,up=side,smooth=2)
BEET={  # top, middle, low (of thighs and shells), dark (its patches), shin: root, dark, ridge; belly, its dark; beak's end
 'buruu':dict(t='3c3474',m='262454',l='141034',d='98200c',r='4c3a86',s='6c140c',i='c04418',b='54101e',bd='16040c',k='d85a14',e='ff4020',sp='c84a1c',sh=0),
 'kryy':dict(t='b06a10',m='94380c',l='500c2c',d='1c1030',r='a83a14',s='2c1214',i='a08a68',b='4e2414',bd='160806',k='90280c',e='ffa030',sp='d8841c',sh=1),
 'yaujj':dict(t='2c4cc0',m='16649c',l='0a6850',d='160e2c',r='1a5a90',s='1c1030',i='9484b8',b='2a1c40',bd='0a0616',k='145a60',e='60a0ff',sp='4668c0',sh=1),
 'vemm':dict(t='a43c24',m='84202c',l='4c0e48',d='1a1438',r='9c2430',s='28101c',i='c0a090',b='4c2c1a',bd='140806',k='7c1c34',e='ff7020',sp='cc6440',sh=1)}
def shellpaint(q,second=0.):
    t,m_,l,d=(rgb(q[k]) for k in 'tmld')
    def f(c):
        u,v=c.uv.T;a=abs(u*2-1);P=c.P/c.S;n=fbm(P*V(7,7,7)*1.6,3);A=P*V(1,1,1);A=np.stack([abs(P[:,0]),P[:,1],P[:,2]],-1);n2=fbm(A*9+3,2);o=mix(t[None],m_[None],sm(.25,.6,a+.2*(n-.5)));o=mix(o,l[None],sm(.55,1.,a+.15*(n-.5)))
        rib=abs(((a*7+.6*(v-.5)*a)%1)-.5)*2;o=o*(1-.32*sm(.8,1,rib)*sm(.3,.5,a))[:,None];o=o*(1+.35*sm(.55,.75,rib)*sm(.92,.8,rib)*sm(.3,.5,a))[:,None]
        if q['sh']:
            k=sm(.03,-.03,a-.2-.55*(n2-.42)-.16*sm(.3,.0,v)*(1-second)+.12*sm(.5,1,v)*(1-second));e=cells(A*V(8,5.5,5.5)+2.1,'near');k=np.maximum(k,sm(.36,.3,e)*sm(.16,.25,a)*sm(.62,.5,a));o=mix(o,(d*(.8+.5*n)[:,None]),k)
        else:
            ch=abs(((v+second)*3.2+a*1.1)%1-.5)*2;k=sm(.34,.24,a+.25*(n2-.5))*(.35+.65*sm(.2,.5,ch));cr=cells(A*V(6,4.5,4.5)+1.7);k=np.maximum(k,sm(.075,.02,cr)*sm(.95,.6,a));o=mix(o,(d*(.75+.8*n2)[:,None]),k);o=mix(o,(d*.35)[None],sm(.86,.98,ch)*sm(.36,.26,a)*.8)
            sw=abs(cells(A*V(5,5,5)+7,'near')*3%1-.5)*2;o=o*(1-.22*sm(.7,1,sw)*(1-k))[:,None]
        o=mix(o,(l*.4)[None],sm(.95,1,v)*.8);o=mix(o,(t*1.35+.05)[None],sm(.86,.91,v)*sm(.96,.93,v)*.55);return mix(o,(l*.35)[None],sm(.92,1,a)*.7)
    return f
@boss('buruu','kryy','yaujj','vemm')
def beetle():
    m=Mould('buruu',tris=2600,res=100);m.shift({'toea.*':(-.05,-.2,.12),'toeb.*':(-.05,-.1,0),'toec.*':(.1,.42,-.05)});m.grain=2.6;s=m.skin
    # the hunched body: a ribbed belly under the shell, a waist, a throat, a small tail end sat on the ground
    s(.06,1,'body');m.ell('hips','belly',(0,2.1,-.5),(1.0,1.0,.6),(-36,0,0));m.ell('hips','belly',(0,2.62,-.72),(.76,.6,.42),(-30,0,0));m.cap('hips','belly',(0,2.7,-.8),(0,3.2,-1.12),.42,.06);m.cap('hips','belly',(0,1.7,.2),(0,.95,.4),.42,.34)
    m.ell('hips','bib',(0,.62,.5),(.36,.46,.32));m.ell('hips','bib',(0,1.08,.62),(.27,.34,.2),(14,0,0))
    m.ell('hips','tail',(0,.42,-.1),(.5,.34,.6));m.cap('hips','tail',(0,.45,-.45),(0,.98,-1.12),.47,.1);m.ell('hips','tail',(0,.52,-.85),(.5,.5,.34),(-20,0,0));m.cap('hips','tail',(0,.7,-.95),(0,1.22,-1.16),.34,.05)
    # the shell: collar, two great plates, the tail's own
    m.sheet('hips','shell',arcs([(.98,1.92,.52,1.45,-.2,.7),(.62,2.36,.9,1.5,-.12,.62),(.1,2.78,1.15,1.6,-.05,.6),(-.22,2.98,1.16,1.72,.02,.6)],a0=96),step=(16,8),thick=.07)
    m.sheet('hips','shell2',arcs([(.0,2.8,1.1,1.68,-.05,.6),(-.42,3.1,1.12,1.72,-.0,.62),(-.78,3.22,1.0,1.9,.06,.7),(-1.04,3.32,.72,2.05,.2,.9)],a0=94),step=(16,7),thick=.07)
    m.sheet('hips','collar',arcs([(.6,2.22,.7,1.5,-.05,.7),(.92,1.95,.68,1.4,-.2,.72),(1.2,1.62,.56,1.3,-.34,.7)],a0=88),step=(24,4),thick=.04,rim=lambda u:.8+.2*abs(np.cos(u*PI*6)))
    m.sheet('hips','shell2',arcs([(.0,.86,.44,.5,0,.7),(-.4,1.0,.56,.5,0,.7),(-.8,1.16,.5,.62,.0,.8),(-1.14,1.34,.26,.8,.2,1)],a0=92),step=(12,6),thick=.05)
    # the head, its beak and pincers
    H=V(0,1.24,.98);s(.03,.7,'head');m.ell('head','face',H,(.25,.23,.34),(20,0,0));m.ell('head','face',H+(0,.12,.12),(.2,.12,.26),(24,0,0));m.ell('head','face',H+(.14,.05,.14),(.11,.1,.16),both=True);m.cap('head','face',H+(0,.02,.2),H+(0,-.13,.62),.15,.085);m.cap('head','bib',H+(0,-.06,-.2),(0,1.25,.5),.2,.25)
    m.tube('head','beak',[H+(0,-.02,.3),H+(0,-.13,.62),H+(0,-.27,.95),H+(0,-.36,1.2),H+(0,-.4,1.56)],[.13,.09,.095,.15,.006],n=6,flat=.5,up=(1,0,0),smooth=3)
    m.ball('head','eye',H+(.1,.06,.2),(.05,.042,.042),look=(.8,.2,.6),both=True,n=10,sit=.45)
    for x,z,l in((.17,.22,.44),(.07,.3,.34)):m.tube('jaw','pincer',[H+(x,-.08,z),H+(x*1.25,-.22,z+.14),H+(x*1.0,-.08-l,z+.1)],[.07,.055,.005],n=5,smooth=2,both=True)
    # his scythe arms, folded back
    m.tube('horn.*','thigh',[(.3,1.45,.62),(.72,1.4,.74),(1.0,1.36,.86)],[.17,.17,.1],n=6,flat=.6,up=(0,.3,1),smooth=2);m.tube('horn.*','thigh',[(1.02,1.34,.94),(1.12,1.5,.5),(1.16,1.66,.0),(1.12,1.72,-.2)],[.1,.15,.12,.03],n=6,flat=.45,up=(1,0,0),smooth=2)
    m.tube('horn.*','scythe',[(.96,1.3,1.02),(1.2,1.42,.42),(1.42,1.78,-.45),(1.46,2.3,-1.2),(1.34,2.95,-1.72)],[.06,.15,.16,.12,.005],n=6,flat=.42,up=(1,.2,.2),smooth=3)
    # legs
    leg(m,'lega.*','toea.*',(.36,.52,.5),(.95,.85,.97),(1.8,0,1.7),w=.3,sw=.12);leg(m,'legb.*','toeb.*',(.42,.6,-.05),(1.12,1.02,-.1),(2.1,0,-.2),w=.27,sw=.11,spikes=4);leg(m,'legc.*','toec.*',(.4,.62,-.5),(1.15,1.5,-1.0),(2.2,0,-1.95),w=.42,sw=.16)
    for n,q in BEET.items():
        sp=lambda k:rgb(q[k]);m.coat(n,belly=ribbed(q['b'],q['bd'],5.5,(0,.75,-.66)),tail=ribbed(q['b'],q['bd'],8,(0,.4,-.92)),bib=ramp((-.8,sp('l')),(0,sp('m')),(.8,sp('t'))),shell=shellpaint(q),shell2=shellpaint(q,.45),collar=shellpaint(q,.2),
            face=ramp((-.8,sp('l')),(-.1,sp('m')),(.6,sp('t'))),beak=ramp((0,sp('t')*.9),(.5,sp('m') if q['sh'] else sp('s')),(1,q['k']),by='v',edge=sp('l')*.6),pincer=ramp((0,sp('m')),(1,sp('k')),by='v'),eye=ember(q['e']),
            thigh=ramp((-.75,sp('l')),(-.1,sp('m')*.9),(.8,sp('t')),edge=sp('l')*.6,by='u',streak=.3),spike=ramp((0,sp('m')),(1,sp('sp')*1.15),by='v'),shin=blade(q['r'],q['s'],q['i'],tip=(sp('i')*.8 if not q['sh'] else None)),scythe=blade(q['r'],q['s'],q['i'],tip=(sp('i')*.7 if not q['sh'] else None),ridge=.95))
    H_=H
    def f(c,col):
        k=c.m('face');col=shadeby(col,k*line(c,[H_+(.24,.2,.06),H_+(.17,.17,.24),H_+(.06,.1,.42)],.03),.6);col=shadeby(col,k*spot(c,H_+(.2,.06,.22),(.08,.07,.08)),.55)
        b=c.m('bib');col=shadeby(col,b*sm(.9,1,abs((c.P[:,1]*5)%1-.5)*2),.45);return col
    m.over(f);m.fine(head=1.7);m.kind(eye='glow');return m

# The sand reavers, Kurinnaxx and Fankriss: long and low, a ringed belly hung beneath an armoured back, a bearded head, a long forked tail
REAV={'kurinnax':dict(t='a85a14',m='882408',l='3c0612',d='1c0c18',b='3c2838',bd='100810',r='5c1820',s='1a1018',i='4c3c4c',sp='d07418',e='e02808'),
      'fankris':dict(t='a88a28',m='a03010',l='580814',d='3c1408',b='4a4024',bd='12100a',r='4c0c18',s='26080c',i='581828',sp='c0701c',e='d82008')}
@boss('kurinnax','fankris')
def reaver():
    m=Mould('kurinnax',tris=2200,res=120);m.grain=2.6;s=m.skin
    s(.05,1,'body')
    m.run('hips','belly',[(0,.62,.75),(0,.52,.2),(0,.58,-.45),(0,.78,-1.05)],[.4,.52,.5,.33]);m.cap('tail_0','belly',(0,.8,-1.1),(0,.93,-1.6),.3,.17);m.cap('tail_1','belly',(0,.93,-1.6),(0,1.0,-2.1),.17,.1);m.cap('tail_2','belly',(0,1.0,-2.1),(0,1.0,-2.6),.1,.05)
    s(.03,.6,'head');H=V(0,.86,1.02);m.ell('head','face',H,(.42,.32,.32));m.ell('head','face',H+(0,.17,.05),(.33,.2,.3),(20,0,0));m.ell('head','face',H+(.3,.02,.12),(.16,.16,.2),both=True);m.ell('head','face',H+(.22,.17,.2),(.13,.1,.13),both=True)
    m.ell('head','face',H+(.33,-.2,.1),(.1,.16,.14),both=True)
    # the dark beard of ridges, his mouth
    m.tube('head','beard',[H+(0,.26,.2),H+(0,.16,.36),H+(0,-.12,.42),H+(0,-.4,.3),H+(0,-.56,.12)],[.03,.13,.22,.18,.03],n=10,flat=.5,smooth=3)
    m.ball('head','eye',H+(.18,.1,.2),(.06,.05,.05),look=(.62,.3,.75),both=True,n=10,sit=.45)
    for x in(.36,):m.tube('head','pincer',[H+(x,-.24,.12),H+(x+.12,-.42,.26),H+(x-.02,-.62,.42),H+(x-.16,-.7,.5)],[.09,.1,.06,.005],n=6,flat=.6,smooth=2,both=True)
    m.tube('arm.*','thigh',[(.3,.62,.92),(.4,.42,1.16),(.38,.24,1.3)],[.08,.1,.06],n=6,smooth=2);m.tube('arm.*','pincer',[(.38,.26,1.28),(.34,.1,1.46),(.2,.02,1.62)],[.07,.05,.004],n=5,smooth=2)
    # the back: plate over plate, each lifting behind the one before, a spine of points
    Z=[(1.16,.42,1.18),(.8,.56,1.26),(.42,.62,1.3),(.04,.63,1.3),(-.34,.58,1.28),(-.72,.48,1.24),(-1.08,.38,1.2),(-1.4,.3,1.18),(-1.7,.24,1.16),(-2.0,.19,1.14)]
    for i,(z,w,t) in enumerate(Z):
        b='head' if not i else 'hips' if i<6 else 'tail_0' if i<8 else 'tail_1';k=w/.62;L=.46 if i<6 else .38;d=t-.5*k
        m.sheet(b,'plate',arcs([(z+.06,t-.05,w*.94,d+.02,-.02,.6),(z-L*.6,t+.0,w*1.0,d,.0,.6),(z-L,t+.045,w*1.06,d+.01,.0,.6)],n=7,a0=92),step=(10,2),thick=.045,rim=lambda u:.86+.14*abs(np.cos(u*PI*4)))
        if 1<=i<9:m.tube(b,'spike',[(0,t-.02,z-L*.5),(0,t+.1*k+.02,z-L*.85),(0,t+.15*k+.03,z-L-.12)],[.09*k,.055*k,.004],n=5,flat=.6,smooth=1)
    # the forked tail: two long tongues over a barbed one
    m.tube('tail_2','plate2',[(.02,1.12,-2.05),(.1,1.13,-2.4),(.16,1.08,-2.8),(.12,1.0,-3.25)],[.1,.13,.1,.004],n=6,flat=.4,up=(0,1,0),smooth=2,both=True)
    m.tube('tail_2','spike',[(0,1.0,-2.3),(0,.88,-2.6),(0,.76,-2.95),(0,.84,-3.2)],[.06,.09,.07,.004],n=5,flat=.6,up=(0,1,0),smooth=2);m.tube('tail_2','spike',[(.03,.84,-2.7),(.13,.74,-2.85),(.2,.76,-3.05)],[.05,.045,.004],n=5,smooth=1,both=True)
    # legs: thighs on edge, their knees above his back
    leg(m,'lega.*','toea.*',(.38,.62,.72),(1.0,1.08,.98),(1.78,0,1.5),w=.27,sw=.13,bow=.3);leg(m,'legb.*','toeb.*',(.46,.62,.08),(1.12,1.2,.02),(2.0,0,-.1),w=.27,sw=.13,bow=.3);leg(m,'legc.*','toec.*',(.44,.66,-.5),(1.08,1.22,-.95),(1.95,0,-1.75),w=.32,sw=.16,bow=.3)
    def plate(q):
        t,m_,l,d=(rgb(q[k]) for k in 'tmld')
        def f(c):
            u,v=c.uv.T;a=abs(u*2-1);P=c.P/c.S;A=np.stack([abs(P[:,0]),P[:,1],P[:,2]],-1);n=fbm(A*11,3);g=fbm(np.stack([a*30,v*2,P[:,2]*3],-1),2);o=mix(t[None],m_[None],sm(.3,.72,a+.4*(n-.5)));o=mix(o,l[None],sm(.72,1,a+.3*(n-.5)))*(.78+.44*g)[:,None]
            e=cells(A*V(9,6,13),'near');o=mix(o,d[None]*(.7+.6*n)[:,None],sm(.42,.32,e+.25*(n-.5))*sm(.72,.45,a));o=mix(o,(l*.5)[None],sm(.3,.0,v)*.75);o=mix(o,(t*1.3+.04)[None],sm(.78,.9,v)*sm(1,.95,v)*(1-a)*.7);return mix(o,(l*.35)[None],sm(.955,.99,v)*.9)
        return f
    for n,q in REAV.items():
        sp=lambda k:rgb(q[k]);m.coat(n,belly=ribbed(q['b'],q['bd'],15,(0,.35,.93),seam=False),face=ramp((-.8,sp('l')),(-.1,sp('m')),(.5,sp('t'))),beard=lambda c,b=sp('b'),d=sp('bd'):mix(d[None]*.6,b[None]*1.0,sm(.25,.9,abs(np.sin(c.uv[:,0]*PI*9)))*(.5+.5*fbm(c.P*9))),pincer=ramp((0,sp('m')),(.5,sp('t')),(1,sp('l')),by='v'),eye=ember(q['e']),
            plate=plate(q),plate2=ramp((0,sp('m')),(.5,sp('t')),(1,sp('m')*.6),by='v',edge=sp('l')),thigh=ramp((-.7,sp('l')),(-.1,sp('m')*.9),(.8,sp('t')),edge=sp('l')*.6,by='u',streak=.3),spike=ramp((0,sp('m')),(1,sp('sp')),by='v'),shin=blade(q['r'],q['s'],q['i'],ridge=.6))
    H_=H
    def f(c,col):
        k=c.m('face');b=c.m('belly');n=fbm(c.P*4,2);col=shadeby(col,k*np.maximum(spot(c,H_+(.25,.13,.3),(.13,.11,.12)),.8*line(c,[H_+(.36,.3,.12),H_+(.24,.25,.32),H_+(.1,.13,.42)],.035)),.75)
        col=mix(col,(col*.35),k*sm(.62,.56,abs(((c.P[:,1]*6+abs(c.P[:,0])*4)%1)-.5)*2*.6+.35*n+.35)*.5);return shadeby(col,b*sm(.6,.9,c.P[:,1]),.4)
    m.over(f);m.fine(head=1.7);m.kind(eye='glow');return m

# The great wasps, Ayamiss and Huhuran: a horned mantis's head, fringed plates for arms with long scythes, two pairs of wings, the sting curled under
WASP={'ayamis':dict(t='b07c10',m='a84410',l='6c1c10',b='1c1230',bd='08060e',d='140c26',ab='9c1c10',w='b4380c',wr='6c1006',w2='c88048',we='a01006',s='b89810',sr='a07010',si='d8c840',sp='b88810',e='ffd020',sh=0),
      'huhurann':dict(t='6c8410',m='4c6c0c',l='5c4408',b='3c2408',bd='140c04',d='a02028',ab='4a8408',w='2c7c0c',wr='0c3c08',w2='5cb428',we='947008',s='7c2c0c',sr='8c7c10',si='b85018',sp='8c7010',e='c0ff40',sh=1)}
@boss('ayamis','huhurann')
def wasp():
    m=Mould('ayamis',tris=1700,res=120);m.grain=2.4;s=m.skin
    s(.03,1,'body');m.ell('hips','dark',(0,2.12,.12),(.26,.24,.4),(-14,0,0));m.cap('hips','dark',(0,2.2,.3),(0,2.22,.56),.15,.12);m.cap('hips','dark',(0,2.12,-.2),(0,2.0,-.42),.12,.1)
    # the abdomen, hung down and curled under him, plated behind
    B=[(0,2.02,-.42),(0,1.78,-.56),(0,1.42,-.6),(0,1.05,-.5),(0,.72,-.3),(0,.46,-.02)];Rr=[.15,.3,.32,.23,.11,.055]
    m.cap('tail_0','belly',B[0],B[1],.14,.27);m.cap('tail_0','belly',B[1],B[2],.27,.29);m.cap('tail_1','belly',B[2],B[3],.29,.2);m.cap('tail_2','belly',B[3],B[4],.2,.09);m.cap('tail_2','belly',B[4],B[5],.09,.05)
    for i,(k,ln) in enumerate(((0,.28),(1,.4),(2,.4),(3,.34))):
        b=['tail_0','tail_0','tail_1','tail_2'][i];p=V(*B[k]) if i else V(0,2.06,-.4);q_=V(*B[k+1]);d=nrm(q_-p);o=nrm(np.cross(V(1,0,0),d));o=o if o[2]<0 else -o;r0,r1=Rr[k]*1.06+.02,Rr[k+1]*1.12+.03;R=[]
        for t,rr in((0,r0*.92),(.5,(r0+r1)*.54),(1.12,r1*1.1)):
            c_=p+(q_-p)*t;R.append([c_+V(np.sin(a)*rr,0,0)+o*np.cos(a)*rr for a in np.linspace(-1.75,1.75,9)])
        m.sheet(b,'abdo',R,step=(12,4),thick=.035)
    for i,(x,y,z) in enumerate(((.24,1.72,-.38),(.25,1.4,-.4),(.18,1.1,-.33))):m.tube(['tail_0','tail_1','tail_1'][i],'spike',[(x,y,z),(x+.08,y-.06,z+.03),(x+.12,y-.16,z+.08)],[.04,.03,.003],n=5,smooth=1,both=True)
    m.tube('tail_2','sting',[(0,.74,-.3),(0,.5,-.06),(0,.34,.2),(0,.34,.52)],[.1,.075,.05,.004],n=6,smooth=3)
    # his back: saddles with raised points
    for z,y,w in((.52,2.4,.24),(.26,2.42,.3),(-.02,2.34,.28)):
        m.sheet('hips','back',[[(np.sin(a)*w*.9,y-.28+.24*np.cos(a),z+.12) for a in np.linspace(-1.5,1.5,7)],[(np.sin(a)*w*1.08,y-.27+.3*np.cos(a),z-.2) for a in np.linspace(-1.5,1.5,7)]],step=(12,3),thick=.03,rim=lambda u:.76+.24*abs(np.cos(u*PI*3)))
        m.tube('hips','spike',[(0,y-.01,z),(0,y+.08,z-.08),(0,y+.12,z-.22)],[.06,.045,.003],n=5,smooth=1)
    # the head: a mask with a swept crest, a jaw of hooks, bulging eyes
    H=V(0,2.16,.82);s(.015,.55,'head');m.ell('head','face',H,(.145,.19,.17),(-16,0,0));m.cap('head','face',H+(.1,-.02,.0),H+(.24,-.1,-.08),.07,.015,both=True);m.cap('head','face',H+(0,-.06,.06),H+(0,-.24,.14),.1,.045);m.cap('head','face',H+(.06,.08,.04),H+(.2,.2,-.04),.075,.02,both=True);m.ell('head','face',H+(.12,.03,.08),(.07,.07,.08),both=True);m.cap('head','dark',H+(0,0,-.1),(0,2.22,.55),.1,.12);m.cap('head','face',H+(0,.12,.05),H+(0,.3,-.02),.055,.012)
    m.ball('head','eye',H+(.12,.05,.1),(.05,.027,.035),look=(.6,.2,.8),both=True,n=8,sit=.45)
    for x,dx in((.07,.14),(.12,.24)):m.tube('head','horn',[H+(x,.12,.0),H+(x+dx*.5,.3,.06),H+(x+dx,.42,.16)],[.055,.04,.003],n=5,smooth=2,both=True)
    m.tube('head','horn',[H+(.09,-.12,.1),H+(.13,-.26,.2),H+(.03,-.34,.27)],[.04,.032,.003],n=5,smooth=2,both=True)
    # arms: fringed plates raised, long scythes; smaller ones below
    def limb(b1,b2,a,k,h,tip,w,sw,sp=4):
        m.tube(b1,'dark',[a,k],[.075,.06],n=6,smooth=1);a,k,h,tip=map(lambda q:V(*q),(k,k,h,tip));d=nrm(h-k);out=nrm(V(1,.15,.1)-d*(V(1,.15,.1)@d));sd=np.cross(d,out)
        m.tube(b2,'thigh',[k-d*.05,k+(h-k)*.3,k+(h-k)*.75,h],[w*.3,w*.85,w,w*.5],n=8,flat=.42,up=out,smooth=2);s0=sd if sd[1]*0+sd[2]<0 else -sd
        for i in range(sp):t=.2+.7*i/(sp-1);p=k+(h-k)*t;m.tube(b2,'spike',[p-sd*0+V(0,0,0)+s0*w*.7,p+s0*(w+.13)+d*.04],[.075,.003],n=4,smooth=1)
        m.tube(b2,'shin',[h-d*.05,h+(tip-h)*.3+out*.08+V(0,.06,.08),h+(tip-h)*.65+V(0,.06,.12),tip],[sw*.8,sw,sw*.7,.003],n=6,flat=.6,up=out,smooth=3)
    limb('arm.*','fore.*',(.2,2.18,.34),(.58,2.02,.42),(.72,2.42,.56),(.62,1.95,1.36),.24,.065);limb('leg.*','toe.*',(.2,2.0,.3),(.42,1.72,.5),(.46,1.62,.86),(.4,1.0,1.36),.18,.06,4)
    # wings: a tall fore pair, a low hind pair, scalloped
    def wing(b,p0,ax,ch,L,W,paint,st):
        ax,ch=nrm(V(*ax)),nrm(V(*ch));R=[]
        for t in np.linspace(0,1,7):
            wd=W*(.1+.9*np.sin(min(1,t*1.12+.02)*PI*.62)**1.4)*(1-.62*sm(.8,1,t));c_=V(*p0)+ax*L*t+ch*(-.12*L*np.sin(t*PI*.8));R.append([c_+ch*wd*q+np.cross(ax,ch)*(.03*np.sin(q*PI)) for q in(-.42,-.1,.25,.58)])
        m.sheet(b,paint,R,both=True,step=st,thick=.012)
    wing('wing.*',(.12,2.36,.05),(.62,.76,-.3),(.5,-.5,-.55),1.8,.72,'wing',(6,11));wing('wing.*',(.12,2.3,-.12),(.8,.18,-.62),(.1,-.75,-.5),1.1,.52,'wing',(5,8))
    m.kind(eye='glow')
    def wingp(q):
        a,rb,w2,e_=(rgb(q[k]) for k in('w','wr','w2','we'))
        def f(c):
            u,v=c.uv.T;n=fbm(np.stack([u*5,v*7,v*0],-1),3);o=mix(a[None],w2[None],sm(.15,.5,v)*sm(1,.7,v)*sm(0,.3,u)*sm(1,.7,u)*(.4+.9*n));ce=cells(np.stack([u*2.6,v*6,v*0+.5],-1));o=mix(o,rb[None],sm(.09,.03,ce)*(.8 if not q['sh'] else .3))
            if q['sh']:k=cells(np.stack([u*4.2,v*(6.5),v*0+4.5],-1),'near');o=mix(o,rgb(q['d'])[None],sm(.42,.34,k)*sm(.42,.55,v)*sm(.1,.2,u)*sm(.92,.82,u))
            for u0 in(.12,.42,.72):o=mix(o,rb[None],sm(.035,.012,abs(u-u0-.1*(v-.5)))*sm(.75,.4,v)*.8)
            return mix(o,e_[None],np.maximum(sm(.84,.95,v),sm(.8,.97,abs(u*2-1))))
        return f
    def abdo(q):
        a,d,t=(rgb(q[k]) for k in('ab','d','t'))
        def f(c):
            u,v=c.uv.T;w=abs(u*2-1);A=np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1);n=fbm(A*6,3);o=mix(d[None]*(.8+.4*n)[:,None],a[None],sm(.16,.24,w+.5*(n-.5))*sm(.05,.12,cells(A*V(3.4,3.4,3.4)+1.3)) if not q['sh'] else sm(.35,.5,w+.7*(n-.5)));o=mix(o,t[None],sm(.72,.86,w));o=mix(o,(d*.4)[None],sm(.0,1,0)*0+sm(.12,.0,v)*.8);return mix(o,(t*.6)[None],np.maximum(sm(.95,1,w),sm(.93,1,v))*.8)
        return f
    for n,q in WASP.items():
        sp=lambda k:rgb(q[k]);m.coat(n,dark=skinned(q['b'],q['bd'],pores=18),belly=ribbed(q['b'],q['bd'],9,(0,1,-.2)),abdo=abdo(q),back=lambda c,q=q:mix(rgb(q['t'])[None]*(.7+.6*fbm(c.P*8))[:,None],rgb(q['l'] if not q['sh'] else q['d'])[None],sm(.4,.15,abs(c.uv[:,0]*2-1)+.4*(fbm(c.P*9)-.5))),face=ramp((-.7,sp('l')),(-.1,sp('m')),(.7,sp('t'))),horn=ramp((0,sp('m')),(1,sp('si')),by='v'),eye=ember(q['e']),
            thigh=ramp((-.8,sp('t')*1.1),(0,sp('m')),(.8,sp('t')*.8),by='u',streak=.35,edge=sp('l')*.6),spike=ramp((0,sp('m')),(1,sp('sp')*1.2),by='v'),shin=blade(q['sr'],q['s'],q['si'],tip=(sp('s')*.5),ridge=.7),sting=ramp((0,sp('l')),(.4,sp('m')),(1,sp('si')),by='v'),wing=wingp(q))
    H_=H
    def f(c,col):
        k=c.m('face');n=fbm(np.stack([abs(c.P[:,0]),c.P[:,1],c.P[:,2]],-1)*14,2);col=shadeby(col,k*line(c,[H_+(.2,.13,.06),H_+(.12,.09,.17),H_+(.03,.02,.2)],.022),.7);col=shadeby(col,k*spot(c,H_+(.13,.05,.13),(.07,.05,.07)),.55);col=shadeby(col,k*line(c,[H_+(0,.2,.1),H_+(0,-.02,.2)],.012),.6);return shadeby(col,k*sm(.55,.62,n),.45)
    m.over(f);m.lift.update(wing=1.);m.fine(head=1.7);return m
