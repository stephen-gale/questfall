#!/usr/bin/env python3
"""The coats of mobs that stand on another kind's body in one place (coats.txt; which mob, where: bodies.txt; into the game: make.py).

    node scripts/atlas.mjs <dir> wolf boar ...            (each body's own atlas out of its GLB)
    python3 scripts/campcoats/paint.py <dir> [name ...]   (writes public/models/g-<name>.webp)

A coat is its body's atlas with each of its colours (hex, before the >) turned into the picture's (after it), shading kept: a speck takes from each
in proportion to how near it is, so there's no hard edge between two."""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'rares'))
from patterns import patterned  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / 'public' / 'models'
M = np.array([[.4124564, .3575761, .1804375], [.2126729, .7151522, .0721750], [.0193339, .1191920, .9503041]]) / np.array([[.95047], [1], [1.08883]])


def lab(rgb):
    c = np.asarray(rgb, float) / 255
    c = np.where(c > .04045, ((c + .055) / 1.055) ** 2.4, c / 12.92) @ M.T
    f = np.where(c > .008856, np.cbrt(c), 7.787 * c + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def rgb(l):
    y = (l[..., 0] + 16) / 116
    f = np.stack([y + l[..., 1] / 500, y, y - l[..., 2] / 200], -1)
    c = np.where(f > .206893, f ** 3, (f - 16 / 116) / 7.787) @ np.linalg.inv(M).T
    c = np.clip(c, 0, 1)
    return (np.where(c > .0031308, 1.055 * c ** (1 / 2.4) - .055, 12.92 * c) * 255).round().astype('uint8')


hexed = lambda h: np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)])
NEAR = np.array([.45, 1, 1])


def coats():
    out = {}
    for line in (HERE / 'coats.txt').read_text().splitlines():
        if line.strip() and line[0] != '#':
            head, _, body = line.partition('|')
            name, source = head.split()[:2]
            out[name] = (source, [[hexed(x) for x in p.split('>')] for p in body.split()], head.split()[2:])
    return out


def spotted(im, atlas, name):
    """A pattern laid over it (`spots=<name>` in the coat's head: patterns.py, among the rares'; the body's atlas is taken as `tiger@`, with where each speck lies)."""
    a, old = np.asarray(im).copy(), np.asarray(Image.open(atlas).convert('RGB'), float) / 255
    v, low = old.max(-1), old.min(-1)
    s = np.where(v > 0, (v - low) / np.maximum(v, 1e-6), 0)
    r, g, b = old[..., 0], old[..., 1], old[..., 2]
    d = np.maximum(v - low, 1e-6)
    h = np.where(v == r, ((g - b) / d) % 6, np.where(v == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    a[..., :3] = patterned(a[..., :3].astype(float), (h, s, v), name, atlas.parent).clip(0, 255)
    return Image.fromarray(a, 'RGBA')


def paint(atlas, pairs):
    im = Image.open(atlas).convert('RGBA')
    if max(im.size) > 1024: im = im.resize((1024, 1024 * im.size[1] // im.size[0]), Image.LANCZOS)
    a = np.asarray(im)
    l = lab(a[..., :3])
    src, dst = (np.stack([lab(p[i]) for p in pairs]) for i in (0, 1))
    d = np.stack([(((l - s) * NEAR) ** 2).sum(-1) for s in src], -1) + 4
    w = 1 / d ** 2
    w /= w.sum(-1, keepdims=True)
    out = np.zeros_like(l)
    for i in range(len(pairs)):
        new = dst[i] + np.stack([(l[..., 0] - src[i][0]) * .95, (l[..., 1] - src[i][1]) * .35, (l[..., 2] - src[i][2]) * .35], -1)
        # A shade darkens its colour too, a light one pales it.
        k = np.clip(new[..., 0] / max(dst[i][0], 8), 0, 1.35)[..., None]
        new[..., 1:] *= np.where(k < 1, .35 + .65 * k, 1)
        out += w[..., i:i + 1] * new
    out[..., 0] = np.clip(out[..., 0], 0, 100)
    return Image.fromarray(np.dstack([rgb(out), a[..., 3]]), 'RGBA')


if __name__ == '__main__':
    where, names = Path(sys.argv[1]), sys.argv[2:]
    for n, (source, pairs, more) in coats().items():
        if names and n not in names: continue
        own = next((w[8:] for w in more if w.startswith('painted=')), None)
        im = Image.open(where / f'{own}_texture.png').convert('RGBA').resize((1024, 1024), Image.LANCZOS) if own else paint(where / f'{source}.webp', pairs)
        for w in more:
            if w.startswith('spots='): im = spotted(im, where / f'{source}.webp', w[6:])
        im.save(OUT / f'g-{n}.webp', quality=82, method=5)
