"""swap.py's exchanges put straight into the packed maps as they stand (no $WOW_MAPS needed): a pocket's mob alone changes.
Run it only after adding rows, on maps packed without them: a row that names one pocket counts those still of its kind.
    python3 scripts/wow-maps/reswap.py <map's key> ..."""
import re,json,os,sys
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
sys.path.insert(0,HERE)
from swap import swapped
ID=eval(re.search(r'^ID=(dict\(.*\))$',open(HERE+'pack.py').read(),re.M).group(1))
for name in ('data','northrend','outland','raids'):
    f=HERE+'../../src/engine/maps/%s.ts'%name
    if not os.path.exists(f):continue
    L=open(f).read().split('\n');at=None
    for i,l in enumerate(L):
        m=re.match(r'  (\w+): \{$',l)
        if m:at=m.group(1)
        if l.startswith('    pockets: '):
            for k in sys.argv[1:]:
                if ID.get(k,k)!=at:continue
                p=json.loads(l[13:-1]);b=swapped(k,[q[0] for q in p]);n=sum(q[0]!=x for q,x in zip(p,b))
                L[i]='    pockets: '+json.dumps([[x]+q[1:] for q,x in zip(p,b)],ensure_ascii=False,separators=(',',':'))+',';print(at,n,'changed')
    open(f,'w').write('\n'.join(L))
