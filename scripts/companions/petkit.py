"""The companions' young bodies (Steve 2026-12-30: WoW's missing companions), sculpted, painted and moved from one list, no Blender: README.md says how one is written.
Facing +Z, feet at y 0, +X its left; about 1 tall (the game sets the size). Soft shapes melt into a skin (`skin`), hard ones lie over it, each on a bone and of a paint (its `coat`)."""
import numpy as np,json,struct,io,sys,zlib
from scipy.ndimage import gaussian_filter,distance_transform_edt
PI=np.pi;V=lambda *a:np.array(a,float);clip=np.clip
def rgb(h):
    if not isinstance(h,str):return np.array(h,float)
    h=h.lstrip('#');return np.array([int(h[i:i+2],16)/255 for i in(0,2,4)])
def sm(a,b,x):t=clip((x-a)/(b-a+1e-12),0,1);return t*t*(3-2*t)
def mix(a,b,k):k=np.asarray(k);return a+(b-a)*(k[...,None] if k.ndim and np.ndim(a)!=k.ndim or k.ndim and np.ndim(b)>np.ndim(k) else k)
def eul(r):
    x,y,z=np.radians(np.array(r,float));cx,sx,cy,sy,cz,sz=np.cos(x),np.sin(x),np.cos(y),np.sin(y),np.cos(z),np.sin(z)
    return np.array([[cy,0,sy],[0,1,0],[-sy,0,cy]])@np.array([[1,0,0],[0,cx,-sx],[0,sx,cx]])@np.array([[cz,-sz,0],[sz,cz,0],[0,0,1]])  # yaw, then pitch, then roll (degrees)
def nrm(v):return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-9)
# ---- noise: a few octaves of a smooth value noise, by place
_T=np.random.RandomState(3).rand(4096)
def _h(i):return _T[(i[...,0]*73+i[...,1]*179+i[...,2]*283)&4095]
def noise(p):
    i=np.floor(p).astype(int);f=p-i;f=f*f*(3-2*f);o=0
    for a in(0,1):
        for b in(0,1):
            for c in(0,1):o=o+_h(i+[a,b,c])*(f[...,0] if a else 1-f[...,0])*(f[...,1] if b else 1-f[...,1])*(f[...,2] if c else 1-f[...,2])
    return o
def fbm(p,n=3):
    s=0;k=1;t=0
    for j in range(n):s=s+k*noise(p*2**j+j*17.3);t+=k;k*=.5
    return s/t
def cells(p,want='edge'):
    """Worley cells: `edge` how near a border between two (0 on it), `near` how far from the middle, `id` a number each"""
    i=np.floor(p).astype(int);A=np.full(p.shape[:-1],9.);B=A.copy();I=A*0
    for a in(-1,0,1):
        for b in(-1,0,1):
            for c in(-1,0,1):
                q=i+[a,b,c];o=np.stack([_h(q),_h(q+91),_h(q+57)],-1)*.8+.1;d=np.linalg.norm(q+o-p,axis=-1);n=d<A;B=np.where(n,A,np.minimum(B,d));I=np.where(n,_h(q+13),I);A=np.where(n,d,A)
    return dict(edge=B-A,near=A,id=I)[want]
# ---- paints. Each is f(c) -> colours, c having P (place), N (facing), uv (along a tube, sheet or box: u round or across, v along, 0..1), S (its size, for grain)
def flat(a,b=None,k=.12):
    """one colour, a little uneven; `b`: what it turns to in patches"""
    a=rgb(a);b=a*.72 if b is None else rgb(b);return lambda c:mix(a[None],b[None],clip(k*2*fbm(c.P*9/c.S),0,1))
def fur(a,dark=None,under=None,k=.5,fine=34,at=-.35,way=(0,.35,1)):
    """a coat of hair lying along `way`: `a`, darker locks, a paler belly (`under`, where it faces down past `at`)"""
    a=rgb(a);d=a*.6 if dark is None else rgb(dark);w=nrm(V(*way))
    def f(c):
        q=c.P/c.S;q=q-np.outer(q@w,w)*.78;n=fbm(q*fine,2);m=fbm(c.P*5/c.S+3);o=mix(a[None],d[None],clip((sm(.4,.66,n)*.95+sm(.45,.75,m)*.35)*k*1.5,0,1));o=o*(1+.45*k*sm(.55,.75,1-n))[:,None]
        if under is not None:o=mix(o,rgb(under)[None]*(.86+.2*n)[:,None],sm(at+.25,at-.25,c.N[:,1]))
        return o
    return f
def skinned(a,b=None,under=None,at=-.35,k=.4,pores=26):
    """bare hide: mottled, finely creased"""
    a=rgb(a);b=a*.62 if b is None else rgb(b)
    def f(c):
        q=c.P/c.S;m=fbm(q*4.5,3);e=cells(q*pores);o=mix(a[None],b[None],clip(sm(.4,.72,m)*k*1.3+(1-sm(0,.16,e))*k*.45,0,1))
        if under is not None:o=mix(o,rgb(under)[None]*(.88+.2*m)[:,None],sm(at+.3,at-.3,c.N[:,1]))
        return o
    return f
def scales(a,edge=None,n=14,under=None,at=-.35,lit=.25,plates=None):
    """overlapping scales, dark between; `plates`: how many bands the belly has across it"""
    a=rgb(a);e=a*.42 if edge is None else rgb(edge)
    def f(c):
        q=c.P/c.S*n;d=cells(q*V(1,1.15,1));i=cells(q*V(1,1.15,1),'id');o=mix(e[None],a[None]*(.8+.4*i)[:,None],sm(.03,.22,d));o=o*(1+lit*sm(.3,.7,d))[:,None]
        if under is not None:
            u=rgb(under)[None]*np.ones_like(o)
            if plates:s=np.abs(((c.P[:,1]*.7-c.P[:,2])/c.S*plates)%1-.5)*2;u=u*(.55+.5*sm(.98,.7,s))[:,None]
            o=mix(o,u,sm(at+.2,at-.15,c.N[:,1] if not plates else -c.N[:,2]*.6+c.N[:,1]*.9))
        return o
    return f
def plumage(a,tip=None,n=11,under=None,at=-.4,way=(0,-1,-.5)):
    """body feathers in overlapping rows, each with a dark edge and a pale quill"""
    a=rgb(a);t=a*.5 if tip is None else rgb(tip);w=nrm(V(*way))
    def f(c):
        q=c.P/c.S;l=(q@w)*n;r=np.floor(l);s=np.arctan2(c.P[:,0],c.P[:,2]+1e-6)*n*.55+(r%2)*.5;fx=s-np.floor(s)-.5;fl=l-r;arc=fl-(.98-1.5*fx*fx);h=_h(np.stack([r,np.floor(s),r*0],-1).astype(int));o=a[None]*(.82+.34*h)[:,None]
        if under is not None:o=mix(o,rgb(under)[None]*(.85+.3*h)[:,None],sm(at+.25,at-.25,c.N[:,1]))
        o=mix(o,t[None],sm(-.34,-.04,arc)*.8);return o*(1+.25*sm(.07,.0,abs(fx))*(fl<.7))[:,None]
    return f
def quill(a,tip=None,shaft=None,bars=None,tip_at=.72):
    """one long feather (a tube or a sheet): its shaft, its barbs, its tip in another colour; `bars` (colour, how many) across it"""
    a=rgb(a);t=a*.55 if tip is None else rgb(tip);h=mix(a,V(1,1,1),.35) if shaft is None else rgb(shaft)
    def f(c):
        u,v=c.uv[:,0]*2-1,c.uv[:,1];b=np.sin((v*26+abs(u)*5)*2*PI*.5);o=a[None]*(.92+.13*b)[:,None];o=mix(o,t[None]*(.94+.12*b)[:,None],sm(tip_at-.18,tip_at+.12,v+abs(u)*.12))
        if bars:o=mix(o,rgb(bars[0])[None],sm(.25,.6,np.sin(v*bars[1]*2*PI))*.85)
        o=o*(1-.35*sm(.72,1,abs(u)))[:,None];return mix(o,h[None],sm(.13,.03,abs(u))*sm(1,.75,v)*.8)
    return f
