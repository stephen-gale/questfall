"""Where WoW stands every boss and mob of each dungeon and raid, on our own plan of it -> spots.txt (Steve 2026-12-29: "Double check the dungeons
(dungeons and raids) maps following the route of the real wow originals and the bosses and mobs are in the correct locations"). dun.py stands ours by it.
    WOW_SET=<none|raids|outland|northrend> python3 spots.py [--draw <dir>] [zone ...]
Needs WoW's spawns ($WOW_MAPS/sp.json and $WOW_FAR/sp.json, by spawns.py out of cmangos's tables) and dump.ts's ours.json of the maps as they stand.
WoW's yards are laid on our cells (across = -y, down = -x): a floor of the client's own map by its real size (floorsizes.json), moved to where the spawns
stand on our floor; an Atlas map, which draws a dungeon's floors apart, piece by piece (SEG). HAND: bosses the tables have no spot for (a script brings
them in), by the number on the Atlas map or the room they come to. Look at --draw's pictures after any change: green is WoW's, red ours.
spots.txt, by zone, in the plan's own units (dungeons.txt): `b` a boss and his spot, `m` a kind of mob of ours, how many WoW has, and where (`*` how many there)."""
import sys,os,json,re,math
import numpy as np
from collections import Counter,defaultdict
from scipy import ndimage as nd
from scipy.signal import fftconvolve
from PIL import Image,ImageDraw,ImageFont
from paths import W as WK,HERE,SET as SETN
import crowds as cr,crowdkinds as ck
from dun import DUN,geom,rast,OPEND
from pack import ID
OURS=cr.OURS;OLD=cr.OLD;LOG=False;DRAW=None
SIZES=json.load(open(HERE+'floorsizes.json'));LOW={k.lower():v for k,v in SIZES.items()}
SP=dict(wk=json.load(open(WK+'sp.json')),wkn=json.load(open(cr.FAR+'sp.json')))
F_='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';font=ImageFont.truetype(F_,13) if os.path.exists(F_) else ImageFont.load_default()
norm=lambda s:re.sub(r'[^a-z]','',s.lower());ground=cr.ground
T=lambda u,v,z:True
SEG={
'ragefire':(7,None,None),
'wailingcaverns':(5.12,.53,None),
'shadowfang':(5.12,1.6,[
 (lambda u,v,z:z>=145,(-2162,121),(107,121)),
 (lambda u,v,z:120<=z<145,(-2169,136),(241,141)),
 (lambda u,v,z:85<=z<120 and v<196 and u>-2190,(-2169,136),(336,169)),
 (lambda u,v,z:95<=z<110 and u>-2165,(-2146,237),(424,331)),
 (lambda u,v,z:85<=z<95 and 242<v<258 and -2195<u<-2132,(-2163,250),(290,392)),
 (T,(-2111,228),(372,320))]),
'blackfathom':(5.12,.55,[(T,(-212,442),(117,219))]),
'stockade':(7,2.25,[(T,(72,-143),(504,246))]),
'gnomeregan':(7,.8,[
 (lambda u,v,z:z<-285 and u<-540,(-670,531),(75,298)),
 (lambda u,v,z:z<-240 and v>700 and u>-470,(-352,830),(330,525)),
 (lambda u,v,z:u<-395,(-510,550),(223,317)),
 (T,(-100,487),(505,236))]),
'razorfenkraul':(7,.98,[(T,(-1864,-2190),(190,237))]),
'razorfendowns':(7,1.3,[(T,(-671,-2467),(612,335))]),
'uldaman':(7,1.2,[(lambda u,v,z:v>150,(-161,226),(446,517)),(lambda u,v,z:v<-60,(-272,-104),(318,102)),(T,(-415,10),(152,226))]),
'zulfarak':(7,.68,[(T,(-859,-1778),(530,232))]),
'maraudon':(7,.52,[(T,(10,-979),(290,98))]),
'sunkentemple':(7,1.15,[(lambda u,v,z:z<-140,(-95,470),(160,486)),(T,(-95,470),(431,208))]),
'blackrockdepths':(7,.57,[(T,(267,-894),(335,337))]),
'lowerblackrock':(7,1.17,[
 (lambda u,v,z:z>84 and v<140,(485,40),(301,375)),
 (lambda u,v,z:z>60 and v>40 or z>75,(338,194),(80,560)),
 (lambda u,v,z:(z>=30 and v<85) or (z>=22 and v<100 ),(227,-78),(55,97)),
 (lambda u,v,z:z>=22 or z>=3 and v<85,(482,121),(564,170)),
 (lambda u,v,z:435<u<560 and -12<v<95,(459,10),(523,315)),
 (T,(566,136),(645,636))]),
'upperblackrock':(7,1.17,[
 (lambda u,v,z:z<80 or z<93 and v<-215,(227,-78),(55,250)),
 (lambda u,v,z:z<109 and u<345 ,(258,-145),(63,460)),
 (lambda u,v,z:z<118 and u>250 and v>-60 ,(286,-36),(257,595)),
 (lambda u,v,z:u>520,(554,-87),(600,560)),
 (T,(229,-80),(297,262))]),
'crypt':(7,1.33,[
 (lambda u,v,z:z<78,(0,-182),(525,497)),
 (lambda u,v,z:78<=z<90 and u>-60,(0,-182),(318,497)),
 (lambda u,v,z:z<99 and v<-220,(-130,-257),(490,130)),
 (T,(-30,-205),(293,235))]),
'diremauleast':(7,.84,[(T,(427,-275),(289,211))]),
'diremaulwest':(7,.84,[(T,(-812,38),(150,383))]),
'diremaulnorth':(7,.84,[(T,(-481,-830),(196,104))]),
'stratholmeliving':(7,.785,[(T,(3336,-4036),(339,148))]),
'stratholmedead':(7,.785,[(T,(3336,-4036),(339,148))]),
'scarletarmoury':(7,1.7,[(T,(432,-1965),(420,60))]),
'scarletcathedral':(7,1.77,[(T,(-1398,-1154),(352,128))]),
'scarletlibrary':(7,2.65,[(T,(429,-148),(622,482))]),
}

