"""Where WoW stands each building and thing in every settlement, from its middle -> src/engine/townPlaces.ts (Steve 2026-12-30: "Don't guess where to place them").
  python3 townplaces.py data.zip kits.json      (data.zip: townbuildings.py; kits.json: VITE_KITS=/abs/kits.json npx vitest run src/engine/townPlaces.test.ts -t kits)
Only each thing's place is kept, as a hundredth of the way from the middle to our wall (east, south): nothing of Blizzard's. Its buildings are matched by
townbuildings.txt, everything else by PROPS. Prints what we have there that WoW's lists don't, and what WoW has that we don't."""
import collections,json,math,os,re,struct,sys,zipfile
HERE=os.path.dirname(os.path.abspath(__file__))+'/';T=533.33333;MID=32*T
MAPS=('000','001','030','530','571')
ZONE={'Theramore':'Theramore Isle','K-3':'K3'}  # (its name in the lists)
def rows(path):
    z=zipfile.ZipFile(path);names=z.namelist();b=z.read(next(n for n in names if n.endswith('/AreaTable.dbc')));_,N,F,R,_=struct.unpack_from('<4sIIII',b);area={}
    for i in range(N):
        r=struct.unpack_from(f'<{F}I',b,20+i*R);o=20+N*R+r[11];area[r[0]]=b[o:b.index(b'\0',o)].decode().strip()
    grid={};out=collections.defaultdict(list);seen=set()
    for n in names:
        f=n.split('/')[-1]
        if f.endswith('.map') and f[:3] in MAPS:
            d=z.read(n);at=struct.unpack_from('<I',d,12)[0];_,flat,one=struct.unpack_from('<4sHH',d,at);grid[int(f[:3]),int(f[3:5]),int(f[5:7])]=[one]*256 if flat&1 else struct.unpack_from('<256H',d,at+8)
    for n in names:
        f=n.split('/')[-1]
        if not n.endswith('.vmtile') or f[:3] not in MAPS:continue
        d=z.read(n);m=int(f[:3]);p=12
        for _ in range(struct.unpack_from('<I',d,8)[0]):
            fl,_,i=struct.unpack_from('<IHI',d,p);x,y,_=struct.unpack_from('<3f',d,p+10);p+=38+(24 if fl&4 else 0);l,=struct.unpack_from('<I',d,p);nm=d[p+4:p+4+l].decode('latin1');p+=8+l
            nm=nm[:-1] if nm.endswith('\0') and fl&1==0 else nm
            if '\0' in nm.strip('\0') or (m,i) in seen:continue
            seen.add((m,i));a,c=x/T,y/T;g=grid.get((m,int(a),int(c)));k=g[int(a%1*16)*16+int(c%1*16)] if g else 0
            # (its lists run south and east from the map's corner: the way our own maps do)
            out[area.get(k,'?')].append((re.sub(r'\.(wmo|m2)$','',nm.strip('\0')),not fl&1,y,x))
    return out
