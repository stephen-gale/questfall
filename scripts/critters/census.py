"""WoW's critters in every place against ours -> critters.txt and src/ui/critterSpots.ts. The spawns are cmangos's and pfQuest's (crit.json: {place: {name: how many}}; spots.json: {zone: {name:
[[x, y] per cent of WoW's map]}}; fit.json: {zone: [_, _, [a, b, c, d]]}, WoW's per cents to our cells, fitted on groups.txt; all made in $CRITTERS, outside the repo), so nearly every one out in a zone stands where
WoW's does. A place too big for how many it has is filled up in the same proportions (SEEN), as the camera sees 25 m by 45 and WoW's a hundred.   python3 census.py
A line of critters.txt: `=` in the game, `-` left out and why; the critter, how many WoW has there, how many we stand on its spots and how many we add."""
import json,os,re,random,math
from collections import Counter
H=os.path.dirname(os.path.abspath(__file__))+'/';W=os.environ.get('CRITTERS','/tmp/w').rstrip('/')+'/'
R=json.load(open(W+'crit.json'))['R'];XY=json.load(open(W+'spots.json'));FIT=json.load(open(W+'fit.json'));G=json.load(open(W+'ground.json'))
ID=dict(stormwind='kingsreach',orgrimmar='orgrimar');CITY=['stormwind','ironforge','darnassus','exodar','thunderbluff','undercity','silvermoon','shattrath','dalaran','orgrimmar']
LATER={l.split(':')[0]:[x.strip() for x in l.split(':')[1].split(',')] for l in open(H+'later.txt') if l[0] not in '#\n'}
# WoW files most as critters; a few harmless ones it files as beasts, and those count too (Snowshoe Hare). Not: beasts that fight back (Vale Moth is one of our mobs), stabled mounts and pack mules, what only
# comes on a holiday or for a quest (elekks, wolpertingers, Black Cat), and the Deeprun Tram's and Arathi Basin's, which ours has not.
# One of a kind, or not a small beast on the ground.
OUT={'School of Fish':'fish: wildlife.ts','Rainbow Trout':'fish: wildlife.ts','Parrot':'a bird: wildlife.ts','Sholazar Tickbird':'a bird: wildlife.ts','Rook':'a bird: wildlife.ts','Corvax':'a bird: wildlife.ts','Ragnarose':'a bird: wildlife.ts',
 'Belfry Bat':'only when the bell of Brill tolls','Glyx Brewright':'a Goblin trader, wrongly listed','Krakle\'s Thermometer':'a thing, not a beast','Sagan':'a pet dragonhawk indoors','Soot':'a pet dog in his kennel','Fang':'a pet wolf','Dog':'one dog, no picture found','Nibbles':'a pet, no picture found','Blood Parasite':'a worm of the Crimson Hall, no picture found'}
