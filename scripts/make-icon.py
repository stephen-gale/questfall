# Makes public/icons/* and public/logo.webp: a quest scroll with the gold "!" before a blue-roofed village (Steve's pick,
# 2026-12-23). Its two layers, art/icon-scroll.png and art/icon-village.png, are rendered by scripts/blender/app_icon.py;
# this adds the sky, the blur, the shadow and the glow.
# Run from the repo root: python3 scripts/make-icon.py (needs numpy and Pillow)
# A new picture needs new file names (and in index.html, the manifest and sw.js): an installed app's icon is only looked at
# again when its address changes.
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter

N, Q = 1024, 256  # the picture, and the size soft things are worked out at
yy, xx = np.mgrid[0:Q, 0:Q].astype(np.float32) / Q


def rgb(h): return [int(h[i:i + 2], 16) for i in (1, 3, 5)]
def full(a): return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).resize((N, N), Image.BICUBIC)
def layer(name): return Image.open(f'art/icon-{name}.png').convert('RGBA').resize((N, N), Image.LANCZOS)
def quarter(im, blur): return im.resize((Q, Q), Image.BOX).filter(ImageFilter.GaussianBlur(blur))


def clouds(seed=12):
    rnd = np.random.default_rng(seed); a = np.zeros((Q, Q), np.float32); amp = 1.0
    for o in range(5):
        n = 3 * 2 ** o; g = (rnd.random((int(n * 2.4), n)) * 255).astype(np.uint8)
        a += np.asarray(Image.fromarray(g).resize((Q, Q), Image.BICUBIC), np.float32) * amp; amp *= 0.55
    a = (a - a.min()) / (a.max() - a.min())
    return np.clip((a - 0.52) / 0.25, 0, 1)


def sky():
    v = np.clip(yy / 0.52, 0, 1); c = np.array([rgb('#2f7fd0'), rgb('#7cc0ee'), rgb('#ffeec0')], np.float32)
    s = np.stack([np.interp(v, [0, 0.55, 1], c[:, k]) for k in range(3)], -1)
    cl = (clouds() * 0.75 * (1 - abs(v - 0.6)))[..., None]
    return full(s * (1 - cl) + np.array(rgb('#fff8ea'), np.float32) * cl)


def picture(size=1.0):
    """The whole icon, the scroll at `size` of its full one."""
    im = sky(); far = layer('village'); im.paste(far, (0, 0), far)
    w = N / 1.2; x, y = (N - w) / 2, (N - w) * 0.3
    im = im.resize((N, N), Image.LANCZOS, box=(x, y, x + w, y + w)).filter(ImageFilter.GaussianBlur(6))
    glow = np.clip(1 - np.hypot(xx - 0.5, yy - 0.45) / 0.62, 0, 1) ** 1.6 * 0.45
    im = ImageChops.screen(im, full(np.stack([glow * c for c in rgb('#ffe6a0')], -1)))
    near = Image.new('RGBA', (N, N)); k = round(N * size); near.paste(layer('scroll').resize((k, k), Image.LANCZOS), ((N - k) // 2, (N - k) // 2))
    shade = quarter(near.getchannel('A'), 6).resize((N, N), Image.BICUBIC).point(lambda p: p // 2)
    im.paste((40, 22, 10), (6, 14), shade); im.paste(near, (0, 0), near)
    im = ImageChops.multiply(im, full(np.stack([(1 - 0.38 * np.clip(np.hypot(xx - 0.5, yy - 0.48) / 0.72, 0, 1) ** 2.4) * 255] * 3, -1)))
    s = np.asarray(im.resize((Q, Q), Image.BOX), np.float32); hot = Image.fromarray((s * np.clip((s.max(-1, keepdims=True) - 232) / 23, 0, 1)).astype(np.uint8))
    halo = ImageChops.screen(hot.filter(ImageFilter.GaussianBlur(4)), hot.filter(ImageFilter.GaussianBlur(16)))
    im = ImageChops.screen(im, ImageEnhance.Brightness(halo).enhance(0.35).resize((N, N), Image.BICUBIC))
    return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(1.07)).enhance(1.06)


def rounded(im, size):
    mask = Image.new('L', (N * 2, N * 2), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, N * 2 - 1, N * 2 - 1], N * 0.44, fill=255)
    out = im.convert('RGBA'); out.putalpha(mask.resize((N, N), Image.LANCZOS))
    return out.resize((size, size), Image.LANCZOS)


WHOLE = picture()
SAFE = picture(0.82)  # the phone crops this one to its own shape, so the scroll keeps clear of the edges
rounded(WHOLE, 192).save('public/icons/scroll-icon-192.png')
rounded(WHOLE, 512).save('public/icons/scroll-icon-512.png')
SAFE.resize((512, 512), Image.LANCZOS).save('public/icons/scroll-maskable-512.png')
WHOLE.resize((180, 180), Image.LANCZOS).save('public/icons/scroll-apple-touch-icon.png')
rounded(WHOLE, 360).save('public/logo.webp', quality=88)
print('icons and logo written')
