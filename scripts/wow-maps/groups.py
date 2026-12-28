"""Every group of mobs WoW has out in each zone (not only the biggest crowds, which is all `build2.py` keeps: Redridge's orcs by the
road up from Lakeshire were lost that way, Steve 2026-12-28), and which of them ours lacks -> <set>/groups.txt, which `camps.py`
puts into the maps. Needs $WOW_MAPS, as build2.py does, and types.json made afresh (dump.ts).
    python3 groups.py; WOW_SET=outland python3 groups.py ...
A line is a group: its mark, our mob, how many WoW has there, its middle, WoW's names for them and, for a camp of ours, its tier and
its spots (all in the map's cells). `=` a camp of ours is there already, `+` a small camp set there by camps.py, `-` left out, as the
zone's full (`MOST`) or has no ground for it (`OUT`). Beasts that roam a zone all over have only their kind counted: one ours has none of is given its best places.
What kinds.py has no rule for is in passed.txt, settled by hand."""
import re,sys,math,json
from collections import Counter,defaultdict
from build import *
W_=W;T=json.load(open(W+'types.json'));KIN,LIVES=T['kin'],T['lives'];kin=lambda k:KIN.get(k,k)
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
ID=eval(re.search(r'^ID=(dict\(.*\))$',open(HERE+'pack.py').read(),re.M).group(1))
REACH=6      # a group: those within so many cells of its middle
NEAR=10      # a camp of ours stands for the groups of its kind within so many
LEAST=dict(folk=3,crowd=3,alone=5) # the fewest that make a group, by how the kind lives (tuning.ts), a beast of WoW's always `alone`
MOST=40      # the most small camps a zone takes
MANY=5       # a kind ours has none of is given its best place, however thinly it's spread, if WoW has so many in the zone
WILD=2       # how many places a beast ours lacks is given
SKIP={'enclave'} # (peopled by hand, story and all)
# Who's not there day to day: an event's, another phase's, a rare's spawn told many times over; or not a mob to fight.
NOT=re.compile(r"umbrafen eel|spell or[gi]+n|target|bunny|harpoon|jotunheim proto|sky shadow|serfex|syreian|syndicate prowler|kaliri$|frostborn stormrider|stormwind royal|fordragon|wyrmrest temple drake|forsaken plaguebringer|stormpeak hatchling|minion of kaw|naga distiller|prison$|captive|trained|tame|^dead |dormant vrykul|warsong elite|horde conscript|fleeing|^helboar$|lord melenas|darnassian|spectral attendant|drone$|fel reaver|conquest hold|solstice hunter|emerald skytalon|stormpeak wyrm|cavern crawler|unbound seer|taneel darkwood|uthil mooncall|icehollow|dreaming whelp|blighted horror|elemental rift|en'kilah hatchling|frostbrood|vile creeper")
# What `kinds.py` takes for something else, or for nothing.
IS=[(r'lake (creeper|skulker)|thornvine creeper','fencreeper'),(r'emerald lasher','lasher'),(r'drakkari plaguebringer','drakkarioracle'),(r'^mana eater$','felhound'),(r'^red dragonspawn$','scalebane'),(r'^scorched guardian$','dragonspawn'),
 (r'^kobold worker$','kobold'),(r'^defias worker$','woodbandit'),(r'razormane warfrenzy','quilboar'),(r'drysnap crawler|slimeshell makrura','makrura'),(r'southsea (cannoneer|dock worker)','buccaneer'),
 (r'^scorpid worker$','scorpid'),(r'rage scar','yeti'),(r'rabid thistle bear','bear'),(r'burning blade bruiser','pactenforcer'),(r'^(vile|ley|mana) sprite$','imp'),(r"deth'ryll satyr",'satyr'),(r'devouring ectoplasm','ooze'),
 (r"mosh'ogg spellcrafter",'ogremage'),(r'deadwind mauler','ogre'),(r'^dreadfang (widow|lurker)$','spiderlurker'),(r"(skithian|vekh'nir) dreadhawk",'windroc'),(r'grishnath basilisk','basilisk'),
 (r'murk (spitter|slitherer)','snake'),(r'^scourgebeak|carrion fleshstripper','vulture'),(r'severed keeper','banshee'),(r'entropic ooze','ooze'),(r"claw of har'koa",'frostsaber'),(r'savage hill','gnoll'),(r'^unbound dryad','dryad'),(r'^unbound (trickster|corrupter)','satyr'),
 (r'felsworn daggermaw|bonescythe ravager','ravager'),(r'felsworn scalewing','serpent'),(r'wyrmcult blackwhelp','blackwhelp'),(r'crashing wave-spirit','waterelemental'),(r'stonescythe whelp','rockflayer')]