# Of a part of the place ours hasn't got.
AWAY=dict(dalaran=({'Underbelly Rat','Dalaran Sewer Rat','Monstrous Underbelly Rat','Sewer Frog','Dalaran Sewer Turtle'},'in the Underbelly, which ours has not'))
FARM={'Cow','Sheep','Chicken','Ram','Cat','Horse','Riding Ram','Ewe','Turkey','Old Blanchy','Young Blanchy','Bess','Broom','Salome','Effsee','Badluck','Mr. Bigglesworth','Spectral Bovine','Fluffy','Noarm','Bambina','Mother of Bambina','Thudder','Flora','Mouse','Swine'}|{'Glacier Penguin','Tundra Penguin','Fjord Penguin','Shore Crab','Crab'} # (not spread about: they keep to their farms, shores and owners)
# Not in the spawn tables, but on their own pages: WoW's per cents, or `shore`: by the water in the zone's southern part.
PAGES=dict(icecrown=('Glacier Penguin',(67,25)),borean=('Tundra Penguin','shore'),howlingfjord=('Fjord Penguin','shore'))
SEEN=900      # m² of open ground to one critter, at the least
FULL=230      # and at the most
def cells(z):return [''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r)) for r in G[z]['rows'].split('|')]
def place(z,wild):
    g=cells(z);h=len(g);w=len(g[0]);ok=lambda x,y:0<=x<w and 0<=y<h and g[y][x] not in '#wvl';area=16*sum(ok(x,y) for y in range(h) for x in range(w));sp={};n0=R.get(z,{})
    names={n:k for n,k in n0.items() if n not in OUT and n!='Salome' or z in('alterac','hillsbrad') and n=='Salome'};late=LATER.get(z,[])
    if late==['-']:return {},{},area,n0
    if wild and z in FIT and FIT[z]:
        a,b,c,d=FIT[z][2]
        for n in names:
            l=set()
            for px,py in XY.get(z,{}).get(n,[]):
                x,y=int(a*px+b),int(c*py+d);q=min(((math.hypot(i,j),x+i,y+j) for i in range(-3,4) for j in range(-3,4) if ok(x+i,y+j)),default=None)
                if q and q[0]<3.2:l.add(q[1:])
            if l:sp[n]=sorted(l)
    if z in PAGES:
        n,at=PAGES[z];r=random.Random(z);all_=[(x,y) for y in range(h) for x in range(w) if ok(x,y)]
        if at=='shore':
            l=[(x,y) for x,y in all_ if y>h*.6 and any(0<=y+j<h and 0<=x+i<w and g[y+j][x+i] in 'wv~' for i in(-1,0,1) for j in(-1,0,1))];at=max(l,key=lambda q:(q[1],sum(math.hypot(q[0]-x,q[1]-y)<7 for x,y in l)))
        else:a,b,c,d=FIT[z][2];at=a*at[0]+b,c*at[1]+d;l=all_
        sp[n]=sorted(sorted(l,key=lambda q:math.hypot(q[0]-at[0],q[1]-at[1])+r.random()*3)[:9]);print(z,n,sp[n])
    tot=sum(map(len,sp.values()));most=area//FULL
    if tot>most:
        r=random.Random(z);sp={n:sorted(r.sample(l,max(1,len(l)*most//tot))) for n,l in sp.items()};tot=sum(map(len,sp.values()))
    want=max(0,round(area/SEEN)-tot) if (names or late) else 0;add={}
    if not wild:want=max(min(sum(names.values()),area//FULL),round(area/(SEEN*.8))) if names or late else 0
    mix={n:k for n,k in names.items() if n not in FARM or not wild or late} if not late else {**{n:k for n,k in names.items() if n not in FARM},**{n:max(4,sum(names.values())//2) for n in late}}
    if not mix:mix=dict(names)
    s=sum(mix.values())
    for n,k in mix.items():
        q=round(want*k/s)
        if q or n not in sp:add[n]=max(1,q)
        if names.get(n)==1 and n not in late:add[n]=1 # (one of a kind)
    for n in names:
        if n not in sp and n not in add:add[n]=1 if n in FARM else 2
    return sp,add,area,n0
if __name__=='__main__':
    T=['# WoW\'s critters by place, and ours: made by census.py (what the marks mean), never by hand.'];S=[];tot=Counter()
    def row(k,label,sp,add,n0,late,why):
        T.append('\n@%s'%k+(' (all but its first few came after Wrath)' if late and late!=['-'] and k[:3]!='ahn' else ''))
        if not sp and not add:T.append('none: '+why)
        for n in sorted(set(n0)|set(sp)|set(add),key=lambda n:(-n0.get(n,0),n)):
            if n in OUT and n not in add:T.append(f'- {n} {n0[n]}: {OUT[n]}');continue
            if n not in sp and n not in add:T.append(f'- {n} {n0[n]}: a neighbour\'s, over the border');continue
            T.append(f'= {n} {n0.get(n,0)}: {len(sp.get(n,[]))} + {add.get(n,0)}');tot[n]+=len(sp.get(n,[]))+add.get(n,0)
        q=[f"{json.dumps(n)}: '{add.get(n,0) or ''}@{' '.join('%d,%d'%p for p in sp.get(n,[]))}'" if sp.get(n) else f"{json.dumps(n)}: '{add[n]}'" for n in sorted(set(sp)|set(add))]
        if q:S.append(f"  {k}: {{ {', '.join(q)} }},")
    for z,m in G.items():
        sp,add,area,n0=place(z,not m['rift']);row(z,m['name'],sp,add,n0,LATER.get(z),'WoW has never had any here' if LATER.get(z)==['-'] else 'WoW has none here')
    for c in CITY:
        n0={n:k for n,k in R.get(c,{}).items()};late=LATER.get(c);away,why=AWAY.get(c,((),''));OUT.update(dict.fromkeys(away,why));names={n:k for n,k in n0.items() if n not in OUT}
        if late and late!=['-']:names={**names,**{n:8 for n in late}}
        k=max(1,24/sum(names.values())) if names else 0;add={n:(1 if v==1 and n in OUT|dict.fromkeys(FARM) else max(1,min(24,round(v*k)))) for n,v in names.items()};row(ID.get(c,c),c,{},add,n0,late,'WoW has never had any here')
    open(H+'critters.txt','w').write('\n'.join(T)+'\n')
    open(H+'../../src/ui/critterSpots.ts','w').write("// Which of WoW's critters live in each place and where: made by scripts/critters/census.py from WoW's own spawns, never by hand. After a critter's name: how many are about anywhere, and after an @ the\n// map cells of those that stand where WoW's do. A place not listed has none in WoW (scripts/critters/critters.txt says why).\nexport const CRITTER_SPOTS: Record<string, Record<string, string>> = {\n"+'\n'.join(S)+'\n};\n')
    print(len(S),'places',sum(tot.values()),dict(tot));print([z for z in G if not any(l.startswith(f'  {z}:') for l in S)])