HAND={
'wailingcaverns':{'mutanus':'32,28'},
'gnomeregan':{'techbot':'68,27'},
'zulfarak':{'gahzrilla':'72,45','nekrum':'44,24','sezzziz':'47,24'},
'sunkentemple':{'hakkaravatar':'34,29','dreamscythe':'57,27','weaver':'65,31'},
'blackrockdepths':{'hurley':'38,52.5','grebmar':'47,66'},
'violethold':{'lavanthor':'99,71','ichoron':'93,28','zuramat':'39,26','moragg':'104,53'},
'oldhillsbrad':{'lieutenantdrake':'98,77','skarloc':'105,82','epochhunter':'72,57'},
}
# Bosses who stand where the client's own map marks them, not where the tables have them (one who walks about, or has his fight elsewhere), and
# those who can't all share WoW's one spot.
KEEP={'moltencore':'geddonn','zulgurub':'mandokirr','zulaman':'nalorakk','ahnruins':'ossiriann','ahntemple':'*','hallsoflightning':'bjarngrim','karazhan':'nightbayne curattor shadearan illhooff netherspight blackhande','sunwell':'sathrovarr kiljaeden',
'tempestkeep':'thaladred sanguinar capernian telonicus','gruulslair':'kroshh olmm kigler blindeyes','ulduar':'mimiron','icecrowncitadel':'deathwhisper lichking','arcatraz':'soccothrates dalliah','ramparts':'vazruden','pitofsaron':'tyrannus'}
ROOMS={} # (dungeonbosses.txt: each one's room)
for l in open(HERE+'dungeonbosses.txt'):
    if l[0]=='@':ROOMS[r_:=l[1:].strip()]={}
    elif l[0] not in '-#\n' and not l.startswith('last '):i_,p_=l.rstrip().split(' ',1);ROOMS[r_][i_]=re.sub(r' \+-?[\d.]+,-?[\d.]+$','',p_)
