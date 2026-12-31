from mould import *
from boss_b0 import *
# The gronn: Gruul (red), Grulloc and Durn (browns): a mountain of a back with a dark mane down it, a small head slung low before it, one eye; arms to the ground
def gronn(name,skin,dark,pale,mane,coats=()):
    m=Mould(name,like='grulloc',tris=3700,tex=1024,res=120);U=.16
    m.shift({'hips':(0,U,0),'lowerleg.*':(0,-.07,.02),'foot.*':(0,-.09,-.02)});m.shift({'head':(0,-.17,.2),'lowerarm.*':(.1,0,0),'wrist.*':(.12,0,0),'upperleg.*':(.03,.0,0)})
    m.hold('spine',(24,0,0));m.hold('head',(-22,0,0));m.hold('upperarm.*',(-12,-6,-40));m.hold('lowerarm.*',(0,-18,0))
    H=m.at_('head');K=1.2;s=m.skin;u=V(0,U,0);h=lambda x,y,z:H+V(x,y,z)*K;Y=lambda x,y,z:(x,y+U,z)
    s(.04,3.4,'body')
    m.ell('chest','skin',Y(0,1.34,-.05),(.6,.46,.44),(18,0,0));m.ell('chest','skin',Y(0,1.64,-.14),(.42,.29,.33),(30,0,0));m.ell('chest','skin',Y(.27,1.2,.22),(.31,.2,.2),(0,0,14),both=True);m.ell('chest','skin',Y(.33,1.5,-.24),(.26,.3,.2),(10,0,-20),both=True)
    m.ell('spine','skin',Y(0,1.0,.02),(.41,.3,.31));m.ell('hips','skin',Y(0,.76,0),(.33,.2,.26))
    m.ell('upperarm.*','skin',Y(.64,1.38,.1),(.31,.3,.28));m.run('upperarm.*','skin',[Y(.62,1.3,.16),Y(.88,1.31,.17),Y(1.14,1.28,.18)],[.25,.21,.155]);m.ell('upperarm.*','skin',Y(.88,1.2,.2),(.19,.12,.15))
    m.run('lowerarm.*','skin',[Y(1.12,1.28,.18),Y(1.3,1.29,.19),Y(1.74,1.28,.19)],[.16,.21,.14])
    m.ell('hand.*','skin',Y(1.8,1.26,.17),(.13,.1,.18))
    k=m.at_('lowerleg.l');f=m.at_('foot.l')
    m.ell('upperleg.*','skin',(.36,.8,.06),(.235,.29,.24),(-12,0,-6));m.cap('upperleg.*','skin',(.35,.7,.08),k+(.02,.03,.06),.2,.15);m.ell('lowerleg.*','skin',k+(.02,-.02,.07),(.125,.13,.12))
    m.run('lowerleg.*','skin',[k+(0,0,.02),k+(.0,-.16,-.04),f+(0,.06,0)],[.15,.14,.13]);m.run('lowerleg.*','fur',[f+(0,.12,0),f+(0,.02,.01)],[.135,.17]);m.ell('foot.*','fur',f+(0,-.06,.05),(.2,.12,.24))
    m.cap('head','skin',Y(0,1.33,.18),h(0,.02,.04),.27,.19)
    s(.016,1.7,'head')
    m.ell('head','skin',h(0,.06,.18),(.16*K,.165*K,.19*K));m.ell('head','skin',h(0,-.1,.27),(.16*K,.12*K,.17*K));m.ell('head','skin',h(0,.125,.32),(.15*K,.04*K,.08*K),(-10,0,0));m.ell('head','skin',h(0,.02,.42),(.055*K,.05*K,.055*K));m.ell('head','skin',h(.038,.0,.44),(.032*K,.026*K,.032*K),both=True)
    m.ell('head','skin',h(.125,-.0,.3),(.045*K,.06*K,.09*K),both=True);m.ell('head','skin',h(0,-.215,.365),(.115*K,.055*K,.08*K));m.ell('head','maw',h(0,-.1,.45),(.115*K,.066*K,.14*K),cut=True);m.ell('head','skin',h(0,.08,.405),(.06*K,.04*K,.03*K),cut=True)
    m.ball('head','eye',h(0,.076,.36),.044*K,look=(0,-.05,1),n=9)
    for x,l,y in((-.095,.085,-.17),(-.05,.045,-.178),(-.015,.034,-.18),(.02,.04,-.18),(.055,.05,-.178),(.095,.085,-.17)):m.tube('head','tooth',[h(x,y-.01,.41-abs(x)*.4),h(x*1.02,y+l,.43-abs(x)*.4)],[.02*K,.003],n=4,smooth=1)
    for x in(-.085,-.045,0,.045,.085):m.tube('head','tooth',[h(x,-.03,.43-abs(x)*.35),h(x,-.08-abs(x)*.25,.445-abs(x)*.35)],[.017*K,.003],n=4,smooth=1)
    m.sheet('head','ear',[[h(.14,.14,.2),h(.165,.04,.15),h(.145,-.06,.19)],[h(.23,.2,.13),h(.235,.09,.08),h(.2,.0,.13)],[h(.31,.3,.06),h(.31,.295,.055),h(.305,.29,.055)]],both=True,thick=.04,step=(5,6))
    # spikes: a crest over the hump, a great one on each shoulder with little ones by it, elbows, calves
    def sp(b,at,to,r,n=5):spike(m,b,'horn',V(*at)+u,V(*at)+u+V(*to),r,n)
    for at,to,r in(((0,1.88,.02),(0,.16,.03),.09),((.26,1.82,-.02),(.13,.32,.0),.13),((-.25,1.82,-.02),(-.06,.25,-.0),.12),((.12,1.8,-.26),(.02,.14,-.12),.07),((-.12,1.8,-.26),(-.02,.14,-.12),.07),((.0,1.62,-.42),(0,.06,-.15),.06)):sp('chest',at,to,r)
    for at,to,r in(((.62,1.6,.22),(.03,.2,.2),.12),((.8,1.55,.02),(.1,.17,-.04),.08),((.95,1.46,.19),(.05,.12,.03),.05),((.48,1.6,.3),(.0,.09,.05),.035)):sp('upperarm.*',at,to,r)
    for at,to,r in(((1.17,1.42,.05),(.0,.2,-.13),.07),((1.26,1.47,.16),(.0,.12,.02),.045),((1.2,1.44,.28),(.0,.1,.07),.04)):sp('lowerarm.*',at,to,r)
    for y,r in((.02,.07),(-.13,.055)):spike(m,'lowerleg.*','horn',k+(.02,y,-.1),k+(.05,y+.08,-.33),r,5)
    # the hands: three great fingers and a thumb, dark clawed
    for i in range(3):
        z=.17+(i-1)*.145;m.tube('hand.*','skin',[Y(1.78,1.27,.17+(i-1)*.1),Y(1.93,1.28,z),Y(2.0,1.2,z)],[.078,.078,.07],n=7,smooth=2);m.tube('handslot.*','skin',[Y(1.98,1.22,z),Y(2.05,1.13,z)],[.072,.062],n=7,smooth=2);m.tube('handslot.*','horn',[Y(2.03,1.16,z),Y(2.09,1.06,z+.01),Y(2.06,.96,z+.02)],[.055,.045,.004],n=6,smooth=2)
    m.tube('hand.*','skin',[Y(1.72,1.24,.26),Y(1.84,1.15,.4),Y(1.94,1.07,.44)],[.08,.075,.06],n=7,smooth=2);m.tube('hand.*','horn',[Y(1.92,1.09,.43),Y(2.0,1.02,.44),Y(2.05,.94,.42)],[.05,.04,.004],n=6,smooth=2)
    # shaggy feet: long dark locks to the ground
    for a in np.radians(np.arange(0,360,36)):
        d=V(np.sin(a),0,np.cos(a)*1.1);o=f+(0,0,.02);m.tube('foot.*','fur',[o+d*.12+(0,.14,0),o+d*.19+(0,-.0,.01),o+d*(.27+.03*np.sin(a*5))+(0,-.145,.02)],[.06,.07,.006],n=4,flat=.45,up=tuple(d),smooth=1)
    # the tail
    m.chain('tail',[Y(0,.72,-.2),Y(0,.6,-.42),Y(0,.42,-.54),Y(0,.24,-.58)],'hips');m.tube('tail+','skin',[Y(0,.76,-.16),Y(0,.62,-.4),Y(0,.4,-.56),Y(0,.14,-.6)],[.14,.115,.08,.012],n=8,smooth=2);[m.sway(f'tail{i}',(0,7,0),1,i*.7) for i in range(3)]
    # what he wears: a deep belt of hide, a skirt behind and a rag before, a skull; forearms bound, a broad cuff of skulls
    m.lathe('hips','hide',[(.4,-.13),(.44,-.1),(.415,0),(.45,.02),(.43,.12),(.39,.15)],Y(0,.82,0),n=18,squash=(.98,.8))
    m.sheet('hips','hide',[[(x,.75+U,.36-.55*x*x) for x in(-.3,-.1,.1,.3)],[(x*.8,.52+U,.44-.4*x*x) for x in(-.3,-.1,.1,.3)],[(x*.42,.24+U,.4) for x in(-.3,-.1,.1,.3)]],rim=ragged(1,.74),step=(12,5),thick=.035)
    m.sheet('hips','hide',[[(np.sin(a)*.43,.76+U,np.cos(a)*.35) for a in np.radians((62,100,140,180,220,260,298))],[(np.sin(a)*.5,.54+U,np.cos(a)*.45) for a in np.radians((62,100,140,180,220,260,298))]],rim=ragged(3,.82,14),step=(20,4),thick=.035)
    skull(m,'hips',Y(0,.82,.385),(0,-.05,1),1.7)
    for a0 in(20,75,130,200,270,325):c=V(0,np.sin(np.radians(a0)),np.cos(np.radians(a0)));skull(m,'lowerarm.*',V(1.37,1.29+U,.19)+c*.25,c,1.15,up=(-1,0,0))
    sleeve(m,'lowerarm.*','wrap',Y(1.25,1.285,.19),Y(1.5,1.28,.19),[(0,.225),(.02,.262),(.5,.25),(.98,.235),(1,.19)],n=13);sleeve(m,'lowerarm.*','wrap',Y(1.47,1.28,.19),Y(1.79,1.28,.19),[(0,.225),(.28,.212),(.3,.198),(.6,.187),(.62,.172),(.96,.165),(1,.14)],n=12)
    tones={name:(skin,dark,pale,mane),**{c:v[:4] for c,v in dict(coats).items()}}
    def wraps(a,d):
        b=cloth(a,d,fold=.35);dd=rgb(d)
        def f(c):o=b(c);v=c.uv[:,1]*4.6+.35*np.sin(c.uv[:,0]*2*PI*2)+.5*fbm(c.P*5);e=abs(v%1-.5)*2;return mix(mix(o,clip(rgb(a)*1.45,0,1)[None],sm(.7,.84,e)*.5),dd[None]*.5,sm(.86,.95,e))
        return f
    def paints(a,d,p,q,w='5c4a38'):return dict(skin=skinned(a,d,pores=30,k=.42),fur=fur(q,rgb(q)*.35,k=.7,fine=46,way=(0,1,.1)),ear=skinned(rgb(a)*.6,rgb(d)*.6),hide=wraps(rgb(w)*.62,rgb(w)*.24),wrap=wraps(w,rgb(w)*.35))
    m.coat(name,maw=flat('3a0c0a','140404'),eye=eye('ffb040','2a0800',white='f0d8b0',size=.32,iris_at=.42,core='fff0b0'),tooth=bone('c8b88c','4a3a20'),horn=bone('4e4234','0e0a08'),bone=skullbone('a89868'),**paints(*tones[name]))
    for c,v in dict(coats).items():m.coat(c,**paints(*v))
    def marks(q):
        def f(c,col):
            a,d,p,mn=map(rgb,tones[q]);k=c.m('skin');P=c.P-u;X=abs(P[:,0]);n=fbm(P*6,3);bod=k*(~c.part('hand.l','hand.r','handslot.l','handslot.r'))
            col=mix(col,p[None]*(.8+.3*n)[:,None],k*sm(.05,-.5,c.N[:,1]*.9-c.N[:,2]*.35)*sm(.62,.4,X)*sm(.6,.85,P[:,1])*.85)          # a pale belly and throat
            col=mix(col,p[None]*(.8+.3*n)[:,None],k*sm(.6,.35,P[:,1])*sm(.3,.15,X)*sm(0,.6,c.N[:,2])*.35)
            c2=C(**{**c.__dict__,'P':P})
            for cx,cy,s_ in((.68,1.42,1.25),(1.0,1.36,.7)):                                                                             # tattoos: spirals round the shoulders
                dx=X-cx;dy=P[:,1]-cy;r=np.hypot(dx,dy)/s_;th=np.arctan2(dy,dx);w=abs(((r/.06-th/(2*PI))%1)-.5)*2;col=mix(col,(d*.75)[None],k*sm(.42,.22,w)*sm(.2,.175,r)*(abs(c.N[:,2])>.25)*.85)
            for x in(.98,1.05,1.12):col=crease(c2,col,[(x,1.5,.05),(x+.03,1.42,.3),(x-.02,1.25,.37),(x+.02,1.1,.22)],.013,k*.8)
            # muscles: chest, belly, shoulder blades, thighs
            L=[[(.03,1.3,.4),(.2,1.13,.42),(.42,1.12,.36),(.56,1.24,.34)],[(.0,1.2,.44),(0,1.0,.36),(0,.9,.33)],[(.1,.99,.35),(.25,1.02,.3),(.36,1.08,.2)],[(.1,.9,.34),(.25,.92,.28),(.38,.98,.15)],[(.5,1.05,.12),(.45,1.2,-.1),(.5,1.4,-.25),(.42,1.58,-.36)],[(.1,1.5,-.5),(.3,1.35,-.46),(.44,1.18,-.36)],[(.08,1.3,-.46),(.25,1.17,-.4),(.38,1.05,-.28)],[(.06,1.1,-.38),(.2,1.0,-.33),(.35,.95,-.2)]]
            col=creases(c2,col,L,.017,bod);k_=m.at_('lowerleg.l')
            col=creases(c,col,[[(.2,.94,.2),(.33,.86,.31),(.5,.88,.22)],[(.2,.78,.27),(.35,.7,.29),(.52,.75,.18)],[k_+V(-.1,.04,.14),k_+V(.02,.09,.18),k_+V(.13,.04,.14)],[k_+V(-.1,-.11,.12),k_+V(.02,-.15,.16),k_+V(.13,-.1,.12)],[(.5,.98,.0),(.6,.8,.0),(.5,.6,-.08)],[(.2,.7,-.12),(.35,.62,-.18),(.5,.66,-.12)]],.013,k)
            col=creases(c2,col,[[(.0,1.5,.4),(.18,1.42,.42),(.36,1.36,.4)],[(.45,1.62,.05),(.5,1.45,.3),(.42,1.28,.42)],[(.66,1.12,.0),(.8,1.1,.28),(1.05,1.17,.3)],[(.7,1.3,.36),(.85,1.38,.36),(1.05,1.38,.3)],[(.7,1.5,-.12),(.9,1.38,-.05),(1.1,1.32,.02)]],.016,bod)
            for i in range(5):col=crease(c2,col,[(.12+i*.02,1.72-i*.1,-.42-(i%2)*.0),(.3,1.68-i*.12,-.44),(.46,1.6-i*.12,-.36)],.009,k*.55*sm(1.75,1.3,P[:,1]),lit=.15)
            # the mane: dark, in rows of hair pointing down his spine, on to his brow
            an=np.arctan2(P[:,2]+.1,P[:,1]-1.25)*1.;hd=sm(.33,.25,np.linalg.norm(c.P-h(0,.0,.3),axis=1)/K);z=k*(1-hd)*sm(.36,.2,X-.28*sm(1.5,1.85,P[:,1])+.16*(fbm(P*V(9,2,2),2)-.5))*sm(1.3,1.45,P[:,1]+.25*np.maximum(P[:,2],0))
            v=an*8+X*4.5;e=v%1;t=np.sin(np.arctan2(P[:,0],.6)*60+3*fbm(P*8));col=mix(col,(mn*(1.25))[None]*(.6+.75*e+.25*t)[:,None],z*.95);col=mix(col,(mn*.25)[None],z*sm(.16,.04,e))
            col=mix(col,(mn*.9)[None],k*sm(.36,.24,c.P[:,1]+.12*n)*.85)                                                       # legs dark to the feet
            for q_ in(.075,.12,.155,.19):col=crease(c,col,[h(0,q_,.38-(q_-.1)*1.3),h(.07,q_+.012,.35-(q_-.1)*1.3),h(.14,q_-.01,.28-(q_-.1))],.008*K,k,lit=.2)
            col=mix(col,(d*.3)[None],k*np.maximum(spot(c,h(0,.078,.4),V(.075,.05,.07)*K),spot(c,h(.038,-.012,.47),V(.02,.014,.03)*K))*.9)
            col=creases(c,col,[[h(.02,.05,.46),h(.075,-.0,.43),h(.13,-.05,.36),h(.155,-.13,.3)],[h(.0,-.27,.46),h(.08,-.255,.44),h(.13,-.2,.36)],[h(.16,.05,.28),h(.12,.03,.36),h(.08,.05,.38)]],.01*K,k)
            col=mix(col,(p*.75)[None],k*(spot(c,h(0,-.185,.47),V(.12,.022,.06)*K)+spot(c,h(0,-.02,.47),V(.11,.014,.06)*K))*.6)
            return col
        return f
    for q in tones:m.over(marks(q),only=[q])
    count(m);m.fine(head=1.8);return m
@boss('gruull','grulloc','durn')
def gruull():return gronn('gruull','5e291c','28100b','96704a','1c1512',[('grulloc',('5e422a','2a1a0e','967a50','1e1812')),('durn',('5a3a20','281608','8e7044','14120e','4c4652'))])