CRATES=r'crate|cargo|Sack|Grainsac';CASKS=r'Barrel|keg';WAGON=r'Westfallwagon01|cart$|haywagon|Gypsywagon|waterwagon|sunkenwagon|Humanwagon|Hu_Wagon'
GRAVES=r'Tombstone|Woodcross|Gravestones|grave(s\d|frame|dirt)|opengrave';TRAIN=r'dummy|archerytarget|^Target|Guntarget';HAY=r'^(Plagueland|Westfall|Duskwood|Dark|Vr_)?_?Hay(stack|bail|pile)|haystack|Haybail'
PAV=r'Excavationtentpavillion$';HUT=r'Humantent|Hu_Tent';ORCTENT=r'Durotarorctent|^Orctent';LAMP=r'Lamppost'
PROPS={ # our piece: WoW's things it stands for
 'huwell huwellw':r'^Well$','hufount hufountw':r'(Stormwind|Tirisfall|Ruined)fountain','nefount':r'Elvenfountain','telfount azcrystal blcrystal':r'Dr_Fountian','fwfount':r'Be_Fountain','trheart':r'Be_Statue',
 'humonument':r'Monumentrock','gobmachine':r'machine|Autolathe','gobspot':r'spotlight','gobcans':r'Oildrum|Gnomebucket|Fuelcell|'+CASKS,'gobcrates bbgoods':CRATES,'bbpile':CASKS,'gobtank gobtanksnow':r'watertower',
 'tmillsmall':r'^Windmillsmall01$','huwagon huwaggon huwaggonc huwaggont':WAGON,'warcart':r'^Orcwagon|^Catapult$','necart':r'Nightelf(cart|wagon)','vatwagon':r'Meatwagon$|Plaguewagon|Fk_Wagon','huballista':r'^Ballista(ruined)?$',
 'hucannon dwcannon':r'(^|_)Cannon(01|large)|Deadminescannon','dwgyro':r'Gyrocopter','totem eagle maskpost':r'totem','drums':r'drum(giant|med|small|\d)','cauldron hucauldron ebfire':r'Cauldron','gibbet':r'Gallows|Hangingcage',
 'headstones hugraves hugravesv':GRAVES,'nhcoffins nhcoffinss':r'^Coffin$','nemoongate':r'moongate','negaz':r'gazeebo|gazibo','neglaive':r'glaivethrower_D','nerune':r'stonerune','netotem':r'Kalidarwoodstatue','neruin':r'elfruin|Darkshoreruin',
 'neroost':r'Hippogryphroost','nebench':r'Gardenbench','necrates':r'Elf(crate|barrel)|'+CRATES,'nepots':r'Elvenpottery','netarget':TRAIN,'nelamp nestonelamp felamp silamp':r'Felwoodlamp|Freestandingtorch|Generaltorch',
 'hulampe hulampr hulampd hulampw hulampv nhlamp nhlamps trlamp fwlamp dwlamps dwlampg dwlampw tellamp dllamp hw_post_lantern tilamp gothlamp':LAMP,'hutorch nhfire nhfires aztorch bltorch ebtorch telbrazier fwtorch':r'^(General)?torch|Freestandingtorch|brazier|Northrendtorch|Northrendgeneraltorch',
 'hufencee hufenced hufencew':r'(Westfall|Elwynnwood|Duskwood|Lochmodanwood)fence|Gatesegment','nhfence nhfences':r'Hu_Fence','dwfences dwfenceg':r'(Dunmorogh|Lochmodan|Elwynn)(stone|wood)fence','huhay hubales':HAY,
 'hustores':CRATES,'hucasks dwkegs trbarrels':CASKS,'stores':r'Orc(crate|barrel)|'+CRATES,'hidestores':r'Hidestack|Taurensack|Orccrate|'+CRATES,'azcrates':r'Dr_Crate|Replacecrate|Karazahncrate|Bl_Sq_Crate|'+CRATES,'telcrates':r'Dr_Crate|Et_Crate|'+CRATES,
 'hutrain':TRAIN,'huarms mk_weaponstand dwrack ebrack':r'weaponrack|Weaponcrate|Gunrack|Rackshield','huflag agflag agflags dbanner fwbanner':r'Flagpole|Banner','fishrack':r'Fishrack','tanrack':r'loom|Rugrack|Hidestack|toolrack','spit':r'meatrack|firepit|Campfire|bonfire|Spit',
 'spears':r'spear|Rackshield','logpile tiwood':r'Firewoodpile|Lumberpile','bones':r'Skull$|Kodoskull|_Bones|bone0','nhcrane ticrane':r'Crane','nhbarrier nhbarriers':r'Barrier$|Spikestrip|Barricade|Barrier_','nhtarp nhtarps':r'Tarp|cargo|Pulley|Woodpile',
 'fwplanter fwtopiary dlplanter':r'Planter|hedge','fwbench':r'bench','azscrap':r'Wreckage','azgems':r'Silvermystcrystal','blgems':r'Bloodmystcrystal|Silvermystcrystal','dwbarrow':r'wheelbarrow|minecar|^Cavemine','ebcage':r'cage','ebribs':r'Obelisk','teltable':r'Dr_Table',
 'hutent hutentl agtent agtents ridgetent taltent':HUT+'|Fk_Tent','nhtent nhtents nhatents':HUT,'hupav hupavarm nhpav nhpavarm':PAV,'titent titent2 dwtent':r'Excavationtent0','bivouac patchtent':ORCTENT,'teltent':r'Et_Tent','qtent qpavilion':r'Be_Tent','aztent aztent2 bltent':r'Dr_Tent','ebtent ebtent2':r'Sc_Tent',
 'stall tstall trolstall ironstall':ORCTENT,'evstall gzstall a5stall k3stall':r'Goblintent','cartstall gothstall':r'pavillion|cart','huburntd huburntw':r'$^'}
