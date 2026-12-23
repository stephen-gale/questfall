"""The dungeons' set pieces and hall styles brought in step with dungeons.txt, in src/engine/maps/data.ts as it stands (no
$WOW_MAPS needed), as marks.py does the outdoor zones': what stands at each place changes, nothing moves.
    python3 scripts/wow-maps/remark.py"""
import json,re,os
HERE=os.path.dirname(os.path.abspath(__file__))+'/'
DATA=HERE+'../../src/engine/maps/data.ts'
ID=eval(re.search(r'^ID=(dict\(.*\))$',open(HERE+'pack.py').read(),re.M).group(1))
Z={}
for l in open(HERE+'dungeons.txt'):
    l=l.rstrip('\n')
    if l[:1]=='@':f=l[1:].split('|');z=Z.setdefault(ID.get(f[0],f[0]),dict(hall=f[4].lstrip('~'),marks={}))
    elif re.match(r'^[or] .*\|',l):p=l.split('|');z['marks'][p[1]]=p[2] if len(p)>2 else ''
out=open(DATA).read()
for zid,want in Z.items():
    at=re.search(r"^  '?%s'?: \{$"%re.escape(zid),out,re.M)
    if not at:print('no zone',zid);continue
    end=out.index('\n  },',at.end());block=out[at.end():end]
    m=re.search(r'^    marks: (.*),$',block,re.M);old=json.loads(m.group(1));new=[[n,want['marks'].get(n,k),x,y] for n,k,x,y in old]
    for o,n in zip(old,new):
        if o!=n:print(zid,o[0],o[1] or '-','->',n[1] or '-')
    block=block[:m.start(1)]+json.dumps(new,ensure_ascii=False,separators=(',',':'))+block[m.end(1):]
    if want['hall'] and '    hall: "%s",'%want['hall'] not in block:
        block=re.sub(r'\n    hall: ".*",','',block);block=re.sub(r'\n    dungeon: true,','\n    dungeon: true,\n    hall: "%s",'%want['hall'],block,count=1);print(zid,'hall',want['hall'])
    out=out[:at.end()]+block+out[end:]
open(DATA,'w').write(out)