def run(k,force=None):
    z=ID.get(k,k) if not SETN else k;d=DUN[k];m=OURS['maps'][z];G=ground(m);floor=~np.isin(G,list('#wvl'));H,W=G.shape
    x0,y0,x1,y1=geom(d);lim=d.get('wide',172)-28;S=min(1.9,lim/(x1-x0),lim/(y1-y0))
    while True:
        walk,lava,water,X,Y,w,h,*_=rast(d,S)
        if walk.sum()-lava.sum()<OPEND*1.15 or S<1:break
        S*=.97
    assert (w,h)==(W,H),(k,w,h,W,H)
    mid=ck.MAP[z];db='wk' if mid in OLD else 'wkn'
    names=OURS['names'];boss=[(b[0],names[b[0]],b[1]+.5,b[2]+.5) for b in (m.get('bosses') or [[i,*m['lair']] for i in ROOMS.get(z,{})]+[[m['last'],*m['lair']]])]
    if not any(b[0]==m['last'] for b in boss):boss.append((m['last'],names[m['last']],m['lair'][0]+.5,m['lair'][1]+.5))
    # (told apart by where the plan has them, never by where they've since been stood: the fit would follow its own mistakes)
    pl={r['name']:r['at'][:2] for r in d['rooms']}|{n:(x,y) for n,x,y in d.get('bosses',[])}|{d.get('last','-'):d['boss']};pl|={i:pl[r] for i,r in ROOMS.get(z,{}).items() if r in pl};boss=[(b[0],b[1],X(pl[b[0]][0]),Y(pl[b[0]][1])) if b[0] in pl else b for b in boss]
    sp=[s for s in SP[db]['c'][str(mid)] if ck.wing(z,*s[:4]) and s[4]!=8 and not re.search('trigger|bunny|invis|stalker|dummy|target',s[0],re.I)]
    P=np.array([[-s[2],-s[1],s[3]] for s in sp])
    x0,y0=geom(d)[:2]
    if len(P)<4:return z,['b %s %s'%(b[0],HAND[z][b[0]]) if b[0] in HAND.get(z,{}) else '# %s: no spot'%b[1] for b in boss] # (none but what scripts bring in)
    BY={}
    for i,s in enumerate(sp):BY.setdefault(norm(s[0]),[]).append(i)
    tele=[t for t in SP[db]['t'].get(str(mid),[]) if ck.wing(z,'x',*t[1:])]
    # floors: which cells are whose
    fl=[f[0] for f in d['floors']];on=[(f,X(x),Y(y)) for f,x,y in d['on'] if f in fl];fl=[f for f in fl if any(o[0]==f for o in on)]
    yy,xx=np.mgrid[0:H,0:W];D=np.array([np.min([np.hypot(xx-o[1],yy-o[2]) for o in on if o[0]==f],0) for f in fl]);own=D.argmin(0)
    res=[];sg=SEG.get(z) if not SETN else None
    if sg and sg[2]:
        pp,k0,L=sg;taken=np.zeros(len(P),bool);DT=nd.distance_transform_edt(~floor);mine=[]
        for n_,(pred,(u0,v0),(px,py)) in enumerate(L):
            I=np.array([j for j in range(len(P)) if not taken[j] and pred(*P[j])],int);taken[I]=True;mine.append(I)
            if not len(I):print(z,'segment',n_,'empty');continue
            cx,cy=X(px/pp),Y(py/pp);best=(-9,);R=np.arange(-6,6.01,.75) if len(I)>5 else [0]
            for s in np.array([.94,.97,1,1.03,1.06])*k0/pp*S:
                q=(P[I][:,:2]-(u0,v0))*s+(cx,cy)
                for dx in R:
                    for dy in R:
                        xi=(q[:,0]+dx).astype(int);yi=(q[:,1]+dy).astype(int);inb=(xi>=0)&(yi>=0)&(xi<W)&(yi<H);dd=np.full(len(I),20.);dd[inb]=DT[yi[inb],xi[inb]]
                        sc=np.exp(-(dd/2)**2).mean()-.004*(dx*dx+dy*dy)**.5-.3*abs(s/(k0/pp*S)-1)
                        if sc>best[0]:best=(sc,(s,s),cx+dx-u0*s,cy+dy-v0*s,dx,dy)
            M=np.zeros((H,W),bool);s=best[1][0];xi=(P[I][:,0]*s+best[2]).astype(int).clip(0,W-1);yi=(P[I][:,1]*s+best[3]).astype(int).clip(0,H-1);M[yi,xi]=True
            res.append(dict(f=str(n_),i=0,fit=(best[0],best[1],best[2],best[3],0,0,0),M=M,I=set(I.tolist()),boss=[(b_,[j for j in BY.get(norm(b_[1]),[]) if j in set(I.tolist())]) for b_ in boss]))
            res[-1]['boss']=[q_ for q_ in res[-1]['boss'] if q_[1]]
            LOG and print(z,'seg',n_,len(I),'fit %.2f k=%.3f (x%.2f) shift %.1f,%.1f'%(best[0],s,s/(k0/pp*S),best[4],best[5]))
        own=np.zeros((H,W),int)
    else:
      for i,f in enumerate(fl):
          M=floor&(own==i);Q_=P if z!='blackwinglair' else P[[next((g for g,q_ in FLOOR[z].items() if q_(*p)),0)==f for p in P]]
          if len(Q_)<6:Q_=P
          if M.sum()<20:continue
          ys,xs=np.nonzero(M);bx=[(b,BY.get(norm(b[1]),[])) for b in boss if own[int(b[3]),int(b[2])]==i]
          ent=[(m['settle'][0]+.5,m['settle'][1]+.5)] if own[int(m['settle'][1]),int(m['settle'][0])]==i else []
          an=[(b[2],b[3],[P[j] for j in js]) for b,js in bx if js]+[(e[0],e[1],[np.array([-t[2],-t[1],t[3]]) for t in tele]) for e in ent if tele]
          K=np.zeros((H,W));K[nd.binary_dilation(M,iterations=2)]=1;near=nd.binary_dilation(M,iterations=9);K[near&(K==0)]=-.6
          K=np.pad(K,10);best=(-9,)
          scx,scy=next((g[2] for g in d['floors'] if g[0]==f),(1,1));base_=re.sub(r'\d+$','',f).lower();sz=LOW.get(base_) or LOW.get(f.lower()) or {}
          if not SETN:sz={}
          cand=[(S*scx*100/v[1],S*scy*100/v[1]) for v in sz.values()] or [(q_,q_) for q_ in np.geomspace(.06,1.4,80)]
          for s_ in cand:
              s=np.array(s_);q=P[:,:2]*s;lo=q.min(0)-2;wh=np.ceil(q.max(0)-lo+3).astype(int)
              if max(wh)>900:continue
              im=np.zeros((wh[1],wh[0]));np.add.at(im,((q[:,1]-lo[1]).astype(int),(q[:,0]-lo[0]).astype(int)),1);im=np.minimum(im,2)
              c=fftconvolve(K,im[::-1,::-1],'full');n=min(im.sum(),M.sum()/12) # shift: K index = cell+10 ; 
              sc=c/n*.6
              # how much of the floor has a spawn by it
              by=nd.maximum_filter(im,9)>0;cov=fftconvolve(np.pad(M.astype(float),10),by[::-1,::-1].astype(float),'full')/M.sum();sc=np.minimum(sc,1)+cov*.7
              B=np.zeros_like(sc)
              for ax,ay,js in an:
                  g=np.zeros_like(sc)
                  for p in js:
                      # cell = p*s + t ; im idx of p = p*s-lo ; out index o: cell+10 = imidx + (o-(size-1))
                      ox=ax+10-(p[0]*s[0]-lo[0])+wh[0]-1;oy=ay+10-(p[1]*s[1]-lo[1])+wh[1]-1
                      if 0<=ox<sc.shape[1] and 0<=oy<sc.shape[0]:
                          a0,a1=int(max(0,oy-15)),int(oy+16);b0,b1=int(max(0,ox-15)),int(ox+16);Yy,Xx=np.mgrid[a0:min(a1,sc.shape[0]),b0:min(b1,sc.shape[1])]
                          g[a0:a1,b0:b1]=np.maximum(g[a0:a1,b0:b1],np.exp(-((Xx-ox)**2+(Yy-oy)**2)/40))
                  B+=g
              if an:sc=sc+B*min(1.2,3/len(an))
              j=np.unravel_index(sc.argmax(),sc.shape)
              if sc[j]>best[0]:best=(sc[j],s_,j[1]-10-(wh[0]-1)-lo[0],j[0]-10-(wh[1]-1)-lo[1],float(cov[j]),float(B[j]),len(an))
          if f in FIT.get(z,{}):yd,(u0,v0),(x_,y_)=FIT[z][f];q_=S/yd;best=(1,(q_,q_),X(x_)-u0*q_,Y(y_)-v0*q_,0,0,0)
          res.append(dict(f=f,i=i,fit=best,M=M,boss=bx));LOG and print(z,f,'score %.2f s=%.3f,%.3f cov=%.2f bosses %.1f/%d'%(best[0],*best[1],best[4],best[5],best[6]))

    # which floor each stands on: the one it lands on; of several, the one whose own stand at its height
    U=[];land=[]
    for r in res:
        _,(sx,sy),tx,ty=r['fit'][:4];u,v=P[:,0]*sx+tx,P[:,1]*sy+ty;dt=nd.distance_transform_edt(~r['M']);ui,vi=u.astype(int),v.astype(int);ok=(ui>=0)&(vi>=0)&(ui<W)&(vi<H);d_=np.full(len(P),99.);d_[ok]=dt[vi[ok],ui[ok]]
        if 'I' in r:d_=np.where(np.isin(np.arange(len(P)),list(r['I'])),0,99.)
        U.append((u,v));land.append(d_)
    land=np.array(land);U=np.array(U);on_=land<=2.5;one=on_.sum(0)==1;med=[np.median(P[on_[i]&one,2]) if (on_[i]&one).sum()>2 else None for i in range(len(res))]
    own_=np.full(len(P),-1)
    for j in range(len(P)):
        c=[i for i in range(len(res)) if on_[i,j]] or ([int(land[:,j].argmin())] if land[:,j].min()<6 else [])
        if c:own_[j]=min(c,key=lambda i:(abs(P[j,2]-med[i]) if med[i] is not None else 1e3)+land[i,j]*2)
    if FLOOR.get(z):
        for j in range(len(P)):own_[j]=next((i for f,q in FLOOR[z].items() if q(*P[j]) for i,r in enumerate(res) if r['f']==f),-1)
    at=lambda j:(U[own_[j]][0][j],U[own_[j]][1][j])
    x0,y0=geom(d)[:2];back=lambda x,y:'%.1f,%.1f'%((x-14)/S+x0,(y-14)/S+y0)
    L=[]
    for b in boss:
        hand=HAND.get(z,{}).get(b[0])
        if hand:L.append('b %s %s'%(b[0],hand));continue
        c=[at(j) for j in BY.get(norm(b[1]),[]) if own_[j]>=0]
        if b[0] in (q:=KEEP.get(z,'').split()) or '*' in q:L.append('# %s: kept, as the client marks him'%b[1]);continue
        if not c:L.append('# %s: no spot'%b[1]);continue
        c.sort(key=lambda q:math.hypot(q[0]-b[2],q[1]-b[3]));L.append('b %s %s'%(b[0],back(*c[0])));e=math.hypot(c[0][0]-b[2],c[0][1]-b[3])
        if e>6:print('  %-14s %-26s %5.1f cells off (%d,%d; WoW %d,%d)'%(z,b[1],e,b[2],b[3],*c[0]))
    C=defaultdict(list);bn={norm(b[1]) for b in boss}
    for j,s in enumerate(sp):
        if own_[j]<0 or norm(s[0]) in bn or s[9]!='0' or ck.NOT.search(s[0]):continue
        q=cr.kindof(z,s[0],s[4],s[8])
        if q and q!='-':C[q].append(at(j))
    for q,g in sorted(C.items(),key=lambda t:-len(t[1])):
        g=np.array(g);left=np.ones(len(g),bool);cl=[]
        while left.any():
            D=np.hypot(g[:,None,0]-g[None,:,0],g[:,None,1]-g[None,:,1]);n=((D<3.5)&left[None]).sum(1)*left;i=int(n.argmax());cl.append((int(n[i]),g[i]));left&=~(D[i]<3.5);left[i]=False
        L.append('m %s %d %s'%(q,len(g),' '.join(back(*p)+('*%d'%n if n>1 else '') for n,p in cl)))
    if DRAW:
        A=draw(z,d,m,G,floor,res,own,P,sp,boss,BY,tele,sg,W,H,own_,U)
    return z,L
