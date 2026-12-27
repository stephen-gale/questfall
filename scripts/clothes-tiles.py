#!/usr/bin/env python3
"""The plain clothes a character starts in (src/ui/clothes.ts), painted: greys laid over each stuff's own colour, mid-grey
leaving it as it is. Our own, no pictures of anyone's.
  cut.webp    how the clothes hang, wrapped once round each part (across: round it, its middle the front; up: along it):
              the body (hem, belt, neck), a sleeve (shoulder, elbow, wrist), a leg (sole, ankle, knee, hip)
  stuff.webp  what they're made of, repeating: woven wool, leather, wear and dirt
  python3 scripts/clothes-tiles.py [out dir]"""
import sys
import numpy as np
from PIL import Image, ImageFilter
OUT = sys.argv[1] if len(sys.argv) > 1 else 'public/clothes'
S = 512
rng = np.random.default_rng(12)
Y, X = np.mgrid[0:S, 0:S].astype(np.float32)  # (rows run up the body: turned over as it's saved)

def blur(a, r):
    """Blurred, wrapping both ways."""
    f = np.fft.rfft2(a); fy = np.fft.fftfreq(S)[:, None]; fx = np.fft.rfftfreq(S)[None]
    return np.fft.irfft2(f * np.exp(-2 * (np.pi * r) ** 2 * (fx * fx + fy * fy)), (S, S)).astype(np.float32)
def noise(rx, ry=None):
    """Soft noise, features about rx by ry px, from -1 to 1."""
    ry = ry or rx; f = np.fft.rfft2(rng.standard_normal((S, S))); fy = np.fft.fftfreq(S)[:, None]; fx = np.fft.rfftfreq(S)[None]
    n = np.fft.irfft2(f * np.exp(-2 * np.pi ** 2 * ((fx * rx) ** 2 + (fy * ry) ** 2)), (S, S)); return (n / (np.abs(n).max() + 1e-6)).astype(np.float32)

H = S // 2; HY, HX = np.mgrid[0:H, 0:H].astype(np.float32) * 2  # (folds are broad: drawn at half the size)
def big(h): return np.asarray(Image.fromarray(h).resize((S, S), Image.BICUBIC), np.float32).copy()
def fold(h, pts, wide, high):
    """A fold laid on a height map along a curve (fractions across and up), sharp on its lower side and soft on its upper, dying away at both ends."""
    p = np.array(pts, np.float32); t = np.linspace(0, 1, 40)[:, None]
    a, b, c = p if len(p) == 3 else (p[0], (p[0] + p[1]) / 2, p[1])
    line = ((1 - t) ** 2 * a + 2 * t * (1 - t) * b + t * t * c) * S
    best = np.full((H, H), 1e9, np.float32); along = np.zeros((H, H), np.float32); side = np.zeros((H, H), np.float32)
    for i in range(len(line) - 1):
        d = line[i + 1] - line[i]; L = float(d @ d) + 1e-6
        dx = (HX - line[i][0] + S / 2) % S - S / 2; dy = HY - line[i][1]
        k = np.clip((dx * d[0] + dy * d[1]) / L, 0, 1); ex, ey = dx - k * d[0], dy - k * d[1]; q = ex * ex + ey * ey
        m = q < best; best[m] = q[m]; along[m] = ((i + k) / (len(line) - 1))[m]; side[m] = np.sign(d[0] * dy - d[1] * dx)[m]
    swell = np.clip(np.sin(np.pi * np.clip(along, 0, 1)), 0, 1)
    r = np.sqrt(best) / (wide * S * np.where(side > 0, 1.8, 0.9) * (0.35 + 0.65 * swell))
    h += high * np.exp(-r * r * 2) * swell ** 1.6

def lit(h, k=1.0, cavity=0.05):
    """A height map as a painter would: lit from above and a little to the left, its hollows dark and its ridges caught."""
    up = np.roll(h, -1, 0) - np.roll(h, 1, 0); right = np.roll(h, -1, 1) - np.roll(h, 1, 1)
    return -(up * 0.9 - right * 0.0 + right * 0.45) * k + (h - blur(h, 7)) * cavity * k

def stitches(d, line, wide=1.6, long=9, gap=5, up=False, dark=0.16, light=0.2):
    """A row of stitches on a seam (a line's place at each pixel, and which way it runs), sunk in the cloth, the thread catching the light."""
    q = np.abs(line); d -= dark * np.exp(-(q / 3.2) ** 2)
    on = ((Y if up else X) % (long + gap)) < long
    d[on] += (light * np.exp(-(q / wide) ** 2))[on]
