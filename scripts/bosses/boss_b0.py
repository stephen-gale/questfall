"""What helper b's bosses share: sleeves, drawn muscles and cracks, runes, rubble, skulls, shaggy hair"""
from mould import *
def far(c,pts,both=True):
    """how far each point is from a line through places"""
    q=c.P.copy()
    if both:q[:,0]=abs(q[:,0])
    P=np.array(pts,float);d=np.full(len(q),9e9)
    for a,b in zip(P[:-1],P[1:]):ab=b-a;h=clip((q-a)@ab/(ab@ab+1e-12),0,1);d=np.minimum(d,np.linalg.norm(q-a-h[:,None]*ab,axis=1))
    return d
def crease(c,col,pts,w,k,dark=.4,lit=.35,both=True,lift=(0,.9,.25),soft=.45):
    """a fold drawn dark, its shadow soft about it, a light swelling above it, where `k`"""
    if np.ndim(k)==0:k=np.full(len(col),float(k))
    P=curve(np.array(pts,float),3);z=w*7;q=c.P*V(1,1,1)
    if both:q[:,0]=abs(q[:,0])
    i=np.nonzero(((q>P.min(0)-z)&(q<P.max(0)+z)).all(1)&(k>.01))[0]  # (only what's near it: quick)
    if not len(i):return col
    col=col.copy();o=col[i];C_=C(P=q[i]);k=k[i];d=far(C_,P,False);e=far(C_,P+V(*lift)*w*3.4,False);o=mix(o,clip(o*(1+lit)+.02,0,1),k*np.exp(-(e/(w*2.2))**2)*.9);o=mix(o,o*.45,k*np.exp(-(d/(w*3))**2)*soft);col[i]=mix(o,o*dark,k*sm(w*.95,w*.3,d));return col
def creases(c,col,L,w,k,**q):
    for p in L:col=crease(c,col,p,w,k,**q)
    return col
def sleeve(m,b,p,at,to,rs,n=12,crease=35,squash=(1,1)):
    """a cuff round a limb: a lathe from `at` to `to`, its half widths evenly along (or (how far, width) pairs)"""
    a=V(*at);d=V(*to)-a;L=np.linalg.norm(d);d=d/L;pr=[(r[1],r[0]*L) if np.ndim(r) else(r,i/(len(rs)-1)*L) for i,r in enumerate(rs)]
    roll=np.degrees(np.arctan2(-d[0],np.hypot(d[1],d[2]))) ;pitch=np.degrees(np.arctan2(d[2],d[1])) if abs(d[1])+abs(d[2])>1e-6 else 0
    m.lathe(b,p,pr,at,(pitch,0,roll),n=n,crease=crease,squash=squash)
def cracked(a,dark,glow=None,n=5.,w=.07,edge=.35,k=.5,wander=.25):
    """great plates of rock with deep cracks between, their edges worn light; `glow`: what burns down in them"""
    a,d=rgb(a),rgb(dark);g=None if glow is None else rgb(glow)
    def f(c):
        q=c.P/c.S*n;q=q+wander*(np.stack([noise(q*2.1),noise(q*2.1+9),noise(q*2.1+23)],-1)-.5);e=cells(q);i=cells(q,'id');m=fbm(q*2.3,3);o=mix(a[None],d[None],clip(sm(.35,.75,m)*k+(i-.5)*.35,0,1));o=o*(.86+.3*i)[:,None]
        o=mix(o,clip(a*1.55+.04,0,1)[None],sm(w,w*1.7,e)*sm(w*3.6,w*2,e)*edge*(.4+.8*m));o=mix(o,(d*.35)[None],sm(w*1.3,w*.5,e))
        if g is not None:o=mix(o,g[None]*.75,sm(w*1.1,w*.45,e)*sm(.38,.55,fbm(q*.8+3)));o=mix(o,clip(g*1.3+.25,0,1)[None],sm(w*.55,w*.1,e)*sm(.45,.6,fbm(q*.8+3)))
        return o
    return f
def molten(hot='ffb030',mid='e04a08',crust='2a1512',n=5.,cover=.5):
    """lava under a broken crust: `cover` how much is crusted over"""
    h,m_,k_=rgb(hot),rgb(mid),rgb(crust)
    def f(c):
        q=c.P/c.S*n;q=q+.5*(np.stack([noise(q*1.3),noise(q*1.3+9),noise(q*1.3+23)],-1)-.5);x=fbm(q*V(1,1.6,1),4);r=abs(fbm(q*1.7+7,3)-.5)*2;o=mix(h[None],m_[None],sm(.05,.35,r+x*.3));o=mix(o,(m_*.45)[None],sm(.3,.7,r));return mix(o,k_[None]*(.7+.9*fbm(q*5))[:,None],sm(1.02-cover,1.12-cover,x+.35))
    return f