def draw(z,d,m,G,floor,res,own,P,sp,boss,BY,tele,sg,W,H,own_,U):
    f=0
    # picture: a panel a floor
    allp=bool(sg and sg[2])
    Q=9 if len(res)==1 or (sg and sg[2]) else 7;pan=[]
    pal={'#':(25,25,30),'w':(60,110,150),'v':(30,60,110),'l':(190,80,30)}
    base=Image.new('RGB',(W,H));base.putdata([pal.get(c,(150,140,120)) for row in G for c in row])
    bn={norm(b[1]) for b in boss}
    for r in ([dict(res[0],M=floor,many=res)] if allp else res):
        ys,xs=np.nonzero(r['M']);pa=5;a0,a1,b0,b1=max(0,ys.min()-pa),min(H,ys.max()+pa),max(0,xs.min()-pa),min(W,xs.max()+pa)
        im=base.crop((b0,a0,b1,a1)).resize(((b1-b0)*Q,(a1-a0)*Q),0);dr=ImageDraw.Draw(im);_,(sx,sy),tx,ty=r['fit'][:4]
        T=lambda x,y:((x-b0)*Q,(y-a0)*Q)
        dr.text((4,4),'%s %s'%(z,r['f']),fill=(255,255,255),font=font)
        for p in m['pockets']:
            for ax_,ay_ in p[3]:
                x,y=T(ax_+.5,ay_+.5);dr.rectangle([x-3,y-3,x+3,y+3],outline=(0,0,0))
            c=np.mean(p[3],0);x,y=T(*(c+.5));dr.text((x-20,y+4),p[0],fill=(0,0,0),font=font)
        zs=P[:,2];zlo,zhi=np.percentile(zs,3),np.percentile(zs,97)
        seen={}
        for j,sq in enumerate(sp):
            if allp:
                g_=next((g for g in res if j in g['I']),None)
                if not g_:continue
                _,(sx,sy),tx,ty=g_['fit'][:4]
            u,v=P[j][0]*sx+tx,P[j][1]*sy+ty
            if not(b0<=u<b1 and a0<=v<a1):continue
            x,y=T(u,v);t=min(1,max(0,(zs[j]-zlo)/max(1,zhi-zlo)));col=(int(255*t),80,int(255*(1-t)))
            if norm(sq[0]) in bn:continue
            dr.ellipse([x-2,y-2,x+2,y+2],fill=col);L=seen.setdefault(sq[0],[])
            if all(math.hypot(x-a,y-b)>110 for a,b in L):L.append((x,y));dr.text((x+3,y-7),sq[0][:22],fill=col,font=font)
        for b in boss:
            x,y=T(b[2],b[3])
            for j in BY.get(norm(b[1]),[]):
                if allp:
                    g_=next((g for g in res if j in g['I']),None)
                    if not g_:continue
                    _,(sx,sy),tx,ty=g_['fit'][:4]
                u,v=P[j][0]*sx+tx,P[j][1]*sy+ty
                if not(b0<=u<b1 and a0<=v<a1):continue
                e=T(u,v);dr.ellipse([e[0]-7,e[1]-7,e[0]+7,e[1]+7],fill=(0,230,60));dr.text((e[0]+8,e[1]-6),b[1],fill=(0,255,60),font=font)
                if own[int(b[3]),int(b[2])]==r['i']:dr.line([x,y,*e],fill=(255,255,0),width=2)
            if own[int(b[3]),int(b[2])]==r['i']:dr.rectangle([x-7,y-7,x+7,y+7],outline=(255,0,0),width=3);dr.text((x+9,y+3),b[1],fill=(255,40,40),font=font)
        x,y=T(m['settle'][0],m['settle'][1]);dr.text((x-15,y-6),'ENTR',fill=(255,255,255),font=font)
        for t in tele:
            e=T(-t[2]*sx+tx,-t[1]*sy+ty);dr.rectangle([e[0]-6,e[1]-6,e[0]+6,e[1]+6],fill=(255,0,255));dr.text((e[0]+8,e[1]-6),t[0][:26],fill=(255,0,255),font=font)
        pan.append(im)
    wid=sum(p.width+8 for p in pan);out=Image.new('RGB',(wid,max(p.height for p in pan)),(255,255,255));x=0
    for p in pan:out.paste(p,(x,0));x+=p.width+8
    out.save(DRAW+'/%s.png'%z)