def seam(d, line, deep=0.2):
    d -= deep * np.exp(-(line / 1.5) ** 2); d += deep * 0.45 * np.exp(-((line - 3.5) / 1.8) ** 2)
def wrapx(x0): return (X - x0 * S + S / 2) % S - S / 2

def body():
    BELT, h = 0.3, np.zeros((H, H), np.float32)
    # (pulled in by the belt: gathers above it and pleats below; drawn from under each arm down across the chest and back; sagging above the belt)
    for u in np.arange(0, 1, 1 / 15):
        u += rng.uniform(-0.025, 0.025); fold(h, [(u, BELT + 0.02), (u + rng.uniform(-0.02, 0.02), BELT + 0.12), (u + rng.uniform(-0.05, 0.05), BELT + rng.uniform(0.16, 0.34))], rng.uniform(0.012, 0.022), rng.uniform(5, 9))
        fold(h, [(u + 0.02, BELT - 0.03), (u + 0.02, 0.12), (u + rng.uniform(-0.01, 0.05), -0.04)], rng.uniform(0.014, 0.024), rng.uniform(5, 9))
    for side in (0.25, 0.75):
        for s in (-1, 1):
            for k in range(4): fold(h, [(side + s * 0.04, 0.86 - k * 0.055), (side + s * 0.1, 0.76 - k * 0.07), (side + s * rng.uniform(0.15, 0.22), 0.72 - k * 0.09)], rng.uniform(0.012, 0.02), rng.uniform(6, 11) * (1 - k * 0.12))
    for u in (0.4, 0.62, 0.05, 0.9): fold(h, [(u - 0.09, 0.47 + rng.uniform(-0.03, 0.03)), (u, 0.42), (u + 0.09, 0.48 + rng.uniform(-0.03, 0.03))], 0.014, 8)
    h = big(h) + noise(26, 40) * 7; d = 0.5 + lit(h, 0.34)
    for u in (0.25, 0.75): seam(d, wrapx(u) + np.sin(Y / 40) * 1.5)
    stitches(d, Y - 0.045 * S); seam(d, Y - 0.02 * S, 0.1)
    # (mended: a patch low on the right of the chest, sewn on by hand)
    px, py, pw, ph = 0.385 * S, 0.56 * S, 24, 27; ax, ay = np.abs(X - px + (Y - py) * 0.12) - pw, np.abs(Y - py - (X - px) * 0.08) - ph; e = np.maximum(ax, ay)
    d[e < 0] = d[e < 0] * 0.6 + 0.4 * 0.62; d -= 0.24 * np.exp(-(np.maximum(e, 0) / 3) ** 2) * (e >= 0)
    for i in range(-2, 3):
        for sx, sy, w, l in ((px + i * 11, py + ph, 1.6, 6), (px + i * 11, py - ph, 1.6, 6), (px + pw, py + i * 12, 6, 1.6), (px - pw, py + i * 12, 6, 1.6)):
            d += 0.3 * np.exp(-((X - sx) / w) ** 4 - ((Y - sy) / l) ** 4)
    return d - 0.13 * np.exp(-((Y / S - BELT) / 0.06) ** 2) - 0.1 * np.clip(0.12 - Y / S, 0, 1) / 0.12

def sleeve():
    h = np.zeros((H, H), np.float32); at = lambda t: t / 1.3  # (a hand's length past the wrist)
    for k in range(15): # (bunched at the elbow, slacker towards the shoulder and the cuff)
        t = [0.5, 0.42, 0.58, 0.34, 0.66, 0.24, 0.74, 0.5, 0.46, 0.56, 0.12, 0.84, 0.9, 0.38, 0.62][k]; u = rng.uniform(0, 1); w = rng.uniform(0.12, 0.24); lean = rng.uniform(-0.07, 0.07)
        fold(h, [(u - w, at(t - lean)), (u, at(t) - 0.03), (u + w, at(t + lean))], rng.uniform(0.012, 0.022), rng.uniform(7, 12))
    h = big(h) + noise(40, 26) * 7; d = 0.5 + lit(h, 0.34); seam(d, wrapx(0.0))
    stitches(d, Y - at(0.955) * S); seam(d, Y - at(0.985) * S, 0.14); return d

