"""The outdoor zones' plans in docs/zone-maps/ drawn again from src/engine/maps/ as it stands (no $WOW_MAPS needed),
with draw.py's own pen: run it after marks.py.
    python3 scripts/wow-maps/plans.py [zone ...]"""
import json,re,os,sys
import numpy as np
from PIL import Image,ImageDraw,ImageFont
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
ROOT=HERE+'../../'
read=lambda p:open(p).read()
ID=eval(re.search(r'^ID=(dict\(.*\))$',read(HERE+'pack.py'),re.M).group(1))
KEY={v:k for k,v in ID.items()}
NAMES={k:(a or b).replace("\\'","'") for k,a,b in re.findall(r"""\b(\w+): (?:'((?:[^'\\]|\\.)*)'|"([^"]*)")""",
    read(ROOT+'src/engine/tuning.ts').split('export const ENEMY_NAMES')[1].split('\n};')[0])}
def font(s):return ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',s)
def zones():
    Z={}
    for part in re.split(r"\n  (?='?\w+'?: \{\n)",'\n'.join(read(ROOT+'src/engine/maps/%s.ts'%f) for f in ('data','raids','northrend','outland','newlands')))[1:]:
        z=re.match(r"'?(\w+)",part).group(1);o={'zone':z}
        for k,v in re.findall(r'^    (\w+): (.*),$',part,re.M):
            try:o[k]=json.loads(v)
            except ValueError:pass
        if not o.get('dungeon') or z in sys.argv:Z[z]=o # (a dungeon only by name, once its boss has moved)
    return Z
Z=zones()
MK={KEY.get(z,z):dict(name=o['name']) for z,o in Z.items()}
pen=read(HERE+'draw.py');exec(pen[pen.index('ICOL='):pen.index('def onwow')]+pen[pen.index('PAL='):pen.index('WOW=')])
def plan(z):
    o=dict(Z[z]);rows=[''.join(c*int(n or 1) for n,c in re.findall(r'(\d*)(\D)',r)) for r in o['rows'].split('|')]
    mid=lambda h:[sum(a[i] for a in h)/len(h) for i in(0,1)]
    o['rows']=[list(r) for r in rows]
    o['pockets']=[dict(mob=m,tier=t,lone=l,x=mid(h)[0],y=mid(h)[1]) for m,t,l,h in o['pockets']+[[m,t,1,h] for m,t,h in o.get('bands',[])]]
    o['marks']=[dict(name=n,x=x,y=y) for n,_,x,y in o['marks']]
    # (every road is on the ground itself, so they're drawn with it)
    if o.get('grey'):o['look']+='grey'
    redrawn(o).save(ROOT+'docs/zone-maps/%s%s.jpg'%('d_' if o.get('dungeon') else '',KEY.get(z,z)),quality=85)
if __name__=='__main__':
    for z in [ID.get(a,a) for a in sys.argv[1:]] or Z:plan(z)
