"""dungeons.txt read: each dungeon's rooms, ways and what's traced (dun.py, trace.py)."""
import math,os
from paths import W,HERE,SET,TAB
SUB={'druidx':'nightelfdruid','dragonx':'drake'}
F=4 # (a trace's pixels to a unit: a hundredth of an Atlas map, or of a floor's height)
TR=HERE+'traces/' # (every set's, by the zone's key)
def patch(q,mv):
    """A line's shape (`shape`): r or o and its numbers, p and its corners, or a way's breadth and points."""
    return (q[0],mv(q[1])) if q[0] in('r','o') else ('p',[mv(p) for p in q[1:]]) if q[0]=='p' else ('w',[float(q[0])]+[mv(p) for p in q[1:]])
def loadd():
    out={};k=None;sh=(0,0);sc=(1,1)
    mv=lambda t:tuple(v*sc[i]+sh[i] if i<2 else v for i,v in enumerate(map(float,t.split(','))))
    for l in open(TAB+'dungeons.txt'):
        l=l.rstrip('\n')
        if not l or l[0]=='#':continue
        if l[0]=='@':
            k,n,s,look,style,img,src=l[1:].split('|');out[k]=dict(key=k,name=n,sett=s,look=look,style=style,img=img,src=src,rooms=[],cor=[],lava=[],water=[],floors=[(img,(0,0),(1,1))],ink=[],add=[],cut=[],hole=[],paint=[],wall=[],on=[]);sh=(0,0);sc=(1,1);fl=img;continue
        t=l.split(' ',2);D_=out[k]
        if t[0]=='f': # (another floor's map, moved on by so much, and drawn in to so much of its size across and down: its places, not its rooms' sizes)
            q=tuple(map(float,t[2].split(',')));sh=q[:2];sc=q[2:] or (1,1);fl=t[1]
            if fl=='-':continue # (no map's: the ways between its floors)
            D_['floors']=[f for f in D_['floors'] if f[0]!=t[1]]+[(t[1],sh,sc)];continue
        if t[0]=='apart':D_['apart']=mv(t[1]);continue # (a place nobody walks to: the gunship over the way, flown to)
        if t[0]=='wide':D_['wide']=float(t[1]);continue # (a raid too big for the usual size of map)
        if t[0]=='last':D_['last']=t[1];continue
        if t[0]=='ink':D_['ink']=l.split()[1:];continue
        if t[0] in'-+x':
            D_[{'-':'cut','+':'add','x':'hole'}[t[0]]].append(patch(l.split()[1:],mv));continue
        if t[0]=='|':D_['wall'].append([mv(p) for p in l.split()[1:]]);continue
        if t[0] in'=,~!v.':D_['paint'].append((t[0],)+patch(l.split()[1:],mv));continue
        if t[0]=='camp':D_['camp']=mv(t[1]);D_['on'].append((fl,)+D_['camp'])
        elif t[0]=='boss':D_['boss']=mv(t[1])
        elif t[0]=='b':D_.setdefault('bosses',[]).append((t[2],)+mv(t[1])) # (a raid's boss, in his own room)
        elif t[0]=='c':D_['cor'].append((float(t[1]),[mv(p) for p in t[2].split()]));D_['on']+=[(fl,)+q for q in D_['cor'][-1][1]]
        elif t[0] in'lw':D_['lava' if t[0]=='l' else 'water'].append(mv(t[1]))
        else:
            p=t[2].split('|');D_['on'].append((fl,)+mv(t[1])[:2]);D_['rooms'].append(dict(sh=t[0],at=mv(t[1]),mob=SUB.get(p[0],p[0]),name=p[1],mark=p[2] if len(p)>2 else '-',behind=p[3] if len(p)>3 else None)) # (`behind`: the raid boss its set piece stands behind)
    return out
DUN=loadd()
def shape(s,a,grow=0):
    """A room's outline; or a patch's: `p` its corners, `w` a way's (its breadth, then its points)."""
    if s=='p':return list(a)
    if s=='w':
        w,P=a[0]/2,a[1:];L=[];R=[]
        for i,(x,y) in enumerate(P): # (square across it at each point, halfway between the two at a bend)
            n=[]
            for u,v in((P[i-1],P[i]) if i else None,(P[i],P[i+1]) if i<len(P)-1 else None) if 0<i<len(P)-1 else [(P[i-1],P[i])] if i else [(P[0],P[1])]:
                dx,dy=v[0]-u[0],v[1]-u[1];l=math.hypot(dx,dy) or 1;n.append((-dy/l,dx/l))
            nx,ny=sum(q[0] for q in n),sum(q[1] for q in n);l=max(math.hypot(nx,ny),.5);m=min(1.5,2/l) if len(n)>1 else 1;L.append((x+nx/l*w*m,y+ny/l*w*m));R.append((x-nx/l*w*m,y-ny/l*w*m))
        return L+R[::-1]
    cx,cy=a[:2];A,B=max(.4,a[2]+grow),max(.4,a[3]+grow);an=math.radians(a[4]) if len(a)>4 else 0
    q=[(math.cos(t/24*math.pi),math.sin(t/24*math.pi)) for t in range(48)] if s=='o' else[(-1,-1),(1,-1),(1,1),(-1,1)]
    return [(cx+math.cos(an)*u*A-math.sin(an)*v*B,cy+math.sin(an)*u*A+math.cos(an)*v*B) for u,v in q]
def extent(d):
    """What a trace of it covers: its rooms and ways, and room round them."""
    P=[p for r in d['rooms'] for p in shape(r['sh'],r['at'],8)]+[p for s,a in d['add'] for p in shape(s,a,2)]+[p for w,c in d['cor'] for p in c]+[d['camp']]
    return min(p[0] for p in P),min(p[1] for p in P),max(p[0] for p in P),max(p[1] for p in P)
def traced(d):
    """Its trace (classes, by pixel) and where its corner lies, or None if it hasn't one."""
    p=TR+d['key']+'.png'
    if not os.path.exists(p):return None
    from PIL import Image
    import numpy as np
    x0,y0,x1,y1=extent(d);a=np.array(Image.open(p));assert a.shape==(int((y1-y0)*F),int((x1-x0)*F)),d['key']+': trace.py again, its rooms have changed'
    return a,x0,y0