def rubble(m,b,p,at,r,n=1,seed=0,spread=.0,both=False,k=(1,1,1),bevel=.35):
    """rough lumps of rock about a place"""
    R=np.random.RandomState(seed)
    for i in range(n):q=V(*at)+(R.rand(3)-.5)*2*V(*(spread if np.ndim(spread) else[spread]*3));s=r*(.75+.5*R.rand(3))*V(*k);m.box(b,p,q,s,tuple(R.rand(3)*70-35),taper=(.6+.35*R.rand(),.6+.35*R.rand()),bevel=bevel,both=both,lean=tuple((R.rand(2)-.5)*r*.5))
def spike(m,b,p,at,to,r,n=6,bend=(0,0,0),both=False,sm=2):
    a=V(*at);t=V(*to);m.tube(b,p,[a-(t-a)*.12,a*.5+t*.5+V(*bend),t],[r,r*.6,.003*m.grain],n=n,smooth=sm,both=both)
def skullbone(a='b8a87c',dark='4a3a20'):
    """a skull drawn on a ball facing +Z: sockets, nose, cheeks, teeth"""
    a,d=rgb(a),rgb(dark)
    def f(c):
        x,y,z=c.L.T;X=abs(x);o=mix(a[None],d[None],clip(.75*sm(.0,-1.,y)*.6+.5*sm(.5,.8,fbm(c.P/c.S*30)),0,1));k=rgb('0c0806');F=z>0
        o=mix(o,k[None],F*sm(1.15,.85,np.hypot((X-.42)/.27,(y+.02-.12*(X-.42))/.25)));o=mix(o,k[None],F*sm(1.2,.8,np.hypot(x/.11,(y+.42)/.15)));o=mix(o,clip(a*1.3,0,1)[None],F*sm(1.2,.6,np.hypot((X-.42)/.36,(y-.33)/.1))*.7)
        return mix(o,k[None],F*sm(-.62,-.68,y)*sm(.55,.5,X)*np.maximum(sm(.25,.12,abs((x*7)%1-.5)),sm(.04,.02,abs(y+.8)))*.85)
    return f
def skull(m,b,at,w,k,p='bone',up=(0,1,0),n=7,both=False):
    """one ball, its face drawn (`skullbone`)"""
    w=nrm(V(*w));up=V(*up);up=nrm(up-w*(up@w));a=Rot.from_matrix(np.stack([np.cross(up,w),up,w],1)).as_euler('YXZ',degrees=True);m.ball(b,p,at,V(.07,.094,.06)*k,rot=(a[1],a[0],a[2]),n=n,both=both)
def shaggy(m,b,p,at,r,down,n=12,w=.05,seed=0,a0=0,a1=360,both=False,out=.2,thick=.4,up=0.):
    """locks round a ring at `at` (half widths r=(x,z)), hanging `down` long"""
    R=np.random.RandomState(seed);at=V(*at)
    for a in np.radians(np.linspace(a0,a1,n,endpoint=abs(a1-a0)<359)):
        d=V(np.sin(a)*r[0],0,np.cos(a)*r[1]);l=down*(.8+.4*R.rand());u=nrm(d);m.tube(b,p,[at+d*.9+V(0,l*.12,0),at+d*(1+out*.6)+V(0,-l*.45,0),at+d*(1+out)+V(0,-l,0)],[w,w*.9,.004*m.grain],n=4,flat=thick,up=tuple(u),smooth=1,both=both)
def ragged(seed=0,lo=.7,n=9.5):return lambda u:lo+(1-lo)*abs(np.sin(u*n+seed*1.7))*(.75+.25*np.sin(u*n*2.6+seed))
def count(m):
    """where its triangles go: by paint"""
    d={}
    for h in m.hard:d[h['m']]=d.get(h['m'],0)+len(h['f'])
    print(m.name,'hard',sum(d.values()),d)