def fan(n,a,tip=None,edge=None,shaft=None,bars=None,tip_at=.7,cov=None):
    """a sheet painted as `n` feathers side by side, u across them, v root to tip; `cov` (colour, how far down): the short ones over their roots"""
    q=quill(a,tip,shaft,bars,tip_at);e=rgb(a)*.28 if edge is None else rgb(edge)
    def f(c):
        s=c.uv[:,0]*n;i=np.floor(s);d=C(**{**c.__dict__,'uv':np.stack([s-i,c.uv[:,1]],-1)});o=q(d)*(.86+.28*_h(np.stack([i,i*3,i*0],-1).astype(int)))[:,None];g=abs(s-i-.5)*2;o=mix(o,e[None],sm(.8,1,g)*.85)
        if cov:
            r=c.uv[:,1]/cov[1]*2.;k=np.floor(r);z=s*1.6+(k%2)*.5;fx=z-np.floor(z)-.5;arc=(r-k)-(.95-1.4*fx*fx);w=rgb(cov[0])[None]*(.8+.4*_h(np.stack([k,np.floor(z),k],-1).astype(int)))[:,None];w=mix(w,e[None],sm(-.35,0,arc)*.75);o=mix(o,w,(c.uv[:,1]+.05*np.cos(z*2*PI)<cov[1])*1.)
        return o
    return f
def membrane(a,rib=None,edge=None,n=4,thin=None):
    """a wing's skin between `n` fingers, u across them, v root to rim: veined, paler where it's thin"""
    a=rgb(a);r=a*.45 if rib is None else rgb(rib);e=a*.6 if edge is None else rgb(edge);t=clip(a*1.35,0,1) if thin is None else rgb(thin)
    def f(c):
        u,v=c.uv.T;s=u*n;g=abs(s-np.floor(s)-.5)*2;m=fbm(np.stack([u*7,v*7,u*0],-1),3);o=mix(a[None],t[None],clip((1-g)*(.3+.9*m)*sm(.05,.6,v),0,1));vein=abs(fbm(np.stack([u*16,v*9,v*0+4],-1),2)-.5);o=mix(o,r[None],sm(.035,.0,vein)*.5);o=mix(o,r[None],sm(.86,.98,g)*.85);return mix(o,e[None],sm(.88,1,v))
    return f
def metal(a,dark=None,rust=None,k=.5,rivets=0,lit=1.):
    """worn plate: brushed, scratched, its edges bright, dirt in its corners; `rust` a second colour eaten into it; `rivets` how many along each side of a box or sheet"""
    a=rgb(a);d=a*.35 if dark is None else rgb(dark)
    def f(c):
        q=c.P/c.S;g=fbm(q*V(60,5,60),2);m=fbm(q*5+9,3);o=mix(a[None],d[None],clip(sm(.5,.8,m)*k*.8+(g-.5)*k*.5,0,1));e=np.minimum(np.minimum(c.uv[:,0],1-c.uv[:,0]),np.minimum(c.uv[:,1],1-c.uv[:,1]));s=abs(fbm(q*V(14,30,14)+5,2)-.5)
        o=mix(o,clip(a*1.5+.08,0,1)[None],sm(.012,.0,s)*.45)
        if rust is not None:o=mix(o,rgb(rust)[None]*(.7+.6*g)[:,None],sm(.52,.7,fbm(q*7+31,3))*.85)
        o=mix(o,d[None],sm(.12,.03,e)*.35*(c.flat));o=mix(o,clip(a*1.45*lit+.06,0,1)[None],sm(.05,.015,e)*.7*(c.flat))
        if rivets:
            r=np.maximum(abs((c.uv[:,0]*rivets)%1-.5)/rivets*2,0);y=np.minimum(abs(c.uv[:,1]-.13),abs(c.uv[:,1]-.87));z=np.hypot(r*.5,y);o=mix(o,d[None],sm(.05,.035,z)*c.flat);o=mix(o,clip(a*1.5,0,1)[None],sm(.034,.02,z)*c.flat)
        return o
    return f
def wood(a,dark=None,n=7,way=1):
    """grain along `way` (0 x, 1 y, 2 z)"""
    a=rgb(a);d=a*.5 if dark is None else rgb(dark);z=np.ones(3);z[way]=.12
    return lambda c:mix(a[None],d[None],clip(.25+.75*np.sin(fbm(c.P/c.S*n*z,3)*22)*sm(.3,.6,fbm(c.P/c.S*n*2*z+7)),0,1)*.8)
def stone(a,dark=None,n=6,moss=None):
    a=rgb(a);d=a*.45 if dark is None else rgb(dark)
    def f(c):
        q=c.P/c.S*n;o=mix(a[None],d[None],clip(sm(.35,.75,fbm(q,3))*.7+sm(.07,.0,cells(q*.8))*.7,0,1));return o if moss is None else mix(o,rgb(moss)[None]*(.7+.6*fbm(q*4))[:,None],sm(.2,.7,c.N[:,1])*sm(.4,.6,fbm(q*1.3+5)))
    return f
def bone(a='e2d6b4',dark='7a6240',rings=0):
    """horn, claw, tusk or bare bone: dark at the root (v 0), pale to the tip; `rings` round it"""
    a,d=rgb(a),rgb(dark)
    def f(c):
        v=c.uv[:,1];o=mix(d[None],a[None],clip(sm(-.1,.55,v)*.9+.25*(fbm(c.P/c.S*V(40,8,40))-.4),0,1));return o if not rings else mix(o,d[None]*.8,sm(.25,.8,np.sin(v*rings*2*PI))*.6*sm(1,.7,v))
    return f
def cloth(a,dark=None,trim=None,hem=.12,n=40,fold=.3):
    """woven, with soft folds; `trim` a band along its rim (v near 1)"""
    a=rgb(a);d=a*.5 if dark is None else rgb(dark)
    def f(c):
        q=c.P/c.S;w=.5+.5*np.sin(q[:,1]*n*6)*np.sin((q[:,0]+q[:,2])*n*6);z=np.sin(np.arctan2(c.P[:,0],c.P[:,2]+1e-6)*9+fbm(q*3)*5);o=mix(a[None],d[None],clip(fold*(.5+.5*z)+.12*w+.3*sm(.45,.75,fbm(q*5)),0,1));return o if trim is None else mix(o,rgb(trim)[None]*(.85+.2*w)[:,None],sm(1-hem-.02,1-hem+.02,c.uv[:,1]))
    return f
def bands(a,b,n=6,at=.5,soft=.12,way=None):
    """stripes along a tube (v), or along a direction `way`"""
    a,b=(x if callable(x) else flat(x) for x in(a,b))
    def f(c):
        s=c.uv[:,1]*n if way is None else c.P@V(*way)/c.S*n;k=s-np.floor(s);return mix(a(c),b(c),sm(at-soft,at+soft,abs(k-.5)*2))
    return f