# What a town of ours lacks altogether that WoW has there, and which of our models it is (Steve 2026-12-30: "Continue to fill gaps where you have reliable source material"): its name in WoW, ours, how wide it's solid (m).
ADD=[(re.compile(w,re.I),m,r) for w,m,r in (
 (r'^Outhouse','lm_pt_huouthouse',1),(r'^Shack$|Westfallshed','lm_pt_hushed',2.2),(r'hearse$','lm_pt_huhearse',1.6),(r'Ironforgesteamtank$','lm_pt_husteamtank',1.7),(r'Westfallwindmill$','lm_pt_huwindmill',1.5),(r'Tirisfallwindmill$','lm_pt_tirismill',2.1),
 (r'^(Windmilltall01|Taurenwindmill[bc])$','lm_pt_tmilltall',.8),(r'^Windmillsmall01$','lm_pt_tmillsmall',1.1),(r'Statue_Varianwynn','lm_pt_huvarian',1.4),(r'^Statuelion$','lm_sw_lion',1.6),
 (r'Westfallwagon01$','lm_pt_huwaggone',1.5),(r'(Duskwood|Westfall)haywagon','lm_pt_huwaggon',1.5),(r'Stormwindgypsywagon','lm_pt_huwagon',1.6),(r'^Orcwagon','lm_pt_warcart',1.8),(r'^Catapult$','dg_hyj_catapult',1.6),(r'Nightelfwagon','lm_pt_necart',1.4),(r'Plaguewagon02$|Fk_Plaguewagon','lm_pt_vatwagon',1.6),
 (r'^Well$','lm_pt_huwell',1.3),(r'Elvenfountain','lm_pt_nefount',1.4),(r'^Stormwindfountain','lm_pt_hufount',2.1),(r'^Tirisfallfountain','lm_pt_hufountw',2.1),(r'Excavationcrane','lm_pt_nhcrane',1.6),(r'Kalidarwoodstatue','lm_pt_netotem',.8),(r'gazeebo|gazibo','lm_pt_negaz',2.2),
 (r'^Gallows','lm_pt_gibbet',1.4),(r'Tombstonemonument','lm_pt_hugraves',1.2),(r'Deadminescannon','lm_pt_hucannon',.9),(r'Humantentmedium|Excavationtent0','lm_pt_hutent',2),(r'Excavationtentpavillion$','lm_pt_hupav',2),(r'Durotarorctent|^Orctent','lm_pt_bivouac',2.4))]