# floors set by hand, where too few stand on one to find it by: yards to a unit of the plan, and a spot in both (Tarren Mill; Chromaggus in his pen)
FIT={'oldhillsbrad':{'CoTHillsbradFoothills':(17.36,(-708.4,-2589.8),(72,57))},'blackwinglair':{'BlackwingLair3':(4.33,(1029,7515),(120.5,72))}}
# which of the client's floors a spawn is on, where they can't be told apart by where they fall (across, down, height)
FLOOR={
'blackwinglair':{'BlackwingLair2':lambda u,v,z:z<435,'BlackwingLair1':lambda u,v,z:z<449.9 and v>7560,'BlackwingLair3':lambda u,v,z:True},
'ahntemple':{'AhnQiraj3':lambda u,v,z:z>60 and v>8480 and u>-2060,'AhnQiraj2':lambda u,v,z:z>60 or z>-15 and u>-2130,'AhnQiraj1':lambda u,v,z:True},
'mechanar':{'TheMechanar1':lambda u,v,z:z<20,'TheMechanar':lambda u,v,z:True},
'karazhan':{'Karazhan1':lambda u,v,z:z<65,'Karazhan5':lambda u,v,z:80<z<150 and u<1830,'Karazhan3':lambda u,v,z:z<125,'Karazhan10':lambda u,v,z:165<z<200 and u<1790,'Karazhan8':lambda u,v,z:z<240 and u>1790,'Karazhan12':lambda u,v,z:z>255 and u<1720,'Karazhan16':lambda u,v,z:z>255},
'blacktemple':{'BlackTemple7':lambda u,v,z:z>300,'BlackTemple6':lambda u,v,z:z>215,'BlackTemple5':lambda u,v,z:z>150 and u>-330,'BlackTemple4':lambda u,v,z:z>150,'BlackTemple3':lambda u,v,z:40<z<104 and u>-490,'BlackTemple2':lambda u,v,z:z>104,'BlackTemple1':lambda u,v,z:True},
'sunwell':{'SunwellPlateau1':lambda u,v,z:z>60 and u>-720,'SunwellPlateau':lambda u,v,z:True},
'draktharon':{'DrakTharonKeep1':lambda u,v,z:z>62,'DrakTharonKeep':lambda u,v,z:True},
'ulduar':{'Ulduar':lambda u,v,z:v>-1300,'Ulduar3':lambda u,v,z:z<390,'Ulduar1':lambda u,v,z:v>-1850,'Ulduar2':lambda u,v,z:True},
'icecrowncitadel':{'IcecrownCitadel6':lambda u,v,z:z>900,'IcecrownCitadel2':lambda u,v,z:z>480,'IcecrownCitadel5':lambda u,v,z:z>395,'IcecrownCitadel4':lambda u,v,z:z>330 and v<-3000,'IcecrownCitadel1':lambda u,v,z:z>150,'IcecrownCitadel3':lambda u,v,z:True},
'oculus':{'Nexus81':lambda u,v,z:z<390,'Nexus82':lambda u,v,z:z<500,'Nexus83':lambda u,v,z:True},
'arcatraz':{'TheArcatraz':lambda u,v,z:z<10,'TheArcatraz1':lambda u,v,z:z<35,'TheArcatraz2':lambda u,v,z:True},
'hallsoflightning':{'HallsofLightning':lambda u,v,z:z<52,'HallsofLightning1':lambda u,v,z:True},
}
if __name__=='__main__':
    a=sys.argv[1:]
    if '--draw' in a:i=a.index('--draw');DRAW=a[i+1];del a[i:i+2]
    if '-v' in a:LOG=True;a.remove('-v')
    from multiprocessing import Pool
    F=HERE+'spots.txt';N={}
    with Pool(4) as p:
        for z,L in p.imap_unordered(run,a or list(DUN),chunksize=1):N[z]=L
    import fcntl;lock=open(WK+'spots.lock','w');fcntl.flock(lock,fcntl.LOCK_EX);T={} # (several sets may be run side by side)
    if os.path.exists(F):
        for l in open(F).read().split('\n@')[1:]:k,*r=l.rstrip('\n').split('\n');T[k]=r
    T|=N
    order=list(OURS['maps']);open(F,'w').write('# Where WoW stands the bosses and mobs of every dungeon and raid, on our plans: made by spots.py (what its lines mean), never by hand.\n'+''.join('@%s\n%s\n'%(z,'\n'.join(T[z])) for z in order if z in T))
