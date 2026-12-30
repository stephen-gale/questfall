"""Paints the game's icons (abilities.py: the buttons; talents.py: the talents; extras.py: pets; junk.py: grey junk; mapmarks.py: the zone map; bags.py: the bags; classes.py: the classes' emblems) into public/.

    python3 scripts/icons/paint.py [name ...]      # all of them if none is named, about half a minute
    OUT=dir SIZE=n python3 scripts/icons/paint.py  # to look at, as PNGs

Needs numpy, scipy and Pillow. A recipe that shows one of the game's models uses its cast (cast.py, casts/)."""
import os, sys
from multiprocessing import Pool
os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')
from PIL import Image
import abilities, bags, classes, extras, junk, mapmarks, talents

ICONS = {**{f'abilities/{k}': f for k, f in abilities.ICONS.items()}, **talents.ICONS, **extras.ICONS, **{f'junk/{k}': f for k, f in junk.JUNKS.items()}, **mapmarks.ICONS, **bags.ICONS, **classes.ICONS}
PUBLIC = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'public')


def paint(name):
    im = Image.fromarray(ICONS[name]().done()); out = os.environ.get('OUT'); n = int(os.environ.get('SIZE', 192 if name.startswith(('bags/', 'classes/')) else 128)); im = im.resize((n, n), Image.LANCZOS)
    if out: im.save(f"{out}/{name.replace('/', '-')}.png")
    else:
        p = os.path.join(PUBLIC, name + '.webp'); os.makedirs(os.path.dirname(p), exist_ok=True); im.save(p, quality=88, method=6)


if __name__ == '__main__':
    ask = sys.argv[1:]; names = [k for k in ICONS if not ask or k in ask or k.split('/')[1] in ask or k.split('/')[0] in ask]
    with Pool(min(4, os.cpu_count() or 1)) as pool: pool.map(paint, names, 2)
    print(len(names), 'painted')