def leg():
    h = np.zeros((H, H), np.float32) # (sole 0, ankle 0.2, knee 0.55, hip 1)
    for t, n in ((0.55, 5), (0.62, 3), (0.48, 3), (0.2, 6), (0.26, 4), (0.15, 3), (0.36, 2)):
        for _ in range(n):
            u = rng.uniform(0, 1); w = rng.uniform(0.09, 0.2); tt = t + rng.uniform(-0.02, 0.02); lean = rng.uniform(-0.03, 0.03)
            fold(h, [(u - w, tt - lean), (u, tt - 0.025), (u + w, tt + lean)], rng.uniform(0.009, 0.017), rng.uniform(6, 10))
    for u in np.arange(0, 1, 1 / 7): fold(h, [(u, 1.02), (u + 0.02, 0.85), (u + rng.uniform(-0.05, 0.05), 0.7)], rng.uniform(0.015, 0.028), rng.uniform(6, 10))
    h = big(h) + noise(30, 44) * 7; d = 0.5 + lit(h, 0.34)
    for u in (0.25, 0.75): seam(d, wrapx(u), 0.17)
    d -= 0.3 * np.exp(-((Y / S - 0.055) / 0.007) ** 2); stitches(d, Y - 0.075 * S) # (the welt, where the sole's sewn on)
    d -= 0.12 * np.clip(0.055 - Y / S, 0, 1) / 0.055; return d

def wool():
    """Coarse twill: slanting ribs of thread, each a little thicker or thinner, with slubs."""
    n = 44; warp = noise(3, 60) * 0.25; a = ((X + Y) / S * n + warp) % 1; b = ((X - Y) / S * n * 2) % 1
    rib = np.sin(np.pi * a) ** 0.8; d = 0.5 + (rib - 0.66) * 0.62 + (np.sin(np.pi * b) - 0.64) * 0.2 * rib
    d += noise(2, 14) * 0.13 + noise(14, 2) * 0.13 + rng.standard_normal((S, S)) * 0.035
    slub = noise(3, 5); return d + np.clip(slub - 0.45, 0, 1) * 0.5

def hide():
    """Leather: pebbled, creased, scuffed pale where it's rubbed."""
    pts = rng.uniform(0, S, (1500, 2)); d1 = np.full((S, S), 1e9, np.float32); d2 = d1.copy()
    for px, py in pts:
        x0, y0 = int(px) - 34, int(py) - 34; ix, iy = np.arange(x0, x0 + 68), np.arange(y0, y0 + 68); g = np.ix_(iy % S, ix % S)
        q = (ix[None] - px) ** 2 + (iy[:, None] - py) ** 2; a, b = d1[g], d2[g]
        d2[g] = np.where(q < a, a, np.minimum(b, q)); d1[g] = np.minimum(a, q)
    cell = np.clip((np.sqrt(d2) - np.sqrt(d1)) / 5, 0, 1); h = blur(cell, 1) * 3 + noise(18) * 9; crease = np.abs(noise(16, 7)); h -= np.exp(-(crease / 0.03) ** 2) * 2.4
    d = 0.5 + lit(h, 0.14, 0.3); return d + np.clip(noise(6, 3) - 0.35, 0, 1) * 0.55 + noise(50) * 0.1

def wear():
    """Wear and dirt: broad faded and grubby patches with brushed edges, a few stains."""
    d = 0.5 + noise(46) * 0.2 + noise(16, 22) * 0.15 + noise(5, 9) * 0.07
    for _ in range(9):
        x, y, r = rng.uniform(0, S), rng.uniform(0, S), rng.uniform(16, 44); q = np.hypot((X - x + S / 2) % S - S / 2, (Y - y + S / 2) % S - S / 2) / r + noise(9) * 0.3
        d -= 0.07 * (1 / (1 + np.exp(np.minimum((q - 1) * 14, 50)))) + 0.06 * np.exp(-((q - 1) / 0.09) ** 2)
    return d

def save(name, maps, level=True):
    """Three greys side by side. What repeats keeps an even mid-grey over all, so it doesn't darken with distance."""
    a = np.concatenate([(m - m.mean() + 0.5 if level else m) for m in maps], 1)[::-1]
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)); im.save(f'{OUT}/{name}.webp', quality=90, method=6); return im
if __name__ == '__main__':
    import os; os.makedirs(OUT, exist_ok=True)
    save('cut', [body(), sleeve(), leg()]); save('stuff', [wool(), hide(), wear()])