def eye(iris='c8a020',pupil='0a0808',white=None,slit=1.,size=.5,iris_at=.62,rim='140c0a',core=None):
    """a ball's paint, looking along its own +Z: `size` the pupil's share, `slit` how narrow it is (1 round), `iris_at` how much of the ball the iris fills, `white` what's round it, `core` lighter by the pupil"""
    I,p,r=rgb(iris),rgb(pupil),rgb(rim);k=clip(I*1.5+.12,0,1) if core is None else rgb(core)
    def f(c):
        L=c.L;x,y,z=L.T;a=np.arccos(clip(z,-1,1))/(PI/2);t=a/iris_at;an=np.arctan2(y,x);o=mix(k[None],I[None],sm(.25,.95,t));o=o*(.85+.3*_T[(np.floor((an+PI)*9).astype(int)*7)&4095])[:,None];o=mix(o,I[None]*.35,sm(.82,1,t));o=o*(1.1-.45*sm(-.2,.9,y/(iris_at*1.2)))[:,None]
        w=rgb(white)[None]*np.ones_like(o) if white is not None else r[None]*np.ones_like(o);o=mix(o,w,sm(.97,1.04,t));q=np.hypot(x/slit,y*(1 if slit==1 else .72))/np.sin(iris_at*PI/2);o=mix(o,p[None],sm(size+.06,size-.04,q)*(z>0));o=mix(o,r[None],sm(.86,1.0,a)*.9)
        g=np.hypot(x-.3*iris_at,y-.42*iris_at);return mix(o,V(1,1,1)[None],sm(.2*iris_at+.04,.13*iris_at+.02,g)*(z>0))
    return f
def fire(a='ff7a10',core='fff0a0',tip='c01800'):
    """flames, v root to tip"""
    a,k,t=rgb(a),rgb(core),rgb(tip)
    def f(c):v=clip(c.uv[:,1]+.35*(fbm(c.P/c.S*9)-.5),0,1);return mix(mix(k[None],a[None],sm(.05,.45,v)),t[None],sm(.55,1,v))
    return f
def fade(paint,side=.45,tip=.6,root=0.):
    """for a paint drawn as `light` on a sheet: it dies away to nothing (black) at its sides, past `tip`, and before `root`"""
    f=flat(paint) if not callable(paint) else paint
    return lambda c:f(c)*(sm(0,side,1-abs(c.uv[:,0]*2-1))*sm(1,tip,c.uv[:,1]+.3*(fbm(c.P/c.S*8)-.5))*(sm(0,root,c.uv[:,1]) if root else 1))[:,None]
class C:  # (what a paint is told)
    def __init__(s,**k):s.__dict__.update(k)