# Kinds that are one to the eye and differ from zone to zone (swap.py's spiders and oozes): the zone's own is what a new camp is of.
LIKE=[('spiderlurker','spider','tarantula'),('ooze','jadeooze','tarooze'),('kobold','snobold')]
FIRST=dict(northrend={'kobold':'snobold'}).get(SET,{})
# Groups our maps have no ground for: a neighbour's, over the border (its own zone has them), or up on cliffs that are closed here.
OUT={('blastedlands','murloc'):None,('dustwallow','quilboar'):(7,139),('dustwallow','zombie'):(5,139),('felwood','furbolg'):(45,167)}
# Those settled one by one (passed.txt): a name's kind, or '-' if it's left out.
PASSED={n.strip():('-' if l[0]=='-' else l.split(':')[0]) for l in open(HERE+'passed.txt') if l[0] not in '#\n' for n in l.split(': ',1)[1].split(',')}
UNSAID=defaultdict(list) # (what WoW has and neither the lists nor passed.txt know, by zone)
def which(n,c,z):
    if n in PASSED:return PASSED[n] if PASSED[n]!='-' else None
    l=n.lower()
    if NOT.search(l):return None
    for r,k in IS:
        if re.search(r,l):return k
    return kind(n,c,z)
def likes(k,have):
    """a mob's fellow in `have` that it's called after there, if it has one (LIKE)"""
    k=FIRST.get(k,k)
    return next((o for r in LIKE if k in r and k not in have for o in r if o in have),k)
def border():
    """a spawn on a border is in both zones' lists: the zone with more of its kind to itself keeps it (the old world's tables)"""
    if SET:return set()
    P=defaultdict(list)
    for e,u in D['un'].items():
        for i,c in enumerate(u['c']):
            z=next((z for z in Z if Z[z]==c[2]),None)
            if z:_,kx,bx,ky,by,_n=R[z];P[e].append((z,z in KAL,(c[0]-bx)/kx,(c[1]-by)/ky,i))
    out=set()
    for e,L in P.items():
        if len({p[0] for p in L})<2:continue
        g=defaultdict(list)
        for p in L:g[p[1],round(p[2]/40),round(p[3]/40)].append(p)
        tw=lambda p:[q for a in(-1,0,1) for b in(-1,0,1) for q in g.get((p[1],round(p[2]/40)+a,round(p[3]/40)+b),()) if q[0]!=p[0] and math.hypot(p[2]-q[2],p[3]-q[3])<14]
        T_={p:tw(p) for p in L};own=Counter(p[0] for p in L if not T_[p])
        for p,t in T_.items():
            if any((own[q[0]],q[0])>(own[p[0]],p[0]) for q in t):out.add((e,p[4]))
    return out
def ground(m):
    return [''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r)) for r in m['rows'].split('|')]
def maps():
    s=open(HERE+'../../src/engine/maps/%s.ts'%(SET or 'data')).read()
    for z in Z:
        m=re.search(r"\n  '?%s'?: \{\n(.*?)\n  \},"%ID.get(z,z),s,re.S)
        if m:yield z,{a:json.loads(re.search(r'^    %s: (.*),$'%a,m[1],re.M)[1]) for a in('w','h','settle','lair','marks','pockets','rows')}
