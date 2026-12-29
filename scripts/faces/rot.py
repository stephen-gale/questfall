# The Undead's rotting faces (WoW's Features), carved and painted on the sheet faces.py works on: seen from the front, in a human head's
# measurements. Each after its pictures in the census (docs/customisation.md).
import numpy as np

IVORY, GUM, PIT = np.array([0.80, 0.72, 0.50]), np.array([0.30, 0.14, 0.16]), np.array([0.10, 0.06, 0.08])


def teeth(x, y, y0, h, w=0.021, up=False, seed=3):
    """A row of teeth, their roots at y0 and h long (up: standing up from it): how much of each point is tooth, and its shade."""
    n = np.floor(x / w); r = np.sin(n * 12.9898 + seed) * 43758.5453; r = r - np.floor(r); long = h * (0.72 + 0.34 * r); u = (x / w - n) * 2 - 1; t = (y - y0) * (1 if up else -1) / long
    s = np.clip(1.25 - np.maximum(np.abs(u) ** 3 * 1.28 + np.clip(t, 0, 2) ** 5 * 0.95, 0), 0, 1) * (t > 0); s = np.clip(s * 4, 0, 1) * (t < 1.03)
    return s, (0.72 + 0.4 * (1 - np.abs(u) ** 2)) * (0.8 + 0.2 * r) * (1 - 0.3 * np.clip(0.25 - t, 0, 1) * 4)


