"""A small animal out of rounded shapes run together: each says which joint it hangs on and which of the coat's colours it takes, so the skin, its joints and its paint
all come from one list (critters.py). Facing +Z, feet at y 0, in the game's metres.   `ell`, `cap`: soft shapes, melted into one skin; `tube`, `eye`: thin or hard ones, laid over it."""
import numpy as np
from skimage.measure import marching_cubes
from fast_simplification import simplify
KIND=dict(body=0,swing=1,head=2,wag=3,sit=4,knee=5,row=6)
V=lambda *a:np.array(a,float)
class Animal:
    def __init__(s,name,tris,melt=.02,slither=0):
        s.name,s.tris,s.melt,s.slither=name,tris,melt,slither;s.parts=[dict(name='body',pivot=[0,0,0],kind=0,amp=0,phase=0,parent=0)];s.soft=[];s.hard=[];s.paints=[]
    def part(s,name,pivot,kind,amp=.5,phase=0,parent='body'):
        """a joint; `name` ending in * makes one each side (x and -x), the far one half a turn behind (`swing`, `knee`, `row`)"""
        for n,x in ((name[:-1]+'L',1),(name[:-1]+'R',-1)) if name[-1]=='*' else ((name,1),):
            p=parent[:-1]+n[-1] if parent[-1]=='*' else parent
            s.parts.append(dict(name=n,pivot=[pivot[0]*x,pivot[1],pivot[2]],kind=KIND[kind],amp=amp,phase=phase+(np.pi if x<0 and kind in('swing','knee','row') else 0),parent=s.at(p)))
    def at(s,n):return next(i for i,p in enumerate(s.parts) if p['name']==n)
    def _add(s,l,part,slot,f):
        both=part[-1]=='*' or f.get('both')
        for x in (1,-1) if both else (1,):
            l.append(dict(part=s.at(part[:-1]+('L' if x>0 else 'R')) if part[-1]=='*' else s.at(part),slot=slot,x=x,**f))
    def ell(s,part,slot,c,r,tilt=0,both=False):s._add(s.soft,part,slot,dict(c=V(*c),r=V(*r),tilt=tilt,both=both))
    def cap(s,part,slot,a,b,ra,rb,both=False):s._add(s.soft,part,slot,dict(a=V(*a),b=V(*b),ra=ra,rb=rb,both=both))
    def tube(s,part,slot,pts,r,n=6,flat=1,up=(0,0,1),both=False,tip=None,rings=None):
        """`r` a radius a point, across; `flat` how thick it is for its width, `up` the way its thin side faces; `tip`: the last points' slot; `rings`: every other point's"""
        s._add(s.hard,part,slot,dict(pts=[V(*p) for p in pts],r=r,n=n,flat=flat,up=V(*up),both=both,tip=tip,rings=rings))
    def eye(s,part,c,r,slot=5,both=True,out=(1,.15,.45),pupil=0,slit=1):
        """a ball looking `out`; `pupil` how wide, for its size (0: all one colour, with a glint), `slit` how narrow"""
        c=V(*c);o=V(*out);o/=np.linalg.norm(o);s.tube(part,slot,[c-o*r*.8,c,c+o*r*.6,c+o*r*.9],[r*.6,r,r*.8,r*.42],8,both=both,up=(0,1,0))
        if pupil:s.tube(part,6,[c+o*r*.6,c+o*r*.97],[r*pupil,r*pupil*.85],6,slit,(0,0,1) if slit==1 else (1,0,0),both=both)
        else:
            g=c+o*r*.75+V(0,r*.38,r*.2);s.tube(part,7,[g-o*r*.1,g+o*r*.2],[r*.24,r*.16],4,both=both,up=(0,1,0))
    def paint(s,f):s.paints.append(f)
    def field(s,P,each=False):
        D=[]
        for q in s.soft:
            p=P*(q['x'],1,1)
            if 'c' in q:
                p=p-q['c'];t=q['tilt'];c,n=np.cos(t),np.sin(t);p=np.stack([p[...,0],c*p[...,1]+n*p[...,2],-n*p[...,1]+c*p[...,2]],-1)
                a=np.linalg.norm(p/q['r'],axis=-1);b=np.linalg.norm(p/q['r']**2,axis=-1);D.append(a*(a-1)/np.maximum(b,1e-6))
            else:
                ab=q['b']-q['a'];h=np.clip(((p-q['a'])@ab)/(ab@ab),0,1);D.append(np.linalg.norm(p-q['a']-h[...,None]*ab,axis=-1)-(q['ra']+(q['rb']-q['ra'])*h))
        D=np.stack(D)
        if each:return D
        m=D.min(0);return m-s.melt*np.log(np.exp(-(D-m)/s.melt).sum(0))
    def build(s):
        lo=np.min([np.minimum(q['c']*(q['x'],1,1)-q['r'].max(),9) if 'c' in q else np.minimum(q['a']*(q['x'],1,1)-q['ra'],q['b']*(q['x'],1,1)-q['rb']) for q in s.soft],0)
        hi=np.max([q['c']*(q['x'],1,1)+q['r'].max() if 'c' in q else np.maximum(q['a']*(q['x'],1,1)+q['ra'],q['b']*(q['x'],1,1)+q['rb']) for q in s.soft],0)
        g=max((hi-lo).max()/84,.004);lo-=3*g+s.melt;n=np.ceil((hi+s.melt+3*g-lo)/g).astype(int)
        X=np.stack(np.meshgrid(*[lo[i]+g*np.arange(n[i]) for i in range(3)],indexing='ij'),-1)
        F=np.concatenate([s.field(X[i:i+12]) for i in range(0,n[0],12)]);v,f,_,_=marching_cubes(F,0);v=v*g+lo
        hard=sum(2*len(q['pts'])*q['n'] for q in s.hard);v,f=simplify(v.astype(np.float32),f.astype(np.int32),target_count=max(80,s.tris-hard),agg=4);v=v.astype(float)
        e=g*.8;N=np.stack([s.field(v+np.eye(3)[i]*e)-s.field(v-np.eye(3)[i]*e) for i in range(3)],-1);N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9
        a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]
        if (np.cross(b-a,c-a)*N[f[:,0]]).sum()<0:f=f[:,::-1]
        D=s.field(v,True);W=np.exp(-(D-D.min(0))/(s.melt*.55));slot=np.zeros((8,len(v)));part=np.zeros((len(s.parts),len(v)))
        for q,w in zip(s.soft,W):slot[q['slot']]+=w
        for q,w in zip(s.soft,np.exp(-(D-D.min(0))/(s.melt*1.3))):part[q['part']]+=w
        best=part.argmax(0);par=np.array([p['parent'] for p in s.parts])[best];i=np.arange(len(v));w=np.where(best==0,1,part[best,i]/(part[best,i]+part[par,i]*(best!=par)+1e-9))
        # (one held half by its parent is the child's too, at that share, so a joint bends smoothly from both sides)
        for k,p in enumerate(s.parts):
            if k:
                m=(best==p['parent'])&(part[k]>.12*part[best,i])&(w>.99);best=np.where(m,k,best);w=np.where(m,part[k]/(part[k]+part[p['parent']]+1e-9),w)
        slot/=slot.sum(0);mask=slot[0].copy()
        for p in s.paints:
            for to,k in p(v,N,slot,D):k=np.clip(k,0,1);slot*=1-k;slot[to]+=k;mask*=1-k
        out=[(v,N,f,slot,best,w,mask)]
        for q in s.hard:out.append(s.loft(q))
        o=0;R=[[] for _ in range(7)]
        for vv,nn,ff,sl,pt,ww,mk in out:
            for l,x in zip(R,(vv,nn,ff+o,sl.T,pt,ww,mk)):l.append(x)
            o+=len(vv)
        v,N,f,sl,pt,w,mk=[np.concatenate(x) for x in R];two=np.argsort(-sl,1)[:,:2];i=np.arange(len(v));a,b=sl[i,two[:,0]],sl[i,two[:,1]]
        ink=np.stack([two[:,0],two[:,1],np.round(255*b/(a+b+1e-9)),np.round(255*mk)],1).astype(int)
        part=np.stack([pt,np.round(255*w),np.zeros(len(v)),np.zeros(len(v))],1).astype(int)
        return dict(name=s.name,slither=s.slither,parts=[[*[round(x,4) for x in p['pivot']],p['kind'],round(p['amp'],3),round(p['phase'],3),p['parent']] for p in s.parts],
                    position=v.round(4).ravel().tolist(),normal=N.round(3).ravel().tolist(),ink=ink.ravel().tolist(),part=part.ravel().tolist(),index=f.astype(int).ravel().tolist())
    def loft(s,q):
        P=[p*(q['x'],1,1) for p in q['pts']];n=q['n'];up=q['up']*(q['x'],1,1);v=[];N=[];f=[];sl=[]
        for i,p in enumerate(P):
            t=P[min(i+1,len(P)-1)]-P[max(i-1,0)];t/=np.linalg.norm(t)+1e-9;a=np.cross(t,up);l=np.linalg.norm(a)
            if l<.05:a=np.cross(t,(1,0,.01));l=np.linalg.norm(a)
            a/=l;b=np.cross(a,t);r=q['r'][i]
            for k in range(n):
                c,d=np.cos(k/n*2*np.pi),np.sin(k/n*2*np.pi);v.append(p+a*c*r+b*d*r*q['flat']);m=a*c*q['flat']+b*d;N.append(m/np.linalg.norm(m));sl.append(q['tip'] if q['tip'] is not None and i>=len(P)-1 else q['rings'] if q['rings'] is not None and i%2 else q['slot'])
        for i in range(len(P)-1):
            for k in range(n):
                a,b=i*n+k,i*n+(k+1)%n;f+=[(a,b,a+n),(b,b+n,a+n)]
        v,N,f=np.array(v),np.array(N),np.array(f)
        if (np.cross(v[f[:,1]]-v[f[:,0]],v[f[:,2]]-v[f[:,0]])*N[f[:,0]]).sum()<0:f=f[:,::-1]
        # (its ends closed, where they're wide enough to see into)
        for i,j in((0,1),(len(P)-1,len(P)-2)):
            if q['r'][i]>.003:
                t=P[i]-P[j];t/=np.linalg.norm(t)+1e-9;k=len(v);ring=v[i*n:i*n+n];v=np.concatenate([v,ring,[P[i]+t*q['r'][i]*.25*min(1,q['flat']*2)]]);N=np.concatenate([N,np.tile(t,(n+1,1))]);sl=sl+[sl[i*n]]*(n+1)
                c=np.array([(k+m,k+(m+1)%n,k+n) for m in range(n)]);c=c[:,::-1] if np.dot(np.cross(v[c[0][1]]-v[c[0][0]],v[c[0][2]]-v[c[0][0]]),t)<0 else c;f=np.concatenate([f,c])
        z=np.zeros((8,len(v)));z[sl,np.arange(len(v))]=1;return v,N,f,z,np.full(len(v),q['part']),np.ones(len(v)),np.zeros(len(v))
under=lambda to=1,at=-.25,k=3:lambda v,N,s,D:[(to,(at-N[:,1])*k*s[0])]
