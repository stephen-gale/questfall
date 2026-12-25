#!/usr/bin/env python3
"""The painted ground (src/ui/ground.ts): seamless grey tiles, 512 px to 4 m, each lit from the top left as if raised, drawn once here
and never in the game. `python3 scripts/ground-tiles.py [name ...]` writes public/ground/<name>.webp (needs numpy and Pillow).

Painted, not photographed (Steve wants the flat KayKit look kept): a few broad shapes with a lit side and a shaded one, quiet between them.
Every tile averages mid grey, so the zone's own colour stays what it is; how far it strays from it is the last number in TILES."""
import sys, os
import numpy as np
from PIL import Image, ImageDraw
S = 512
Y, X = np.mgrid[0:S, 0:S].astype(float)
F = np.hypot(np.fft.fftfreq(S)[:, None], np.fft.fftfreq(S)[None, :])

def soft(a, px): return np.fft.ifft2(np.fft.fft2(a) * np.exp(-2 * (np.pi * F * px) ** 2)).real  # (a blur that wraps)
def unit(a): return (a - a.mean()) / (a.std() + 1e-9)
def cloud(R, px): return unit(soft(R.standard_normal((S, S)), px))
def step(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def lit(h, k=1.0): return (np.roll(h, -1, 0) + np.roll(h, -1, 1) - np.roll(h, 1, 0) - np.roll(h, 1, 1)) * k * 0.5  # (raised things light on their top left)
def warp(R, px, by): return X + cloud(R, px) * by, Y + cloud(R, px) * by

def cells(R, n, x=X, y=Y, wide=1.0):
    """Nearest and second nearest of about n*n scattered points: how far each is, and which."""
    g = S / n; P = [((i + 0.5 + R.uniform(-0.42, 0.42)) * g, (j + 0.5 + R.uniform(-0.42, 0.42)) * g) for j in range(n) for i in range(n)]
    a = np.full((S, S), 1e9); b = a.copy(); who = np.zeros((S, S), int)
    for k, (px, py) in enumerate(P):
        dx = (x - px + S / 2) % S - S / 2; dy = ((y - py + S / 2) % S - S / 2) * wide; d = np.hypot(dx, dy)
        near = d < a; b = np.where(near, a, np.minimum(b, d)); who = np.where(near, k, who); a = np.where(near, d, a)
    return a, b, who

class Paint:
    """Shapes laid one over another at twice the size, each drawn again across every edge it runs over."""
    K = 2
    def __init__(self, base=0): self.im = Image.new('F', (S * self.K,) * 2, base); self.d = ImageDraw.Draw(self.im)
    def poly(self, pts, v):
        n = S * self.K; q = [(x * self.K, y * self.K) for x, y in pts]
        xs = [p[0] for p in q]; ys = [p[1] for p in q]
        for ox in ([0] + ([n] if min(xs) < 0 else []) + ([-n] if max(xs) > n else [])):
            for oy in ([0] + ([n] if min(ys) < 0 else []) + ([-n] if max(ys) > n else [])): self.d.polygon([(x + ox, y + oy) for x, y in q], fill=v)
    def done(self): return np.asarray(self.im.resize((S, S), Image.BOX)).astype(float)

def pebbles(R, n, r0, r1):
    """Stones half sunk in the ground: their height, and where they are."""
    h = np.zeros((S, S)); on = h.copy()
    for _ in range(n):
        x, y, r = R.uniform(0, S), R.uniform(0, S), R.uniform(r0, r1); a = R.uniform(0, 3.14); sq = R.uniform(0.6, 0.9); lo = int(r * 1.6) + 2
        ix = (np.arange(int(x) - lo, int(x) + lo)) % S; iy = (np.arange(int(y) - lo, int(y) + lo)) % S
        gx, gy = np.meshgrid(np.arange(int(x) - lo, int(x) + lo) - x, np.arange(int(y) - lo, int(y) + lo) - y)
        u = gx * np.cos(a) + gy * np.sin(a); v = (gy * np.cos(a) - gx * np.sin(a)) / sq
        ang = np.arctan2(v, u); d = np.hypot(u, v) / (r * (1 + 0.1 * np.sin(ang * 3 + x) + 0.07 * np.sin(ang * 5 + y)))
        dome = np.sqrt(np.clip(1 - d ** 2.6, 0, 1)) * r; cur = h[np.ix_(iy, ix)]; h[np.ix_(iy, ix)] = np.maximum(cur, dome); on[np.ix_(iy, ix)] = np.maximum(on[np.ix_(iy, ix)], step(1.05, 0.9, d))
    return h, on

def grass(R):  # tufts, each a fan of a few broad blades, the later ones lying over the earlier and lighter
    p = Paint(-0.7); N = 3800
    tone = cloud(R, 34)
    for k in range(N):
        x, y = R.uniform(0, S, 2); lean = R.normal(0, 0.5); v = -0.8 + 1.2 * (k / N) + tone[int(y), int(x)] * 0.22
        for b in range(R.integers(3, 6)):
            a = lean + R.normal(0, 0.42); l = R.uniform(13, 25); w = R.uniform(1.5, 2.6); bx = x + R.normal(0, 3)
            tx, ty = bx + np.sin(a) * l, y - np.cos(a) * l; mx, my = bx + np.sin(a * 0.6) * l * 0.55, y - np.cos(a * 0.6) * l * 0.55
            s = v + R.normal(0, 0.16); p.poly([(bx - w * 0.7, y), (mx - w, my), (tx, ty), (mx + w, my), (bx + w * 0.7, y)], s)
            p.poly([(bx - w * 0.5, y - 2), (mx - w * 0.9, my), (tx, ty), (mx, my)], s + 0.22)  # (its lit side)
    return p.done()

def moss(R):  # soft low cushions of it, with a fine nap
    a, b, _ = cells(R, 19, *warp(R, 14, 7)); h = np.sqrt(np.clip(1 - (a / 21) ** 2, 0, 1)); h = soft(h, 2.2) * 9 + cloud(R, 22) * 4
    return lit(soft(h, 1), 0.7) + (h - h.mean()) * 0.07 + cloud(R, 1.8) * 0.3 + cloud(R, 45) * 0.25

def dirt(R):  # trodden earth: shallow dents, a crust worn through in places, stones pressed into it
    h = cloud(R, 13) * 3 + cloud(R, 5) * 0.8; crust = step(-0.12, 0.12, cloud(R, 20) + cloud(R, 5) * 0.28); h += crust * 1.7
    st, on = pebbles(R, 30, 3, 8); fine, fon = pebbles(R, 130, 1.4, 2.8); on = np.maximum(on, fon); h = np.maximum(soft(h, 1), 0) * (1 - on) + on * (st + fine + 1)
    shade = soft(np.roll(on, (3, 3), (0, 1)), 1.6) * (1 - on)
    return lit(h, 0.55) + crust * 0.4 + on * 0.55 - shade * 0.7 + cloud(R, 1.2) * 0.1 + cloud(R, 50) * 0.2

def sand(R):  # ripples blown by the wind: sharp on the lee, running together and parting, lying flat in places
    wx, wy = warp(R, 46, 15); t = (wy + wx * 0.0 + np.sin(X / S * 2 * np.pi) * 14) / S * 17 + cloud(R, 26) * 0.24
    t = t - np.floor(t); ridge = np.where(t < 0.68, t / 0.68, (1 - t) / 0.32); ridge = soft(ridge, 1.6)
    flat = step(-0.9, 0.5, cloud(R, 42)); h = ridge * 5.5 * (0.2 + 0.8 * flat) + cloud(R, 30) * 3
    st, on = pebbles(R, 9, 1.5, 3.5); return lit(h, 0.7) + (ridge - 0.5) * 0.5 * flat + on * (lit(st, 0.5) + 0.3) + cloud(R, 0.9) * 0.1

def snow(R):  # drifts with soft lips, the crust between them fine and even
    wx, wy = warp(R, 40, 22); d = cloud(R, 24) + 0.3 * cloud(R, 11); lip = step(-0.05, 0.2, d) * 3.4
    h = soft(lip, 1.8) + d * 6; return lit(h, 0.5) + d * 0.18 + np.clip(cloud(R, 0.7) - 2.4, 0, 1) * 1.4 + cloud(R, 1.6) * 0.05

def mud(R):  # wet earth slumped in lobes round shallow pools, a gleam along the wet edge
    d = cloud(R, 21) + 0.35 * cloud(R, 9); pool = step(1.0, 1.15, -d); bank = step(-0.5, 0.1, d)
    h = bank * 6 + cloud(R, 12) * 1.7 + cloud(R, 4.5) * 0.5 * (1 - pool); h = h * (1 - pool) - pool * 2
    gleam = pool * np.clip(cloud(R, 9) - 0.2, 0, 1); st, on = pebbles(R, 26, 1.6, 4)
    on *= 1 - pool; return lit(soft(h, 1.4), 0.55) + bank * 0.45 - pool * 0.5 + soft(gleam, 1) * 0.8 + on * (0.35 + lit(st, 0.4)) + cloud(R, 1.2) * 0.07

def cracked(R):  # baked plates, curled a little at their edges, small ones between the great
    wx, wy = warp(R, 15, 5); a, b, who = cells(R, 7, wx, wy); a2, b2, who2 = cells(R, 15, wx, wy); some = R.random(49)[who] < 0.42
    gap = np.where(some, np.minimum(b - a, (b2 - a2) * 1.25), b - a); wide = 1.6 + 1.6 * np.clip(cloud(R, 26) + 0.6, 0, 2)
    crack = step(wide + 2.2, wide * 0.5, gap); h = step(0, 17, gap) * 4.6 + cloud(R, 14) * 1.4
    plate = R.normal(0, 0.2, 49)[who] + np.where(some, R.normal(0, 0.16, 225)[who2], 0)
    return lit(soft(h, 0.8), 0.62) * (1 - crack) + plate - crack * 2.1 + cloud(R, 1.2) * 0.08 + cloud(R, 4) * 0.1

def rock(R):  # bare stone in broken shelves, chipped along their lips
    wx, wy = warp(R, 12, 8); a, b, who = cells(R, 6, wx, wy, 1.4); lev = R.uniform(0, 1, 36)[who]
    h = soft(lev, 1.5) * 7 + cloud(R, 9) * 1.5 + cloud(R, 3.5) * 0.6; seam = step(3.2, 0.6, b - a) * (cloud(R, 18) > -0.5)
    st, on = pebbles(R, 34, 2, 5); return lit(h, 0.6) * 0.9 + (lev - 0.5) * 0.65 - soft(seam, 0.7) * 0.9 + on * (lit(st, 0.5) + 0.25) + cloud(R, 1.2) * 0.1

def gravel(R):  # loose stones of all sizes over grit
    st, on = pebbles(R, 900, 3, 10); f, fon = pebbles(R, 1500, 1.5, 3); h = np.where(on > 0.5, st + 2, f); all_ = np.maximum(on, fon)
    a, b, who = cells(R, 22); shade = soft(np.roll(on, (2, 2), (0, 1)), 1.2) * (1 - on)
    return lit(h, 0.42) + on * 0.35 - (1 - all_) * 0.45 - shade * 0.35 + R.normal(0, 0.22, 484)[who] * on + cloud(R, 40) * 0.12

def litter(R):  # leaves lying three deep, each with its rib
    p = Paint(-1.5); N = 2000
    for k in range(N):
        x, y = R.uniform(0, S, 2); a = R.uniform(0, 6.283); l = R.uniform(9, 17); w = l * R.uniform(0.3, 0.44); v = -1.2 + 1.7 * k / N + R.normal(0, 0.28); c, s = np.cos(a), np.sin(a)
        def at(u, t, o=0): return (x + u * c - t * s + o, y + u * s + t * c + o)
        out = [(-l, 0), (-l * 0.45, w * 0.85), (l * 0.2, w), (l, 0), (l * 0.2, -w), (-l * 0.45, -w * 0.85)]
        p.poly([at(u, t, 1.8) for u, t in out], v - 1.0); p.poly([at(u, t) for u, t in out], v); up = 1 if (c - s) > 0 else -1
        p.poly([at(u, t * up) for u, t in [(-l, 0), (-l * 0.45, -w * 0.85), (l * 0.2, -w), (l, 0)]], v + 0.26); p.poly([at(-l * 1.3, -0.5), at(l * 0.8, -0.4), at(l * 0.8, 0.4), at(-l * 1.3, 0.5)], v - 0.35)
    return p.done()

def ice(R):  # glassy, long pale fractures running through it, snow blown over parts
    wx, wy = warp(R, 20, 8); a, b, who = cells(R, 4, wx, wy); a2, b2, _ = cells(R, 9, *warp(R, 12, 6)); vein = step(2.6, 0.4, b - a) + 0.45 * step(2, 0.3, b2 - a2) * (cloud(R, 30) > 0.1)
    drift = step(0.45, 0.8, cloud(R, 24) + 0.25 * cloud(R, 8)); return (R.normal(0, 0.28, 16)[who] + cloud(R, 26) * 0.24 + vein * 1.0) * (1 - drift * 0.8) + drift * 0.75 + lit(soft(drift, 1.5) * 5, 0.6) + cloud(R, 1.2) * 0.05

def laid(R, stones, joint, tone=0.32, worn=0.5, bevel=9):
    """Cut stones (x, y, w, h in px) with their joints: edges rounded and chipped, each its own shade, pits, scuffs and the odd hairline crack."""
    e = np.full((S, S), -99.0); who = np.zeros((S, S), int); wob = cloud(R, 5) * 1.1 + cloud(R, 14) * 0.8
    for k, (x, y, w, h) in enumerate(stones):
        dx = np.abs((X - x - w / 2 + S / 2) % S - S / 2); dy = np.abs((Y - y - h / 2 + S / 2) % S - S / 2); qx, qy = w / 2 - joint / 2 - dx, h / 2 - joint / 2 - dy; r = 7
        d = np.where((qx < r) & (qy < r), r - np.hypot(np.clip(r - qx, 0, None), np.clip(r - qy, 0, None)), np.minimum(qx, qy)); m = d > e; e = np.where(m, d, e); who = np.where(m, k, who)
    e = e + wob * worn * 1.6 - step(1.5, 2.4, cloud(R, 9)) * 9 * worn; n = len(stones); on = step(-0.6, 0.9, e); h = step(-1, bevel, e) * 6
    crack = np.zeros((S, S)); a, b, _ = cells(R, 5, *warp(R, 11, 7)); crack = step(1.9, 0.3, b - a) * (R.random(n)[who] < 0.22) * step(0, 0.5, cloud(R, 26))
    pits = step(1.7, 2.2, cloud(R, 2.2)) * 0.5
    return lit(h, 0.75) * on + R.normal(0, tone, n)[who] * on + cloud(R, 18) * 0.16 * on + cloud(R, 1.3) * 0.09 - pits * 0.5 * on - crack * 0.8 * on - (1 - on) * 2.3 - step(5, 0, e) * 0.2, on, who
def courses(R, rows, across, slide=None):
    out = []
    for j in range(rows):
        c = np.cumsum([0] + list(R.uniform(0.75, 1.25, across))); c = c / c[-1] * S; o = R.uniform(0, S) if slide is None else (j % 2) * slide * S / across
        out += [(c[i] + o, j * S / rows, c[i + 1] - c[i], S / rows) for i in range(across)]
    return out
def slabs(R): return laid(R, courses(R, 4, 4), 5)[0]
def bricks(R): return laid(R, [(x, y, S / 6, h) for x, y, _, h in [((i + (j % 2) / 2) * S / 6, j * S / 12, 0, S / 12) for j in range(12) for i in range(6)]], 4, bevel=6)[0]
def marble(R):  # polished, veined, close-jointed
    g = laid(R, [(i * S / 3, j * S / 3, S / 3, S / 3) for i in range(3) for j in range(3)], 3, 0.18, 0.12, 4)[0]; a, b, _ = cells(R, 5, *warp(R, 24, 26)); return g * 0.8 - step(3.5, 0.3, b - a) * 0.5 * (cloud(R, 20) > -0.2) + cloud(R, 26) * 0.2
def plates(R):  # great metal plates, each with a raised ring and four rivets
    g, on, _ = laid(R, [(i * S / 2, j * S / 2, S / 2, S / 2) for i in range(2) for j in range(2)], 5, 0.14, 0.05, 6); w = S / 2; u = X % w - w / 2; v = Y % w - w / 2; d = np.hypot(u, v)
    ring = step(7, 3.5, np.abs(d - w * 0.33)); riv = step(8, 5, np.hypot(np.abs(u) - w * 0.4, np.abs(v) - w * 0.4)); return g * 0.8 + lit(soft((ring + riv) * 5, 1), 0.9) + ring * 0.3 + scuffs(R) * 0.5
def scuffs(R):
    p = Paint(0)
    for _ in range(260):
        x, y = R.uniform(0, S, 2); a = R.normal(0.6, 0.5); l = R.uniform(8, 46); w = R.uniform(0.3, 0.8); c, s = np.cos(a) * l, np.sin(a) * l; p.poly([(x, y), (x + c / 2 - w, y + s / 2 + w), (x + c, y + s), (x + c / 2 + w, y + s / 2 - w)], R.choice([-1.0, 1.0]))
    return p.done()
def metal(R): return scuffs(R) * 0.8 + cloud(R, 30) * 0.4 + cloud(R, 1) * 0.12 - step(1.1, 1.8, cloud(R, 12) + cloud(R, 3) * 0.3) * 0.9
def stone(R):  # the face of one dressed stone, for floors whose stones are modelled
    a, b, _ = cells(R, 4, *warp(R, 11, 9)); crack = step(2, 0.3, b - a) * step(0.2, 0.7, cloud(R, 30)); h = cloud(R, 7) * 1.4 + cloud(R, 3) * 0.5; chip = step(1.4, 1.7, cloud(R, 8) + cloud(R, 3) * 0.2)
    return lit(h - chip * 4, 0.6) + cloud(R, 28) * 0.24 + cloud(R, 1.3) * 0.16 - crack * 1.3 - step(1.8, 2.2, cloud(R, 2)) * 0.8 + scuffs(R) * 0.25
def wood(R):  # sawn boards' grain, running across: long streaks bending round knots
    v = Y + cloud(R, 40) * 9; k = [(R.uniform(0, S), R.uniform(0, S), R.uniform(5, 10)) for _ in range(9)]; knot = np.zeros((S, S))
    for x, y, r in k:
        dx = (X - x + S / 2) % S - S / 2; dy = (Y - y + S / 2) % S - S / 2; v += np.sign(dy) * r * 1.6 * np.exp(-(dx / (r * 3.2)) ** 2 - (dy / (r * 2.2)) ** 2); knot = np.maximum(knot, step(1, 0.6, np.hypot(dx / 1.5, dy) / r))
    row = lambda px: unit(np.fft.ifft(np.fft.fft(R.standard_normal(S * 4)) * np.exp(-2 * (np.pi * np.fft.fftfreq(S * 4) * px) ** 2)).real); g = 0
    for px, m in ((14, 0.5), (5, 0.6), (2.5, 0.35)): t = row(px); g = g + np.interp((v * 4) % (S * 4), np.arange(S * 4), t) * m
    st = np.fft.ifft2(np.fft.fft2(R.standard_normal((S, S))) * np.exp(-2 * np.pi ** 2 * ((np.fft.fftfreq(S)[None, :] * 40) ** 2 + (np.fft.fftfreq(S)[:, None] * 0.9) ** 2))).real
    return g + unit(st) * 0.45 - knot * 1.4
def cobble(R, ids=False):  # rounded street stones of all sizes, packed close
    a, b, who = cells(R, 9, *warp(R, 9, 3)); gap = b - a; on = step(3, 6.5, gap); v = R.permutation(81) / 80
    if ids: return on * (50 + v[who] * 205) / 255
    h = np.sqrt(np.clip(step(2, 26, gap), 0, 1)) * 11; return (lit(soft(h, 1), 0.75) + (v[who] - 0.5) * 0.7 + cloud(R, 6) * 0.12) * on + cloud(R, 1.3) * 0.12 - (1 - on) * 1.9

TILES = dict(grass=(grass, 0.15), moss=(moss, 0.13), dirt=(dirt, 0.12), sand=(sand, 0.085), snow=(snow, 0.075), mud=(mud, 0.13), cracked=(cracked, 0.14), rock=(rock, 0.13), gravel=(gravel, 0.13), litter=(litter, 0.16), ice=(ice, 0.11),
             slabs=(slabs, 0.13), bricks=(bricks, 0.14), marble=(marble, 0.08), plates=(plates, 0.1), cobble=(cobble, 0.15), stone=(stone, 0.12), wood=(wood, 0.13), metal=(metal, 0.09))
if __name__ == '__main__':
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../public/ground'); os.makedirs(out, exist_ok=True)
    for n in sys.argv[1:] or TILES:
        if n == 'cobble': Image.fromarray(np.clip(cobble(np.random.default_rng(sum(map(ord, n))), True) * 255, 0, 255).astype('uint8')).save(f'{out}/cobble-ids.webp', lossless=True)  # (each stone a grey of its own, the joints black)
        f, k = TILES[n]; a = unit(f(np.random.default_rng(sum(map(ord, n))))); a = np.tanh(a / 2.6) * 2.6; a = a - soft(a, 90) * 0.7  # (nothing so broad that the repeat shows)
        a = 0.5 + unit(a) * k; Image.fromarray(np.clip(a * 255 + 0.5, 0, 255).astype('uint8')).save(f'{out}/{n}.webp', quality=82, method=6); print(n, os.path.getsize(f'{out}/{n}.webp') // 1024, 'KB')
