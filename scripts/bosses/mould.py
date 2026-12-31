"""A boss's body moulded: an existing model's bones and moves kept, its pieces kept, bent, painted over or left out, and new ones sculpted in petkit.py's words. README.md says how.
Native units and rest pose of the model it's made from; facing +Z, feet at y 0, +X its left; `*` in a bone's name is a side each ('upperarm.*')."""
import sys,os,io,json,struct,subprocess
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','companions'))
import numpy as np, petkit
from petkit import *
from petkit import _smoothn
from scipy.spatial.transform import Rotation as Rot
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'));RAW=os.environ.get('RAW','/tmp/bosses/raw')
BOSSES={};WHO={}
def boss(*ids):
    """@boss('gruull','grulloc'): the bosses this body is for, the first its own colours (and its name), the rest a coat each"""
    def on(f):BOSSES[ids[0]]=f;WHO[ids[0]]=ids;return f
    return on
def plain(name,ref=None):
    """the model as it was before any moulding (from the commit `ref`, else as it is now; kept in RAW)"""
    os.makedirs(RAW,exist_ok=True);o=f'{RAW}/{name}.glb'
    if not os.path.exists(o):
        t=f'{RAW}/{name}.{os.getpid()}.in.glb';u=f'{RAW}/{name}.{os.getpid()}.out.glb';git=['git','-C',ROOT]
        h=ref or 'HEAD'  # (one since taken out: say the commit it was last in)
        open(t,'wb').write(subprocess.run([*git,'show',f'{h}:public/models/{name}.glb'],capture_output=True,check=True).stdout)
        subprocess.run(['node',f'{ROOT}/scripts/bosses/plain.mjs',t,u],check=True,cwd=ROOT);os.rename(u,o);os.remove(t)
    return o
