"""The groups of mobs WoW has and our maps lacked (each `groups.txt`'s `+` lines, by groups.py), put straight into the maps as their
`bands`: small camps on WoW's own spots, besides the big `pockets` build2.py picks. Needs no source maps; run it after pack.py."""
import os,re,json,math,itertools
HERE=os.path.dirname(os.path.abspath(__file__))+'/';MAPS=HERE+'../../src/engine/maps/'
# Water the shore folk need where the zone's trace has none (middle, half its width and depth; cells): Borean Tundra's Winterfin murlocs' cove.
POOLS=dict(borean=[(51,23,3.6,5.2)])
unrle=lambda r:''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r))
rle=lambda r:''.join((str(n) if n>1 else '')+c for c,g in itertools.groupby(r) for n in [len(list(g))])
def pool(rows,x,y,w,h):
    rows=[list(unrle(r)) for r in rows.split('|')]
    for j,row in enumerate(rows):
        for i,c in enumerate(row):
            if c=='.' and ((i-x)/w)**2+((j-y)/h)**2+.18*math.sin(i*1.7+j)<=1:row[i]='~'
    return '|'.join(map(rle,rows))
for table,data in(('','data'),('outland/','outland'),('northrend/','northrend'),('newlands/','newlands')):
    B={};z=None
    for l in open(HERE+table+'groups.txt'):
        if l[0]=='@':z=l[1:].strip()
        elif l[0]=='+':
            tier,*spots=l.split(' | ')[1].split()
            B.setdefault(z,[]).append([l.split()[1],int(tier),[[int(v) for v in s.split(',')] for s in spots]])
    out=re.sub(r'^    bands: .*\n','',open(MAPS+data+'.ts').read(),flags=re.M);n=0
    for z,b in B.items():
        at=re.search(r"^  '?%s'?: \{$"%re.escape(z),out,re.M).end();m=re.compile(r'^    pockets: .*\n',re.M).search(out,at)
        out=out[:m.end()]+'    bands: %s,\n'%json.dumps(b,separators=(',',':'))+out[m.end():];n+=len(b)
        for p in POOLS.get(z,[]):
            m=re.compile(r'^    rows: "(.*)",$',re.M).search(out,at);out=out[:m.start(1)]+pool(m[1],*p)+out[m.end(1):]
    open(MAPS+data+'.ts','w').write(out);print(data,len(B),'zones',n,'small camps')
