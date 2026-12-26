# The backdrop as filmed (kit.shoot) made into a picture: a painted sky behind it, the air between, shafts of light, bloom and a grade.
# Beside it a small map for what lives in it (src/ui/charStage.ts): red how far off, green how much of the light is lamps', blue what sways
# (above half) or ripples (below).
import numpy as np
import OpenEXR
from PIL import Image


def load(path):
    ch = {n: c.pixels.astype(np.float32) for p in OpenEXR.File(path, separate_channels=True).parts for n, c in p.channels.items()}
    pick = lambda name, cs: np.stack([ch[f'ViewLayer.{name}.{c}'] for c in cs], -1)
    return pick('Combined', 'RGBA'), ch['ViewLayer.Mist.Z'], pick('Combined_lamps', 'RGB'), pick('move', 'RG')


def blur(a, s):
    """A wide soft blur, done small."""
    h, w = a.shape[:2]
    k = max(1, int(s / 3))
    if k > 1:
        H, W = h // k * k, w // k * k
        b = a[:H, :W].reshape(H // k, k, W // k, k, -1).mean((1, 3))
    else:
        b = a.reshape(h, w, -1)
    sg = s / k
    r = int(sg * 3) + 1
    g = np.exp(-(np.arange(-r, r + 1) ** 2) / (2 * sg * sg))
    g /= g.sum()
    for ax in (0, 1):
        p = np.pad(b, [(r, r) if i == ax else (0, 0) for i in range(3)], mode='edge')
        b = sum(gg * np.take(p, np.arange(i, i + b.shape[ax]), ax) for i, gg in enumerate(g))
    if k > 1:
        b = up(b, h, w)
    return b.reshape(a.shape)


def up(b, h, w):
    ys, xs = np.clip((np.arange(h) + .5) * b.shape[0] / h - .5, 0, b.shape[0] - 1), np.clip((np.arange(w) + .5) * b.shape[1] / w - .5, 0, b.shape[1] - 1)
    y0, x0 = ys.astype(int), xs.astype(int)
    y1, x1 = np.minimum(y0 + 1, b.shape[0] - 1), np.minimum(x0 + 1, b.shape[1] - 1)
    fy, fx = (ys - y0)[:, None, None], (xs - x0)[None, :, None]
    return (b[y0][:, x0] * (1 - fx) + b[y0][:, x1] * fx) * (1 - fy) + (b[y1][:, x0] * (1 - fx) + b[y1][:, x1] * fx) * fy


def noise(h, w, sy, sx, octaves=5, seed=1, gain=0.52):
    rng = np.random.default_rng(seed)
    out, amp, tot = np.zeros((h, w), np.float32), 1, 0
    for o in range(octaves):
        gy, gx = max(2, int(h / sy * 2 ** o)) + 2, max(2, int(w / sx * 2 ** o)) + 2
        g = rng.random((gy, gx, 1)).astype(np.float32)
        ys, xs = np.linspace(0, gy - 1.001, h), np.linspace(0, gx - 1.001, w)
        y0, x0 = ys.astype(int), xs.astype(int)
        s = lambda t: t * t * (3 - 2 * t)
        fy, fx = s(ys - y0)[:, None], s(xs - x0)[None]
        a = g[..., 0]
        out += amp * ((a[y0][:, x0] * (1 - fx) + a[y0][:, x0 + 1] * fx) * (1 - fy) + (a[y0 + 1][:, x0] * (1 - fx) + a[y0 + 1][:, x0 + 1] * fx) * fy)
        tot += amp
        amp *= gain
    return out / tot


L = lambda c: np.array(c, np.float32)


def sky(h, w, k):
    """top, mid, low: its colours; clouds: how much is covered, lit and shaded in what colours; light: where the sun or moon is (share of the
    picture across and down) and its colour; disc: how big it's seen; stars."""
    y = np.linspace(0, 1, h)[:, None, None] / k.get('horizon', 0.5)
    y = np.clip(y, 0, 1)
    top, mid, low = L(k['top']), L(k['mid']), L(k['low'])
    m = k.get('at', 0.55)
    s = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
    out = np.where(y < m, top + (mid - top) * s(y / m), mid + (low - mid) * s((y - m) / (1 - m))) * np.ones((h, w, 3), np.float32)
    lx, ly = k['light']
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.hypot(xx / w - lx, (yy / h - ly) * h / w)
    if k.get('stars'):
        rng = np.random.default_rng(4)
        st = np.zeros((h, w), np.float32)
        n = k['stars']
        sy, sx = (rng.random(n) ** 1.4 * h * .5).astype(int), rng.integers(1, w - 1, n)
        st[sy, sx] = rng.random(n) ** 4 * 6 + .3
        out += (st + blur(st[..., None], 1.6)[..., 0] * 5)[..., None] * L((.8, .9, 1.1)) * .5
    out += L(k['shine'])[None, None] * (np.exp(-d / k.get('halo', 0.22)) * k.get('halo_k', 1.0))[..., None]
    if k.get('disc'):
        e = np.clip((k['disc'] - d) * w / 2.5, 0, 1)
        face = 1 - .22 * noise(h, w, h * k['disc'] * .5, w * k['disc'] * .8, 3, 9)
        out = out * (1 - e[..., None]) + (L(k['disc_c']) * face[..., None]) * e[..., None]
    if k.get('cover'):
        # Clouds in two layers, stretched towards the horizon, their edge towards the sun bright, their bellies in shade.
        for i, (big, amount, seed) in enumerate(k.get('layers', ((0.55, 1.0, 11), (0.24, 0.8, 23)))):
            seed += k.get('seed', 0)
            m = int(w * .03)
            g = noise(h + 2 * m, w + 2 * m, h * big * .36, w * big * .95, 6, seed)
            dx, dy = int(w * .024 * (1 if lx > .5 else -1)), -int(h * .014)
            f = g[m:m + h, m:m + w]
            lit = np.clip((f - g[m + dy:m + dy + h, m + dx:m + dx + w]) * 6 + .4, 0, 1)
            c0 = 1 - k['cover'] * amount
            a = np.clip((f - (c0 * .5 + .27)) / .15, 0, 1)
            a = a * a * (3 - 2 * a) * k.get('thick', .9)
            near = np.exp(-d / .5)[..., None]
            col = L(k['shade']) * (1 - lit[..., None]) + L(k['bright']) * lit[..., None] * (1 + near * k.get('rim', .9))
            fade = np.clip(1.15 - np.clip(y, 0, 1) ** 3, 0, 1)
            out = out * (1 - a[..., None] * fade) + col * a[..., None] * fade
    return out


def shafts(img, mask, at, strength, colour, length=0.8, steps=40):
    """Shafts of light: what's bright by the sun drawn out away from it."""
    h, w = img.shape[:2]
    q = 4
    m = mask[: h // q * q, : w // q * q].reshape(h // q, q, w // q, q).mean((1, 3))
    H, W = m.shape
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sx, sy = at[0] * W, at[1] * H
    acc = np.zeros_like(m)
    for i in range(steps):
        t = 1 - length * i / steps
        X, Y = np.clip(sx + (xx - sx) * t, 0, W - 1).astype(int), np.clip(sy + (yy - sy) * t, 0, H - 1).astype(int)
        acc += m[Y, X] * (1 - i / steps) ** 1.2
    acc /= steps * .45
    acc = blur(acc[..., None], 3)
    return img + up(acc, h, w) * L(colour) * strength


def tone(x):
    # (A filmic curve that keeps its colours: the game's own is ACES.)
    a, b, c, d, e = 2.51, 0.03, 2.43, 0.59, 0.14
    x = np.maximum(x, 0) * 0.72
    return np.clip((x * (a * x + b)) / (x * (c * x + d) + e), 0, 1)


def make(exr, out, k, quality=82):
    rgba, mist, lamps, move = load(exr)
    h, w = mist.shape
    alpha = np.clip(rgba[..., 3:], 0, 1)
    sk = sky(h, w, k['sky'])
    far = np.clip(mist[..., None], 0, 1)
    # The air: things fade into its colour, warmer by the sun.
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    lx, ly = k['sky']['light']
    near = np.exp(-np.hypot(xx / w - lx, (yy / h - ly) * h / w) / .55)[..., None]
    air = L(k['air']) * (1 - near) + L(k.get('air_sun', k['air'])) * near
    a = 1 - np.exp(-far * k.get('thick', 3.0))
    a *= k.get('most', 1.0)
    rgb = rgba[..., :3] / np.maximum(alpha, 1e-4)
    rgb = rgb * (1 - a) + air * a
    img = rgb * alpha + sk * (1 - alpha)
    if k.get('shafts'):
        lum = sk.mean(-1) * (1 - alpha[..., 0])
        img = shafts(img, np.minimum(lum, 3) * np.exp(-np.hypot(xx / w - lx, (yy / h - ly) * h / w) / .35), (lx, ly), k['shafts'], k.get('shaft_c', k['sky']['shine']))
    bright = np.maximum(img - k.get('bloom_from', .9), 0)
    img = img + blur(np.minimum(bright, 6), w * .008) * .35 * k.get('bloom', 1) + blur(np.minimum(bright, 6), w * .035) * .3 * k.get('bloom', 1)
    img = tone(img * k.get('expose', 1.0))
    # The grade: shadows and lights each given their colour, a little more colour, the corners held back.
    lum = img.mean(-1, keepdims=True)
    img = img * (1 + (L(k.get('lights', (1, 1, 1))) - 1) * lum) + (L(k.get('shadows', (0, 0, 0)))) * (1 - lum) ** 3
    img = np.clip(lum + (img - lum) * k.get('colour', 1.12), 0, 1)
    v = np.hypot((xx / w - .5) / .5, (yy / h - .46) / .62)
    img *= (1 - np.clip(v - .55, 0, 1) ** 1.6 * k.get('corners', .55))[..., None]
    s = np.where(img <= .0031308, img * 12.92, 1.055 * np.maximum(img, 1e-6) ** (1 / 2.4) - .055)
    s += np.random.default_rng(0).normal(0, .0035, (h, w, 1))
    Image.fromarray((np.clip(s, 0, 1) * 255 + .5).astype(np.uint8)).save(out + '.webp', quality=quality, method=6)
    share = lamps.sum(-1) / np.maximum(rgba[..., :3].sum(-1), 1e-3)
    q = 5
    small = lambda z: z[: h // q * q, : w // q * q].reshape(h // q, q, w // q, q).mean((1, 3))
    sway, wet = small(np.clip(move[..., 0], 0, 1)), small(np.clip(move[..., 1], 0, 1))
    mp = np.stack([small(np.where(alpha[..., 0] > .5, far[..., 0], 1)), blur(small(np.clip(share, 0, 1))[..., None], 2)[..., 0], np.where(sway >= wet, .5 + sway * .5, .5 - wet * .5)], -1)
    Image.fromarray((np.clip(mp, 0, 1) * 255 + .5).astype(np.uint8)).save(out + '-map.webp', quality=80, method=6)
