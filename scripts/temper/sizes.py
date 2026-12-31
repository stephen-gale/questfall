"""How much bigger or smaller a kind stands in one place than in most, as WoW scales each of its creatures (Steve 2026-12-30) -> src/ui/placeSizes.ts.
    python3 sizes.py /tmp/temper    (after dump.ts and load.py, as temper.py)
A creature's size in WoW is its model's, by its display's scale and its own (CreatureModelData.dbc, CreatureDisplayInfo.dbc, creature_template). Our kinds have one height
each (HEIGHT, models.ts), set beside WoW's middling one; this is the rest: eased, never under 0.75 nor over 1.35. With a second word it prints WoW's sizes beside ours."""
import json,re,struct,sys,os,statistics as st
from collections import defaultdict
D=sys.argv[1];HERE=os.path.dirname(os.path.abspath(__file__))
def dbc(n):
    b=open(f'{D}/dbc/{n}.dbc','rb').read();_,r,f,s,t=struct.unpack_from('<4s4I',b);S=b[20+r*s:]
    return {x[0]:x for x in(struct.unpack_from(f'<{s//4}I',b,20+i*s) for i in range(r))},lambda o:S[o:S.index(b'\0',o)].decode('utf8','replace')
F=lambda u:struct.unpack('<f',struct.pack('<I',u))[0]
M,NAME=dbc('CreatureModelData');S,_=dbc('CreatureDisplayInfo')
O=json.load(open(D+'/ours.json'));N=defaultdict(list)
for x in json.load(open(D+'/wow.json'))['all']:N[x['name']].append(x)
VIEW=open(HERE+'/../../src/ui/view.ts').read();VIEW=VIEW[VIEW.index('const ZONE_COATS'):]
COATS={m[1]:(re.findall(r'\w+',m[2]),m[3]) for m in re.finditer(r'^\s+(\w+): \{ coats: \[([^\]]*)\], in: \{(.*?)\} \}',VIEW,re.M)}
src=open(HERE+'/../../src/ui/models.ts').read();i=src.index('const HEIGHT');HEIGHT={k:float(v) for k,v in re.findall(r'\b(\w+): ([\d.]+)',src[i:src.index('};',i)])}
def drawn(k,z):
    if k not in COATS:return k
    c,at=COATS[k];m=re.search(r'\b'+z+r': \[?(\d+)',at);return c[int(m[1]) if m else 0]
rows=defaultdict(list)
for z,ks in O['local'].items():
    for k,n in ks.items():
        c=N.get(n,[]);c=[x for x in c if x['n']] or c
        d=next((x for x in c if x['display'] and x['display'][0] in S),None)
        if not d:continue
        r=S[d['display'][0]];m=M[r[1]];file=NAME(m[2]).split('\\')[-1].split('.')[0].lower();scale=F(r[4])*F(m[4])*(d['scale'] or 1)
        rows[drawn(k,z)].append((z,k,n,file,scale,F(m[22])*scale))
HOLD={('snow','chimaera'),('silithus','scorpid'),('arcatraz','shivarra'),('stormpeaks','protodrake')} # (never taller than their boss there: Steve left the bosses as they were, 2026-12-31)
out=defaultdict(dict)
for key,v in rows.items():
    if len(sys.argv)>2:print(key,HEIGHT.get(key),[(z,n,f,round(h*.79,1)) for z,k,n,f,s,h in v])
    for file in{x[3] for x in v}:
        same=[x for x in v if x[3]==file];
        if re.search('male|tauren',file) or len(same)<2:continue # (people are as tall as their race)
        mid=st.median(x[4] for x in same)
        for z,k,n,f,s,h in same:
            q=min(1.35,max(.75,(s/mid)**.7))
            if key in HEIGHT and HEIGHT[key]*q>7.2:q=max(1,7.2/HEIGHT[key])
            if abs(q-1)>=.08 and not(q>1 and (z,k) in HOLD):out[z][k]=round(q,2)
open(HERE+'/../../src/ui/placeSizes.ts','w').write("// Made by scripts/temper/sizes.py from WoW's own scales: change that and make it again.\n/** How many times its usual height (HEIGHT, models.ts) a kind stands in a place. */\nexport const PLACE_SIZES: Readonly<Record<string, Readonly<Record<string, number>>>> = {\n"+''.join(f"  {z}: {{ {', '.join(f'{k}: {q:g}' for k,q in sorted(out[z].items()))} }},\n" for z in O['local'] if out.get(z))+'};\n')
print(sum(map(len,out.values())),'in',len(out),'places')
