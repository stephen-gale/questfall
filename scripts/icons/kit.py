"""The brush box for the painted icons (scripts/icons/paint.py): solid subjects modelled as distance fields and lit by hand
(a warm key from the upper left, the move's colour from behind), and fire, frost, lightning, smoke, blood and light painted
round them. numpy and scipy only; everything is seeded, so an icon comes out the same each time.

The picture is square, x right and y up, both -1 to 1; z comes towards you."""
import math
import numpy as np
from scipy import ndimage as ndi

S = 288  # painted at this size, saved smaller
_ax = (np.arange(S) + 0.5) / S * 2 - 1
X, Y = np.meshgrid(_ax, -_ax)
X = X.astype(np.float32); Y = Y.astype(np.float32)


# ---- colour and noise ----

def rgb(h):
    h = h.lstrip('#'); return np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], np.float32) ** 2.2


def ramp(t, *stops):
    """Colours along `t` (0 to 1): stops of (place, '#hex'), blended in light."""
    ps = [p for p, _ in stops]; cs = np.stack([rgb(c) if isinstance(c, str) else c for _, c in stops])
    return np.stack([np.interp(t, ps, cs[:, i]) for i in range(3)], -1).astype(np.float32)


_tile = {}
def _grid(seed):
    if seed not in _tile: _tile[seed] = np.random.default_rng(seed).random((64, 64)).astype(np.float32)
    return _tile[seed]


def noise(x, y, seed=0):
    """Smooth noise, 0 to 1, one lump a unit."""
    x, y = np.broadcast_arrays(x, y)
    return ndi.map_coordinates(_grid(seed), [np.asarray(y) + 17.3, np.asarray(x) + 9.1], order=3, mode='grid-wrap', prefilter=False)


def fbm(x, y, seed=0, n=5, rough=0.5):
    out, a, tot = 0, 1.0, 0
    for i in range(n):
        out = out + a * noise(x * 2 ** i, y * 2 ** i, seed + i); tot += a; a *= rough
    return np.clip((out / tot - 0.5) * 1.7 + 0.5, 0, 1)