def emberrock(crust='1c0806',mid='8c1c04',hot='f06a10',line_='ffcc50',n=5.,wander=.3,way=(1,1,1),deep=.5):
    """a crust of rock, black in the middle of each plate, burning red to its edges, a bright seam between"""
    k_,m_,h,l=map(rgb,(crust,mid,hot,line_))
    def f(c):
        q=c.P/c.S*n*V(*way);q=q+wander*(np.stack([noise(q*2.1),noise(q*2.1+9),noise(q*2.1+23)],-1)-.5);e=cells(q);x=e+.45*(fbm(q*1.6+5,3)-.5)+.15*(cells(q,'id')-.5);o=mix(k_[None],m_[None],sm(deep,deep*.35,x));o=mix(o,h[None],sm(deep*.4,.03,x)*.8);return mix(o,l[None],sm(.055,.015,e)*sm(.3,.55,fbm(q*.9+3)))
    return f
def mossy(a='4a6416',dark='1c2c08',tip='a0a040'):
    """moss, in clumps lying down, its tips dry"""
    a,d,t=rgb(a),rgb(dark),rgb(tip)
    def f(c):
        q=c.P/c.S;m=fbm(q*V(9,7,9)+3*np.stack([noise(q*5),q[:,1]*0,q[:,1]*0],-1),3);n=fbm(q*V(34,16,34),2);o=mix(a[None],d[None],sm(.5,.32,m)*.9);o=mix(o,t[None],sm(.55,.75,m*.6+n*.5)*.8);return o*(.75+.5*n)[:,None]
    return f
def tufts(m,b,p,L,h,w=.05,seed=0,n=3,both=False,out=.55):
    """clumps of fronds: L [(place, way)...]"""
    R=np.random.RandomState(seed)
    for at,d in L:
        d=nrm(V(*d));s=nrm(np.cross(d,(.3,.2,1)));t=np.cross(d,s)
        for i in range(n):a=i/n*2*PI+R.rand();e=s*np.cos(a)+t*np.sin(a);l=h*(.7+.6*R.rand());o=V(*at)+e*w*.6;m.tube(b,p,[o-d*h*.2,o+d*l*.55+e*l*.12*out,o+d*l+e*l*.5*out],[w,w*.85,.003*m.grain],n=4,flat=.35,up=tuple(e),smooth=1,both=both)
_ROCK=[0]
def rock(m,b,p,c,size,rot=(0,0,0),taper=(1,1),bevel=.3,both=False,lean=(0,0),seed=None,n=16):
    """a broken stone, about a block of these half sizes: flat faces, no two alike. As m.box is said"""
    from scipy.spatial import ConvexHull
    from petkit import _face,_flatn
    _ROCK[0]+=1;R=np.random.RandomState(_ROCK[0]*7+3 if seed is None else seed);X=V(*size)
    def make():
        g=2.39996;i=np.arange(n);y=1-2*(i+.5)/n;r=np.sqrt(1-y*y);q=np.stack([np.cos(g*i)*r,y,np.sin(g*i)*r],1);q=q+(R.rand(n,3)-.5)*.35;q=q/(np.abs(q)**4.5).sum(1,keepdims=True)**(1/4.5)*(.93+.12*R.rand(n,1));t=(q[:,1:2]+1)/2;q=q*X;q[:,0:1]*=1+(taper[0]-1)*t;q[:,2:3]*=1+(taper[1]-1)*t;q[:,0:1]+=lean[0]*t;q[:,2:3]+=lean[1]*t
        h=ConvexHull(q);v=q[h.simplices].reshape(-1,3);f=np.arange(len(v)).reshape(-1,3);N=np.repeat(h.equations[:,:3],3,0);M=eul(rot);w=v@M.T+V(*c);return _face(w,N@M.T,f,np.tile([(0,0),(1,0),(.5,1)],(len(f),1)).astype(float),None,0.,None)
    m._hard(b,p,both,make)
def disc(m,b,p,at,yaw,r,t=None,n=8,tilt=0,both=False,hole=.3):
    """a round plate or coin facing out (`yaw` round the body, 0 before him); uv: u round it, v from its rim to its middle"""
    t=t or r*.22;m.lathe(b,p,[(r*.96,-t*.6),(r,t*.4),(r*.88,t),(r*hole,t),(0,t*.75)],at,(90-tilt,yaw,0),n=n,crease=30,both=both)
