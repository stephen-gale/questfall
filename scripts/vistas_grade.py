"""The loading screens' pictures made to look filmed (Steve 2026-12-25: "more cinematic"): soft focus nearer and further than
what's being looked at, haze with distance, light shafts, a glow round what's bright, and a film's colours.
    python3 scripts/vistas_grade.py <dir with <id>.png and <id>-far.png> <out dir> <id ...>
The vignette isn't here: it stays put on the screen while the picture drifts (index.html)."""
import sys
import numpy as np
from PIL import Image, ImageFilter

WIDE = 720


def blur(a, r):
    """An RGB picture (0 to 1) blurred, quickly: wide ones at a quarter of the size."""
    k = 4 if r > 12 else 1
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8))
    size = im.size
    if k > 1:
        im = im.resize((size[0] // k, size[1] // k), Image.BILINEAR)
    im = im.filter(ImageFilter.GaussianBlur(r / k))
    return np.asarray(im.resize(size, Image.BICUBIC) if k > 1 else im, np.float32) / 255


def step(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def grade(src, out, k):
    im = Image.open(f'{src}/{k}.png').convert('RGB')
    size = (WIDE, round(im.height * WIDE / im.width))
    a = np.asarray(im.resize(size, Image.LANCZOS), np.float32) / 255
    far = np.asarray(Image.open(f'{src}/{k}-far.png').convert('L').resize(size, Image.BILINEAR), np.float32) / 255
    far = far ** 2 * 80  # (metres)
    h, w = far.shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    # What's being looked at: the middle of the picture, whatever's there that isn't sky.
    mid = far[int(h * .4):int(h * .62), int(w * .3):int(w * .7)]
    mid = mid[mid < 60]
    at = float(np.percentile(mid, 22)) if mid.size > 200 else 25.
    sky = step(70, 79, far)[..., None]

    # Soft focus.
    near = step(.55, .22, far / at)[..., None]
    off = step(1.5, 3.2, far / at)[..., None]
    near = blur(np.repeat(near, 3, 2), 5)
    a = a * (1 - near) + blur(a, 7) * near
    a = a * (1 - off * .8) + blur(a, 2.6) * off * .8

    # Haze: the colour of the air low in the sky, thicker with distance and lying low.
    row = int(h * .5)
    air = a[row - 60:row + 20][far[row - 60:row + 20] > 60]
    air = np.median(air, 0) if air.size > 300 else blur(a, 60)[row, w // 2]
    dark = float(air.mean()) < .16
    glow = blur(a, 70)
    if dark:  # (a hall: lit air rising off what's in it)
        air = np.clip(glow[int(h * .55), w // 2] * 1.5 + .02, 0, 1)
    low = np.exp(-((y / h - .56) / (.2 if dark else .15)) ** 2)[..., None]
    thick = np.clip(step(at * .8, at + 45, far)[..., None] * (.12 if dark else .30) + low * step(at * .9, at + 14, far)[..., None] * (.42 if dark else .26), 0, .62)
    a = a * (1 - thick) + np.clip(air * (1.25 if dark else 1.08), 0, 1) * thick

    # Light shafts, from high on the left, behind what stands near.
    ang = np.arctan2(x - w * .02, y + h * .28)
    ray = .5 + .5 * np.sin(ang * 23 + 1.2) * np.sin(ang * 9.1 + .4) * (.7 + .3 * np.sin(ang * 41))
    ray = ray ** 2.2 * step(1.15, .1, y / h) * step(at * .35, at * 1.2, far)
    warm = np.array([1., .9, .7]) * .5 + np.clip(air / max(float(air.max()), .05), 0, 1) * .5
    a = 1 - (1 - a) * (1 - ray[..., None] * warm * (.09 if dark else .15))

    # Glow round what's bright, and a wide one that lights the air.
    lum = a.max(2, keepdims=True)
    hot = a * step(.62, .98, lum)
    hot = hot * (1 - sky * .6)
    a = 1 - (1 - a) * (1 - blur(hot, 9) * .08) * (1 - blur(hot, 38) * .08)
    if dark:
        a = 1 - (1 - a) * (1 - glow * .06)

    # A film's colours: deeper shadows leaning blue-green, warm lights, a little less colour, more contrast.
    lum = (a @ np.array([.3, .59, .11], np.float32))[..., None]
    a = lum + (a - lum) * .92
    a = np.clip(a, 0, 1)
    a = a * .35 + (a * a * (3 - 2 * a)) * .65
    a = a + (1 - lum) ** 2 * np.array([-.022, .004, .028]) + lum ** 1.5 * np.array([.035, .012, -.035])
    # Darker towards the bottom, where the name goes and there's only ground, and at the very top.
    a = a * (1 - .5 * step(.68, 1.02, y / h) - .22 * step(.22, -.02, y / h))[..., None]
    # A touch of grain, so that skies don't band.
    a = a + np.random.default_rng(7).normal(0, .007, (h, w, 1))
    Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).save(f'{out}/{k}.webp', quality=66, method=6)


if __name__ == '__main__':
    for k in sys.argv[3:]:
        grade(sys.argv[1], sys.argv[2], k)
