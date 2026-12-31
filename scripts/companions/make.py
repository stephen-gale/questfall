"""Makes the companions' bodies and coats (petkit.py, pets_*.py).   python3 make.py <out dir> [--quick] [body ...], then node scripts/companions/pack.mjs <out dir>"""
import sys,os,glob,importlib
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import petkit
A=[a for a in sys.argv[1:] if a[0]!='-'];OUT=A[0];only=A[1:]
errs={}
for f in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'pets_*.py'))):
    try:importlib.import_module(os.path.basename(f)[:-3])
    except Exception as e:errs[os.path.basename(f)]=e  # (another's half-written file)
def one(n):petkit.PETS[n]().build(OUT,quick='--quick' in sys.argv)
if __name__=='__main__':
    for f,e in errs.items():print('!!',f,repr(e))
    miss=[n for n in only if n not in petkit.PETS]
    if miss:sys.exit(f'no body called {miss}')
    names=only or list(petkit.PETS)
    if len(names)==1:one(names[0])
    else:
        with Pool(min(4,len(names))) as p:p.map(one,names,1)