class Glb:
    def __init__(s,f):
        b=open(f,'rb').read();n=struct.unpack('<I',b[12:16])[0];s.g=json.loads(b[20:20+n]);s.b=b[28+n:]
    def acc(s,i):
        a=s.g['accessors'][i];c={'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4,'MAT4':16}[a['type']];t=np.dtype({5121:'u1',5123:'<u2',5125:'<u4',5126:'<f4',5122:'<i2',5120:'i1'}[a['componentType']])
        v=s.g['bufferViews'][a['bufferView']];w=t.itemsize*c;q=v.get('byteStride') or w;o=v.get('byteOffset',0)+a.get('byteOffset',0);r=np.frombuffer(s.b,'u1',q*(a['count']-1)+w,o)
        r=np.lib.stride_tricks.as_strided(r,(a['count'],w),(q,1)).copy().view(t).reshape(a['count'],c);return r[:,0] if c==1 else r
    def img(s,m):
        from PIL import Image
        t=m.get('pbrMetallicRoughness',{}).get('baseColorTexture')
        if t is None:return None
        t=s.g['textures'][t['index']];v=s.g['bufferViews'][s.g['images'][t.get('source',0)]['bufferView']];o=v.get('byteOffset',0);return np.asarray(Image.open(io.BytesIO(s.b[o:o+v['byteLength']])).convert('RGB'))/255.
def trs(x):M=np.eye(4);M[:3,:3]=Rot.from_quat(x.get('rotation',[0,0,0,1])).as_matrix()*np.array(x.get('scale',[1,1,1]));M[:3,3]=x.get('translation',[0,0,0]);return M
class Mould(petkit.Pet):
    def __init__(s,name,like=None,ref=None,tris=5000,tex=1024,res=110):
        """`like`: the model whose bones and moves it takes (its own if not said); `tris` for what's newly sculpted soft"""
        s.like=like or name;G=s.G=Glb(plain(s.like,ref));g=G.g;N=g['nodes'];par={c:i for i,x in enumerate(N) for c in x.get('children',[])}
        W={}
        def world(i):
            if i not in W:W[i]=(world(par[i]) if i in par else np.eye(4))@trs(N[i])
            return W[i]
        joints={j for k in g.get('skins',[]) for j in k['joints']};need=set()
        for j in joints|{i for a in g['animations'] for c in a['channels'] for i in[c['target']['node']] if 'mesh' not in N[i]}:
            while j is not None and j not in need:need.add(j);j=par.get(j)
        order=[];st=[i for i in range(len(N)) if i in need and par.get(i) not in need][::-1]
        while st:i=st.pop();order.append(i);st+=[c for c in N[i].get('children',[]) if c in need][::-1]
        at={i:k for k,i in enumerate(order)};s.at=at;P=[];tot=0;s.rest=[world(i) for i in order]
        # the old pieces: every bit joined to itself, in the rest pose
        V_=[];Nn=[];U=[];F=[];WW=[];MT=[];o=0
        for i,x in enumerate(N):
            if 'mesh' not in x:continue
            sk=g['skins'][x['skin']] if 'skin' in x else None
            for p in g['meshes'][x['mesh']]['primitives']:
                A=p['attributes'];v=G.acc(A['POSITION']).astype(float);n=G.acc(A['NORMAL']).astype(float) if 'NORMAL' in A else None;k=len(v);w=np.zeros((k,len(order)))
                f=G.acc(p['indices']).reshape(-1,3).astype(int) if 'indices' in p else np.arange(k).reshape(-1,3)
                if sk and 'JOINTS_0' in A:
                    I=G.acc(sk['inverseBindMatrices']).reshape(-1,4,4).transpose(0,2,1);M=np.array([world(j)@I[q] for q,j in enumerate(sk['joints'])]);J=G.acc(A['JOINTS_0']).astype(int);ww=G.acc(A['WEIGHTS_0']).astype(float);ww/=ww.sum(1,keepdims=True)+1e-9
                    B=np.einsum('kj,kjab->kab',ww,M[J]);v=np.einsum('kab,kb->ka',B[:,:3,:3],v)+B[:,:3,3];n=None if n is None else np.einsum('kab,kb->ka',B[:,:3,:3],n)
                    for q in range(4):np.add.at(w,(np.arange(k),[at[sk['joints'][j]] for j in J[:,q]]),ww[:,q])
                else:
                    M=world(i);v=v@M[:3,:3].T+M[:3,3];n=None if n is None else n@M[:3,:3].T;j=i
                    while j not in at:j=par[j]
                    w[:,at[j]]=1
                if n is None:n=petkit._smoothn(v,f)
                V_.append(v);Nn.append(nrm(n));U.append(G.acc(A['TEXCOORD_0']).astype(float) if 'TEXCOORD_0' in A else np.zeros((k,2)));F.append(f+o);WW.append(w);MT.append(np.full(len(f),p.get('material',0)));o+=k
        v,n,u,w=map(np.concatenate,(V_,Nn,U,WW));f=np.concatenate(F);mt=np.concatenate(MT);lo,hi=v.min(0),v.max(0);s.lo,s.hi=lo,hi
        super().__init__(name,tris,tex,res,float(hi[1]-lo[1]));s.bones=[(N[i].get('name',f'n{i}'),world(i)[:3,3].copy(),at[par[i]] if par.get(i) in at else -1) for i in order];s.moved={};s.holds=[];s.sways=[];s.kept=[]
        from scipy.sparse import coo_matrix;from scipy.sparse.csgraph import connected_components
        _,same=np.unique(np.round(v/s.grain*4e3).astype(int),axis=0,return_inverse=True);same=same.ravel();e=same[f];q=same.max()+1;_,cc=connected_components(coo_matrix((np.ones(len(f)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,2]])),shape=(q,q)),False);cf=cc[e[:,0]]
        s.imgs=[(G.img(m),np.array(m.get('pbrMetallicRoughness',{}).get('baseColorFactor',[1,1,1,1])[:3])**(1/2.2)) for m in g.get('materials',[{}])];s.mats=[m.get('name','') for m in g.get('materials',[{}])];s.pieces=[]
        for c in dict.fromkeys(cf.tolist()):
            for m in sorted(set(mt[cf==c])):
                t=f[(cf==c)&(mt==m)];use,inv=np.unique(t,return_inverse=True);p=v[use];b=int(w[use].sum(0).argmax());z=p-p.mean(0);ax=np.linalg.svd(z.T@z)[0][:,0];h=z@ax;j=s.bones[b][1]
                if np.linalg.norm(p[h.argmin()]-j)>np.linalg.norm(p[h.argmax()]-j):h=-h
                h=(h-h.min())/(np.ptp(h)+1e-9);y=np.cross(ax,(0,1,.1));an=np.arctan2(z@nrm(np.cross(ax,y)),z@nrm(y))/(2*PI)+.5
                im,k=s.imgs[m];q={'v':p,'n':n[use],'f':inv.reshape(-1,3),'uv':np.c_[an,h],'ouv':u[use],'W':w[use],'mat':m,'bone':s.bones[b][0],'tris':len(t)};q['col']=s._old(m)(np.c_[u[use],u[use][:,:1]]).mean(0);s.pieces.append(q)
    def _old(s,m):
        im,k=s.imgs[m]
        if im is None:return lambda l:np.tile(k,(len(l),1))
        h,w=im.shape[:2]
        return lambda l:im[(np.mod(l[:,1],1)*h).astype(int).clip(0,h-1),(np.mod(l[:,0],1)*w).astype(int).clip(0,w-1)]*k
    def b(s,n):
        for i,q in enumerate(s.bones):
            if q[0].lower()==n.lower():return i
        raise KeyError(f'no bone {n}: '+' '.join(q[0] for q in s.bones))
    def at_(s,n):return s.bones[s.b(n)][1]
    # ---- the old pieces
    def pick(s,which):
        """piece numbers: a number, a list, 'all', bones' names ('head', 'upperarm.*'), or f(piece) -> bool"""
        if which=='all':return list(range(len(s.pieces)))
        if callable(which):return[i for i,q in enumerate(s.pieces) if which(q)]
        if isinstance(which,str):w={which.lower()} if which[-1]!='*' else{which[:-1].lower()+x for x in'lr'};return[i for i,q in enumerate(s.pieces) if q['bone'].lower() in w]
        return[which] if isinstance(which,int) else list(which)
    def keep(s,which,m,where=None,warp=None,but=()):
        """old pieces kept, painted `m`. `where(P)` -> bool keeps only the faces whose middles pass; `warp(P)` -> P bends them (rest pose); `but`: pieces left out"""
        no=set(s.pick(but)) if not isinstance(but,(list,tuple)) or but else set()
        for i in s.pick(which):
            if i in no:continue
            q=s.pieces[i];f=q['f']
            if where is not None:f=f[where(q['v'][f].mean(1))]
            if len(f):s.kept.append((q,m,f,warp))
    # ---- its bones and moves
    def move(s,**k):raise SystemExit("use m.shift({'bone.*': (x,y,z)})")
    def shift(s,d,alone=False):
        """joints moved (x is outward for a `*` pair), with all that hangs on them (`alone`: only that joint). Kept pieces stretch along with them. Say it before sculpting: at_() then answers the new place"""
        for n,x in d.items():
            for name,sg in(((n[:-1]+'L',1),(n[:-1]+'R',-1)) if n[-1]=='*' else((n,1),)):
                i=s.b(name);x_=V(*x)*(sg,1,1)
                for j in range(len(s.bones)):
                    k=j
                    while k!=i and k>=0 and not alone:k=s.bones[k][2]
                    if k==i:q=s.bones[j];s.bones[j]=(q[0],q[1]+x_,q[2]);s.moved[j]=s.moved.get(j,0)+x_
    def hold(s,bone,turn,clips=None):
        """a joint turned (pitch, yaw, roll degrees, as petkit's clips) all through its moves, or only through `clips`: a hunch, a spread of wings, arms hung wider. A `*` pair is mirrored"""
        for n,k in(((bone[:-1]+'L',1),(bone[:-1]+'R',-1)) if bone[-1]=='*' else((bone,1),)):s.holds.append((s.b(n),eul(V(*turn)*(1,k,k)),clips))
    def sway(s,bone,turn,times=1,lag=0.,clips=None):
        """a joint of your own that swings this far each way, `times` a clip"""
        for n,k in(((bone[:-1]+'L',1),(bone[:-1]+'R',-1)) if bone[-1]=='*' else((bone,1),)):s.sways.append((s.b(n),V(*turn)*(1,k,k),times,lag,clips))
    def onto(s,at,way,far=None):
        """where a line from `at` (inside) going `way` leaves the skins and kept pieces for good"""
        w=nrm(V(*way));L=far or s.grain;t=np.linspace(0,L,900);Q=V(*at)+t[:,None]*w;best=-1.;G_=[g for g in s.groups if g['l']]
        if G_:
            d=np.min([s.field(g,Q) for g in G_],0);i=np.nonzero(d<0)[0];best=t[i[-1]] if len(i) else -1
        if s.kept:
            import trimesh
            v=[];f=[];o=0
            for q,m,f_,wp in s.kept:p=s._bent(q,wp);v.append(p);f.append(f_+o);o+=len(p)
            h=trimesh.Trimesh(np.concatenate(v),np.concatenate(f),process=False).ray.intersects_location([V(*at)],[w])[0]
            if len(h):best=max(best,((h-V(*at))@w).max())
        return V(*at)+w*max(best,0)
    def _child(s,j):
        c=[i for i,b in enumerate(s.bones) if b[2]==j]
        return min(c,key=lambda i:(abs(s.bones[i][1][0]-s.bones[j][1][0]) if abs(s.bones[j][1][0])<.02 else 0)-1e-3*np.linalg.norm(s.bones[i][1]-s.bones[j][1])) if c else None
    def _bent(s,q,warp):
        v=q['v'].copy()
        if s.moved:
            z=np.zeros(3);d=np.zeros_like(v);n=q['W'].shape[1]
            for j in range(n):
                w=q['W'][:,j]
                if w.max()<=0:continue
                a=s.moved.get(j,z);c=s._child(j)
                if c is None or c>=n:d+=w[:,None]*a;continue
                e=s.moved.get(c,z);p0=s.bones[j][1]-a;p1=s.bones[c][1]-e;ab=p1-p0;t=clip((v-p0)@ab/(ab@ab+1e-9),0,1);d+=w[:,None]*(a+(e-a)*t[:,None])
            v+=d
        return v if warp is None else warp(v.copy())
    def mesh(s):
        pc=[p for p in super().mesh()] if any(g['l'] for g in s.groups) or s.hard else []
        for q,m,f,wp in s.kept:
            v=s._bent(q,wp);use,inv=np.unique(f,return_inverse=True);v=v[use];f=inv.reshape(-1,3);n=q['n'][use] if wp is None and not s.moved else _smoothn(v,f);W=np.zeros((len(use),len(s.bones)));W[:,:q['W'].shape[1]]=q['W'][use];o=q['ouv'][use]
            pc.append(dict(v=v,n=n,f=f,uv=q['uv'][use],L=np.c_[o,o[:,:1]],W=W,g=None,flat=0.,m=m,part=q['bone'],old=s._old(q['mat'])))
        return pc
    def build(s,out,only=None,quick=False):
        s.groups=[g for g in s.groups if g['l']];super().build(out,only,quick)
    def _glb(s,out,meshes,rep,names):
        from PIL import Image
        os.makedirs(out,exist_ok=True);buf=bytearray();views=[];acc=[];had={}
        def png(a):b=io.BytesIO();Image.fromarray(a).save(b,'PNG');return b.getvalue()
        for c in names[1:]:Image.fromarray(rep[c]).save(f'{out}/m-{c}.png')
        def put(a,t,comp,typ,mm=False):
            while len(buf)%4:buf.append(0)
            a=np.ascontiguousarray(a,t);b=a.tobytes();k=(b,typ,comp,mm)
            if k in had:return had[k]  # (many moves share their times)
            had[k]=len(acc);views.append(dict(buffer=0,byteOffset=len(buf),byteLength=len(b)));buf.extend(b);q=dict(bufferView=len(views)-1,componentType=comp,count=len(a),type=typ)
            if mm:q.update(min=a.reshape(len(a),-1).min(0).tolist(),max=a.reshape(len(a),-1).max(0).tolist())
            acc.append(q);return len(acc)-1
        N=s.G.g['nodes'];order=list(s.at);nb=len(s.bones);B=[];nodes=[];T0=[]
        for i,(n,p,q) in enumerate(s.bones):
            M=np.eye(4)
            if i<len(order):M[:3,:3]=s.rest[i][:3,:3]
            elif q>=0:M[:3,:3]=B[q][:3,:3]/np.linalg.norm(B[q][:3,:3],axis=0)  # (one of its own lies as its parent does)
            M[:3,3]=p;B.append(M);L=np.linalg.inv(B[q])@M if q>=0 else M;T0.append(L[:3,3]);x=dict(name=n,translation=L[:3,3].tolist())
            if i<len(order):x.update({k:N[order[i]][k] for k in('rotation','scale') if k in N[order[i]]})
            c=[k for k,b in enumerate(s.bones) if b[2]==i]
            if c:x['children']=c
            nodes.append(x)
        ib=put(np.array([np.linalg.inv(M).T for M in B]).reshape(nb,16),'<f4',5126,'MAT4');mats=[];ms=[];top=[i for i,b in enumerate(s.bones) if b[2]<0]
        for q in meshes:
            e=dict(name=s.name+('_'+q['kind'] if q['kind'] else ''),pbrMetallicRoughness=dict(baseColorTexture=dict(index=0),metallicFactor=0,roughnessFactor=.85))
            if q['kind']=='glow':e.update(emissiveTexture=dict(index=0),emissiveFactor=[1,1,1]);e['pbrMetallicRoughness']['baseColorFactor']=[.35,.35,.35,1]
            mats.append(e);ms.append(dict(name=e['name'],primitives=[dict(attributes=dict(POSITION=put(q['p'],'<f4',5126,'VEC3',True),NORMAL=put(q['n'],'<f4',5126,'VEC3'),TEXCOORD_0=put(q['uv'],'<f4',5126,'VEC2'),JOINTS_0=put(q['j'],'u1',5121,'VEC4'),WEIGHTS_0=put(q['w'],'<f4',5126,'VEC4')),indices=put(q['f'].reshape(-1),'<u2',5123,'SCALAR'),material=len(mats)-1)]))
            nodes.append(dict(name=e['name'],mesh=len(ms)-1,skin=0));top.append(len(nodes)-1)
        an=[]
        for a in s.G.g['animations']:
            sa=[];ch=[];ends=max(s.G.acc(x['input'])[-1] for x in a['samplers']);seen=set()
            def add(t,o,j,path,interp='LINEAR'):sa.append(dict(input=put(t,'<f4',5126,'SCALAR',True),output=put(o,'<f4',5126,'VEC4' if path=='rotation' else 'VEC3'),interpolation=interp));ch.append(dict(sampler=len(sa)-1,target=dict(node=j,path=path)))
            H=lambda j:[R for k,R,c in s.holds if k==j and(c is None or a['name'] in c)]
            def turned(j,q):
                for R in H(j):
                    p=s.bones[j][2];Rp=B[p][:3,:3] if p>=0 else np.eye(3);Rp=Rp/np.linalg.norm(Rp,axis=0);q=(Rot.from_matrix(Rp.T@R@Rp)*Rot.from_quat(q)).as_quat()
                for i in range(1,len(q)):
                    if q[i]@q[i-1]<0:q[i]*=-1
                return q
            for c in a['channels']:
                x=a['samplers'][c['sampler']];i=c['target']['node'];path=c['target']['path']
                if i not in s.at:continue
                j=s.at[i];t=s.G.acc(x['input']);o=s.G.acc(x['output']).astype(float)
                if path=='rotation':o=turned(j,o);seen.add(j)
                if path=='translation':o=o+(T0[j]-np.array(N[i].get('translation',[0,0,0])))
                add(t,o,j,path,x.get('interpolation','LINEAR'))
            for j in{h[0] for h in s.holds}-seen:
                if H(j):add(np.array([0,ends]),turned(j,np.array([nodes[j].get('rotation',[0,0,0,1])]*2,float)),j,'rotation')
            for j,turn,times,lag,c in s.sways:
                if c is None or a['name'] in c:t=np.linspace(0,ends,25);z=0 if a['name'].startswith(('Death','UAL_Death')) else 1;k=np.sin(t/ends*2*PI*times-lag);Rj=B[j][:3,:3]/np.linalg.norm(B[j][:3,:3],axis=0);add(t,np.array([quat(Rj.T@eul(turn*x)@Rj) for x in(k if z else k*np.linspace(1,0,25))]),j,'rotation')
            an.append(dict(name=a['name'],samplers=sa,channels=ch))
        im=png(rep[names[0]])
        while len(buf)%4:buf.append(0)
        views.append(dict(buffer=0,byteOffset=len(buf),byteLength=len(im)));buf.extend(im)
        while len(buf)%4:buf.append(0)
        g=dict(asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=top)],nodes=nodes,meshes=ms,materials=mats,skins=[dict(joints=list(range(nb)),inverseBindMatrices=ib,skeleton=top[0])],animations=an,textures=[dict(source=0,sampler=0)],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=33071,wrapT=33071)],images=[dict(bufferView=len(views)-1,mimeType='image/png',name=s.name)],buffers=[dict(byteLength=len(buf))],bufferViews=views,accessors=acc)
        j=json.dumps(g).encode();j+=b' '*(-len(j)%4);open(f'{out}/m_{s.name}.glb','wb').write(struct.pack('<4sIIII',b'glTF',2,28+len(j)+len(buf),len(j),0x4e4f534a)+j+struct.pack('<II',len(buf),0x004e4942)+bytes(buf))
