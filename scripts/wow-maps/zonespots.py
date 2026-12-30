"""Where WoW has each kind of mob we stand in an outdoor zone, and each place we have as a landmark, in cells of our own maps -> zonespots.txt, which src/engine/zonespots.test.ts holds the camps, landmarks
and roads to (Steve 2026-12-29: "do the same for outdoor zones and their paths and settlement, landmark, and mob locations").
    for s in "" outland northrend newlands; do WOW_SET=$s python3 zonespawns.py; done; python3 zonespots.py
Reads /tmp/wkv/sp_<set>.json (zonespawns.py), marks.txt (each place's % is read off its name on WoW's own map) and roads.txt.
`m kind x,y ...`: where that kind stands, thinned to one spot every STEP cells; `p x,y name`: where WoW has that place; `t x,y`: its settlement."""
import json,re
from marks import HERE,MAPS,ID,fit,places
STEP=5
SETS=[('','data','vanilla'),('outland/','outland','outland'),('northrend/','northrend','northrend'),('newlands/','newlands','newlands')]
SRC='/tmp/wkv/';KIN=json.load(open(SRC+'types.json'))['kin']
LIKE=[('spiderlurker','spider','tarantula'),('ooze','jadeooze','tarooze'),('kobold','snobold')]  # (near enough one kind)
def fam(k):
    k=KIN.get(k,k);return next((l[0] for l in LIKE if k in l),k)
NAMED={};z=None  # (what each of ours stands for in each zone: zonekinds.txt)
for l in open(HERE+'zonekinds.txt'):
    if l[0]=='@':z=NAMED.setdefault(l[1:].strip(),{})
    elif z is not None and ':' in l and l[0]!='#':
        a,b=l.strip().split(':',1);z[a.strip()]=[q.strip(' ?') for q in re.split(r'[,;/]',b)]
ISLES={};z=None  # (islands brought in from further out than our maps reach: where their mobs stand is isles.txt's)
for l in open(HERE+'isles.txt'):
    if l[0]=='@':z=l[1:].strip()
    elif l.startswith('band '):q=l.split();ISLES.setdefault((z,fam(q[1])),[]).extend(tuple(float(v) for v in p.split(',')) for p in q[3:])
out=['# Where WoW stands the mobs, places and towns of every outdoor zone, on our maps: made by zonespots.py (what its lines mean), never by hand.']
for d,data,name in SETS:
    SP=json.load(open(SRC+'sp_%s.json'%name));src=open(MAPS+data+'.ts').read();M=places(d+'marks.txt')
    TOWN={l.split()[0]:tuple(map(float,l.split()[1].split(','))) for l in open(HERE+d+'roads.txt') if l[0] not in '# \n'}
    for z in TOWN:
        k=ID.get(z,z);at=re.search(r"^  '?%s'?: \{$"%re.escape(k),src,re.M).end();zone=src[at:src.index('\n  },',at)]
        get=lambda f:json.loads(m.group(1)) if (m:=re.search(r'^    %s: (.*),$'%f,zone,re.M)) else []
        have={q[0]:q for q in get('marks')};(a,b),(c,e)=fit([(*p,*have[n][2:]) for n,_,p in M[z] if p and n in have])
        cell=lambda x,y:(a*x+b,c*y+e);out.append('@'+k);out.append('t %d,%d'%cell(*TOWN[z]))
        W,H=(int(re.search(r'\b%s: (\d+)'%q,zone).group(1)) for q in 'wh')
        for n,_,p in M[z]:
            if n in have and p:out.append('p %d,%d %s'%(*cell(*p),n))
        ours={};said=NAMED.get(k,{})
        for q in get('pockets')+get('bands'):ours.setdefault(fam(q[0]),set())
        for t,who in said.items():
            if fam(t) in ours:ours[fam(t)].update(who)
        for f in sorted(ours):
            S=[]
            for x,y,kind,who,*_ in SP.get(z,[]):
                if (kind and fam(kind)==f) or who in ours[f]:
                    x,y=cell(x,y)
                    if 0<x<W and 0<y<H and all((x-i)**2+(y-j)**2>=STEP**2 for i,j in S):S.append((x,y))
            S+=[p for p in ISLES.get((k,f),[]) if all((p[0]-i)**2+(p[1]-j)**2>=STEP**2 for i,j in S)]
            out.append('m '+' '.join([f]+['%d,%d'%p for p in S]))
open(HERE+'zonespots.txt','w').write('\n'.join(out)+'\n')