FEW,KIND,WIDE,DEEP=6,2,48,32  # (as many as fit in a town a third as wide as WoW's: one of each kind first, two of any at most)
OF={i:re.compile(r,re.I) for k,r in PROPS.items() for i in k.split()}
WALLS=re.compile(r'wall|gate|post|dock|bridge',re.I);INSIDE=11
if __name__=='__main__':
    R=rows(sys.argv[1]);kits=json.load(open(sys.argv[2]));built={}
    for t in open(HERE+'townbuildings.txt').read().split('\n== ')[1:]:
        head,*ls=t.strip().split('\n');z,side,name=re.match(r'(\S+) (\S+) (.+?)(?: ~\w*)?$',head).groups();b=built[z+'/'+side]={}
        for l in ls:
            m=re.match(r'^(\S+)(?: x\d+)? = (\w+)(?: \((.+)\))?$',l)
            if m:b[m[1]]=[m[2]]+[w for w in re.findall(r'\w+',m[3] or '')]
    out={};lack={}
    for key,v in sorted(kits.items()):
        k=v['kit'];own=built.get(key) or next((b for q,b in built.items() if q.split('/')[0]==key.split('/')[0] and kits.get(q,{}).get('name')==v['name']),{});all_=R.get(ZONE.get(v['name'],v['name']),[])
        z=[r for r in all_ if r[1]];core=[r for r in z if r[0] in own and not WALLS.search(r[0])]
        have=k['halls']+k['homes']+(k.get('watch') or [])
        tents=[r for r in all_ if not r[1] and any(i in OF and OF[i].search(r[0]) for i in have)]
        base=core+tents if len(core)<4 else core
        if len(base)<2:base=[r for r in all_ if not r[1] and not re.search(r'tree|rock|bush|shrub|root',r[0],re.I)]+core
        if len(base)<2:print(key,v['name'],'NOTHING');continue
        # The middle is the openest ground between its buildings (ours is a green), then the nearest to the middle of them all; each side is drawn in by itself, so all four are filled.
        W,D=(v['size']['wide']/2-6,v['size']['deep']/2-6);pts=[(r[2],r[3]) for r in base];cap=lambda a:max(25,sorted(a)[min(len(a)-1,int(len(a)*.85))]) if a else 25
        lo=[min(p[i] for p in pts) for i in(0,1)];hi=[max(p[i] for p in pts) for i in(0,1)];gx,gy=(sum(p[i] for p in pts)/len(pts) for i in(0,1));best=None
        for i in range(25):
            for j in range(25):
                cx,cy=lo[0]+(hi[0]-lo[0])*i/24,lo[1]+(hi[1]-lo[1])*j/24;e=(cap([p[0]-cx for p in pts if p[0]>cx]),cap([cx-p[0] for p in pts if p[0]<cx]),cap([p[1]-cy for p in pts if p[1]>cy]),cap([cy-p[1] for p in pts if p[1]<cy]));cost=0;put=[]
                for x,y in pts:
                    X=max(-1,min(1,(x-cx)/e[0 if x>cx else 1]))*W;Y=max(-1,min(1,(y-cy)/e[2 if y>cy else 3]))*D;cost+=max(0,min(9+4-abs(X),(7.5 if Y>0 else 5.5)+4-abs(Y)));cost+=sum(max(0,8-math.hypot(X-a,Y-b)) for a,b in put);put.append((X,Y))
                cost+=.25*len(pts)*math.hypot((cx-gx)/max(25,hi[0]-lo[0])*W,(cy-gy)/max(25,hi[1]-lo[1])*D)
                if not best or cost<best[0]:best=(cost,cx,cy,e)
        _,cx,cy,e=best
        # (Its lists are in yards east and south, as our own maps run.)
        at=lambda r:((r[2]-cx)/e[0 if r[2]>cx else 1],(r[3]-cy)/e[2 if r[3]>cy else 3]);cl=lambda q:max(-100,min(100,round(q*100)))
        got={};groups=collections.defaultdict(list)
        for r in core+[r for r in z if r[0] in own and WALLS.search(r[0]) and any(i in have for i in own[r[0]])]:
            ids=[i for i in own[r[0]] if i in have] or own[r[0]][:1];groups[tuple(sorted(set(ids)))].append([cl(q) for q in at(r)])
        for ids,pts in groups.items():
            slots=[i for i in have if i in ids];pts.sort(key=lambda p:p[0]**2+p[1]**2)
            for i,p in zip(slots,pts):got.setdefault(i,[]).append(p)
        things=list(dict.fromkeys(have+[k['stall'],k['heart'][0].replace('lm_pt_','')]+[a[0].replace('lm_pt_','') for a in k.get('about') or []]+k['yard']));used={};miss=[]
        fams={}
        for i in things:
            if i in got:continue
            if i not in OF:miss.append(i);continue
            fams.setdefault(OF[i].pattern,[]).append(i)
        for pat,ids in fams.items():
            rx=re.compile(pat,re.I);pts=[]
            for r in all_:
                if r[1] or not rx.search(r[0]) or 'tent' not in pat and any(abs(r[2]-w[2])**2+abs(r[3]-w[3])**2<INSIDE**2 for w in z):continue
                x,y=at(r)
                if abs(x)<=1.25 and abs(y)<=1.25:pts.append((x,y))
            pts.sort(key=lambda p:p[0]**2+p[1]**2);thin=[]
            for p in pts:
                if all((p[0]-q[0])**2+(p[1]-q[1])**2>.03 for q in thin):thin.append(p)
            if not thin:miss+=ids;continue
            slots=[i for i in things for _ in range((have+k['yard']*3).count(i) or 1) if i in ids]
            n=min(len(thin),len(slots));pick=thin[::max(1,len(thin)//n)][:n]
            for i,p in zip(slots,pick):got.setdefault(i,[]).append([cl(q) for q in p])
        # (And what we've nothing of: one of each kind first, those nearest the middle.)
        more=[]
        for rx,m,rr in ADD:
            if any(m.split('_')[-1]==i or i in OF and any(rx.search(r[0]) and OF[i].search(r[0]) for r in all_ if not r[1]) for i in things):continue
            pts=sorted((p for r in all_ if not r[1] and rx.search(r[0]) and not any(abs(r[2]-w[2])**2+abs(r[3]-w[3])**2<64 for w in z) for p in [at(r)] if abs(p[0])<=2 and abs(p[1])<=2),key=lambda p:p[0]**2+p[1]**2);thin=[]
            for p in pts:
                if all((p[0]-q[0])**2+(p[1]-q[1])**2>.06 for q in thin):thin.append(p)
            more+=[(n,-rr,m,rr,p) for n,p in enumerate(thin[:KIND])]
        more.sort(key=lambda q:q[:2]);roomy=FEW*(v['size']['wide']*v['size']['deep'])/(WIDE*DEEP)
        lack[key]=[(m,rr,cl(p[0]),cl(p[1])) for _,_,m,rr,p in more[:round(roomy)]]
        out[key]=got;need=collections.Counter(have);short=[f'{i} x{n-len(got.get(i,[]))}' for i,n in need.items() if n>len(got.get(i,[]))]
        extra=collections.Counter(r[0] for r in all_ if not r[1] and re.search(r'windmill|crane|catapult$|ballista$|^well$|fountain|wagon|tent|cannon0|statue|water(tower|pump)|gazeebo|gazibo|moongate|shrine|altar|monument|steamtank$|shack|shed|outhouse|kennel|doghouse|silo|scaffold|gallows|hearse|gyrocopter|rocketship|guardtower|watchtower',r[0],re.I) and not any(i in OF and OF[i].search(r[0]) for i in things))
        print(f"{key} {v['name']}: homes without a place {short or '-'}; things {[m for m in miss if m not in have]}; WoW also has {dict(extra) or '-'}")
    J=lambda g:'{ '+', '.join(f"{i}: {json.dumps(p,separators=(',',':'))}" for i,p in g.items())+' }'
    open(HERE+'../../src/engine/townPlaces.ts','w').write("/** Where WoW stands each building and thing of every settlement (Steve 2026-12-30: \"Don't guess where to place them\"), by zone and side: hundredths of the way from\n *  the middle to our wall, east and south. Made by scripts/wow-maps/townplaces.py, never by hand. */\nexport const TOWN_SPOTS: Record<string, Record<string, [number, number][]>> = {\n"+''.join(f"  '{k}': {J(g)},\n" for k,g in out.items())+'};\n')
    open(HERE+'../../src/engine/townMore.ts','w').write("/** What WoW has in each settlement that its own kit lacks (pactTowns.ts): the model, how wide it's solid (m), and where, as in townPlaces.ts.\n *  Made by scripts/wow-maps/townplaces.py, never by hand. */\nexport const TOWN_MORE: Record<string, [kind: string, r: number, east: number, south: number][]> = {\n"+''.join(f"  '{k}': {json.dumps(v,separators=(', ',': ')).replace(chr(34),chr(39))},\n" for k,v in lack.items() if v)+'};\n')
    print(len(out),'towns',sum(map(len,lack.values())),'things more')
