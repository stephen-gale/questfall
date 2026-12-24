from paths import W,TAB,SET
import pickle,numpy as np
import os
P=W+'d%s.pkl'%(SET and '_'+SET)
D=pickle.load(open(P,'rb')) if os.path.exists(P) or not SET else {} # (the raids' plans need no spawns)
Z=dict(alterac=36,arathi=45,ashenvale=331,azshara=16,badlands=3,barrens=17,blastedlands=4,burningsteppes=46,darkshore=148,deadwind=41,desolace=405,dunmorogh=1,durotar=14,duskwood=10,dustwallow=15,epl=139,elwynn=12,felwood=361,feralas=357,hillsbrad=267,hinterlands=47,lochmodan=38,moonglade=493,mulgore=215,redridge=44,searinggorge=51,silithus=1377,silverpine=130,stonetalon=406,stranglethorn=33,swampofsorrows=8,tanaris=440,teldrassil=141,thousandneedles=400,tirisfal=85,ungoro=490,wpl=28,westfall=40,wetlands=11,winterspring=618)
KAL={'ashenvale','azshara','barrens','darkshore','desolace','durotar','dustwallow','felwood','feralas','moonglade','mulgore','silithus','stonetalon','tanaris','teldrassil','thousandneedles','ungoro','winterspring'}
TABLES={} # (each zone's rectangle and walkable country, where they're set down rather than worked out: Northrend's)
if SET:
    import os
    KAL=set();Z={}
    for l in open(TAB+'zones.txt'):
        if l[0] in '#\n':continue
        if l[0]!=' ':
            z,i,*r=l.split();Z[z]=int(i);TABLES[z]=(tuple(map(float,r)),[])
        else:TABLES[z][1].append([tuple(map(float,p.split(','))) for p in l.split()])
def spawns(zid,kind='un'):
    for e,u in D[kind].items():
        for c in u['c']:
            if c[2]==zid: yield e,c[0],c[1],u
def rect(z):
    """world rect: x% = (L - y)/w, y% = (T - x)/h"""
    if SET:l,r,t,b=TABLES[z][0];return 0,-100/(l-r),100*l/(l-r),-100/(t-b),100*t/(t-b),0
    zid=Z[z];mp=1 if z in KAL else 0
    by={}
    for g,e,m,x,y,*_ in D['cr']:
        if m==mp: by.setdefault(e,[]).append((x,y))
    A=[];B=[];C=[]
    for e,u in D['un'].items():
        if len(u['c'])==1 and u['c'][0][2]==zid and len(by.get(e,[]))==1:
            A.append((u['c'][0][0],by[e][0][1]));B.append((u['c'][0][1],by[e][0][0]))
    def fit(P):
        P=np.array(P)
        for _ in range(6):
            k,b=np.polyfit(P[:,1],P[:,0],1);r=np.abs(P[:,0]-k*P[:,1]-b);keep=r<=max(0.15,np.median(r)*4)
            if keep.all():break
            P=P[keep]
        return k,b,len(P)
    kx,bx,n=fit(A);ky,by_,_=fit(B)
    return mp,kx,bx,ky,by_,n  # px=kx*Y+bx ; py=ky*X+by_
if __name__=='__main__':
    R={}
    for z in Z:
        try:R[z]=rect(z);r=R[z];print(z,r[5],'w=%.0f h=%.0f yd'%(-100/r[1],-100/r[3]))
        except Exception as e:print(z,'ERR',e)
    pickle.dump(R,open(W+'rect.pkl','wb'))
