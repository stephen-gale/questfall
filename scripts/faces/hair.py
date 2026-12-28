# The hair everyone's is painted with (src/ui/faces.ts, HAIR): one tile of overlapping locks, each tapering to a point, lit
# down its middle and dark where it slips under the next. It repeats both ways; across is round the head, down is from the
# crown to the ends.
#
#   python3 scripts/faces/hair.py
#
# Writes public/models/faces/hair.webp: red how light each place is, green how high it stands (lit as relief), blue which lock.
import os
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as blur

N, S = 512, 2                                # px a side, and how much finer it's painted
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../public/models/faces/hair.webp')
rng = np.random.default_rng(11); M = N * S
V, U = np.meshgrid((np.arange(M) + 0.5) / M, (np.arange(M) + 0.5) / M, indexing='ij')
wrap = lambda d: d - np.round(d)
tone, high, tint = np.full((M, M), 0.1), np.zeros((M, M)), np.full((M, M), 0.5)
fine = blur(rng.standard_normal((M, M)), (0, 1.6), mode='wrap'); fine /= fine.std()      # (single hairs, drawn along each lock)


def lock(u0, v0, wide, long, lean, wave, k):
    """One lock laid over what's there: from (u0, v0) down, `wide` at its fullest."""
    t = (V - v0) % 1.0 / long; on = t < 1; mid = u0 + lean * t + wave * np.sin(t * 4.2 + k) * t
    half = wide * np.clip(1 - np.clip(t - 0.3, 0, 1) / 0.7, 0, 1) ** 0.75; x = wrap(U - mid) / np.maximum(half, 1e-4); on &= abs(x) < 1
    column = (np.round((x * 0.5 + 0.5) * wide * 2 * M + k * 137).astype(int)) % M; hair = fine[(k * 53) % M, column]
    body = np.sqrt(np.clip(1 - x * x, 0, 1)); ridge = np.exp(-((x + 0.22) / 0.34) ** 2)
    shine = 0.24 + 0.34 * body + 0.26 * ridge * (0.45 + 0.55 * np.sin(np.clip(t, 0, 1) * np.pi)) + 0.075 * hair * body
    edge = np.clip((1 - abs(x)) * np.maximum(half, 1e-4) * M / 2.0, 0, 1) * on * np.clip(t / 0.34, 0, 1) ** 1.5          # (soft by a pixel, its root lost in what it grows out of)
    tone[:] = tone + (shine - tone) * edge; high[:] = high + (0.25 + 0.65 * body + 0.05 * hair - high) * edge; tint[:] = tint + (rng.uniform(0.2, 0.8) - tint) * edge


# (Under, broad ones side by side; over them narrower ones, and a few stray wisps.)
k = 0
for wide, long, across, rows, stray in ((0.085, 0.95, 9, 3, 0.02), (0.06, 0.8, 9, 3, 0.05), (0.026, 0.7, 7, 3, 0.07)):
    order = [(i, r) for r in range(rows) for i in range(across)]; rng.shuffle(order)
    for i, r in order:
        k += 1; lock((i + (r % 2) * 0.5) / across + rng.normal(0, stray), r / rows + rng.uniform(0, 0.3), wide * rng.uniform(0.75, 1.2), long * rng.uniform(0.75, 1.0), rng.normal(0, 0.035), rng.normal(0, 0.014), k)
shadow = np.clip(blur(high, 7, mode='wrap') - high, 0, 1); tone -= shadow * 0.55
img = np.stack([np.clip(tone, 0, 1), np.clip(blur(high, 1.5, mode='wrap'), 0, 1), tint], -1).reshape(N, S, N, S, 3).mean((1, 3))
Image.fromarray((img * 255).round().astype('u1')).save(OUT, quality=86, method=6)
print(os.path.getsize(OUT) // 1024, 'KB; mean', img[..., 0].mean().round(3))
