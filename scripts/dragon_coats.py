# The dragons' other coats, painted with their bodies (scripts/blender/drake.py, dragon.py, whelp.py: `coats`), into the game.
#
#   python3 scripts/dragon_coats.py <mobs dir> [name ...]        (writes public/models/<name>.webp)
import sys
from pathlib import Path
from PIL import Image

SRC = Path(sys.argv[1]); OUT = Path(__file__).resolve().parent.parent / 'public/models'
COATS = {
    'drake-black': 'drake/Drake-black', 'g-drake_azure': 'drake/Drake-blue', 'g-epochhunter': 'drake/Drake-infinite',
    'g-emberstrife': 'drake/Drake-emberstrife', 'g-vyragosa': 'drake/Drake-vyragosa',
    'g-firemawe': 'drake/Drake-saviana', 'g-aeonus': 'dragon/Dragon-infinite', 'wyrm-black': 'dragon/Dragon',
    'g-eranikus': 'keristrasza/Keristrasza-green',
    'g-azuregos': 'malygos/Malygos-azuregos', 'g-somnus': 'keristrasza/Keristrasza-green',
    'g-drake_twilight': 'drake/Drake-twilight', 'g-whelp_twilight': 'whelp/Whelp-twilight',
    'whelp-black': 'whelp/Whelp-black', 'whelp-azure': 'whelp/Whelp-azure', 'whelp-emerald': 'whelp/Whelp-green',
    'whelp-nether': 'whelp/Whelp-nether',
}
for name, src in COATS.items():
    if sys.argv[2:] and name not in sys.argv[2:]: continue
    Image.open(SRC / f'{src}_texture.png').convert('RGB').resize((512, 512), Image.LANCZOS).save(OUT / f'{name}.webp', quality=88, method=6)
    print(name, (OUT / f'{name}.webp').stat().st_size // 1024, 'KB')