def carve(L, z, m, X, Y, K):
    ss, bump, line, blur, noise = K['ss'], K['bump'], K['line'], K['blur'], K['noise']; a = np.abs(X); g = L.get; man = L['rot'] == 'man'
    (ex, ey), my, mw, ny = L['eye'], L['mouth_y'], L['mouth_w'], L['nose_y']; over = m['over'] = []; rag = noise(6) * 0.0045 + noise(2.5) * 0.002
    def lay(k, colour, shade=0.0): over.append((np.clip(k, 0, 1), np.array(colour, float), shade))
    def hole(d, deep, ink=PIT, rim=1.0):                                         # (d: under 1 inside, its edge soft)
        nonlocal z
        k = ss(1.08, 0.82, d); z = z - deep * ss(1.0, 0.45, d) + 0.004 * rim * np.exp(-((d - 1.12) / 0.12) ** 2); lay(np.exp(-((d - 1.02) / 0.16) ** 2) * 0.6 * rim, (0.42, 0.26, 0.28), 0.2); lay(k, ink); return k
    if man:                                                                   # (the seam of the skull down the brow, the long folds of a dry upper lip and neck)
        f = np.exp(-(X / 0.004) ** 2) * ss(ey + 0.1, ey + 0.14, Y) * ss(ey + 0.4, ey + 0.3, Y); z = z - 0.003 * f; lay(f * 0.3, (0.2, 0.16, 0.24))
        for x_, k_ in ((0.035, 0.5), (0.062, 0.7), (0.092, 0.6)): f = np.exp(-((a - x_) / 0.005) ** 2) * ss(my + 0.012, my + 0.03, Y) * ss(ny - 0.02, ny - 0.045, Y); z = z - 0.002 * f; lay(f * 0.14 * k_, (0.2, 0.16, 0.24))
    f = 0                                                                     # (gaunt lines from the cheekbone to the jaw)
    for x_, k_ in ((0.17, 0.8), (0.2, 1.0), (0.232, 0.7)): f = f + k_ * np.exp(-((a - x_ - 0.12 * (Y - my)) / 0.0085) ** 2) * ss(my - 0.09, my - 0.02, Y) * ss(ey - 0.12, ey - 0.17, Y)
    z = z - 0.003 * f; lay(f * (0.16 if man else 0.08), (0.2, 0.15, 0.24))
    if g('sores') == 'slits':
        spots = [(0.036, ey + 0.2, 0.0085, 0.03, 0), (0.098, ey + 0.178, 0.0085, 0.03, -0.12), (0.185, ey - 0.075, 0.006, 0.021, 0.2), (0.115, ey - 0.085, 0.0045, 0.014, 0)] if man else \
                [(0.022, ey + 0.165, 0.0095, 0.012, 0), (0.05, ey + 0.187, 0.009, 0.013, 0.3), (0.082, ey + 0.178, 0.007, 0.017, -0.2), (0.108, ey + 0.196, 0.0085, 0.011, 0), (0.2, ey - 0.1, 0.0085, 0.012, 0.3), (0.222, ey - 0.13, 0.006, 0.01, 0), (0.17, my - 0.045, 0.007, 0.011, 0)]
        for x_, y_, w, h, t in spots:
            for s in (1, -1): dx, dy = X * s - x_ - rag * 0.3, Y - y_ - (0.006 if s < 0 else 0); u = dx * np.cos(t) + dy * np.sin(t); v = dy * np.cos(t) - dx * np.sin(t); hole(np.abs(u) / w + (np.abs(v) / h) ** 1.5 if man else np.hypot(u / w, v / h), 0.011, (0.2, 0.09, 0.1))
    if g('sores') == 'torn':
        flesh = (0.2, 0.12, 0.1)
        if man:
            for s in (1, -1):
                x, y = X * s - 0.082 - rag, Y - (ey + 0.2); arch = np.abs(y - 0.028 + np.abs(x) * 1.35) / (0.0095 + 0.05 * np.abs(x)); hole(np.where(np.abs(x) < 0.043, arch, 9), 0.008, flesh)   # (torn up to a point)
        else:
            for x_, y_, r in ((-0.075, 0.18, 0.0135), (0.03, 0.2, 0.011), (0.1, 0.165, 0.0125), (-0.02, 0.16, 0.008), (0.165, 0.145, 0.009)): hole(np.hypot(X - x_ - rag, Y - ey - y_) / r, 0.01, flesh)
        for s in (1, -1):                                                     # (the flesh gone in strips under each eye)
            x, y = X * s, Y - rag * 0.6
            for x_, top, foot, w in ((0.105, 0.062, 0.105, 0.0075), (0.13, 0.058, 0.135, 0.011), (0.16, 0.058, 0.17, 0.0125), (0.19, 0.055, 0.14, 0.01)):
                t = (ey - top - y) / (foot - top); hole(np.where((t > -0.15) & (t < 1.1), np.abs(x - x_ - 0.02 * t - rag * 0.45 - 0.004 * np.sin(y * 160 + x_ * 90)) / (w * np.clip(1.15 - t * 0.8, 0.1, 1.1)) + np.clip(-t, 0, 1) * 6, 9), 0.008, flesh, 0.7)
    gape = g('gape', 0)
    if g('gash') == 'holes':
        lo, hi = (my - 0.035, ny - 0.0) if man else (my - 0.006, my + 0.03)
        x0, x1 = (0.163, 0.285) if man else (mw + 0.005, 0.285); mid = (lo + hi) / 2 + (a - x0) * (0.24 if man else 0.36); half = (hi - lo) / 2 * np.sqrt(np.clip(1 - ((a - (x0 + x1) / 2) / ((x1 - x0) / 2)) ** 2, 0, 1)) ** (0.6 if man else 0.8)
        d = np.where((a > x0) & (a < x1), np.abs(Y - mid + rag * 1.5) / np.maximum(half, 1e-3), 9); k = hole(np.minimum(d, 4), 0.034 if man else 0.02)
        for j in range(5 if man else 6):                                       # (strings of flesh still across it)
            c = x0 + (x1 - x0) * (0.12 + 0.18 * j if man else 0.1 + 0.16 * j); st = np.exp(-((a - c - 0.25 * (Y - mid) * (1 if j % 2 else -0.6) - rag) / (0.0052 if man else 0.0036)) ** 2) * k; z = z + 0.022 * st; lay(st * (0.95 if j % 2 else 0.8), (0.5, 0.42, 0.48) if j % 2 else (0.36, 0.24, 0.28), 0.5)
    if g('bone') or g('gash') == 'toothy':
        bone = np.array([0.42, 0.39, 0.42]) if g('bone') else np.array([0.60, 0.63, 0.58]); toothy = not g('bone')
        # What the skin's gone from: the lower jaw, and (Toothy) the cheeks up to their bones.
        edge = line(a, [(0, my - 0.003), (mw * 0.8, my - 0.004), (mw * 1.25, my + 0.004), (0.2, my + (0.02 if man else 0.012)), (0.27, my + 0.05), (0.33, my + 0.09)]) + rag * 2.4 + 0.006 * np.sin(a * 95) * ss(mw, mw * 1.3, a)
        k = ss(-0.003, 0.004, edge - Y) * ss(0.335, 0.315, a); z = z - 0.012 * k + 0.004 * np.exp(-((Y - edge - 0.004) / 0.006) ** 2) * ss(0.335, 0.315, a); lay(k, bone, 0.95); lay(np.exp(-((Y - edge) / 0.0045) ** 2) * ss(0.33, 0.3, a) * 0.85, (0.2, 0.12, 0.13))
        if not toothy:                                                         # (the bone's own shape: a groove under the teeth, a keel to the chin, its corners)
            z = z - 0.01 * k * np.exp(-((Y - my + 0.052) / 0.012) ** 2) * ss(0.2, 0.1, a) + 0.012 * k * bump(a, Y, 0.05, 0.022, 0.05, 0.02) + 0.01 * k * bump(a, Y, 0.23, 0.06, 0.05, 0.03)
            for x_ in (0.0, 0.045, 0.1, 0.155, 0.2): f = np.exp(-((a - x_ - rag * 1.6 - (0.03 - Y) * 0.2) / 0.003) ** 2) * k * ss(my - 0.045, my - 0.065, Y); z = z - 0.003 * f; lay(f * 0.4, (0.2, 0.17, 0.17))
        if not gape or toothy:
            s, sh = teeth(X, Y, my - 0.036, 0.034 if not toothy else 0.03, up=True); wide = ss(0.2 if toothy else mw * 1.15, (0.2 if toothy else mw * 1.15) - 0.02, a); band = k * wide * ss(my - 0.04, my - 0.034, Y)
            lay(band * 0.95, GUM * 0.7); z = z + 0.013 * s * band; lay(s * band, IVORY, 0.0); lay(s * band * np.clip(1.05 - sh, 0, 1), (0.3, 0.2, 0.1))
        if toothy:
            x0, x1 = mw * (1.0 if man else 1.05), 0.3; top = my + (0.052 if man else 0.024) + (a - x0) * (0.3 if man else 0.25); foot = my - 0.012 + (a - x0) * (0.12 if man else 0.22); mid, half = (top + foot) / 2, (top - foot) / 2 * np.clip((a - x0 + 0.004) / 0.02, 0, 1) ** 0.5 * np.clip((x1 - a) / 0.05, 0, 1) ** 0.5
            d = np.where((a > x0 - 0.003) & (a < x1), np.abs(Y - mid + rag * 1.5) / np.maximum(half, 1e-3), 9); c = hole(np.minimum(d, 4), 0.026 if man else 0.016)
            s, sh = teeth(a + 0.004, Y, top + 0.003, 0.045 if man else 0.022, 0.024 if man else 0.017, seed=9); inn = c * ss(0.262, 0.235, a); z = z + 0.012 * s * inn; lay(s * inn, IVORY * 0.92); lay(s * inn * np.clip(1.05 - sh, 0, 1), (0.3, 0.2, 0.1))
            for x_ in ((0.232, 0.262, 0.286) if man else (0.14, 0.18, 0.222, 0.262)): st = np.exp(-((a - x_ - 0.2 * (Y - mid) - rag) / 0.0048) ** 2) * c; z = z + 0.016 * st; lay(st * 0.9, (0.42, 0.33, 0.38), 0.5)
    if g('muzzle'):                                                           # (tanned leather sewn over nose and mouth, moulded to them)
        side = line(Y, [(-0.1, 0.1), (0.0, 0.118), (0.03, 0.135), (my - 0.03, 0.158), (my + 0.03, 0.156), (ny - 0.02, 0.138), (ny + 0.03, 0.09), (ny + 0.075, 0.045), (ny + 0.09, 0.0)]) + rag * 1.2 + 0.0035 * np.sign(np.sin(Y * 150))
        d = side - a; k = ss(-0.002, 0.003, d) * ss(ny + (0.082 if man else 0.068), ny + (0.074 if man else 0.06), Y) * ss(0.004, 0.012, Y); soft = blur(z, 5); z = z * (1 - k) + (soft * 0.55 + z * 0.45 + 0.013) * k
        lay(k, (0.27, 0.205, 0.15), 1.0); lay(k * np.clip(noise(3) * 0.5, 0, 0.5), (0.22, 0.14, 0.09)); lay(k * ss(0.012, 0.0, d) * 0.65, (0.16, 0.1, 0.07)); f = np.exp(-(np.abs(d + 0.006) / 0.006) ** 2) * (Y < ny + 0.07) * (Y > 0.01); lay(f * 0.55 * (1 - k), (0.18, 0.12, 0.16))
        for t in (0.03, 0.062): w = np.exp(-((Y - my + t - 0.5 * a * a + 0.002 * np.sin(X * 60)) / 0.0035) ** 2) * k * ss(0.13, 0.06, a); z = z - 0.003 * w; lay(w * 0.4, (0.14, 0.09, 0.06))
        dash = np.exp(-((Y * 34 - np.floor(Y * 34) - 0.5) / 0.17) ** 2) * ss(0.017, 0.013, d) * ss(-0.011, -0.007, d) * (Y > 0.012) * (Y < ny + 0.05); z = z + 0.004 * dash; lay(dash * 0.95, (0.13, 0.09, 0.08))
        f = np.exp(-((Y - my) / 0.003) ** 2) * ss(mw * 0.95, mw * 0.8, a); lay(f * 0.85, (0.08, 0.05, 0.04)); m['hush'] = k
    if g('straps'):                                                           # (two leather straps crossed on the bridge of the nose, studded)
        cx, cy, w = 0.0, ey - 0.012, 0.0215 if man else 0.018
        for s in (1, -1):
            t = 0.74 * s if man else 0.66 * s; u = (X - cx) * np.cos(t) + (Y - cy) * np.sin(t); v = -(X - cx) * np.sin(t) + (Y - cy) * np.cos(t); v = v + 0.16 * u * np.abs(u) * (1 if s > 0 else -1) * 0
            k = ss(w + 0.0015, w - 0.0015, np.abs(v)); bed = np.exp(-(np.maximum(np.abs(v) - w, 0) / 0.007) ** 2) * (1 - k); lay(bed * 0.5, (0.16, 0.12, 0.2)); flat = blur(z, 9); z = z * (1 - k) + (np.maximum(flat, z - 0.01) + 0.013 + 0.003 * ss(w, w * 0.6, np.abs(v))) * k
            lay(k, (0.17, 0.12, 0.10), 1.0); lay(k * np.exp(-((np.abs(v) - w * 0.72) / 0.0022) ** 2) * 0.6, (0.36, 0.26, 0.2)); m['hush'] = np.maximum(m.get('hush', 0), k)
            for q in (0.0, 0.098, 0.19, 0.28):
                r = np.hypot(np.abs(u) - q, v) / 0.0098; b = ss(1.05, 0.85, r); z = z + 0.007 * np.sqrt(np.clip(1 - r * r, 0, 1)); lay(b, (0.46, 0.42, 0.38), 0.6); lay(ss(0.5, 0.2, np.hypot(np.abs(u) - q + 0.0025, v - 0.0035) / 0.0098), (0.82, 0.78, 0.7)); lay(np.exp(-((r - 1.15) / 0.14) ** 2) * 0.7, (0.07, 0.05, 0.05))
    return z