def coin(a,dark,strap=None,hole=True,rays=8):
    """a carved bronze disc: a groove within its rim, marks between, red cords laced to its hole"""
    a,d=rgb(a),rgb(dark);s=None if strap is None else rgb(strap)
    def f(c):
        u,v=c.uv.T;n=fbm(c.P/c.S*26,2);o=mix(a[None],d[None],sm(.4,.75,n)*.6);o=mix(o,clip(a*1.5,0,1)[None],sm(.28,.31,v)*sm(.37,.34,v)*.8);o=mix(o,d[None]*.6,sm(.36,.4,v)*sm(.47,.43,v))
        g=abs(((u*rays*2)%1)-.5)*2;o=mix(o,d[None]*.55,sm(.5,.56,v)*sm(.78,.72,v)*sm(.55,.3,abs(g-.45)*2)*.9)
        if s is not None:o=mix(o,s[None]*(.7+.5*n)[:,None],sm(.88,.93,abs(((u*rays/2)%1)-.5)*2)*(v>.24))
        return mix(o,d[None]*.25,sm(.86,.9,v)) if hole else o
    return f
def shieldy(face,rim,boss,k=0.):
    """a shield's paint (a `disc`): rim with studs, boards or plate, a bright boss"""
    F,r,b=map(rgb,(face,rim,boss))
    def f(c):
        u,v=c.uv.T;n=fbm(c.P/c.S*V(30,8,30),2);o=mix(F[None],F[None]*.45,sm(.35,.7,n)*.8);o=mix(o,r[None]*(.6+.7*n)[:,None],sm(.44,.41,v));o=mix(o,clip(r*1.9,0,1)[None],sm(.4,.3,abs((u*10)%1-.5)*2)*sm(.09,.06,abs(v-.35)));o=mix(o,r[None]*.3,sm(.03,.015,abs(v-.45)));return mix(o,mix(b[None]*.5,clip(b*1.5,0,1)[None],sm(-.4,.9,c.N[:,1]+n*.5)),sm(.78,.81,v))
    return f
def chainy(a='6a6660',dark='141210',n=16):
    a,d=rgb(a),rgb(dark)
    def f(c):
        u=abs(c.uv[:,0]*2-1);v=(c.uv[:,1]*n)%1;w=abs(v-.5)*2;o=mix(a[None]*.6,clip(a*1.5,0,1)[None],sm(.2,.9,c.N[:,1]*.5+.5));r=np.maximum(abs(u-.55)*2.2,0);return mix(o,d[None],np.maximum(sm(.5,.3,u)*sm(.8,.6,w),sm(.86,.95,w)*sm(.4,.6,u)))
    return f
GLYPH=dict(T=[[(-.7,.8),(.75,.95)],[(.0,.85),(-.15,.2),(-.75,-.9)],[(-.1,.2),(.5,-.8),(.8,-.9)]],Z=[[(-.6,.8),(.6,.7),(-.1,-.1),(.5,-.8)],[(-.5,-.6),(-.1,-.8)]],V=[[(-.8,.7),(-.1,-.6),(.8,.8)]],P=[[(-.8,.7),(.8,.7)],[(-.4,.7),(-.6,-.8)],[(.4,.7),(.5,-.8)]],S=[[(.7,.9),(-.5,.35),(.5,-.05),(-.6,-.9)]],O=[[(np.sin(a)*.95,np.cos(a)*.95) for a in np.linspace(0,2*PI,9)]],A=[[(-.8,.75),(0,.4),(.8,.75)],[(-.75,.7),(-.65,-.7)],[(.75,.7),(.65,-.7)]])
def rune(m,b,p,at,out,k,g='T',up=(0,1,0),w=.13,both=False):
    """a glyph of light standing on a surface: strokes, `k` half its height"""
    o=nrm(V(*out));u=V(*up);u=nrm(u-o*(u@o));r=np.cross(u,o)
    for s in GLYPH[g]:m.tube(b,p,[V(*at)+(r*x+u*y)*k for x,y in s],w*k,n=4,flat=.35,up=tuple(o),smooth=1 if g=='O' or len(s)<3 else 2,both=both)
def dagger(m,b,at,way,l,both=False,shaft='shaft',fletch='fletch'):
    """an arrow or spear stuck in him"""
    a=V(*at);w=nrm(V(*way));m.tube(b,shaft,[a-w*l*.1,a+w*l],l*.035,n=4,smooth=1,both=both);m.tube(b,fletch,[a+w*l*.8,a+w*l*1.05],l*.075,n=4,flat=.3,smooth=1,both=both)