def smooth(a, b, t):
    t = np.clip((t - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def turn(x, y, deg):
    a = math.radians(deg); return x * math.cos(a) + y * math.sin(a), -x * math.sin(a) + y * math.cos(a)


def blur(a, r):
    """Blurred by `r` in picture units; wide blurs at quarter size."""
    s = r * S / 2; three = a.ndim == 3
    if s < 5: return ndi.gaussian_filter(a, (s, s, 0) if three else s)
    k = 4; h, w = a.shape[:2]
    small = a.reshape(h // k, k, w // k, k, *a.shape[2:]).mean((1, 3))
    small = ndi.gaussian_filter(small, (s / k, s / k, 0) if three else s / k)
    return np.clip(ndi.zoom(small, (k, k, 1) if three else k, order=1, mode='nearest', grid_mode=True), 0, None)


# ---- distance fields: p is (n, 3) ----

def V(*a): return np.array(a, np.float32)
def length(p): return np.sqrt((p * p).sum(-1))


def rot(p, x=0, y=0, z=0):
    """The shape turned by these degrees (z: anticlockwise as you see it)."""
    for ang, (i, j) in ((z, (0, 1)), (y, (2, 0)), (x, (1, 2))):
        if ang:
            a = math.radians(ang); c, s = math.cos(a), math.sin(a); q = p.copy()
            q[:, i] = p[:, i] * c + p[:, j] * s; q[:, j] = -p[:, i] * s + p[:, j] * c; p = q
    return p


def ball(p, c, r):
    """A ball, or an egg where `r` is three sizes."""
    q = p - V(*c)
    if np.isscalar(r): return length(q) - r
    r = V(*r); k0 = length(q / r); k1 = length(q / (r * r)); return k0 * (k0 - 1) / np.maximum(k1, 1e-6)


def box(p, c, h, r=0.03):
    q = np.abs(p - V(*c)) - V(*h) + r
    return length(np.maximum(q, 0)) + np.minimum(q.max(-1), 0) - r


def rod(p, a, b, ra, rb=None):
    """A round bar from a to b, `ra` thick at one end and `rb` at the other."""
    a, b = V(*a), V(*b); rb = ra if rb is None else rb; ab = b - a
    t = np.clip(((p - a) @ ab) / max(1e-6, float(ab @ ab)), 0, 1)
    return length(p - a - t[:, None] * ab) - (ra + (rb - ra) * t)


def hoop(p, c, R, r):
    """A ring lying in the picture's plane."""
    q = p - V(*c); return np.hypot(np.hypot(q[:, 0], q[:, 1]) - R, q[:, 2]) - r


def poly(p, pts):
    """The flat distance to an outline of (x, y) corners."""
    x, y = p[:, 0], p[:, 1]; d = np.full(len(p), 1e9, np.float32); inside = np.zeros(len(p), bool); n = len(pts)
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[i - 1]
        ex, ey, wx, wy = bx - ax, by - ay, x - ax, y - ay
        t = np.clip((wx * ex + wy * ey) / max(1e-9, ex * ex + ey * ey), 0, 1)
        d = np.minimum(d, (wx - ex * t) ** 2 + (wy - ey * t) ** 2)
        inside ^= ((ay > y) != (by > y)) & (x < (bx - ax) * (y - ay) / (by - ay if by != ay else 1e-9) + ax)
    return np.where(inside, -np.sqrt(d), np.sqrt(d))


def plate(p, pts, thick, bevel=0.5, z=0.0):
    """An outline given thickness, its face sloping up from the edge as a blade's does (`bevel`: how steeply)."""
    d = poly(p, pts); h = np.minimum(thick, np.maximum(0, -d) * bevel)
    return np.maximum(d, (np.abs(p[:, 2] - z) - h) / math.sqrt(1 + bevel * bevel))


def curve(pts, n=10):
    """A smooth line through these points."""
    pts = np.array(pts, float); m = len(pts)
    from scipy.interpolate import CubicSpline
    t = np.linspace(0, 1, m); f = CubicSpline(t, pts) if m > 2 else (lambda u: pts[0] + (pts[1] - pts[0]) * u[:, None])
    return f(np.linspace(0, 1, n))


def horn(p, pts, r0, r1, n=9, k=0.02, power=1.0):
    """A horn, claw, fang or finger along a curve, thinning from r0 to r1."""
    c = curve(pts, n); d = None
    rs = [r1 + (r0 - r1) * (1 - i / (n - 1)) ** power for i in range(n)]
    for i in range(n - 1):
        e = rod(p, c[i], c[i + 1], rs[i], rs[i + 1]); d = e if d is None else join(d, e, k)
    return d


def join(a, b, k=0.06):
    """Two shapes melted together over `k`."""
    h = np.maximum(k - np.abs(a - b), 0) / k; return np.minimum(a, b) - h * h * k * 0.25


def cut(a, b, k=0.03): return -join(-a, b, k)


# ---- painting a solid subject ----

class Layer:
    """Something painted: its colour (as light) and how much of what's behind it it hides."""
    def __init__(self, col, a): self.col, self.a = col.astype(np.float32), a.astype(np.float32)


# what a thing is made of: colour, shine (how much, how tight), the grain painted on it, its own glow
def stuff(col, shine=0.25, tight=18, grain='brush', glow=0.0, dark=None, amount=1.0, edge=0.55):
    return dict(col=rgb(col), shine=shine, tight=tight, grain=grain, glow=glow, dark=rgb(dark) if dark else None, amount=amount, edge=edge)

STEEL = stuff('#aeb8c6', 0.95, 26, 'metal', edge=1.0); DARKSTEEL = stuff('#5c6474', 0.9, 26, 'metal', edge=1.0); GOLD = stuff('#e8ab3c', 0.9, 20, 'metal', edge=0.9)
BONE = stuff('#e6d6b2', 0.3, 14, 'bone'); STONE = stuff('#8c8378', 0.12, 8, 'stone', edge=0.9); WOOD = stuff('#8a5426', 0.15, 10, 'wood')
SKIN = stuff('#d8935f', 0.28, 12, 'brush'); LEATHER = stuff('#70411f', 0.3, 14, 'brush'); ICE = stuff('#8fd4ff', 1.2, 40, 'ice', glow=0.28)
FANG = stuff('#f2e6c8', 0.6, 22, 'bone')


def grain_of(kind, P, seed):
    """The brushwork, as a brightening and darkening about 1."""
    x, y, z = P[:, 0] + P[:, 2] * 0.35, P[:, 1] - P[:, 2] * 0.35, P[:, 2]
    if kind == 'metal':
        g = 0.72 + 0.5 * fbm(x * 2.2, y * 2.2, seed) ; s = noise(x * 3 + y * 26, y * 3 - x * 2, seed + 7); s2 = noise(x * 30 - y * 9, y * 2, seed + 8)
        return g + 0.45 * smooth(0.74, 0.86, s) - 0.28 * smooth(0.76, 0.88, s2)
    if kind == 'bone':
        c = np.abs(fbm(x * 3.2, y * 3.2, seed) - 0.5); return 0.74 + 0.42 * fbm(x * 5, y * 5, seed + 3) - 0.42 * (1 - smooth(0.0, 0.022, c))
    if kind == 'stone':
        c = np.abs(fbm(x * 2.6, y * 2.6, seed) - 0.5); return 0.6 + 0.75 * fbm(x * 7, y * 7, seed + 3) - 0.35 * (1 - smooth(0, 0.03, c))
    if kind == 'wood': return 0.62 + 0.6 * noise(x * 16 + 2 * noise(x * 3, y * 2, seed), y * 2.2, seed + 1) + 0.2 * noise(x * 40, y * 4, seed + 2)
    if kind == 'fur': return 0.55 + 0.8 * noise(x * 22 + 3 * noise(x * 4, y * 4, seed), y * 7, seed + 1)
    if kind == 'ice': return 0.7 + 0.7 * fbm(x * 3 + y * 2, y * 5 - x * 3, seed, 3)
    if kind == 'none': return np.ones(len(P), np.float32)
    return 0.72 + 0.55 * fbm(x * 9, y * 4, seed, 4)


def solid(parts, rim='#ffffff', key=(-0.55, 0.62, 0.62), rimk=1.5, seed=1, keyc='#fff0d8', keyk=1.0, under='#5a70b0', zoom=1.0, at=(0, 0), spin=0, tilt=(0, 0), wear=.75):
    """Paint a subject: `parts` is a function of points giving [(distance, stuff), ...]. Turned by `spin`, tipped by `tilt`, `zoom`ed and moved to `at`."""
    n = S * S; ox, oy = (X.ravel() - at[0]) / zoom, (Y.ravel() - at[1]) / zoom
    def where(p): return rot(rot(p, z=spin), x=tilt[0], y=tilt[1]) if spin or tilt != (0, 0) else p
    def dist(p): return np.min([d for d, _ in parts(where(p))], 0)
    z = np.full(n, 1.7, np.float32); live = np.arange(n); hit = np.zeros(n, bool)
    for _ in range(70):
        d = dist(np.stack([ox[live], oy[live], z[live]], -1)); z[live] -= d * 0.82
        got = d < 0.0035; hit[live[got]] = True; live = live[~got & (z[live] > -1.7)]
        if not len(live): break
    k = np.flatnonzero(hit); P = np.stack([ox[k], oy[k], z[k]], -1)
    if not len(k): return Layer(np.zeros((S, S, 3)), np.zeros((S, S)))
    e = 0.006; N = np.zeros_like(P)
    for s in ((1, -1, -1), (-1, -1, 1), (-1, 1, -1), (1, 1, 1)): N += V(*s) * dist(P + V(*s) * e)[:, None]
    N /= np.maximum(length(N), 1e-6)[:, None]
    ds = parts(where(P)); which = np.argmin([d for d, _ in ds], 0)
    ao = np.ones(len(k), np.float32)
    for i, h in enumerate((0.05, 0.12, 0.24)): ao -= np.clip(h - dist(P + N * h), 0, 1) * (2.6, 1.3, 0.75)[i]
    ao = np.clip(ao, 0.12, 1)
    L = V(*key); L /= length(L); lit = N @ L
    sh = np.ones(len(k), np.float32)  # (soft shadows cast by the subject on itself)
    for t in (0.06, 0.12, 0.2, 0.32, 0.48, 0.7): sh = np.minimum(sh, np.clip(0.35 + 6 * dist(P + N * 0.02 + L * t) / t * 0.5, 0, 1))
    # which way the surface bends, on the picture: edges catch the light, creases go dark
    img = np.zeros((S, S, 3), np.float32); img.reshape(-1, 3)[k] = N; a0 = np.zeros((S, S), np.float32); a0.ravel()[k] = 1
    w = np.maximum(ndi.gaussian_filter(a0, 1.6), 1e-3); nx, ny = ndi.gaussian_filter(img[..., 0], 1.6) / w, ndi.gaussian_filter(img[..., 1], 1.6) / w
    bend = (np.gradient(nx, axis=1) - np.gradient(ny, axis=0)).ravel()[k]
    H = L + V(0, 0, 1); H /= length(H); hl = np.clip(N @ H, 0, 1)
    R = V(0.75, -0.1, -0.35); R /= length(R); back = np.clip(N @ R, 0, 1) + 0.35 * np.clip(-N[:, 0] * 0.6 + N[:, 1] * 0.2 - 0.2, 0, 1)
    edgeon = 1 - np.clip(N[:, 2], 0, 1)
    out = np.zeros((len(k), 3), np.float32); em = np.zeros(len(k), np.float32)
    kc, uc, rc = rgb(keyc), rgb(under), rgb(rim); Q = where(P)
    for i, (_, m) in enumerate(ds):
        j = np.flatnonzero(which == i)
        if not len(j): continue
        g = grain_of(m['grain'], Q[j], seed + i % 3) ** m['amount']; c = m['col'] * g[:, None]
        if m['dark'] is not None: c = m['dark'] + (c - m['dark']) * smooth(-0.35, 0.75, lit[j] + (g - 1) * 0.3)[:, None]
        d = smooth(-0.15, 1.0, lit[j]) * (0.35 + 0.65 * sh[j]); d = 0.5 * d + 0.5 * smooth(0.3, 0.6, d)  # (two tones laid side by side, as a brush would)
        v = c * (kc * (1.02 * keyk * d)[:, None] + uc * (0.2 * (0.6 - 0.4 * N[j, 1]))[:, None]) * ao[j, None]
        b = bend[j]; v = v * (1 + m['edge'] * 1.5 * np.clip(b * 5 - 0.06, 0, 1) - 0.55 * np.clip(-b * 5, 0, 1))[:, None] + (m['edge'] * 0.16 * np.clip(b * 6 - 0.35, 0, 1) * (0.3 + d))[:, None] * kc
        v = v + (m['shine'] * hl[j] ** m['tight'] * (0.3 + 0.7 * sh[j]))[:, None] * (kc * 0.6 + m['col'] * 0.6)
        v = v + rc * (rimk * back[j] * edgeon[j] ** 1.6 * (0.35 + 0.65 * ao[j]))[:, None] * (0.35 + m['col'] * 0.9)
        out[j] = v * (1 - 0.6 * min(1, m['glow'])) + m['col'] * (m['glow'] * (0.35 + 0.65 * np.clip(N[j, 2], 0, 1)) * g)[:, None]
    col = np.zeros((S, S, 3), np.float32); col.reshape(-1, 3)[k] = out
    # soften the outline by a pixel
    a = ndi.gaussian_filter(a0, 0.7); col = ndi.gaussian_filter(col, (0.7, 0.7, 0)) / np.maximum(a, 1e-3)[..., None]; a = smooth(0.25, 0.8, a)
    l = Layer(col * a[..., None], a); w = np.full(S * S, -1); w[np.flatnonzero(a0.ravel())] = which; l.which = w.reshape(S, S); return worn(l, spin, wear, seed + 5, 0) if wear else l  # (`which`: the part seen at each spot)


# ---- the picture ----

class Pic:
    def __init__(self, hot, dark, glow=(0, 0), size=1.0, seed=1, streak=20.0, black='#050308'):
        """The ground: the move's colour glowing behind the subject, brushed, falling to near black at the edges."""
        self.seed = seed; x, y = turn(X, Y, streak)
        n = fbm(x * 1.4, y * 4.2, seed, 5); w = fbm(X * 1.5 + 5, Y * 1.5, seed + 11, 4)
        r = np.hypot(X - glow[0], Y - glow[1]) / (1.25 * size) + (n - 0.5) * 0.55 + (w - 0.5) * 0.5
        self.c = ramp(np.clip(1 - r, 0, 1), (0, black), (0.34, dark), (1.15, hot)) * (0.62 + 0.5 * n)[..., None]

    def add(self, light, k=1.0): self.c = self.c + light * k; return self
    def lay(self, l, shadow=0.55, halo=None, halok=1.0, wide=0.1):
        """Lay a painted thing on, a dark breath round it so it stands off the ground, and (with `halo`) its glow behind."""
        if halo is not None: self.c = self.c + rgb(halo) * (np.clip(blur(l.a, wide) * 1.7, 0, 1.2) * halok)[..., None]
        if shadow: self.c = self.c * (1 - shadow * np.clip(blur(l.a, 0.035) * 1.6, 0, 1))[..., None]
        self.c = self.c * (1 - l.a[..., None]) + l.col; return self
    def dim(self, m, k=0.6): self.c = self.c * (1 - k * m)[..., None]; return self
    def tint(self, m, col, k=1.0): m = np.clip(m * k, 0, 1)[..., None]; self.c = self.c * (1 - m) + rgb(col) * m; return self
    def paint(self, col, m): m = np.clip(m, 0, 1)[..., None]; self.c = self.c * (1 - m) + col * m; return self

    def done(self, vig=0.55):
        c = self.c; b = np.clip(c - 0.75, 0, 3); c = c + 0.35 * blur(b, 0.05) + 0.22 * blur(b, 0.16)
        c = c * (1 - vig * smooth(0.95, 1.5, np.hypot(X, Y)))[..., None]
        c = c * 1.12; c = c * (1 + c * 0.12) / (1 + c * 0.62)  # (highlights roll off towards white rather than clip)
        c = np.clip(c * 1.28, 0, 1) ** (1 / 2.2); c = daub(np.pad(c, ((6, 6), (6, 6), (0, 0)), mode='edge'), 2)[6:-6, 6:-6]; l = c @ V(0.3, 0.59, 0.11)
        c = l[..., None] + (c - l[..., None]) * 1.14; c = c + 0.45 * (c - ndi.gaussian_filter(c, (1.6, 1.6, 0)))
        c = c + 0.10 * (smooth(0.12, 0.85, l) - l)[..., None]
        return (np.clip(c, 0, 1) * 255 + 0.5).astype(np.uint8)


def daub(c, r):
    """Kuwahara: each spot takes the calmest patch beside it, so the picture breaks into daubs with crisp edges."""
    l = c @ V(0.3, 0.59, 0.11); k = r + 1; best = None
    m = np.stack([ndi.uniform_filter(c[..., i], k) for i in range(3)], -1); mm = ndi.uniform_filter(l, k); vv = ndi.uniform_filter(l * l, k) - mm * mm
    h = k // 2 + (k % 2 == 0) * 0 or 1; out = np.zeros_like(c); bv = np.full(l.shape, 9.0, np.float32)
    for dy in (-h, h):
        for dx in (-h, h):
            v = np.roll(vv, (dy, dx), (0, 1)); t = v < bv; bv = np.where(t, v, bv); out = np.where(t[..., None], np.roll(m, (dy, dx), (0, 1)), out)
    return out


# ---- effects (light to `add`, unless they say otherwise) ----

FIRE = ((0, '#000000'), (0.18, '#5a0a02'), (0.4, '#d83a08'), (0.62, '#ff8a18'), (0.82, '#ffd050'), (1, '#fff6d0'))
FEL = ((0, '#000000'), (0.18, '#08300a'), (0.4, '#1c8a18'), (0.62, '#58d828'), (0.82, '#c0ff60'), (1, '#f8ffe0'))
SHADOW = ((0, '#000000'), (0.2, '#1c0640'), (0.45, '#5c1cb0'), (0.68, '#a850ff'), (0.86, '#e0a8ff'), (1, '#fff4ff'))
FROST = ((0, '#000000'), (0.2, '#06205a'), (0.45, '#1a6ad0'), (0.68, '#58b8ff'), (0.86, '#b8ecff'), (1, '#ffffff'))
HOLY = ((0, '#000000'), (0.2, '#4a2604'), (0.45, '#c87a14'), (0.68, '#ffc040'), (0.86, '#ffec9a'), (1, '#fffdf0'))
BLOOD = ((0, '#000000'), (0.25, '#3a0206'), (0.5, '#a00c14'), (0.75, '#f0302a'), (0.92, '#ff9a80'), (1, '#fff0e0'))
ARCANE = ((0, '#000000'), (0.2, '#200850'), (0.45, '#6a30d8'), (0.68, '#b878ff'), (0.86, '#eab8ff'), (1, '#ffffff'))
STORM = ((0, '#000000'), (0.2, '#081a58'), (0.45, '#2060d8'), (0.68, '#68a8ff'), (0.86, '#c0e0ff'), (1, '#ffffff'))
NATURE = ((0, '#000000'), (0.2, '#063018'), (0.45, '#128a50'), (0.68, '#40e090'), (0.86, '#b0ffd0'), (1, '#ffffff'))
ROT = ((0, '#000000'), (0.2, '#1a2406'), (0.45, '#5a7a14'), (0.68, '#a8d030'), (0.86, '#e4f890'), (1, '#ffffe8'))


def fire(cols=FIRE, at=(0, -1.05), h=1.9, w=1.0, seed=3, ang=0, lick=1.0, k=1.0, detail=1.0):
    """Tongues of flame rising from `at`, `h` high and `w` wide each way, leaning to `ang` (0: straight up)."""
    x, y = turn(X - at[0], Y - at[1], ang); u, v = x / w, y / h
    wx = (fbm(u * 1.6 * detail, v * 1.8 - 3, seed, 4) - 0.5) * 1.1 * lick * np.clip(v + 0.15, 0, 1)
    u2 = u + wx; n = fbm(u2 * 3.4 * detail, v * 1.5 - 2, seed + 5, 5, 0.55); t = np.abs(np.sin(u2 * 4.2 * detail + 4 * noise(u * 1.5, v * 1.5, seed + 9)))
    f = fbm(u2 * 7 * detail, v * 2.4 - 5, seed + 13, 4); e = 1.02 - np.clip(v, 0, 2) * 0.95 - np.abs(u2) ** 1.7 * 0.8 + (n - 0.55) * 1.25 + (f - 0.5) * 0.5 - t * 0.42 * np.clip(v + 0.15, 0, 1)
    e = np.where(v < 0, e + v * 3, e); return ramp(np.clip(e, 0, 1), *cols) * 1.35 * k


def comet(cols=FIRE, head=(-0.32, 0.32), ang=135, size=0.42, tail=1.9, seed=4, k=1.0, wild=1.0):
    """A bolt flying towards `ang` (degrees, 0 right): a hot head and a torn tail streaming behind it."""
    x, y = turn(X - head[0], Y - head[1], ang); s = -x / tail; w = size * (1 - np.clip(s, 0, 1) * 0.55)
    wob = (fbm(s * 4.2, y / size * 1.2, seed, 4) - 0.5) * 1.1 * wild * np.clip(s * 2.2, 0, 1); v = y / w + wob
    n = fbm(s * 3.2, y / size * 3.0 + wob, seed + 3, 5)
    g = fbm(s * 2.4 + 3, y / size * 5.5 + wob * 2, seed + 21, 4)
    e = np.where(x > 0, 1.22 - np.hypot(x / (size * 0.95), y / size) * 1.05, 1.22 - np.abs(v) * 0.95 - np.clip(s, 0, 2) * 0.72) + (n - 0.55) * (0.6 + 0.8 * np.clip(s * 3, 0, 1)) + (g - 0.55) * 1.1 * np.clip(s * 4 + 0.35, 0, 1)
    return ramp(np.clip(e, 0, 1), *cols) * 1.35 * k


def rays(col, at=(0, 0), n=16, seed=5, inner=0.1, k=1.0, soft=1.0, reach=1.6):
    """Shafts of light from a point."""
    a = np.arctan2(Y - at[1], X - at[0]) / math.tau; r = np.hypot(X - at[0], Y - at[1])
    g = _grid(seed); t = (a % 1) * n; i = np.floor(t).astype(int) % n; f = t - np.floor(t)
    v = g[1, i] * (1 - f) + g[1, (i + 1) % n] * f; v2 = noise((a % 1) * 64, 0.3, seed + 2) if n > 12 else v
    m = smooth(0.35, 0.95, v * 0.75 + v2 * 0.35) ** 1.3 * smooth(inner * 0.4, inner * 1.6, r) * np.clip(1 - r / reach, 0, 1) ** soft
    return rgb(col) ** 1.5 * m[..., None] * 1.15 * k


def flare(col, at=(0, 0), r=0.3, k=1.0, core='#ffffff'):
    d = np.hypot(X - at[0], Y - at[1]) / r
    return rgb(col) * (np.exp(-d * 1.25) * 0.95 * k)[..., None] + rgb(core) * (np.exp(-(d * 2.3) ** 2) * 1.25 * k)[..., None]


def star(col, at, r, k=1.0, ang=0):
    x, y = turn(X - at[0], Y - at[1], ang); x, y = np.abs(x) / r, np.abs(y) / r
    m = np.clip(1 - x, 0, 1) ** 2 * np.exp(-(y * 14) ** 1.3 / (0.12 + np.clip(1 - x, 0, 1))) + np.clip(1 - y, 0, 1) ** 2 * np.exp(-(x * 14) ** 1.3 / (0.12 + np.clip(1 - y, 0, 1)))
    return rgb(col) * (np.exp(-np.hypot(x, y) * 4) * 0.6 * k)[..., None] + rgb('#ffffff') * (m * 1.5 * k)[..., None]


def sparks(col, n=26, seed=6, at=(0, 0), spread=1.0, size=0.016, k=0.8, inner=0.25, ang=None, wide=360):
    g = np.random.default_rng(seed); out = np.zeros((S, S), np.float32); n, size = math.ceil(n * .4), size * .75  # (few and fine: Steve 2026-12-28 wasn't "keen on the rapid fire sparks")
    for _ in range(n):
        a = g.random() * math.tau if ang is None else math.radians(ang + (g.random() - 0.5) * wide); r = inner + (spread - inner) * g.random() ** 0.8
        cx, cy, s = at[0] + math.cos(a) * r, at[1] + math.sin(a) * r, size * (0.5 + g.random() * 1.1)
        x, y = turn(X - cx, Y - cy, math.degrees(a)); d = np.hypot(x / 2.6, y) / s; out += np.exp(-d * d) * 1.5 + 0.18 * np.exp(-d * 0.55)
    return (rgb(col) * 0.8 + 0.2 * rgb('#ffffff')) * out[..., None] * k


def _zig(a, b, rough, g, n=6):
    pts = [np.array(a, float), np.array(b, float)]
    for i in range(n):
        new = [pts[0]]
        for p, q in zip(pts, pts[1:]):
            d = q - p; new += [(p + q) / 2 + np.array([-d[1], d[0]]) * (g.random() - 0.5) * rough, q]
        pts = new
    return np.array(pts)


def _line(pts, taper=(1, 1)):
    """How far each spot is from a broken line, and how far along it."""
    d = np.full((S, S), 9.0, np.float32); w = np.ones((S, S), np.float32); n = len(pts) - 1
    for i in range(n):
        a, e = pts[i], pts[i + 1] - pts[i]; t = np.clip(((X - a[0]) * e[0] + (Y - a[1]) * e[1]) / max(1e-9, e @ e), 0, 1)
        q = np.hypot(X - a[0] - e[0] * t, Y - a[1] - e[1] * t); m = q < d; d = np.where(m, q, d); w = np.where(m, taper[0] + (taper[1] - taper[0]) * (i + t) / n, w)
    return d, w


def bolt(a, b, col='#5a9cff', w=0.035, seed=7, rough=0.55, forks=3, k=1.0, n=5):
    """Lightning from a to b, with forks."""
    g = np.random.default_rng(seed); main = _zig(a, b, rough, g, n); out = np.zeros((S, S, 3), np.float32)
    lines = [(main, w, (1, 0.6))]
    for _ in range(forks):
        i = g.integers(len(main) // 6, len(main) * 4 // 5); d = main[min(len(main) - 1, i + 6)] - main[i]; d = d / max(1e-6, np.hypot(*d))
        a2 = math.radians((25 + g.random() * 40) * (1 if g.random() < 0.5 else -1)); L = 0.35 + g.random() * 0.5
        lines.append((_zig(main[i], main[i] + np.array([d[0] * math.cos(a2) - d[1] * math.sin(a2), d[0] * math.sin(a2) + d[1] * math.cos(a2)]) * L, rough, g, n - 1), w * 0.55, (1, 0.1)))
    for pts, ww, tp in lines:
        d, t = _line(pts, tp); d = d / (ww * t); out += rgb(col) * (np.exp(-d * 0.42) * 0.5 + np.exp(-(d * 0.6) ** 2) * 0.9)[..., None] + rgb('#ffffff') * (np.exp(-(d * 1.35) ** 4) * 1.5)[..., None]
    return out * k


def slash(cols, c=(0, 0), R=0.95, a0=20, a1=170, w=0.3, seed=8, k=1.0, sq=1.0, tilt=0):
    """A sweep of a blade: a crescent, hot along its outer edge and trailing off inside in streaks."""
    x, y = turn(X - c[0], Y - c[1], tilt); y = y / sq; r = np.hypot(x, y); a = (np.degrees(np.arctan2(y, x)) - a0) % 360; t = a / (a1 - a0)
    env = np.where(t < 1, np.clip(np.sin(np.clip(t, 0, 1) * math.pi), 0, 1) ** 0.65, 0); u = (R - r) / (w * np.maximum(env, 1e-3))
    n = noise(r * 30, a / 40, seed) * 0.6 + noise(r * 70, a / 60, seed + 1) * 0.4
    e = np.where((u > 0) & (u < 1), 1 - u * 0.85 + (n - 0.5) * 0.6 * np.clip(u, 0, 1) ** 0.5, np.where(u <= 0, 1 + u * w * 28, 0)) * (env > 0.01) * np.clip(env * 1.6, 0, 1)
    return ramp(np.clip(e, 0, 1), *cols) * 1.3 * k


def swirl(cols, c=(0, 0), arms=3, twist=2.2, seed=9, R=1.25, k=1.0, thick=0.5, flip=1, eye=0.12):
    """A whirl of light winding into its middle."""
    x, y = X - c[0], Y - c[1]; r = np.hypot(x, y); a = np.arctan2(y, x) * flip
    p = a * arms + twist * arms * np.log(np.maximum(r, 0.03)) + (fbm(X * 2, Y * 2, seed) - 0.5) * 1.5
    n = fbm(r * 5, np.sin(a) + np.cos(a) * 2 + r, seed + 2, 4); e = (0.5 + 0.5 * np.sin(p)) ** (1 / thick) * np.clip(1.15 - r / R, 0, 1) * (0.55 + 0.75 * n) + 0.9 * np.exp(-(r / eye) ** 2)
    return ramp(np.clip(e, 0, 1), *cols) * 1.35 * k


def smoke(col, seed=10, at=(0, 0), r=1.0, scale=1.8, k=1.0, lo=0.42, hi=0.85):
    """Drifting murk: how thick it is, for `paint` with a colour or `add`."""
    q = fbm(X * scale, Y * scale, seed, 4); n = fbm(X * scale + q * 2.2, Y * scale + q * 1.4, seed + 4, 5)
    m = smooth(lo, hi, n) * np.clip(1.25 - np.hypot(X - at[0], Y - at[1]) / r, 0, 1) * k
    return rgb(col) * (0.5 + 0.9 * n)[..., None] * m[..., None]


def drops(p, spots, col='#c80c16', shine='#ffb0a0'):
    """Round fat drops, tails up: (x, y, size, lean)."""
    for x0, y0, s, *l in spots:
        x, y = turn(X - x0, Y - y0, l[0] if l else 0); x, y = x / s, y / s; w = np.where(y > 0, np.clip(1 - y / 2.1, 0, 1) ** 1.15, np.sqrt(np.clip(1 - y * y, 0, 1)))
        e = np.where((y > -1) & (y < 2.1), w - np.abs(x), -1); m = smooth(0, 0.14, e)
        body = rgb(col) * (0.45 + 0.9 * np.clip(0.55 - x * 0.45 + y * 0.35, 0, 1.2))[..., None]
        p.dim(blur(m, 0.03), 0.6); p.paint(body, m); hl = np.exp(-(((x + 0.33) / 0.2) ** 2 + ((y - 0.15) / 0.36) ** 2)); p.add(rgb(shine) * (hl * m * 1.2)[..., None])


def splat(seed=12, at=(0, 0), ang=0, size=1.0, n=60, wide=70, stretch=2.6):
    """Blood flung one way: how thick it lies."""
    g = np.random.default_rng(seed); out = np.zeros((S, S), np.float32)
    for i in range(n):
        a = math.radians(ang + (g.random() - 0.5) * wide * (0.4 + g.random())); r = (g.random() ** 0.8) * 1.25 * size; s = (0.085 * (1 - r / 1.7) * (0.3 + g.random() ** 2 * 1.3)) * size + 0.008
        x, y = turn(X - at[0] - math.cos(a) * r, Y - at[1] - math.sin(a) * r, math.degrees(a)); out = np.maximum(out, 1.35 - np.hypot(x / (1 + (stretch - 1) * r), y) / s)
    return smooth(0, 0.5, out)


def tear(a, b, w=0.12, seed=13, bow=0.15, rough=0.25):
    """A rent torn by a claw, widest in the middle: how far inside it each spot is (0 at its lip, 1 at its heart)."""
    a, b = np.array(a, float), np.array(b, float); L = np.hypot(*(b - a)); x, y = turn(X - a[0], Y - a[1], math.degrees(math.atan2(*(b - a)[::-1]))); t = x / L
    y = y - bow * 4 * t * (1 - t) * L; env = np.where((t > 0) & (t < 1), np.clip(np.sin(np.clip(t, 0, 1) ** 0.8 * math.pi), 0, 1) ** 0.8, 0)
    j = (fbm(t * 9, 0.5, seed, 4) - 0.5) * rough * 2; return np.clip((w * env * (1 + j) - np.abs(y)) / (w * 0.6), -1, 1)


def rents(p, marks, hot='#ff3a20', deep='#2a0204', lip='#ffd8b0', glow=0.8):
    """Claw marks through the picture."""
    for a, b, w, s in marks:
        t = tear(a, b, w, s); p.add(rgb(hot) * (blur(np.clip(t, 0, 1), 0.05) * 1.2 * glow)[..., None])
        p.paint(ramp(np.clip(t, 0, 1), (0, lip), (0.18, hot), (0.6, deep), (1, '#0a0002')), smooth(-0.02, 0.1, t))


def shards(spec, m=ICE, facets=6):
    """Crystals for `solid`: each (foot, tip, width)."""
    def parts(p):
        d = None
        for a, b, w in spec:
            a, b = V(*a), V(*b); L = float(length(b - a)); u = (b - a) / L; q = p - a; h = q @ u; s = np.cross(u, V(0.2, 0.3, 0.93)); s /= length(s); o = np.cross(u, s)
            qs, qo = q @ s, q @ o; r = np.max([qs * math.cos(i * math.tau / facets + 0.3) + qo * math.sin(i * math.tau / facets + 0.3) for i in range(facets)], 0)
            top = L * 0.72; ww = np.where(h > top, w * (L - h) / (L - top), w * (0.8 + 0.2 * h / top)); e = np.maximum((r - ww) * 0.86, -h); d = e if d is None else np.minimum(d, e)
        return [(d, m)]
    return parts


# ---- the game's own models (scripts/icons/cast.py) ----

_casts = {}
AXES = {'arced_war_axe', 'gorehowl', 'havocs_call'}
def model(name, zoom=1.0, at=(0, 0), ang=0, flip=False, rim='#ffffff', rimk=1.1, tint=None, tintk=0.5, light=1.0, shine=0.35, edge=0.6, seed=1, sat=1.0, under='#5a70b0', chop=True, wear=.8):
    """One of the game's models, turned `ang` degrees anticlockwise, `zoom`ed and moved to `at`, lit as `solid` lights. An axe's edge faces down, into the chop (Steve 2026-12-26), whatever `flip` says, unless not `chop`. `tint` washes it in a colour."""
    import os
    if chop and name in AXES: flip = ang % 360 < 180
    if name not in _casts:
        z = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'casts', name + '.npz')); a = z['albedo'].astype(np.float32) / 255
        _casts[name] = (np.concatenate([a[..., :3] ** 2.2, a[..., 3:]], -1), z['normal'].astype(np.float32) / 127, z['ao'].astype(np.float32) / 255)
    alb, nor, ao = _casts[name]; x, y = turn(X - at[0], Y - at[1], ang); x, y = x / zoom, y / zoom; x = -x if flip else x
    c = [(1 - y) * S / 2 - 0.5, (x + 1) * S / 2 - 0.5]; get = lambda im: ndi.map_coordinates(im, c, order=1, mode='constant')
    a = get(alb[..., 3]); w = np.maximum(a, 1e-3); C = np.stack([get(alb[..., i] * alb[..., 3]) for i in range(3)], -1) / w[..., None]; o = get(ao * alb[..., 3]) / w
    N = np.stack([get(nor[..., i] * alb[..., 3]) for i in range(3)], -1); N /= np.maximum(np.sqrt((N * N).sum(-1, keepdims=True)), 1e-4); N[..., 0] *= -1 if flip else 1
    t = math.radians(ang); N = np.stack([N[..., 0] * math.cos(t) - N[..., 1] * math.sin(t), N[..., 0] * math.sin(t) + N[..., 1] * math.cos(t), N[..., 2]], -1)
    l = C @ V(0.3, 0.59, 0.11); C = np.clip(l[..., None] + (C - l[..., None]) * sat, 0, 1)
    if tint is not None: C = C * (1 - tintk) + rgb(tint) * (l[..., None] * 1.6 + 0.05) * tintk
    L = V(-0.55, 0.62, 0.62); L /= length(L); lit = N @ L; g = 0.72 + 0.55 * fbm(x * 8, y * 4, seed, 4)
    k = ndi.gaussian_filter(a, 1.4); nx, ny = [ndi.gaussian_filter(N[..., i] * a, 1.4) / np.maximum(k, 1e-3) for i in (0, 1)]; bend = np.gradient(nx, axis=1) - np.gradient(ny, axis=0)
    d = smooth(-0.15, 1.0, lit); d = 0.5 * d + 0.5 * smooth(0.3, 0.6, d); o = 0.25 + 0.75 * o; kc = rgb('#fff0d8')
    v = C * g[..., None] * (kc * (1.35 * light * d)[..., None] + rgb(under) * (0.32 * (0.6 - 0.4 * N[..., 1]))[..., None]) * o[..., None]
    v = v * (1 + edge * 1.5 * np.clip(bend * 5 - 0.06, 0, 1) - 0.5 * np.clip(-bend * 5, 0, 1))[..., None] + (edge * 0.12 * np.clip(bend * 6 - 0.35, 0, 1) * (0.3 + d))[..., None] * kc
    H = L + V(0, 0, 1); H /= length(H); v = v + (shine * np.clip(N @ H, 0, 1) ** 22)[..., None] * (kc * 0.4 + C)
    R = V(0.75, -0.1, -0.35); R /= length(R); back = np.clip(N @ R, 0, 1) + 0.35 * np.clip(-N[..., 0] * 0.6 + N[..., 1] * 0.2 - 0.2, 0, 1)
    v = v + rgb(rim) * (rimk * back * (1 - np.clip(N[..., 2], 0, 1)) ** 1.4)[..., None] * (0.35 + C)
    a = smooth(0.3, 0.75, a); l = Layer(v * a[..., None], a); return worn(l, ang, wear, seed + 3) if wear else l


def worn(l, ang=0, k=1.0, seed=3, cuts=34, warm='#6a5040', cool='#7088b0'):
    """Metal that has been used (Steve 2026-12-29: "They both need more texture"): the smith's streaks along its length (`ang`), hammer marks that
    catch the light, dirt in the hollows, warm and cool stains, and scratches, each a dark cut with a bright lip."""
    g = np.random.default_rng(seed); x, y = turn(X, Y, ang); grey = l.col @ V(.3, .59, .11); on = l.a > .5; top = max(1e-3, np.percentile(grey[on], 90)) if on.any() else 1
    s = .5 * noise(x * 26, y * 1.1, seed) + .5 * noise(x * 60, y * 2.2, seed + 1) if cuts else .5 * fbm(x * 13, y * 13, seed, 4) + .5 * fbm(x * 5, y * 5, seed + 1, 4); h = fbm(x * 9, y * 3.2, seed + 2, 4); b = ndi.gaussian_filter(h, S / 256); gy, gx = np.gradient(b, 2 / S); ham = np.clip((.55 * gx + .62 * gy) * .06, -.3, .4)
    pit = smooth(.63, .74, fbm(x * 13, y * 11, seed + 4, 3)); dirt = smooth(.5, .72, fbm(x * 2.6, y * 2.1, seed + 5, 4))
    m = 1 + k * (1.0 * (s - .5) + ham - .14 * pit - .22 * dirt); cut, lip = np.zeros((S, S)), np.zeros((S, S)); N = np.argwhere(on)
    for i in range(cuts if len(N) else 0):
        r, c = N[g.integers(len(N))]; a = math.radians(ang + g.choice((62, -58, 40, 84)) + g.normal() * 14); L = g.uniform(.05, .2); u, v = X - X[r, c], Y - Y[r, c]; t = u * math.cos(a) + v * math.sin(a); q = -u * math.sin(a) + v * math.cos(a); e = np.clip(1 - np.abs(t) / L, 0, 1) ** .5; w = .0085
        cut = np.maximum(cut, smooth(w, w * .3, np.abs(q)) * e); lip = np.maximum(lip, smooth(w, w * .3, np.abs(q + w * 1.5)) * e)
    m = m * (1 - .5 * k * cut) ; c = l.col * np.clip(m, .12, 2)[..., None]; st = smooth(.45, .7, fbm(x * 1.9, y * 1.5, seed + 6)) - smooth(.55, .3, fbm(x * 1.9, y * 1.5, seed + 6))
    lum = (c @ V(.3, .59, .11))[..., None]; c = c + (rgb(warm) * 2.6 * lum - c) * (np.clip(st, 0, 1) * .3 * k)[..., None] + (rgb(cool) * 2.4 * lum - c) * (np.clip(-st, 0, 1) * .24 * k)[..., None]
    out = Layer((c + (lip * grey * .8 * k)[..., None]) * (l.a > 0)[..., None], l.a)
    if hasattr(l, 'which'): out.which = l.which
    return out

def furry(l, ang=0, k=1.0, seed=3, rag=.05):
    """A layer grown over with fur lying along `ang`: strands light and dark, and a ragged edge."""
    w = 26 * (fbm(X * 1.6, Y * 1.6, seed + 3) - .5); x, y = turn(X, Y, ang); a = np.radians(w); x, y = x * np.cos(a) + y * np.sin(a), y * np.cos(a) - x * np.sin(a)
    s = .6 * noise(x * 30, y * 3.4, seed) + .4 * noise(x * 62, y * 6, seed + 1); m = noise(x * 9, y * 2.6, seed + 2); t = math.radians(ang); yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); q = (s - .5) * rag * S; c = [yy + math.cos(t) * q, xx + math.sin(t) * q]
    al = np.maximum(l.a, ndi.map_coordinates(l.a, c, order=1, mode='nearest')) if rag else l.a; col = np.stack([ndi.map_coordinates(l.col[..., i], c, order=1, mode='nearest') for i in range(3)], -1) if rag else l.col
    col = np.where((l.a > .5)[..., None], l.col, col); return Layer(col * np.clip(1 + k * (1.5 * (s - .5) + .6 * (m - .5)), .15, 2.2)[..., None] + col * (k * .5 * smooth(.72, .9, s))[..., None], al)

def steel(p, pts, ang=45, cols=((0, '#16161c'), (.3, '#4c4e58'), (.55, '#8e9098'), (.8, '#cfd0d6'), (1, '#fbfaf4')), bevel=.13, rim='#ffffff', k=1.0, seed=3, line=None, halo=None, halok=.6, shadow=.7, spine=.0, light=1.0, nick=.012, shine=.5, lay=True):
    """A blade (or any forged piece) from its outline in the picture: ground faces meeting in ridges, forged, scratched and nicked. `spine`: how
    dark a groove runs inside the bevel; `line`: a bright line drawn round it, as WoW draws them. Returns its layer and how far inside each spot is."""
    d = -poly(np.stack([X.ravel(), Y.ravel()], -1), pts).reshape(S, S); d = d - nick * 2 * smooth(.5, .72, fbm(X * 9, Y * 9, seed + 9)) * smooth(.09, 0, d)
    e = 2 / S; h = np.minimum(d, bevel) * (.95 if bevel else 1) + .16 * np.clip(d - bevel, 0, .5); gy, gx = np.gradient(ndi.gaussian_filter(h, S / 256 * 1.2), e); N = np.stack([-gx, -gy * -1, np.full_like(gx, .62)], -1); N /= np.sqrt((N * N).sum(-1, keepdims=True)); L = V(-.55, .66, .5); L /= length(L); f = N @ L
    n = fbm(X * 4, Y * 4, seed, 4); c = ramp(np.clip(.08 + .86 * smooth(-.35, 1.0, f) + .3 * (n - .5), 0, 1), *cols) * light; H = L + V(0, 0, 1); H /= length(H); c = c + (shine * np.clip(N @ H, 0, 1) ** 24)[..., None] * rgb(rim)
    ridge = smooth(.022, .004, np.abs(d - bevel)); c = c * (1 + .5 * ridge * (f > .3) - .3 * ridge * (f <= .3))[..., None]
    if spine: c = c * (1 - spine * smooth(bevel + .02, bevel + .07, d))[..., None]
    a = smooth(-.008, .008, d); l = worn(Layer(np.clip(c, 0, 3) * a[..., None], a), ang, k, seed); l.col = l.col + (rgb(rim) * (smooth(.026, .006, np.abs(d - .012)) * np.clip(f + .25, .12, 1) * .75)[..., None]) * a[..., None]
    if lay:
        if line: p.paint(np.broadcast_to(rgb(line), (S, S, 3)), smooth(-.045, -.03, d) * 1.0)
        p.lay(l, halo=halo, halok=halok, shadow=0 if line else shadow)
    return l, d


def spirit(l, cols, seed=20, gain=1.5, tatter=0.6, drift=(0.0, 0.0), k=1.0):
    """A painted subject turned to light, smoke or shadow: its shading becomes the glow, its edges torn and drifting off."""
    lum = (l.col @ V(0.35, 0.5, 0.15)); lum = np.clip(lum * gain * 0.62, 0, 1.1) ** 1.15
    n = fbm(X * 3, Y * 3, seed, 4); m = fbm(X * 3 + 4, Y * 3 + 9, seed + 5, 4); q = tatter * 0.12 * S / 2
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32); c = [yy + (n - 0.5) * q, xx + (m - 0.5) * q]
    e = ndi.map_coordinates(lum, c, order=1, mode='nearest'); a = ndi.map_coordinates(l.a, c, order=1, mode='nearest')
    if drift != (0.0, 0.0):  # (streaming off that way)
        t = np.zeros_like(e)
        for i in range(1, 9): j = i / 8; t = np.maximum(t, ndi.map_coordinates(a * (0.25 + 0.6 * e), [c[0] + drift[1] * j * S / 2 + (m - 0.5) * q * 3 * j, c[1] - drift[0] * j * S / 2 + (n - 0.5) * q * 3 * j], order=1, mode='constant') * (1 - j) * 0.75)
        e = np.maximum(e, t * (0.6 + 0.8 * n))
    e = e * (0.75 + 0.5 * fbm(X * 5, Y * 5, seed + 9, 4)) + 0.35 * np.clip(blur(a, 0.09), 0, 1) * (1 - a)
    return ramp(np.clip(e, 0, 1), *cols) * 1.35 * k


def shade(l, inner='#050208', edge='#ff8020', w=0.03, k=1.0):
    """A subject as a black shape against the light, its edges burning."""
    rimm = np.clip(l.a - ndi.gaussian_filter(l.a, w * S / 2), 0, 1) * 2
    return Layer((rgb(inner) + rgb(edge) * (rimm * k)[..., None]) * l.a[..., None], l.a)


def blood(p, m, cols=('#3a0206', '#c40e16', '#ff7a60')):
    """A wet splash laid on, its edges dark and its swells catching the light."""
    h = blur(m, 0.02) + 0.6 * blur(m, 0.06); g = np.gradient(h, axis=1) * 0.6 + np.gradient(h, axis=0) * 0.8; lit = np.clip(0.42 + g * 5 + (fbm(X * 6, Y * 6, 41) - 0.5) * 0.5, 0, 1)
    p.dim(blur(m, 0.03), 0.5); p.paint(ramp(lit, (0, cols[0]), (0.5, cols[1]), (0.92, cols[1]), (1, cols[2])), smooth(0.15, 0.6, m))