class Pet:
    def __init__(s,name,tris=4500,tex=512,res=96,grain=1.):
        """`tris` for all its soft skins together; `res` the sculpt's fineness, cells along its longest side; `grain`: how big its pattern is (its size, about)"""
        s.name,s.tris,s.tex,s.res,s.grain=name,tris,tex,res,grain;s.bones=[('root',V(0,0,0),-1)];s.groups=[];s.hard=[];s.coats={};s.overs=[];s.clips=[];s.kinds={};s.ao=1.;s.shine={};s.lift={};s.fines={}  # (lift: a paint's name -> how much its shading is turned to the sky, 1.2 for thin feathers and wings, whose undersides would go black)
    # ---- bones
    def bone(s,name,at,parent='root'):
        """a joint at a place; a name ending in * makes one each side (L at +x, R at -x)"""
        for n,x in((name[:-1]+'L',1),(name[:-1]+'R',-1)) if name[-1]=='*' else((name,1),):
            p=parent[:-1]+n[-1] if parent[-1]=='*' else parent;s.bones.append((n,V(*at)*(x,1,1),s.b(p)))
    def chain(s,name,pts,parent='root'):
        """joints name0, name1... at each point but the last; a tube or cap run given part `name+` bends along them"""
        for i,p in enumerate(pts[:-1]):s.bone(name[:-1]+str(i)+'*' if name[-1]=='*' else name+str(i),p,parent if not i else (name[:-1]+str(i-1)+'*' if name[-1]=='*' else name+str(i-1)))
    def b(s,n):
        for i,q in enumerate(s.bones):
            if q[0]==n:return i
        raise KeyError(f'no bone {n}')
    # ---- soft shapes, melted together a skin at a time
    def skin(s,melt=.03,share=1.,name=''):
        """begin a skin: what follows runs together by `melt`; `share` of the triangles"""
        s.groups.append(dict(melt=melt,share=share,l=[],name=name))
    def _sides(s,part,both):return(1,-1) if both or part[-1]=='*' or part[-2:]=='*+' else(1,)
    def _part(s,part,x):
        if part[-2:]=='*+':return part[:-2]+('L' if x>0 else 'R')+'+'
        return part[:-1]+('L' if x>0 else 'R') if part[-1]=='*' else part
    def _soft(s,part,m,both,q):
        for x in s._sides(part,both):s.groups[-1]['l'].append(dict(part=s._part(part,x),m=m,x=x,**q))
    def ell(s,part,m,c,r,rot=(0,0,0),both=False,cut=False):
        """an egg: centre, half its size each way, turned `rot` degrees (pitch, yaw, roll); `cut` takes it away instead (a mouth)"""
        s._soft(part,m,both,dict(k='e',c=V(*c),r=V(*r) if np.ndim(r) else V(r,r,r),R=eul(rot),cut=cut))
    def cap(s,part,m,a,b,ra,rb,both=False,flat=None,cut=False,vv=(0,1)):
        """a limb from a to b; `flat` (nx,ny,nz, how thin): squashed that way"""
        s._soft(part,m,both,dict(k='c',a=V(*a),b=V(*b),ra=ra,rb=rb,flat=flat,cut=cut,vv=vv))
    def run(s,part,m,pts,r,both=False,flat=None):
        """caps through all the points; part `name+` bends along that chain. (A cap's or run's paint is told v along it, 0 to 1)"""
        k=len(pts)-1
        for i in range(k):s.cap(part,m,pts[i],pts[i+1],r[i],r[i+1],both,flat,vv=(i/k,(i+1)/k))
    def brick(s,part,m,c,size,rot=(0,0,0),soft=.02,both=False,cut=False):
        """a rounded block, half its size each way"""
        s._soft(part,m,both,dict(k='b',c=V(*c),r=V(*size),R=eul(rot),soft=soft,cut=cut))
    def onto(s,at,way):
        """where a line from `at` going `way` comes out of the skins made so far: the place on the surface (eyes, buttons, spots, horns' roots)"""
        w=nrm(V(*way));t=np.linspace(0,.8,321);Q=V(*at)+t[:,None]*w;d=np.min([s.field(g,Q) for g in s.groups if g['l']],0);o=np.where(d>0)[0];i=o[0] if len(o) else 0;return Q[i]
    # ---- hard ones, laid over
    def _hard(s,part,m,both,make):
        for x in s._sides(part,both):
            v,n,f,uv,L,fl,al=make();
            if x<0:v=v*(-1,1,1);n=n*(-1,1,1);f=f[:,::-1]
            s.hard.append(dict(part=s._part(part,x),m=m,v=v,n=n,f=f,uv=uv,L=L,flat=fl,al=al))
    def tube(s,part,m,pts,r,n=8,flat=1.,up=(0,0,1),both=False,smooth=3,cap=True):
        """a horn, tail, feather or rope through the points, a radius each; `flat` how thick for its width, its thin side facing `up`; `smooth` steps between points"""
        def make():
            P=np.array(pts,float);R=np.array(r,float) if np.ndim(r) else np.full(len(P),r);P,R=curve(P,smooth),curve(R[:,None],smooth)[:,0];R=np.maximum(R,1e-4);T=nrm(np.gradient(P,axis=0));U=V(*up);v=[];nn=[];uv=[];a=None
            d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];d/=d[-1]+1e-9
            for i,(p,t) in enumerate(zip(P,T)):
                q=np.cross(t,U)
                if np.linalg.norm(q)<.15:q=a if a is not None else np.cross(t,(1,.01,0))
                if a is not None and q@a<0:q=-q
                a=nrm(q-t*(q@t));b=np.cross(a,t)
                for k in range(n+1):
                    w=k/n*2*PI;c,z=np.cos(w),np.sin(w);v.append(p+a*c*R[i]+b*z*R[i]*flat);nn.append(nrm(a*c*flat+b*z));uv.append((.5+.5*c if flat<.6 else k/n,d[i]))
            f=[]
            for i in range(len(P)-1):
                for k in range(n):x=i*(n+1)+k;y=x+n+1;f+=[(x,x+1,y),(x+1,y+1,y)]
            v,nn,uv=np.array(v),np.array(nn),np.array(uv);al=np.repeat(d,n+1);f=np.array(f)
            if cap:
                for i,s_ in((0,-1),(len(P)-1,1)):
                    if R[i]>.004:o=len(v);q=v[i*(n+1):(i+1)*(n+1)];v=np.r_[v,q,[P[i]+T[i]*s_*R[i]*.35*min(1,flat*1.5)]];nn=np.r_[nn,np.tile(T[i]*s_,(n+2,1))];uv=np.r_[uv,uv[i*(n+1):(i+1)*(n+1)],[(.5,d[i])]];al=np.r_[al,np.full(n+2,d[i])];f=np.r_[f,[(o+k,o+k+1,o+n+1) for k in range(n)]]
            return _face(v,nn,f,uv,None,0.,al)
        s._hard(part,m,both,make)
    def ball(s,part,m,c,r,rot=(0,0,0),look=None,both=False,n=16,sit=None):
        """an egg of its own; `look`: a direction it faces (an eye), in place of `rot`; `sit`: moved along `look` till it sits in the skin, that much of its depth sunk (.6 an eye)"""
        if sit is not None:c=s.onto(c,look)+nrm(V(*look))*(V(*r)[2] if np.ndim(r) else r)*(1-2*sit)
        def make():
            R_=V(*r) if np.ndim(r) else V(r,r,r);h=max(6,n*2//3);v=[];uv=[]
            for i in range(h+1):
                for k in range(n+1):a=i/h*PI;b=k/n*2*PI;v.append((np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)));uv.append((k/n,i/h))
            L=np.array(v);M=facing(look) if look is not None else eul(rot);f=[]
            for i in range(h):
                for k in range(n):x=i*(n+1)+k;y=x+n+1;f+=([(x,y,x+1)] if i else[])*0+([(x,y,y+1)] if i<h else[])+([(x,y+1,x+1)] if i else[])
            return _face((L*R_)@M.T+V(*c),nrm(L/R_)@M.T,np.array(f),np.array(uv),L,0.,None)
        s._hard(part,m,both,make)
    def box(s,part,m,c,size,rot=(0,0,0),taper=(1,1),bevel=.12,both=False,lean=(0,0)):
        """a hard-edged block (half sizes): `taper` its top's share of its foot (x, z), `bevel` cut off its edges, `lean` how far its top is moved (x, z)"""
        def make():
            X=V(*size);b=bevel*X.min();g=[]
            for ax in range(3):
                for sg in(1,-1):
                    o=[i for i in range(3) if i!=ax];q=[]
                    for i,j in((-1,-1),(1,-1),(1,1),(-1,1)):p=np.zeros(3);p[ax]=sg*X[ax];p[o[0]]=i*(X[o[0]]-b);p[o[1]]=j*(X[o[1]]-b);q.append(p)
                    g.append((q,[(0,0),(1,0),(1,1),(0,1)],1.))
            for ax in range(3):
                o=[i for i in range(3) if i!=ax]
                for i in(1,-1):
                    for j in(1,-1):
                        q=[]
                        for z,w in((-1,0),(1,0),(1,1),(-1,1)):p=np.zeros(3);p[ax]=z*(X[ax]-b);p[o[0]]=i*(X[o[0]]-(b if w else 0));p[o[1]]=j*(X[o[1]]-(0 if w else b));q.append(p)
                        g.append((q,[(0,.02)]*4,1.))
            for i in(1,-1):
                for j in(1,-1):
                    for k in(1,-1):e=V(i,j,k);g.append(([e*(X-b*(1-np.eye(3)[a])) for a in range(3)],[(0,.02)]*3,1.))
            M=eul(rot);v=[];uv=[];f=[]
            for q,w,_ in g:
                q=np.array(q);t=(q[:,1]+X[1])/(2*X[1]);q[:,0]=q[:,0]*(1+(taper[0]-1)*t)+lean[0]*t;q[:,2]=q[:,2]*(1+(taper[1]-1)*t)+lean[1]*t;o=len(v)
                a=np.cross(q[1]-q[0],q[2]-q[0]);r=range(len(q)) if a@(q.mean(0)-V(lean[0]/2,0,lean[1]/2))>0 else range(len(q)-1,-1,-1);v+=[q[i] for i in r];uv+=[w[i] for i in r];f+=[(o,o+i,o+i+1) for i in range(1,len(q)-1)]
            v=np.array(v)@M.T+V(*c);f=np.array(f);return _face(v,_flatn(v,f),f,np.array(uv,float),None,1.,None)
        s._hard(part,m,both,make)
    def lathe(s,part,m,prof,c=(0,0,0),rot=(0,0,0),n=14,both=False,crease=35,squash=(1,1)):
        """turned on a wheel round its own Y: `prof` [(radius, height)...] from the foot up"""
        def make():
            P=np.array(prof,float);v=[];uv=[];f=[];o=0;k=len(P);d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))];d/=d[-1]
            for i,(r,y) in enumerate(P):
                for j in range(n+1):a=j/n*2*PI;v.append((np.sin(a)*r*squash[0],y,np.cos(a)*r*squash[1]));uv.append((j/n,d[i]))
            for i in range(k-1):
                for j in range(n):x=i*(n+1)+j;y=x+n+1;f+=([(x,x+1,y+1)] if P[i][0]>1e-6 else[])+([(x,y+1,y)] if P[i+1][0]>1e-6 else[])
            v,f,uv=np.array(v),np.array(f),np.array(uv);v,f,uv=_creased(v,f,uv,crease);M=eul(rot);nn=_smoothn(v,f);return _face(v@M.T+V(*c),nn@M.T,f,uv,None,0.,None,False)
        s._hard(part,m,both,make)
    def sheet(s,part,m,rows,both=False,thick=.012,step=(10,10),rim=None,bulge=0.,along=None):
        """a fin, wing, leaf or hem: rows of points (each a line across it, u), from its root to its rim (v), curved between. `rim(u)`: how far down each line reaches (1 all of it): scallops, tatters, feather tips; `bulge` how far its middle stands out. Part `name+` bends along that chain by v (or `along='u'`)"""
        def make():
            G=np.array(rows,float);nu,nv=step[0]+1,step[1]+1;G=curve(G,None,nv);G=curve(G.transpose(1,0,2),None,nu).transpose(1,0,2);u=np.linspace(0,1,nu);w=np.linspace(0,1,nv)
            if rim is not None:
                k=clip(np.array([rim(x) for x in u]),.02,1);H=np.empty_like(G)
                for j in range(nu):
                    for a in range(3):H[:,j,a]=np.interp(w*k[j],w,G[:,j,a])
                G=H
            du=np.gradient(G,axis=1);dv=np.gradient(G,axis=0);N=nrm(np.cross(du,dv));G=G+N*(bulge*np.outer(np.sin(w*PI),np.sin(u*PI))[...,None] if bulge else 0)
            t=thick*.5*(np.outer(1-.75*w,np.minimum(1,np.minimum(u,1-u)*6+.25)))[...,None];uv=np.stack(np.meshgrid(u,w),-1).reshape(-1,2);A=(G+N*t).reshape(-1,3);B=(G-N*t).reshape(-1,3);nn=N.reshape(-1,3);f=[]
            for i in range(nv-1):
                for j in range(nu-1):x=i*nu+j;y=x+nu;f+=[(x,x+1,y),(x+1,y+1,y)]
            f=np.array(f);o=len(A);e=[(0*nu+j,0*nu+j+1) for j in range(nu-1)][::-1]+[((nv-1)*nu+j+1,(nv-1)*nu+j) for j in range(nu-1)]+[(i*nu+nu-1,(i+1)*nu+nu-1) for i in range(nv-1)]+[((i+1)*nu,i*nu) for i in range(nv-1)]
            F=np.r_[f,f[:,::-1]+o] if thick<.0015 else np.r_[f,f[:,::-1]+o,[(b,a,a+o) for a,b in e],[(b,a+o,b+o) for a,b in e]]  # (a leaf of light has no edge to show)
            al=uv[:,1] if along!='u' else uv[:,0]
            return _face(np.r_[A,B],np.r_[nn,-nn],F,np.r_[uv,uv],None,0.,np.r_[al,al],False)
        s._hard(part,m,both,make)
    def plate(s,part,m,outline,at,rot=(0,0,0),thick=.03,both=False,bevel=.3,bow=0.):
        """a shape cut from a board: `outline` [(x,y)...], standing at `at`, facing +Z turned by `rot`; `bevel` how much of its thickness is cut off its edge, `bow` how far its sides bend back"""
        def make():
            import mapbox_earcut as ec
            O=np.array(outline,float);area=.5*np.sum(O[:,0]*np.roll(O[:,1],-1)-np.roll(O[:,0],-1)*O[:,1]);O=O if area>0 else O[::-1];lo,hi=O.min(0),O.max(0);k=len(O);b=bevel*thick
            e=nrm(np.roll(O,-1,0)-O);nn=np.stack([e[:,1],-e[:,0]],-1);w=nrm(nn+np.roll(nn,1,0));I=O-w*b/np.maximum(.45,np.sum(w*nn,1))[:,None]
            T=ec.triangulate_float64(I,np.array([k],np.uint32)).reshape(-1,3).astype(int);a2=lambda t:np.cross(I[t[1]]-I[t[0]],I[t[2]]-I[t[0]]);T=np.array([t if a2(t)>0 else t[::-1] for t in T]);uvf=lambda q:(q-lo)/(hi-lo+1e-9);z=thick/2;v=[*np.c_[I,np.full(k,z)],*np.c_[I,np.full(k,-z)]];uv=[*uvf(I),*uvf(I)];f=[*T,*(T[:,::-1]+k)]
            for i in range(k):
                j=(i+1)%k
                for A,za,B,zb in((I,z,O,z-b),(O,z-b,O,-z+b),(O,-z+b,I,-z)):o=len(v);v+=[(*A[i],za),(*B[i],zb),(*B[j],zb),(*A[j],za)];uv+=[(0,.02)]*4;f+=[(o,o+1,o+2),(o,o+2,o+3)]
            v=np.array(v);f=np.array(f);
            if bow:v[:,2]-=bow*(v[:,0]/(hi[0]-lo[0])*2)**2
            M=eul(rot);v=v@M.T+V(*at);return _face(v,_flatn(v,f),f,np.array(uv,float),None,1.,None)
        s._hard(part,m,both,make)
    # ---- paint
    def coat(s,name,**m):
        """a coat: each paint by its name. The first is the model's own; the rest come out as pictures to swap in. A name left out keeps the first's"""
        s.coats[name]={**(next(iter(s.coats.values())) if s.coats else {}),**{k:(v if callable(v) else flat(v)) for k,v in m.items()}}
    def over(s,f,only=None):
        """what's painted over all: f(c, colours) -> colours; c.m(name) is how far a point is of that paint, c.on(bone)"""
        s.overs.append((f,only))
    def kind(s,**k):
        """what a paint's drawn as: 'glow' (its own light), 'clear' (half see-through), 'ghost' (a little), 'light' (light itself, added to what's behind: black is nothing; flames, rays, wings of light), 'halo' (a `ball` of soft light, bright in the middle, gone at its rim)"""
        s.kinds.update(k)
    def fine(s,**k):
        """more of the picture for what's looked at: `head=2` twice as fine each way as the rest, by a skin's `name` or a hard part's bone"""
        s.fines.update(k)
    # ---- moving
    def clip(s,name,secs,f,n=24):
        """a looping clip: f(t) with t from 0 to 2 pi gives {bone: (pitch, yaw, roll) degrees, or (pitch, yaw, roll, dx, dy, dz)}; a bone* gives both sides: f's value may be a function of the side (1 or -1)"""
        s.clips.append((name,secs,f,n))
    # ---- making it
    def field(s,g,P,each=False):
        D=[];cut=[]
        for q in g['l']:
            p=P*(q['x'],1,1)
            if q['k']=='e':p=(p-q['c'])@q['R'];a=np.linalg.norm(p/q['r'],axis=-1);b=np.linalg.norm(p/q['r']**2,axis=-1);d=a*(a-1)/np.maximum(b,1e-6)
            elif q['k']=='b':p=np.abs((p-q['c'])@q['R'])-q['r']+q['soft'];d=np.linalg.norm(np.maximum(p,0),axis=-1)+np.minimum(p.max(-1),0)-q['soft']
            else:
                ab=q['b']-q['a'];h=clip(((p-q['a'])@ab)/(ab@ab+1e-12),0,1);w=p-q['a']-h[...,None]*ab
                if q['flat'] is not None:fn=nrm(V(*q['flat'][:3]));w=w+np.multiply.outer(w@fn,fn)*(1/q['flat'][3]-1)
                d=np.linalg.norm(w,axis=-1)-(q['ra']+(q['rb']-q['ra'])*h)
                if q['flat'] is not None:d=d*max(.5,q['flat'][3])
            (cut if q['cut'] else D).append(d)
        D=np.stack(D);
        if each:return D
        k=g['melt'];m=D.min(0);r=m-k*np.log(np.exp(-(D-m)/k).sum(0))
        for d in cut:h=clip(.5-.5*(r+d)/(k*.6),0,1);r=r*(1-h)+(-d)*h+k*.6*h*(1-h)
        return r
    def _w(s,part,v,al=None):
        """a part's bones and weights at points: rigid, or along a chain"""
        W=np.zeros((len(v),len(s.bones)))
        if part[-1]!='+':W[:,s.b(part)]=1;return W
        base=part[:-1];side='';
        if base[-1] in'LR' and any(b[0]==base[:-1]+'0'+base[-1] for b in s.bones):side=base[-1];base=base[:-1]
        c=[i for i,b in enumerate(s.bones) if b[0].startswith(base) and b[0].endswith(side) and b[0][len(base):len(b[0])-len(side)].isdigit()];c.sort(key=lambda i:int(s.bones[i][0][len(base):len(s.bones[i][0])-len(side)]))  # (by their number, however they were made)
        if al is None:
            Q=np.array([s.bones[i][1] for i in c]);
            if len(Q)>1:Q=np.r_[Q,[2*Q[-1]-Q[-2]]]
            else:Q=np.r_[Q,Q+V(0,.01,0)]
            best=np.full(len(v),9e9);t=np.zeros(len(v))
            for i in range(len(c)):ab=Q[i+1]-Q[i];h=clip((v-Q[i])@ab/(ab@ab+1e-12),0,1);d=np.linalg.norm(v-Q[i]-h[:,None]*ab,axis=1);n=d<best-1e-9;best=np.where(n,d,best);t=np.where(n,i+h,t)
        else:t=np.asarray(al)*len(c)
        t=clip(t-.5,0,len(c)-1);i=np.floor(t).astype(int);j=np.minimum(i+1,len(c)-1);r=np.arange(len(v));c=np.array(c);W[r,c[i]]+=1-(t-i);W[r,c[j]]+=t-i;return W
    def mesh(s):
        from skimage.measure import marching_cubes
        from fast_simplification import simplify
        pieces=[];tot=sum(g['share'] for g in s.groups) or 1
        for g in s.groups:
            lo=np.full(3,9.);hi=-lo
            for q in g['l']:
                if q['cut']:continue
                pp=[(q['c'],q['r'].max()*(1 if q['k']=='e' else 1.75))] if q['k']!='c' else[(q['a'],q['ra']),(q['b'],q['rb'])]
                for c,r in pp:c=c*(q['x'],1,1);lo=np.minimum(lo,c-r);hi=np.maximum(hi,c+r)
            z=max((hi-lo).max()/s.res,.0035);lo=lo-3*z-g['melt'];n=np.ceil((hi+g['melt']+3*z-lo)/z).astype(int);X=np.stack(np.meshgrid(*[lo[i]+z*np.arange(n[i]) for i in range(3)],indexing='ij'),-1)
            F=np.concatenate([s.field(g,X[i:i+16]) for i in range(0,n[0],16)]);v,f,_,_=marching_cubes(F,0);v=v*z+lo;want=int(s.tris*g['share']/tot)
            if len(f)>want:v,f=simplify(v.astype(np.float32),f.astype(np.int32),target_count=max(60,want),agg=3)
            if getattr(s,'strict',0) and len(f)>want*1.1:v,f=simplify(np.asarray(v,np.float32),np.asarray(f,np.int32),target_count=max(60,want),agg=8)  # (`p.strict=1`: held to its `tris`)
            v=v.astype(float);f=f.astype(int);e=z*.7;N=nrm(np.stack([s.field(g,v+np.eye(3)[i]*e)-s.field(g,v-np.eye(3)[i]*e) for i in range(3)],-1));a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]
            if(np.cross(b-a,c-a)*N[f[:,0]]).sum()<0:f=f[:,::-1]
            D=s.field(g,v,True);w=np.exp(-(D-D.min(0))/(g['melt']*.9));w/=w.sum(0);W=np.zeros((len(v),len(s.bones)));sol=[q for q in g['l'] if not q['cut']]
            for q,k in zip(sol,w):W+=s._w(q['part'],v)*k[:,None]
            pieces.append(dict(v=v,n=N,f=f,uv=np.zeros((len(v),2)),L=None,W=W,g=g,flat=0.,m=None))
        for h in s.hard:pieces.append(dict(v=h['v'],n=h['n'],f=h['f'],uv=h['uv'],L=h['L'],W=s._w(h['part'],h['v'],h['al']),g=None,flat=h['flat'],m=h['m'],part=h['part']))
        return pieces
    def build(s,out,only=None,quick=False):
        import xatlas,trimesh
        T=s.tex if not quick else 256;pc=s.mesh();o=0;Vv=[];Nn=[];Ff=[];UV=[];LL=[];WW=[];pid=[]
        for i,p in enumerate(pc):k=len(p['v']);Vv.append(p['v']);Nn.append(p['n']);Ff.append(p['f']+o);UV.append(p['uv']);LL.append(p['L'] if p['L'] is not None else np.zeros((k,3)));WW.append(p['W']);pid.append(np.full(len(p['f']),i));o+=k
        v,n,f,uv,L,W,pid=map(np.concatenate,(Vv,Nn,Ff,UV,LL,WW,pid))
        at=xatlas.Atlas();at.add_mesh((v if not s.fines else v*np.concatenate([np.full(len(p['v']),s.fines.get(p['g']['name'] if p['g'] else p.get('part'),1.)) for p in pc])[:,None]).astype(np.float32),f.astype(np.uint32),n.astype(np.float32));co=xatlas.ChartOptions();po=xatlas.PackOptions();po.padding=3;po.resolution=T;po.bilinear=True;po.create_image=False;co.max_iterations=1;at.generate(co,po)
        vm,ix,tuv=at[0];vm=vm.astype(int);ix=ix.astype(int);sc=max(at.width,at.height)
        if at.atlas_count>1 or True:tuv=tuv*V(at.width,at.height)/sc
        # (the faces come back in the order they went)
        P,N,U,Lp=v[vm],n[vm],uv[vm],L[vm];face=np.full((T,T),-1);bar=np.zeros((T,T,3));q=tuv*T-.5
        for t,(a,b,c) in enumerate(ix):
            A,B,Cc=q[a],q[b],q[c];x0,y0=np.maximum(np.floor(np.minimum(np.minimum(A,B),Cc)-.6),0).astype(int);x1,y1=np.minimum(np.ceil(np.maximum(np.maximum(A,B),Cc)+.6),T-1).astype(int);d=(B[0]-A[0])*(Cc[1]-A[1])-(Cc[0]-A[0])*(B[1]-A[1])
            if abs(d)<1e-9 or x1<x0 or y1<y0:continue
            X,Y=np.meshgrid(np.arange(x0,x1+1),np.arange(y0,y1+1));w1=((X-A[0])*(Cc[1]-A[1])-(Cc[0]-A[0])*(Y-A[1]))/d;w2=((B[0]-A[0])*(Y-A[1])-(X-A[0])*(B[1]-A[1]))/d;w0=1-w1-w2;e=np.minimum(np.minimum(w0,w1),w2);h=max(np.linalg.norm(B-A),np.linalg.norm(Cc-A),np.linalg.norm(Cc-B))/abs(d);ok=e>-.75*h
            sub=face[y0:y1+1,x0:x1+1];ok&=(sub<0)|(e>=0);sub[ok]=t;w=np.stack([w0,w1,w2],-1);bar[y0:y1+1,x0:x1+1][ok]=w[ok]
        yy,xx=np.nonzero(face>=0);t=face[yy,xx];b=clip(bar[yy,xx],0,1);b/=b.sum(1,keepdims=True);tri=ix[t];I=lambda a:(a[tri]*b[...,None]).sum(1);p_,n_,u_,l_=I(P),nrm(I(N)),I(U),I(Lp);pi=pid[t]
        # light and dark: how shut in each point is, and whether it stands out or lies in a hollow
        tm=trimesh.Trimesh(v,f[~np.isin(pid,[i for i,p in enumerate(pc) if p['g'] is None and s.kinds.get(p['m']) in('light','halo')])],process=False);size=float((v.max(0)-v.min(0)).max());rs=np.random.RandomState(1);K=8 if quick else 22;hit=np.zeros(len(p_))
        from trimesh.ray.ray_pyembree import RayMeshIntersector
        R=RayMeshIntersector(tm);far=size*.22
        for k in range(K):
            d=nrm(rs.normal(size=(len(p_),3)));d=nrm(d+n_*1.02);o_=p_+n_*size*.004;l=R.intersects_location(o_,d,multiple_hits=False);g=np.linalg.norm(l[0]-o_[l[1]],axis=1);hit[l[1]]+=clip(1-g/far,0,1)**.7
        ao=1-hit/K;im=np.zeros((T,T));wt=im.copy();im[yy,xx]=ao;wt[yy,xx]=1;ao=(gaussian_filter(im,1.4)/np.maximum(gaussian_filter(wt,1.4),1e-6))[yy,xx]
        names=[c for c in s.coats if not only or c in only];rep={}
        for cn in names:
            coat=s.coats[cn];col=np.zeros((len(p_),3));share={}
            for i,pc_ in enumerate(pc):
                m=pi==i
                if not m.any():continue
                c=C(P=p_[m],N=n_[m],uv=u_[m],L=nrm(l_[m]),S=s.grain,flat=pc_['flat'],old=pc_['old'](l_[m]) if pc_.get('old') else None)
                if pc_['g'] is None:col[m]=coat[pc_['m']](c);share.setdefault(pc_['m'],np.zeros(len(p_)))[m]=1;continue
                sol=[q for q in pc_['g']['l'] if not q['cut']];D=s.field(pc_['g'],c.P,True);w=np.exp(-(D-D.min(0))/(pc_['g']['melt']*.4+.002));w/=w.sum(0);tot={}
                for q,k in zip(sol,w):tot[q['m']]=tot.get(q['m'],0)+k
                for x in pc_['g']['l']:
                    if x['cut'] and x['m'] in coat:d=s.field(dict(melt=.001,l=[{**x,'cut':False}]),c.P);k=sm(size*.012,-size*.004,d);tot={a:b_*(1-k) for a,b_ in tot.items()};tot[x['m']]=tot.get(x['m'],0)+k
                a=np.zeros((m.sum(),3))
                for name,k in tot.items():
                    z=k>.004
                    if z.any():a[z]+=coat[name](C(P=c.P[z],N=c.N[z],uv=_along(sol,name,c.P[z]),L=c.L[z],S=c.S,flat=0.))*k[z,None];share.setdefault(name,np.zeros(len(p_)))[np.nonzero(m)[0][z]]=k[z]
                col[m]=a
            zero=np.zeros(len(p_));c=C(P=p_,N=n_,uv=u_,L=l_,S=s.grain,ao=ao,m=lambda *k:sum(share.get(x,zero) for x in k),part=lambda *k:np.isin(pi,[i for i,x in enumerate(pc) if x.get('part') in k]))
            for g,on in s.overs:
                if on is None or cn in on:col=g(c,col)
            lum=np.zeros(len(p_))
            for name,kd in s.kinds.items():
                if kd in('glow','light','halo'):lum=np.maximum(lum,share.get(name,zero))
            sh=mix(np.array([.34,.33,.42])[None],V(1,1,1)[None],clip(ao*1.12,0,1)**(1.15*s.ao));lit=.9+.16*n_[:,1]+.04*n_[:,2];col=clip(col,0,1);k=(1-lum)[:,None];col=col*(sh*lit[:,None]*k+(1-k));img=np.zeros((T,T,3));img[yy,xx]=clip(col,0,1)
            d,(iy,ixx)=distance_transform_edt(face<0,return_indices=True);img=img[iy,ixx];rep[cn]=(img*255+.5).astype(np.uint8)
        # one mesh a kind of paint
        for i,p in enumerate(pc):
            if s.lift.get(p['m']):w=np.unique(ix[pid==i]);N[w]=nrm(N[w]+V(0,s.lift[p['m']],0))
        kd=np.array([s.kinds.get(p['m'],'') if p['g'] is None else s.kinds.get(next((q['m'] for q in p['g']['l'] if not q['cut'])),'') for p in pc]);kf=kd[pid];meshes=[]
        for k in sorted(set(kf)):
            F=ix[kf==k];use,inv=np.unique(F,return_inverse=True);w=W[vm[use]];w=np.pad(w,((0,0),(0,max(0,4-w.shape[1]))));top=np.argsort(-w,1)[:,:4];top=np.where(top<len(s.bones),top,0);ww=np.take_along_axis(w,top,1);ww/=ww.sum(1,keepdims=True);meshes.append(dict(kind=k,p=P[use],n=N[use],uv=tuv[use],j=top,w=ww,f=inv.reshape(-1,3)))
        s._glb(out,meshes,rep,names);print(s.name,len(f),'tris',len(vm),'corners',f'{(face>=0).mean():.0%} of its picture used',*names,flush=True)
    def _glb(s,out,meshes,rep,names):
        from PIL import Image
        import os
        os.makedirs(out,exist_ok=True);png=lambda a:(lambda b:(Image.fromarray(a).save(b,'PNG'),b.getvalue())[1])(io.BytesIO())
        for c in names[1:]:Image.fromarray(rep[c]).save(f'{out}/pet-{c}.png')
        buf=bytearray();views=[];acc=[]
        def put(a,t,comp,typ,mm=False):
            while len(buf)%4:buf.append(0)
            b=np.asarray(a,t).tobytes();views.append(dict(buffer=0,byteOffset=len(buf),byteLength=len(b)));buf.extend(b);q=dict(bufferView=len(views)-1,componentType=comp,count=len(a),type=typ)
            if mm:q.update(min=np.asarray(a,t).reshape(len(a),-1).min(0).tolist(),max=np.asarray(a,t).reshape(len(a),-1).max(0).tolist())
            acc.append(q);return len(acc)-1
        nb=len(s.bones);nodes=[]
        for i,(n,p,q) in enumerate(s.bones):
            nodes.append(dict(name=n,translation=(p-(s.bones[q][1] if q>=0 else 0)).tolist()));ch=[k for k,b in enumerate(s.bones) if b[2]==i]
            if ch:nodes[-1]['children']=ch
        M=np.tile(np.eye(4),(nb,1,1));M[:,3,:3]=-np.array([b[1] for b in s.bones]);ib=put(M.reshape(nb,16),'<f4',5126,'MAT4');mats=[];ms=[];top=[0]
        for q in meshes:
            e=dict(name=s.name+('_'+q['kind'] if q['kind'] else ''),pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.85))
            if q['kind']=='glow':e.update(emissiveTexture=dict(index=0),emissiveFactor=[1,1,1]);e['pbrMetallicRoughness']['baseColorFactor']=[.35,.35,.35,1]
            mats.append(e);ms.append(dict(name=e['name'],primitives=[dict(attributes=dict(POSITION=put(q['p'],'<f4',5126,'VEC3',True),NORMAL=put(q['n'],'<f4',5126,'VEC3'),TEXCOORD_0=put(q['uv'],'<f4',5126,'VEC2'),JOINTS_0=put(q['j'],'u1',5121,'VEC4'),WEIGHTS_0=put(q['w'],'<f4',5126,'VEC4')),indices=put(q['f'].reshape(-1),'<u2',5123,'SCALAR'),material=len(mats)-1)]))
            nodes.append(dict(name=e['name'],mesh=len(ms)-1,skin=0));top.append(len(nodes)-1)
        an=[]
        for name,secs,fn,k in s.clips:
            ts=np.linspace(0,secs,k+1);Q={};X={}
            for t in np.linspace(0,2*PI,k+1):
                got={}
                for b,r in fn(t).items():
                    for bb,sd in((b[:-1]+'L',1),(b[:-1]+'R',-1)) if b[-1]=='*' else((b,0),):
                        z=r(sd) if callable(r) else r;z=np.r_[np.array(z,float),np.zeros(6-len(z))] if len(z)<6 else np.array(z,float)
                        if sd<0 and not callable(r):z=z*(1,-1,-1,-1,1,1)
                        got[bb]=got.get(bb,0)+z
                for b,z in got.items():Q.setdefault(b,[]).append(quat(eul(z[:3])));X.setdefault(b,[]).append(s._rest(b)+z[3:])
            ti=put(ts,'<f4',5126,'SCALAR',True);sa=[];chn=[]
            for b in Q:
                qq=np.array(Q[b]);
                for i in range(1,len(qq)):
                    if qq[i]@qq[i-1]<0:qq[i]*=-1
                sa.append(dict(input=ti,output=put(qq,'<f4',5126,'VEC4')));chn.append(dict(sampler=len(sa)-1,target=dict(node=s.b(b),path='rotation')))
                if np.ptp(np.array(X[b]),0).max()>1e-5 or np.abs(np.array(X[b])[0]-s._rest(b)).max()>1e-5:sa.append(dict(input=ti,output=put(np.array(X[b]),'<f4',5126,'VEC3')));chn.append(dict(sampler=len(sa)-1,target=dict(node=s.b(b),path='translation')))
            an.append(dict(name=name,samplers=sa,channels=chn))
        im=png(rep[names[0]]);
        while len(buf)%4:buf.append(0)
        views.append(dict(buffer=0,byteOffset=len(buf),byteLength=len(im)));buf.extend(im)
        while len(buf)%4:buf.append(0)
        g=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=top)],nodes=nodes,meshes=ms,materials=mats,skins=[dict(joints=list(range(nb)),inverseBindMatrices=ib,skeleton=0)],animations=an,textures=[dict(source=0,sampler=0)],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071)],images=[dict(bufferView=len(views)-1,mimeType='image/png',name=s.name)],buffers=[dict(byteLength=len(buf))],bufferViews=views,accessors=acc)
        j=json.dumps(g).encode();j+=b' '*(-len(j)%4);open(f'{out}/{s.name}.glb','wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(buf),len(j),0x4e4f534a)+j+struct.pack('<II',len(buf),0x004e4942)+bytes(buf))
    def _rest(s,b):i=s.b(b);p=s.bones[i][2];return s.bones[i][1]-(s.bones[p][1] if p>=0 else 0)
def _along(l,m,P):
    uv=np.zeros((len(P),2));best=np.full(len(P),9.)
    for q in l:
        if q['m']!=m or q['k']!='c':continue
        p=P*(q['x'],1,1);ab=q['b']-q['a'];h=clip((p-q['a'])@ab/(ab@ab+1e-12),0,1);d=np.linalg.norm(p-q['a']-h[:,None]*ab,axis=1)-(q['ra']+(q['rb']-q['ra'])*h);n=d<best;best=np.where(n,d,best);uv[:,1]=np.where(n,q['vv'][0]+(q['vv'][1]-q['vv'][0])*h,uv[:,1])
    return uv
def quat(m):
    from scipy.spatial.transform import Rotation as R_
    return R_.from_matrix(m).as_quat()
def facing(d):
    z=nrm(V(*d));x=np.cross((0,1,0),z);x=nrm(x) if np.linalg.norm(x)>.02 else V(1,0,0);return np.stack([x,np.cross(z,x),z],1)
def curve(P,k,n=None):
    """a smooth line through points: k steps between each, or n points in all"""
    m=len(P)
    if m<2:return P if n is None else np.repeat(P,n,0)
    n=(m-1)*k+1 if n is None else n;t=np.linspace(0,m-1,n);i=np.minimum(t.astype(int),m-2);f=(t-i).reshape((-1,)+(1,)*(P.ndim-1))
    if m==2:return P[i]*(1-f)+P[i+1]*f
    E=np.concatenate([[2*P[0]-P[1]],P,[2*P[-1]-P[-2]]]);a,b,c,d=E[i],E[i+1],E[i+2],E[i+3];return .5*(2*b+(c-a)*f+(2*a-5*b+4*c-d)*f**2+(3*b-a-3*c+d)*f**3)
def _face(v,n,f,uv,L,fl,al,turn=True):
    a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]];x=np.cross(b-a,c-a);ok=np.linalg.norm(x,axis=1)>1e-12;f=f[ok]
    if turn:w=(x[ok]*(n[f[:,0]]+n[f[:,1]]+n[f[:,2]])).sum(1)<0;f=np.where(w[:,None],f[:,::-1],f)
    return v,n,f,uv,L,fl,al