def lay(c, glow, m, light):
    """What was carved, over the skin: each its colour, with (`shade`) this much of the face's own light on it."""
    for k, colour, shade in m['over']:
        lit = colour * (1 + (np.clip(light * 1.0, -0.6, 0.6) * shade))[..., None]; c = c + (np.clip(lit, 0, 1) - c) * k[..., None]
    return c, glow * (1 - np.clip(m['hush'], 0, 1)) if 'hush' in m else glow


# ---- An open mouth: rows of the mask of its own, between the lips ----
ROWS = np.array([0.0, 0.03, 0.1, 0.24, 0.4, 0.55, 0.7, 0.84, 0.95, 1.0])


def open_rows(V, at):
    V = V[np.abs(V - at) > 0.004]; i = int(np.sum(V > at)); T = np.full(len(V), np.nan)
    return np.r_[V[:i], np.full(len(ROWS), at), V[i:]], np.r_[T[:i], ROWS, T[i:]]


RISE = 0.42                                     # how far the upper lip lifts, beside how far the jaw drops
def shape(L, x): return np.sqrt(np.clip(1 - np.abs(x / (L['mouth_w'] * 0.8)) ** 2.1, 0, 1))


def gaped(L, P, T, ss):
    """The jaw dropped, and the mouth's inside set back between the lips."""
    G, my = L['gape'], L['mouth_y']; P = P.copy(); x = P[..., 0]; s = shape(L, x); first = int(np.flatnonzero(np.isfinite(T))[0]); after = first + len(ROWS)
    front = ss(-0.02, 0.16, P[..., 2]) * ss(0.36, 0.2, np.abs(x)); fall = G * (s + (1 - s) * ss(0.0, 0.085, my - P[..., 1])) * front
    low = P[after:].copy(); f = fall[after:]; P[after:, :, 1] -= f; P[after:, :, 2] -= f * 0.16
    high = RISE * G * (s + (1 - s) * ss(0.0, 0.07, P[..., 1] - my) * 0.5) * ss(0.075, 0.0, P[..., 1] - my) * front; P[:first, :, 1] += high[:first]
    a, b = P[first - 1], P[after]
    for i in range(first, after):
        t = T[i]; p = a + (b - a) * t; deep = np.interp(t, [0, 0.03, 0.1, 0.24, 0.4, 0.55, 0.7, 0.84, 0.95, 1], [0, 0.012, 0.02, 0.05, 0.1, 0.085, 0.045, 0.03, 0.012, 0]) * shape(L, b[:, 0]); P[i] = p; P[i, :, 2] -= deep
    return P


