#!/usr/bin/env python3
"""Coats a mob's own script painted beside its first (<form>-<name>_texture.png), made the game's: public/models/g-<name>.webp.

    python3 scripts/coats_from.py <dir the script wrote to> <form> [name ...]"""
import sys
from pathlib import Path
from PIL import Image

folder, form, only = Path(sys.argv[1]), sys.argv[2], sys.argv[3:]
for f in sorted(folder.glob(f'{form}-*_texture.png')):
    name = f.name[len(form) + 1:-len('_texture.png')]
    if only and name not in only:
        continue
    out = Path(__file__).resolve().parent.parent / 'public' / 'models' / f'g-{name}.webp'
    Image.open(f).convert('RGB').resize((1024, 1024), Image.LANCZOS).save(out, quality=78, method=6)
    print(out.name, out.stat().st_size // 1024, 'KB')