def _flatn(v,f):
    n=np.zeros_like(v);x=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])
    for k in range(3):np.add.at(n,f[:,k],x)
    return nrm(n)
def _smoothn(v,f):
    key=np.round(v*1e5).astype(np.int64);x=np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]);n=np.zeros_like(v);
    for k in range(3):np.add.at(n,f[:,k],x)
    fn=nrm(n);_,inv=np.unique(key,axis=0,return_inverse=True);inv=inv.ravel();out=fn.copy();order=np.argsort(inv);sp=np.split(order,np.nonzero(np.diff(inv[order]))[0]+1)
    for g in sp:
        if len(g)>1:
            for i in g:out[i]=nrm(sum(n[j] for j in g if fn[j]@fn[i]>.82))
    return out
def _creased(v,f,uv,deg):
    """corners split where two faces meet sharper than `deg`"""
    x=nrm(np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]]));k=np.cos(np.radians(deg));vv=[];uu=[];F=np.zeros_like(f);by={}
    for t,q in enumerate(f):
        for c,i in enumerate(q):
            for n,j in by.setdefault(i,[]):
                if n@x[t]>k:F[t,c]=j;break
            else:j=len(vv);by[i].append((x[t],j));vv.append(v[i]);uu.append(uv[i]);F[t,c]=j
    return np.array(vv),F,np.array(uu)