def braid(a,dark,n=9):
    a,d=rgb(a),rgb(dark)
    def f(c):
        u=c.uv[:,0]*2*PI;v=c.uv[:,1]*n;x=(v+.5*abs(np.sin(u)))%1;h=fbm(c.P/c.S*V(60,20,60),2);o=mix(a[None],clip(a*1.45,0,1)[None],sm(.3,.7,x)*.6);return mix(o,d[None],np.maximum(sm(.2,.03,x),sm(.55,.8,h)*.5))
    return f
def obsidian(a='1c1c22',lit='8c8ca8',hot='a02808',n=6.,burn=.5):
    """black glassy rock in wavy layers, a cold shine along each, fire low in the clefts"""
    a,l,h=map(rgb,(a,lit,hot))
    def f(c):
        q=c.P/c.S*n;w=q[:,1]*2.6+2.2*fbm(q*V(.9,.7,.9)+7,3);v=w%1;s=fbm(q*V(1.2,3,1.2)+3,2);o=mix(a[None],a[None]*.25,sm(.75,.98,v));o=mix(o,l[None],sm(.05,.16,v)*sm(.42,.2,v)*sm(.42,.68,s)*sm(-.5,.7,c.N[:,1])*.85);k=sm(.8,.93,v)*sm(.42,.6,noise(q*.9+5))*sm(.5,-.4,c.N[:,1])*burn*2;return mix(o,h[None],clip(k,0,1))
    return f
def glyphs(ground,ink,n=9,rim=.0):
    """a band of written light: signs in a row round it (u), between its rims (v)"""
    g,k=(x if callable(x) else flat(x) for x in(ground,ink));R=np.random.RandomState(4);L=[R.rand(3,4)*V(.6,.7,.6,.7)+V(.2,.15,.2,.15) for _ in range(n)]
    def f(c):
        u=(c.uv[:,0]*n)%1;i=np.floor(c.uv[:,0]*n).astype(int)%n;v=c.uv[:,1];d=np.full(len(u),9.)
        for j in range(n):
            m=i==j
            if m.any():
                for x0,y0,x1,y1 in L[j]:a=V(x0,y0);w=V(x1,y1)-a;q=np.stack([u[m],v[m]],1)-a;t=clip(q@w/(w@w),0,1);d[m]=np.minimum(d[m],np.linalg.norm(q-t[:,None]*w,axis=1))
                x=L[j][0][:2];d[m]=np.minimum(d[m],abs(np.hypot(u[m]-x[0],v[m]-.5)-.17))
        return mix(g(c),k(c),sm(.075,.045,d))
    return f
def blaze(hot='ffd860',mid='f07808',low='c03004',n=5.,way=(1,.55,1),hi=(9,9)):
    """a body of fire: licks of it, pale where it's hottest; `hi` (y0, y1): paler toward the top"""
    h,m_,l=map(rgb,(hot,mid,low))
    def f(c):
        q=c.P/c.S*n*V(*way);q=q+.6*(np.stack([noise(q*1.4),noise(q*1.4+9),noise(q*1.4+23)],-1)-.5);x=fbm(q,3);r=1-abs(fbm(q*1.3+7,3)-.5)*3.2;y=sm(hi[0],hi[1],c.P[:,1]);o=mix(l[None],m_[None],sm(.3,.55,x+.25*y));return mix(o,h[None],clip(sm(.55,.95,r)*.65+sm(.5,.72,x)*.7+y*.55,0,1))
    return f
def licks(m,b,p,L,w=.09,n=4,both=False,sm_=2,flat=.3):
    """tongues of flame: L [(from, through, to, how wide)...], flat, edge on to where they lean"""
    for a,q,t,*r in L:
        r=r[0] if r else w;a,q,t=V(*a),V(*q),V(*t);o=nrm(np.cross(t-a,V(0,1,.01)) if abs(nrm(t-a)[1])<.95 else V(a[2],0,-a[0]+1e-3));u=nrm(np.cross(t-a,o));m.tube(b,p,[a,q,t],[r*.7,r,.004*m.grain],n=n,flat=flat,up=tuple(u),smooth=sm_,both=both)
def ripple(a='30c0a0',n=5):
    """rings on water, for a disc of light (its v from the rim in)"""
    h=rgb(a)
    def f(c):r=np.hypot(c.P[:,0],c.P[:,2])/c.S;v=abs(((r*n*3+.3*fbm(c.P/c.S*7))%1)-.5)*2;return h[None]*(.25+.75*sm(.5,.95,v))[:,None]*sm(1,.55,c.uv[:,0]*0+np.minimum(1,r/.62))[:,None]
    return f