def groups(z,m,out,gone):
    # (as the map stands: places added since may have stretched what `size` makes of it, so it's fitted on the places it holds)
    (x0,y0,x1,y1),_,_,_,_=size(z);w,h=m['w'],m['h']
    at=[(p,q) for n,_,p in MK[z]['places'] for q in m['marks'] if q[0]==n]
    X=lambda x:(x-x0)/(x1-x0)*(w-4)+2;Y=lambda y:(y-y0)/(y1-y0)*(h-4)+2
    if np.median([abs(X(p[0])-q[2])+abs(Y(p[1])-q[3]) for p,q in at])>.5:
        fit=lambda a,b:(lambda s:(s,np.median(np.array(b)-s*np.array(a))))(np.median([(b[j]-b[i])/(a[j]-a[i]) for i in range(len(a)) for j in range(i) if abs(a[j]-a[i])>8]))
        (a,b),(c,d)=fit([p[0] for p,q in at],[q[2] for p,q in at]),fit([p[1] for p,q in at],[q[3] for p,q in at]);X=lambda x,a=a,b=b:a*x+b;Y=lambda y,c=c,d=d:c*y+d
    g=ground(m);mobs={p[0] for p in m['pockets'] if p[2]<2};seen=set();S=defaultdict(list);lv=[]
    for e,u in D['un'].items():
        c=D['ct'].get(e)
        if not c or c['type']==8 or c['rank']>1 or e in out or (c['npc'] or u['fac']) and not c['loot'] and c['name'] not in PASSED:continue
        k=which(c['name'],c,z) if c['name'] in PASSED or not(c['npc'] or u['fac']) else None
        if not k:
            n=sum(p[2]==Z[z] for p in u['c'])
            if c['loot'] and c['name'] not in PASSED and n>=3:UNSAID[z].append('%s %d'%(c['name'],n))
            continue
        k=likes(k,mobs)
        for i,p in enumerate(u['c']):
            if p[2]!=Z[z] or (e,i) in gone:continue
            x,y=X(p[0]),Y(p[1]);t=(round(x*2),round(y*2),kin(k))
            if t in seen or not(2<=x<w-2 and 2<=y<h-2) or g[int(y)][int(x)] in 'vl':continue
            seen.add(t);S[kin(k)].append((x,y,k,c['name'],c['hi'],c['type']));lv.append(c['hi'])
    lv=np.array(lv);old=[p for p in m['pockets'] if p[2]<2];L=[]
    for k,sp in S.items():
        life='alone' if np.mean([s[5]==1 for s in sp])>.5 else LIVES.get(k,'folk');have=[h for p in old if kin(p[0])==k for h in p[3]]
        if life=='alone' and have:continue
        left=list(sp);n=0
        while left:
            P=np.array([s[:2] for s in left]);d=np.hypot(P[:,None,0]-P[None,:,0],P[:,None,1]-P[None,:,1])<=REACH;b=int(np.argmax(d.sum(1)))
            q=[s for s,f in zip(left,d[b]) if f]
            if len(q)<LEAST[life] and (n or have or len(sp)<MANY) or life=='alone' and n>=WILD:break
            n+=1;x,y=np.mean([s[:2] for s in q],0);left=[s for s in left if math.hypot(s[0]-P[b][0],s[1]-P[b][1])>REACH]
            near=min((math.hypot(a+.5-x,b_+.5-y) for a,b_ in have),default=99)
            L.append(dict(mark='=' if near<=NEAR else '?',kind=Counter(s[2] for s in q).most_common(1)[0][0],n=len(q),x=x,y=y,near=near,names=[n_ for n_,_ in Counter(s[3] for s in q).most_common(2)],q=q,life=life))
    for l in L:
        if (z,l['kind']) in OUT and l['mark']=='?' and (not OUT[z,l['kind']] or math.dist(OUT[z,l['kind']],(l['x'],l['y']))<4):l['mark']='-'
    # those ours lacks, the loneliest and largest first
    new=[]
    while True:
        c=[l for l in L if l['mark']=='?' and (len(new)<MOST or l['near']==99 and all(kin(o['kind'])!=kin(l['kind']) for o in new))] # (a full zone still takes one of each kind it has none of)
        if not c:break
        for l in c:l['far']=min([l['near']]+[math.hypot(l['x']-o['x'],l['y']-o['y']) for o in new if kin(o['kind'])==kin(l['kind'])])
        c=[l for l in c if l['far']>NEAR-1]
        if not c:break
        b=max(c,key=lambda l:min(l['n'],8)*min(l['far'],40)*(2 if l['near']==99 else 1));b['mark']='+';new.append(b)
        # (packs of two or three stand for the pairs and threes WoW has: at most five of them, on WoW's own spots)
        want=max(2,min(5,math.ceil(b['n']/2)));q=sorted(b['q'],key=lambda s:math.hypot(s[0]-b['x'],s[1]-b['y']));spots=[q[0]]
        while len(spots)<want:
            f=max(q,key=lambda s:min(math.hypot(s[0]-t[0],s[1]-t[1]) for t in spots))
            if min(math.hypot(f[0]-t[0],f[1]-t[1]) for t in spots)<2.2:break
            spots.append(f)
        l=float(np.median([s[4] for s in b['q']]));t=(lv<l).mean()+(lv==l).mean()/2
        b['spots']=[(int(s[0]),int(s[1])) for s in spots];b['tier']=min(3,int(t*4))
    for l in L:
        if l['mark']=='?':l['mark']='=' if l.get('far',99)<=NEAR-1 else '-'
    return sorted(L,key=lambda l:(kin(l['kind']),-l['n']))
if __name__=='__main__':
    ev=W+'event%s.json'%(SET and '_'+SET);out=set(json.load(open(ev))) if os.path.exists(ev) else set()
    gone=border();O=['# Every group of mobs WoW has in each zone and whether ours has it: made by groups.py (what the marks mean), never by hand.'];tot=Counter()
    for z,m in maps():
        if z in SKIP:continue
        L=groups(z,m,out,gone);n=Counter(l['mark'] for l in L);tot+=n;print('%-16s'%z,dict(n));O+=['','@'+ID.get(z,z)]
        for l in L:O.append('%s %s %d %.0f,%.0f %s'%(l['mark'],l['kind'],l['n'],l['x'],l['y'],', '.join(l['names']))+(' | %d %s'%(l['tier'],' '.join('%d,%d'%s for s in l['spots'])) if l['mark']=='+' else ''))
    if UNSAID:sys.exit('\n'.join(['Neither kinds.py nor passed.txt knows these: settle each by its picture.']+['  %s: %s'%(z,'; '.join(v)) for z,v in UNSAID.items()]))
    open(TAB+'groups.txt','w').write('\n'.join(O)+'\n');print(dict(tot))
