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
def spike(m,b,p,at,to,r,n=6,bend=(0,0,0),both=False):
    a=V(*at);t=V(*to);m.tube(b,p,[a-(t-a)*.12,a*.5+t*.5+V(*bend),t],[r,r*.6,.003*m.grain],n=n,smooth=2,both=both)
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