# ---- painter's helpers, for `over`
def spot(c,at,r,both=True,soft=.35):
    """how far a point is inside a dab at a place (r: one size or three), both sides"""
    q=c.P.copy();
    if both:q[:,0]=abs(q[:,0])
    r=V(*r) if np.ndim(r) else V(r,r,r);return sm(1+soft*.5,1-soft*.5,np.linalg.norm((q-V(*at))/r,axis=1))
def line(c,pts,w,both=True):
    """how far a point is on a line through places, `w` wide"""
    q=c.P.copy();
    if both:q[:,0]=abs(q[:,0])
    P=np.array(pts,float);d=np.full(len(q),9.)
    for a,b in zip(P[:-1],P[1:]):ab=b-a;h=clip((q-a)@ab/(ab@ab+1e-12),0,1);d=np.minimum(d,np.linalg.norm(q-a-h[:,None]*ab,axis=1))
    return sm(w*1.25,w*.75,d)
def tint(col,h,k):return mix(col,rgb(h)[None],k)
def shadeby(col,k,by=.5):return col*(1-by*k)[:,None]
# ---- ways of going, for `clip`: each gives {bone: turn}. t 0..2pi
S=np.sin;K=np.cos
def trot(t,fore='fore*',hind='hind*',amp=32,knee=None,lag=.6,k=30):
    """four legs, corner to corner; `knee` the lower joints' names (fore, hind)"""
    o={fore:lambda s:(amp*S(t+(0 if s>0 else PI)),0,0),hind:lambda s:(amp*S(t+(PI if s>0 else 0)),0,0)}
    if knee:o[knee[0]]=lambda s:(-k*max(0,S(t+(0 if s>0 else PI)+PI/2+lag)),0,0)[0:3];o[knee[1]]=lambda s:(k*max(0,S(t+(PI if s>0 else 0)+PI/2+lag)),0,0)
    return o
