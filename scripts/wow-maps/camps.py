"""The groups of mobs WoW has and our maps lacked (each `groups.txt`'s `+` lines, by groups.py), put straight into the maps as their
`bands`: small camps on WoW's own spots, besides the big `pockets` build2.py picks. The dungeons' and raids' are `crowds.txt`'s (crowds.py), with the `kinds` that
may stand in each; outdoors those are `zonekinds.txt`'s. Needs no source maps; run it after pack.py or redun.py."""
import os,re,json,math,itertools
HERE=os.path.dirname(os.path.abspath(__file__))+'/';MAPS=HERE+'../../src/engine/maps/'
# Water the shore folk need where the zone's trace has none (middle, half its width and depth; cells): Borean Tundra's Winterfin murlocs' cove.
# (`v` last: shallows out of the deep instead of the land: off Stranglethorn's southern shore, where Rippa swims, and south of Booty Bay's dock, Ol' Eary.)
POOLS=dict(borean=[(51,23,3.6,5.2)],icecrown=[(8,38,2.7,2.3)],jungle=[(51.5,154.5,4,2.8,'v'),(35.5,144,4.5,3.6,'v')])
# Camps whose spots Steve gave from having played there: Redridge's orcs lie on the right of the road north from Lakeshire, before it splits (2026-12-28).
TOLD={('redridge','orc',76,55):[[68,54],[73,54]]}
unrle=lambda r:''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r))
rle=lambda r:''.join((str(n) if n>1 else '')+c for c,g in itertools.groupby(r) for n in [len(list(g))])
def pool(rows,x,y,w,h,of='.'):
    rows=[list(unrle(r)) for r in rows.split('|')]
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c==of and ((i-x)/w)**2+((j-y)/h)**2+.18*math.sin(i*1.7+j)<=1:row[i]='~'
    return '|'.join(map(rle,rows))
CROWDS={};KINDS={}
for l in open(HERE+'crowds.txt'):
    if l[0]=='@':z=l[1:].strip()
    elif l[0]==':':KINDS[z]=l.split()[1:]
    elif l[0]=='+':
        for c in l.split(' | ')[1:]:
            tier,*spots=c.split();CROWDS.setdefault(z,[]).append([l.split()[1],int(tier),[[int(v) for v in s.split(',')] for s in spots]])
for l in open(HERE+'zonekinds.txt'): # (outdoors: every kind that may stand there, by WoW's name for it)
    if l[0]=='@':KINDS[z:=l[1:].strip()]=[]
    elif l[0] not in '#\n':KINDS[z].append(l.split(':')[0])
for table,data in(('','data'),('outland/','outland'),('northrend/','northrend'),('newlands/','newlands'),(None,'raids')):
    B={};z=None
    for l in open(HERE+table+'groups.txt') if table is not None else ():
        if l[0]=='@':z=l[1:].strip()
        elif l[0]=='+':
            tier,*spots=l.split(' | ')[1].split()
            at=[[int(v) for v in s.split(',')] for s in spots];B.setdefault(z,[]).append([l.split()[1],int(tier),TOLD.get((z,l.split()[1],*at[0]),at)])
    out=re.sub(r'^    (bands|kinds): .*\n','',open(MAPS+data+'.ts').read(),flags=re.M);n=0
    here={m[1] for m in re.finditer(r"^  '?(\w+)'?: \{$",out,re.M)};B|={k:CROWDS.get(k) or B.get(k,[]) for k in KINDS if k in here}
    for z,b in B.items():
        at=re.search(r"^  '?%s'?: \{$"%re.escape(z),out,re.M).end();m=re.compile(r'^    pockets: .*\n',re.M).search(out,at)
        out=out[:m.end()]+('    bands: %s,\n'%json.dumps(b,separators=(',',':')) if b else '')+('    kinds: %s,\n'%json.dumps(KINDS[z],separators=(',',':')) if z in KINDS else '')+out[m.end():];n+=len(b)
        for p in POOLS.get(z,[]):
            m=re.compile(r'^    rows: "(.*)",$',re.M).search(out,at);out=out[:m.start(1)]+pool(m[1],*p)+out[m.end(1):]
    open(MAPS+data+'.ts','w').write(out);print(data,len(B),'zones',n,'small camps')
