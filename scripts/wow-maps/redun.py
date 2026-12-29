"""Dungeons and raids laid out again from dungeons.txt (and their traced maps, trace.py), put straight into the packed maps: nothing else
moves. Bosses and rooms' mobs stand where spots.txt has WoW's; no spawn tables are needed.
    WOW_SET=<none|raids|outland|northrend> python3 redun.py [zone ...]
Wants $WOW_MAPS/types.json and markr.json (dump.ts)."""
from paths import W,HERE,SET
import json,os,pickle,re,sys
for f,e in(('rect.pkl',{}),('d.pkl',dict(zs={},zn={},un={},ob={}))):
    if not os.path.exists(W+f):pickle.dump(e,open(W+f,'wb')) # (the outdoor zones' own, not wanted here)
from pack import ID,zone
from dun import DUN,builddun
F=HERE+'../../src/engine/maps/%s.ts'%(SET or 'data')
LAID=json.load(open(HERE+'laid.json')) if os.path.exists(HERE+'laid.json') else {} # (how each plan's units fall on its cells: (u - x0) * S + 14)
def splice(names,check=False):
    out=open(F).read()
    for k in names:
        builddun(k);o=zone(k);zid=ID.get(k,k) if not SET else k
        at=re.search(r"^  '?%s'?: \{\n"%re.escape(zid),out,re.M);end=out.index('\n  },',at.end());old=out[at.end():end]
        z=json.load(open(W+'zones/%s.json'%k));LAID[zid]=[round(z['S'],4),*(round(v,3) for v in z['g0'])]
        far=re.search(r'^    continent: .*\n    at: .*,$|^    at: .*\n    continent: .*,$',old,re.M)
        new='\n'.join('    %s: %s,'%(a,json.dumps(o[a],ensure_ascii=False,separators=(',',':'))) for a in o)
        if far:new+='\n'+far.group(0)
        if check:
            a,b=old.split('\n'),new.split('\n');print(zid,'same' if a==b else 'differs: '+' '.join(sorted({x.split(':')[0].strip() for x in set(a)^set(b)})))
        out=out[:at.end()]+new+out[end:]
    if not check:
        open(F,'w').write(out);open(HERE+'laid.json','w').write('{\n'+',\n'.join('"%s": %s'%(a,json.dumps(LAID[a])) for a in sorted(LAID))+'\n}\n')
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if x[0]!='-'];splice(a or list(DUN),'--check' in sys.argv)