def walk2(t,leg='leg*',arm='arm*',amp=30,swing=24,knee=None,k=35):
    """two legs and arms, opposite"""
    o={leg:lambda s:(amp*S(t+(0 if s>0 else PI)),0,0)}
    if arm:o[arm]=lambda s:(-swing*S(t+(0 if s>0 else PI)),0,0)
    if knee:o[knee]=lambda s:(k*max(0,S(t+(0 if s>0 else PI)+PI/2)),0,0)
    return o
def wave(t,name,n,amp=10,lag=.7,axis=1,grow=1.12,at=0.):
    """a tail or a body rippling down a chain"""
    o={}
    for i in range(n):z=[0,0,0];z[axis]=amp*grow**i*S(t-lag*i+at);o[f'{name[:-1]}{i}*' if name[-1]=='*' else f'{name}{i}']=(lambda z:(lambda s:tuple(z)))(z) if name[-1]=='*' else tuple(z)
    return o
def flap(t,wing='wing*',amp=38,mid=8,tip=None,k=22,lag=.8):
    """both wings together (roll about their roots); `tip` the outer joint, trailing"""
    o={wing:lambda s:(0,0,s*(mid+amp*S(t)))}
    if tip:o[tip]=lambda s:(0,0,s*(k*S(t-lag)))
    return o
def both(*d):
    o={}
    for q in d:
        for b,r in q.items():
            if b in o:a=o[b];o[b]=(lambda a,r:(lambda s:tuple(np.r_[np.array(a(s) if callable(a) else a,float),np.zeros(6)][:6]+np.r_[np.array(r(s) if callable(r) else r,float),np.zeros(6)][:6])))(a,r) if callable(a) or callable(r) else tuple(np.r_[np.array(a,float),np.zeros(6)][:6]+np.r_[np.array(r,float),np.zeros(6)][:6])
            else:o[b]=r
    return o
PETS={}
def pet(f):PETS[f.__name__]=f;return f