TONGUE = {'plum': (0.42, 0.13, 0.30), 'green': (0.10, 0.34, 0.24), 'brown': (0.34, 0.15, 0.12)}


def inside(L, img, gl, br, a, v, T, U, K, B):
    """What's seen in it: the gums and teeth above and below, the tongue lying in it, the dark behind."""
    ss, mix = K['ss'], K['mix']; h = len(T); r = v * (h - 1); i = np.flatnonzero(np.isfinite(T)); r0, r1 = i[0], i[-1]; t = np.interp(r, i, T[i]); k = (r > r0 - 0.5) & (r < r1 + 0.5); x = B[..., 0]; w = L['mouth_w'] * 0.8; s = shape(L, x)
    G = L['gape']; y = t * G * (1 + RISE) * np.maximum(s, 0.05); c = np.ones_like(img) * PIT * 0.75; tongue = np.array(TONGUE[L.get('lick', 'plum')])
    d = np.hypot(x / (w * 0.62), (t - 0.66) / 0.24); lit = np.clip(1.05 - d * 0.45, 0, 1.1) * (1 - 0.35 * np.exp(-(x / 0.005) ** 2)); c = mix(c, tongue[None, None] * lit[..., None], ss(1.05, 0.85, d))
    c = mix(c, GUM * 1.0, np.maximum(ss(0.016, 0.006, y), ss(0.018, 0.008, G * (1 + RISE) * s - y)) * 0.9)
    up, su = teeth(x, -y, -0.006, 0.021, 0.02); lo, sl = teeth(x + 0.007, -(G * (1 + RISE) * s - y), -0.006, 0.0, 0.02) if False else teeth(x + 0.007, G * (1 + RISE) * s - y, 0.027, 0.02, 0.019)
    for q, sh in ((up, su), (lo, sl)): c = mix(c, IVORY[None, None] * sh[..., None], q * (np.abs(x) < w * 0.93))
    lipc = K['rgb'](L['lip_c']) * 0.55; c = mix(c, lipc, np.maximum(ss(0.05, 0.0, t), ss(0.95, 1.0, t)) * 0.8) if not L.get('bone') else c
    k = k & (np.abs(x) < w * 1.02) & (B[..., 2] > 0.05); keep = 1 - k.astype(float); return mix(img, c, k.astype(float)), gl * keep, br * keep
