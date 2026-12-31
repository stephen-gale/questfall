"""Moulds bosses (mould.py, boss_*.py).   python make.py <out dir> [--quick] <boss ...>, then node scripts/bosses/pack.mjs <out dir>"""
import sys,os,glob,importlib,json,fcntl
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import mould
A=[a for a in sys.argv[1:] if a[0]!='-']
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'boss_*.py'))):
    try:importlib.import_module(os.path.basename(f)[:-3])
    except Exception as e:print('!!',os.path.basename(f),repr(e))
for n in A[1:]:
    m=mould.BOSSES[n]();m.build(A[0],quick='--quick' in sys.argv);miss=set(mould.WHO[n])-set(m.coats)
    if miss:print('!! no coat for',*miss)
    p=os.path.join(mould.ROOT,'src/ui/moulded.json')  # (who has which body: models.ts)
    with open('/tmp/moulded.lock','w') as k:
        fcntl.flock(k,fcntl.LOCK_EX);d=json.load(open(p));e=dict(sorted({**d,**{i:n for i in mould.WHO[n]}}.items()))
        if e!=d:open(p+'.new','w').write('{\n'+',\n'.join(f'  "{a}": "{b}"' for a,b in e.items())+'\n}\n');os.replace(p+'.new',p)
