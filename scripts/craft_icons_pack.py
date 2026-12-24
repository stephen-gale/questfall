"""Lays professions' icons (scripts/blender/craft_icons.py) on a dark ground glowing their own colour, dabbed smooth as paint, and
ships them as 128 px webp to public/crafts/:  python3 scripts/craft_icons_pack.py <rendered dir>"""
import glob, os, sys
from PIL import Image, ImageFilter
N = 320
ramp = Image.radial_gradient('L').resize((N, N))  # (dark in the middle, light at the corners)
for f in sorted(glob.glob(f'{sys.argv[1]}/*.png')):
    im = Image.open(f).convert('RGBA'); a = im.getchannel('A'); im.putalpha(a.filter(ImageFilter.GaussianBlur(0.8)))
    # (Its own colour: the average of what's bright in it.)
    small = [p for p in im.resize((40, 40)).getdata() if p[3] > 200] or [(120, 120, 120, 255)]
    small.sort(key=lambda p: max(p[:3]) - min(p[:3])); top = small[len(small) // 2:]; c = [sum(p[k] for p in top) / len(top) for k in range(3)]
    glow = Image.new('RGB', (N, N), tuple(int(12 + x * 0.52) for x in c)); base = Image.composite(Image.new('RGB', (N, N), (12, 10, 14)), glow, ramp.point(lambda v: min(255, int(v * 1.25))))
    halo = Image.new('RGB', (N, N), tuple(int(min(255, x * 1.05 + 20)) for x in c)); base.paste(halo, mask=a.filter(ImageFilter.GaussianBlur(16)).point(lambda v: int(v * 0.42)))
    paint = im.convert('RGB').filter(ImageFilter.ModeFilter(5)); base.paste(Image.blend(im.convert('RGB'), paint, 0.65), mask=im.getchannel('A'))
    os.makedirs('public/crafts', exist_ok=True); base.resize((128, 128), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1, 60, 2)).save(f'public/crafts/{os.path.basename(f)[:-4]}.webp', quality=88)
