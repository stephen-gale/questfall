#!/usr/bin/env python3
"""The worn grey stone behind what's not yet collected (Collections): src/ui/img/locked.webp, tiling. python3 scripts/locked_tile.py"""
import numpy as np
from PIL import Image
N = 256
rng = np.random.default_rng(7)
f = np.fft.fftfreq(N) * N
fx, fy = np.meshgrid(f, f)

def noise(power, low, stretch=1.0):
    """Tiling noise: rougher the smaller `power`, nothing broader than `low` waves a tile, drawn out sideways by `stretch`."""
    r = np.hypot(fx * stretch, fy)
    amp = np.where(r >= low, 1 / np.maximum(r, 1) ** power, 0)
    n = np.fft.ifft2(np.fft.fft2(rng.standard_normal((N, N))) * amp).real
    return n / n.std()

height = noise(1.7, 3) + 0.25 * noise(0.8, 12)
lit = (np.roll(height, 1, 0) - np.roll(height, -1, 0)) + (np.roll(height, 1, 1) - np.roll(height, -1, 1))  # lit from the top left
g = 146 + 7 * noise(2.0, 2) - 8 * lit / lit.std() + 3 * noise(0.6, 10, 6)
rgb = np.stack([g * 0.985, g, g * 1.03], -1).clip(0, 255).astype(np.uint8)
Image.fromarray(rgb).save('src/ui/img/locked.webp', quality=72, method=6)