# ---- paints for what's kept
def old(grain=.25,k=1.,tint=None):
    """the colour it had, unevened; `k` lighter or darker"""
    h=None if tint is None else rgb(tint)
    def f(c):o=c.old*k*(1-grain+2*grain*fbm(c.P*7/c.S+2))[:,None];return o if h is None else o*h
    return f
def by_old(*pairs):
    """its old colours, each painted over by another paint: ('d08050', skinned(...)), ... (nearest wins); the old shading is kept a little"""
    H=np.array([rgb(a) for a,_ in pairs]);ps=[p if callable(p) else flat(p) for _,p in pairs]
    def f(c):
        d=((c.old[:,None]-H[None])**2).sum(2);i=d.argmin(1);o=np.zeros_like(c.old);l=c.old.mean(1)
        for k,p in enumerate(ps):
            m=i==k
            if m.any():o[m]=p(C(**{a:(b[m] if isinstance(b,np.ndarray) and len(b)==len(i) else b) for a,b in c.__dict__.items()}))*clip(.55+.45*l[m]/(H[k].mean()+.02),.6,1.25)[:,None]
        return o
    return f
def info(name,ref=None):
    s=Mould(name,ref=ref);print(name,'size',np.round(s.lo,2),np.round(s.hi,2),'moves',[a['name'] for a in s.G.g['animations']],'materials',s.mats)
    print('bones',' '.join(f"{b[0]}({','.join(f'{x:.2f}' for x in b[1])})" for b in s.bones));hx=lambda c:''.join(f'{int(clip(x,0,1)*255):02x}' for x in c)
    print('pieces: number bone triangles colour middle size')
    for i,q in enumerate(s.pieces):v=q['v'];print(f"{i} {q['bone']} {q['tris']} {hx(q['col'])} {np.round((v.max(0)+v.min(0))/2,2).tolist()} {np.round(np.ptp(v,0),2).tolist()}{' '+s.mats[q['mat']] if q['mat'] else ''}")
if __name__=='__main__':info(*sys.argv[1:])
