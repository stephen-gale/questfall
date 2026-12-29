"""The bags (public/bags/bag0..6.webp: the one you start with, then each the merchant sells, BAG in tuning.ts), each one of
WoW's own by its name, shape and marks (the census: docs/bags.md) in our own painting, a colour a bag. paint.py paints them."""
from kit import *


def loop(pts, n=36):
    """A closed smooth outline through these corners."""
    from scipy.interpolate import CubicSpline
    q = np.array(list(pts) + [pts[0]], float); t = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T) ** .5)]
    return [tuple(a) for a in CubicSpline(t, q, bc_type='periodic')(np.linspace(0, t[-1], n, endpoint=False))]
_flat = {}
def flat(p, pts, soft=.045):
    """How far from an outline, worked out once on a grid and softened, so what's stuffed swells evenly from its corners."""
    k = (id(pts), soft); n = 320
    if k not in _flat:
        a = np.linspace(-1.6, 1.6, n, dtype=np.float32); u, v = np.meshgrid(a, a); d = poly(np.stack([u.ravel(), v.ravel()], -1), pts).reshape(n, n); g = ndi.gaussian_filter(d, soft / 3.2 * n); m = smooth(-.02, -.12, d)
        _flat[k] = (pts, d * (1 - m) + g * m)
    c = (p[:, :2] + 1.6) / 3.2 * (n - 1); return ndi.map_coordinates(_flat[k][1], [c[:, 1], c[:, 0]], order=1, mode='nearest')
def puff(p, pts, h, r, z=0.0):
    """An outline stuffed: `h` deep each way from `z`, its edges rounded over `r`."""
    d = flat(p, pts) + r; e = np.abs(p[:, 2] - z) - h + r
    return np.hypot(np.maximum(d, 0), np.maximum(e, 0)) + np.minimum(np.maximum(d, e), 0) - r
def on(f, pts, lift=0.0, n=None):
    """These (x, y) spots laid on the front of `f`, a smooth line through them if `n`."""
    q = curve(pts, n) if n else np.array(pts, float); P = np.concatenate([q, np.full((len(q), 1), 1.6)], 1).astype(np.float32)
    for _ in range(90): P[:, 2] -= f(P) * .7
    P[:, 2] = np.clip(P[:, 2], -.2, 1.5) + lift; return P
def cord(p, P, r): return np.minimum.reduce([rod(p, a, b, r) for a, b in zip(P, P[1:])])
def threads(*many):
    """Many fine cords at once, each (line, thickness), found by the nearest of the spots along them: quick however many."""
    from scipy.spatial import cKDTree
    sets = {}
    for P, r in many:
        P = np.asarray(P, float); L = np.linalg.norm(np.diff(P, axis=0), axis=1); t = np.r_[0, np.cumsum(L)]; k = np.linspace(0, t[-1], max(2, int(t[-1] / r * 2.5))); sets.setdefault(r, []).append(np.stack([np.interp(k, t, P[:, i]) for i in range(3)], -1))
    trees = [(r, cKDTree(np.concatenate(v))) for r, v in sets.items()]
    return lambda p: np.minimum.reduce([t.query(p, workers=1)[0].astype(np.float32) - r for r, t in trees])
def twist(p, P, r, turns=9):
    """Two strands laid round each other along a line."""
    P = np.array(P, float); n = len(P); d = np.gradient(P, axis=0); d /= np.linalg.norm(d, axis=1)[:, None]; u = np.cross(d, V(0, 0, 1)); u /= np.maximum(np.linalg.norm(u, axis=1), 1e-3)[:, None]; w = np.cross(d, u)
    a = np.linspace(0, turns * math.pi, n)[:, None]; o = (np.cos(a) * u + np.sin(a) * w) * r * .62
    return np.minimum(cord(p, P + o, r * .62), cord(p, P - o, r * .62))
def sewn(p, P, r, long, lean=0.0):
    """Stitches over a seam at each spot, `long` each way across it."""
    d = None
    for i, a in enumerate(P):
        t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]; t = t / max(1e-6, np.linalg.norm(t)); m = np.array([-t[1], t[0], 0]) * long + t * lean
        e = horn(p, [a - m - (0, 0, r * .8), a + (0, 0, r * .9), a + m - (0, 0, r * .8)], r, r, 5, .001); d = e if d is None else np.minimum(d, e)
    return d
_c = lambda c, s=.3, g='brush', t=14, **k: stuff(c, s, t, g, **k)
KEY = (-.3, .55, .9)  # (lit more from the front than the other icons: a bag shows its face)


def spots(cx, cy, s): return lambda *q: [((u - cx) / s, (cy - v) / s) for u, v in q]
def slab(p, pts, h, r, z=0.0, gx=0.0, gy=0.0, k=.8):
    """An outline stuffed on a slope: its face leans back by `gx` across and `gy` up."""
    q = p.copy(); q[:, 2] -= z + gx * p[:, 0] + gy * p[:, 1]; return puff(q, pts, h, r) * k


def side(p, x0, y0, x1, y1, k):
    """The bag turned a little: what's left of this line falls away behind the front, `k` steep."""
    q = p.copy(); q[:, 2] += k * np.maximum(0, x0 + (y0 - p[:, 1]) * (x1 - x0) / (y0 - y1) - p[:, 0]); return q
def aged(l, hot, seed, k=1.0, grain=1.0, at=(-.35, .45), scuff=1.0):
    """The hide's own painting over the light's: mottled, warm where the lamp falls and deep away from it, rubbed and scratched."""
    n, f = fbm(X * 3.2, Y * 3.2, seed, 5), fbm(X * 9, Y * 9, seed + 3, 4); g = np.clip(1 - np.hypot(X - at[0], Y - at[1]) / 1.7, 0, 1); lum = np.clip(l.col @ V(.3, .59, .11), 0, 1)
    c = l.col * (.12 + .75 * n + .5 * (f - .5) + .62 * g ** 1.3)[..., None]; c = c + rgb(hot) * (k * lum * smooth(.4, .95, g) * (.35 + 1.1 * n) * .8)[..., None]
    h = fbm(X * 2.4 + 7, Y * 2.4, seed + 11, 4) - .5; c = c * (1 + grain * h[..., None] * V(.9, .1, -1.1)); v = (1 - np.abs(2 * fbm(X * 7, Y * 7, seed + 21, 4) - 1)) * smooth(.45, .65, fbm(X * 2.2, Y * 2.2, seed + 23, 3)); c = c * (1 - grain * .2 * smooth(.7, .97, v) + grain * .14 * np.roll(smooth(.75, .97, v), (-3, -2), (0, 1)))[..., None]
    q = turn(X, Y, -35); c = c * (1 + grain * .5 * (fbm(q[0] * 4, q[1] * 22, seed + 31, 4) - .5) + grain * .34 * (noise(X * 38, Y * 38, seed + 41) - .5))[..., None]
    a, b = turn(X, Y, 28); w = smooth(.72, .84, noise(a * 5, b * 34, seed + 5)) * smooth(.45, .7, fbm(X * 2.5, Y * 2.5, seed + 8)); return Layer(c * (1 + (.55 * w - .3 * np.roll(w, (3, 1), (0, 1))) * scuff)[..., None], l.a)
def show(parts, ground, seed, hot, rim, halo, zoom, at, extra=(), scuff=1.0, over=(), heat=1.0, grain=1.0, tints=(), **k):
    """The bag aged and laid on its ground; `extra`: what's metal, bone or thread, laid on again unworn; `over`: what throws a shadow on the rest."""
    p = Pic(*ground, seed=seed); a = solid(lambda q: parts(q), key=KEY, rim=rim, zoom=zoom, at=at, seed=seed % 9, **k); w = aged(a, hot, seed, heat, grain, scuff=scuff)
    def only(those): return ndi.gaussian_filter(np.isin(a.which, those).astype(np.float32), .7)
    for x, y, rx, ry, ang, col, tk, those in tints:  # (a patch of another colour painted into some of the parts, its edges lost)
        u, v = turn(X - x, Y - y, ang); m = smooth(1, .15, np.hypot(u / rx, v / ry) + .5 * (fbm(X * 4, Y * 4, seed + 51, 4) - .5)) * tk * (only(those) if those else 1); w.col = w.col * (1 - m[..., None]) + (w.col @ V(.5, .4, .1))[..., None] * rgb(col) * 2.6 * m[..., None]
    if extra: m = only(extra)[..., None]; w.col = w.col * (1 - m) + a.col * m
    if over: m = only(over); d = np.maximum(blur(np.roll(m, (15, 5), (0, 1)), .045), .8 * blur(np.roll(m, (6, 2), (0, 1)), .015)) * (1 - m) * (1 - (only(extra) if extra else 0)); w.col = w.col * (1 - .8 * np.clip(d * 1.25, 0, 1))[..., None]
    p.lay(w, halo=halo, halok=.1, wide=.2, shadow=.85); return p


def pouch():
    """Small Brown Pouch: on its belt, a slanting flap with a pearl stud, a gusset seam, every edge piped in pale hide."""
    flap = loop([(-.62, .26), (-.38, .55), (-.02, .77), (.28, .8), (.53, .67), (.65, .42), (.62, .1), (.48, -.09), (.22, -.09), (-.04, .05), (-.33, .17)], 44); LIP = [(-.58, .26), (-.32, .19), (-.04, .08), (.22, -.05), (.45, -.05), (.58, .1), (.61, .34)]
    body = loop([(-.54, .3), (-.46, -.2), (-.3, -.66), (.04, -.9), (.46, -.86), (.74, -.54), (.84, -.08), (.8, .24), (.5, .45), (0, .5)], 44)
    hide, flapm, pipe, belt = _c('#aa6420', .18, dark='#381402', amount=1.4), _c('#bc7a30', .22, dark='#482006', amount=1.4), _c('#d09450', .3, dark='#6a3812'), _c('#94541c', .2, dark='#260c02', amount=1.4)
    def b(p): return puff(side(p, -.28, .1, .12, -.86, .7), body, .34, .26)
    def f(p): return join(puff(p, flap, .25, .21, .33), np.maximum(puff(p, flap, .36, .28), .2 - p[:, 1]), .05)
    lip = on(f, LIP, 0, 30); lip[:, 2] = np.maximum(lip[:, 2], .4); seam = on(b, [(-.3, .14), (-.2, -.12), (-.05, -.42), (.1, -.86)], .0, 16); edge = on(b, [(.8, .16), (.81, -.1), (.71, -.52), (.45, -.82), (.12, -.87)], .0, 18); edge[:, 2] = np.maximum(edge[:, 2], .05); stud = on(f, [(.4, .13)], .02)[0]
    S = spots(256, 250, 250); near, far = loop(S((-40, 345), (40, 318), (120, 292), (200, 320), (210, 440), (130, 490), (40, 512), (-40, 505)), 36), loop(S((395, -30), (470, 0), (508, 80), (500, 190), (450, 260), (400, 230), (425, 120)), 36)
    ne = on(lambda p: slab(p, near, .16, .1, -.16), S((-20, 340), (60, 318), (130, 303)), .0, 10); nf = on(lambda p: slab(p, near, .16, .1, -.16), S((-20, 495), (60, 497), (130, 480), (180, 440)), .0, 12); fe = on(lambda p: slab(p, far, .16, .1, -.2), S((408, 0), (433, 110), (415, 215)), .0, 10); ff = on(lambda p: slab(p, far, .16, .1, -.2), S((470, 10), (500, 90), (490, 190)), .0, 10)
    def parts(p):
        B = np.minimum(slab(p, near, .16, .1, -.16), slab(p, far, .16, .1, -.2)); E = np.minimum(np.minimum(cord(p, ne, .022), cord(p, nf, .022)), np.minimum(cord(p, fe, .02), cord(p, ff, .02)))
        g = cut(b(p), cord(p, seam + (.05, 0, .03), .045), .03)
        return [(g, hide), (f(p), flapm), (np.minimum(cord(p, lip, .022), np.minimum(cord(p, edge, .022), cord(p, seam, .02))), pipe), (B, belt), (E, _c('#a86a2c', .3, dark='#3a1a06')), (ball(p, stud, (.1, .1, .085)), _c('#f6f0e4', 1.5, 'none', 30, dark='#8a7a6a')), (hoop(p, stud - (0, 0, .03), .105, .024), _c('#4a2a14', .6, 'metal'))]
    return show(parts, ('#3a200e', '#0e0603'), 711, '#ffc070', '#ffc890', '#a05a20', 1.0, (-.02, .03), (5, 6), over=(1, 2), tilt=(3, 4))


def leather():
    """Green Leather Bag: tipped towards you, its dark side showing, a pale flap with sharp shoulders, a round amber button on a
    rosewood toggle, great red stitches along its foot."""
    body = [(-.9, .42), (-.86, .5), (.4, .82), (.62, .52), (.96, .1), (1.0, .02), (.98, -.52), (.92, -.6), (-.3, -.94), (-.4, -.9)]
    CUR = [tuple(a) for a in curve([(-.88, .52), (-.76, .32), (-.46, .1), (-.1, .02), (.2, .12), (.41, .36), (.47, .68)], 18)]; flap = [(-.95, .58), (.45, .97)] + CUR[::-1]
    hide, pale = _c('#7e8c40', .14, dark='#1c2208', amount=1.5), _c('#8cc0a2', .2, dark='#28483a', amount=1.4)
    def turned(p): return side(p, -.62, .14, -.28, -.92, 1.5)
    def b(p): return puff(turned(p), body, .3, .1) * .72 - .012 * np.sin(p[:, 0] * 6 + p[:, 1] * 4)
    def f(p): z = p[:, 2] - .4 - .1 * np.exp(-((p[:, 0] + .1) ** 2 + (p[:, 1] - .4) ** 2) * 4) + .25 * np.maximum(0, p[:, 1] - .62 - .28 * p[:, 0]); d = flat(p, flap, .02); return (np.hypot(np.maximum(d + .03, 0), np.maximum(np.abs(z) - .035, 0)) - .035) * .8
    line = lambda x: -.6 + (x + .22) * .33; foot = on(b, [(x, line(x)) for x in np.linspace(-.13, .87, 6)], .015); groove = on(b, [(x, line(x)) for x in np.linspace(-.27, .94, 14)], .01)
    lip = on(f, [(x * .98 - .002, y + .03) for x, y in CUR], 0); lip[:, 2] = np.maximum(lip[:, 2], .4); but = on(f, [(-.14, .44)], .04)[0]; corner = on(b, [(-.56, .0), (-.45, -.36), (-.3, -.8)], -.005, 9); hem = on(b, [(-.28, -.89), (.3, -.74), (.93, -.56)], .0, 10)
    def parts(p):
        q = rot(p - but, z=17); bar = np.minimum(rod(q, (-.32, 0, .02), (.32, 0, .02), .05), np.minimum(ball(q, (-.34, 0, .03), (.1, .085, .085)), ball(q, (.34, 0, .03), (.1, .085, .085))))
        B = cut(b(p), cord(p, groove, .035), .02); s = p[:, 0] < -.62 + (.14 - p[:, 1]) * .321; return [(np.where(s, 9, B), hide), (f(p), pale), (cord(p, lip, .02), _c('#a4d4b0', .2, dark='#3c6444')), (np.minimum(cord(p, corner, .022), cord(p, hem, .018)), _c('#94a454', .2, dark='#38461a')), (ball(p, but + V(0, 0, .03), (.23, .2, .12)), _c('#e89a2c', 1.2, 'none', 26, dark='#6a2c06')), (hoop(p, but + V(0, 0, .01), .215, .03), _c('#4a2408', .5)), (bar, _c('#a04050', .7, 'wood', dark='#30080f')), (sewn(p, foot, .07, .1, .0), _c('#cc1420', .3, dark='#40030a')), (np.where(s, B, 9), _c('#2c3812', .05, dark='#0a0e03', amount=1.3))]
    return show(parts, ('#24380f', '#070c03'), 712, '#f0ffb0', '#e0ffb0', '#6a9a30', .99, (.0, .0), (4, 5, 6, 7), over=(1, 2, 4, 7), tilt=(3, 3), tints=((.25, -.1, .35, .25, 20, '#b07050', .4, (0,)), (.62, .1, .25, .2, 0, '#c08a60', .35, (0,)), (.1, -.62, .5, .2, 15, '#a8b490', .4, (0,)), (-.3, .5, .3, .3, 0, '#a0d8d8', .35, (1,))))


def sack():
    """Large Blue Sack: fat and squat, gathered to a neck at its upper right, deep folds running into it, tied in russet cord with
    a hanging end, its mouth ruffled."""
    blue, cloth = _c('#3c54d8', .2, dark='#0e1a60', amount=1.4, edge=.8), _c('#3c64c8', .2, dark='#0a1648', amount=1.3, edge=.9); N = V(.47, .53, .12); U = V(.6, .78, .12); U /= length(U); A = np.cross(U, V(0, 0, 1)); A /= length(A); B = np.cross(U, A)
    S = spots(425, 440, 455); fat = loop(S((590, 215), (440, 255), (250, 262), (105, 340), (25, 480), (20, 640), (75, 775), (210, 855), (410, 880), (620, 855), (755, 755), (808, 610), (780, 440), (735, 310), (700, 235)), 60)
    def around(p): q = p - N; h = q @ U; a, b = q @ A, q @ B; return h, np.hypot(a, b), np.arctan2(b, a)
    def raw(p): return join(slab(p, fat, .6, .56, 0, 0, 0, .85), rod(p, (.22, .22, .1), N, .3, .12), .2)
    folds = [(on(raw, S(*q), .0, 22), w) for q, w in (([(600, 270), (500, 350), (380, 385), (250, 365)], .11), ([(610, 285), (540, 420), (500, 560)], .1), ([(650, 290), (650, 430), (640, 580)], .13), ([(690, 300), (735, 430), (745, 560)], .07))]; ridges = [(on(raw, S(*q), -.055, 22), w) for q, w in (([(610, 280), (470, 400), (330, 440), (190, 430)], .08), ([(635, 290), (585, 430), (565, 600)], .075), ([(680, 300), (705, 440), (700, 600)], .07))]
    def b(p):
        d = raw(p); R = lambda i, w: w * (.4 + .6 * math.sin(math.pi * i / 21)); tube = lambda P, w: np.minimum.reduce([rod(p, P[i], P[i + 1], R(i, w), R(i + 1, w)) for i in range(len(P) - 1)])
        for P, w in folds: d = cut(d, tube(P, w), .16)
        for P, w in ridges: d = join(d, tube(P, w), .14)
        h, r, t = around(p); return (d + .025 * np.exp(-np.clip(-h, 0, 9) * 5) * np.sin(t * 9)) * .75
    def m(p):
        h, r, t = around(p); R = .1 + .5 * np.clip(h, 0, 1) + .055 * np.sin(t * 5 + 1) * smooth(.02, .25, h) * (1 + h); top = .4 + .07 * np.sin(t * 4 + 1) + .04 * np.sin(t * 9 + 2); return np.maximum(np.abs(r - R) - .035, np.maximum(h - top, -h - .05)) * .5
    ring = lambda o, R: [N + U * (o + .015 * math.sin(a * 2)) + (A * math.cos(a) + B * math.sin(a)) * R for a in np.linspace(0, math.tau, 26)]
    r1, r2 = ring(-.04, .185), ring(.05, .175); K = N + A * .12 + V(.02, -.02, .16); tail = curve([K, K + V(.15, -.1, .05), K + V(.27, -.36, .0), K + V(.34, -.66, -.02), K + V(.3, -.82, .0)], 26)
    cordm = _c('#c06a34', .4, dark='#401404')
    def parts(p): return [(b(p), blue), (m(p), cloth), (np.minimum(twist(p, r1, .05, 9), twist(p, r2, .048, 9)), cordm), (np.minimum(twist(p, tail, .036, 11), np.minimum(ball(p, K, .075), ball(p, tail[-1], .042))), cordm)]
    return show(parts, ('#14224a', '#03050f'), 713, '#c8b8ff', '#a8c8ff', '#3050c0', .72, (-.07, -.04), (2, 3), scuff=.5, over=(2, 3), heat=.8, grain=.8, tints=((-.42, -.1, .5, .5, 0, '#8878ff', .55, (0,)), (.4, -.6, .5, .3, 0, '#2888c0', .5, (0,)), (-.1, -.85, .7, .16, 0, '#30a0c8', .5, (0,))))


def knapsack():
    """Large Knapsack: a tall red pack turned to its side, its lid glowing orange on top and folded over to a cream stud, a pale
    seam down its corner with stitches by it, a pocket on each side."""
    red, deep, lid, pipe = _c('#b81420', .2, dark='#30020c', amount=1.3), _c('#9c1018', .18, dark='#28020a', amount=1.3), _c('#d42c1c', .22, dark='#50080c', amount=1.4), _c('#d8686a', .3, dark='#6a1822')
    flap = loop([(-.84, .5), (-.6, .73), (-.2, .9), (.24, .95), (.56, .9), (.66, .62), (.62, .3), (.44, .1), (.12, .03), (-.22, .15), (-.52, .33)], 44); LIP = [(-.8, .5), (-.5, .37), (-.21, .19), (.12, .07), (.42, .14), (.58, .32), (.62, .58)]
    body = loop([(-.78, .5), (-.74, .0), (-.72, -.5), (-.5, -.84), (-.1, -.94), (.42, -.86), (.76, -.56), (.8, .0), (.68, .5), (0, .7)], 44)
    pock = loop([(-.92, -.3), (-.78, -.24), (-.6, -.42), (-.3, -.42), (-.17, -.5), (-.16, -.88), (-.4, -.95), (-.72, -.84), (-.9, -.6)], 36); far = loop([(.62, .3), (.84, .3), (.93, .1), (.88, -.3), (.66, -.4)], 24)
    turned = lambda p: side(p, -.4, .3, -.12, -.92, .85)
    def b(p): return puff(turned(p), body, .36, .24) - .014 * np.sin(p[:, 0] * 7 + p[:, 1] * 5)
    def f(p): q = p.copy(); q[:, 2] += .55 * np.maximum(0, (p[:, 1] - .36 - .48 * (p[:, 0] + .45)) * .9); return join(puff(q, flap, .24, .17, .34), np.maximum(puff(p, flap, .3, .24), .36 - p[:, 1]), .05)
    def k(p): return puff(turned(p), pock, .42, .12)
    lip = on(f, LIP, .0, 28); lip[:, 2] = np.maximum(lip[:, 2], .33); lip[0, 2] = lip[1, 2]; seam = on(b, [(-.38, .3), (-.24, .0), (-.16, -.4), (-.11, -.9)], .01, 16); mouth = on(k, [(-.88, -.29), (-.76, -.28), (-.6, -.45), (-.32, -.46), (-.2, -.52)], .0, 16); edge = on(b, [(.77, .1), (.75, -.5), (.42, -.82), (.0, -.9)], .0, 16); edge[:, 2] = np.maximum(edge[:, 2], .05)
    fold = on(f, [(x, .37 + (x + .46) * .47 - .07 * math.sin((x + .46) * 2.8)) for x in np.linspace(-.46, .6, 14)], .0); st = lambda dx: on(b, [(x + dx, y) for x, y in ((-.23, -.04), (-.2, -.16), (-.18, -.28), (-.16, -.4), (-.15, -.52), (-.14, -.64))], .008); s1 = st(.12); stud = on(f, [(.28, .34)], .02)[0]
    def parts(p):
        q = rot(p - stud, z=22); L = cut(f(p), cord(p, fold, .02), .03); return [(cut(b(p), cord(p, seam + (.05, 0, .02), .035), .03), red), (np.minimum(k(p), puff(p, far, .16, .12, -.12)), deep), (L, lid), (np.minimum.reduce([cord(p, lip, .021), cord(p, seam, .023), cord(p, mouth, .02), cord(p, edge, .02)]), pipe), (cord(p, fold, .008), _c('#f09040', .2, dark='#a03010')), (np.minimum(sewn(p, s1, .017, .045, .0), sewn(p, st(-.1), .017, .04, .0)), _c('#3a040c', .1)), (ball(q, (0, 0, 0), (.115, .085, .07)), _c('#f2ecc8', 1.2, 'none', 26, dark='#8a7a50'))]
    return show(parts, ('#48100c', '#110303'), 714, '#ffb040', '#ff9080', '#b02018', .98, (-.01, .0), (6,), over=(2, 3), tilt=(2, 3), tints=((-.25, .62, .75, .3, 22, '#ff9420', .95, (2,)), (-.35, .3, .45, .16, -25, '#ffa030', .7, (2,)), (.45, -.3, .5, .5, 0, '#e04058', .35, (0,)), (-.6, -.65, .3, .3, 0, '#e04058', .3, (1,))))


def backpack():
    """Traveler's Backpack: close up, as WoW's: golden hide, its strap coming down from the upper right through a great square silver
    buckle, its corners rounded, its pin over the rim and its rounded end hanging below; a pointed flap piped
    along its foot, a side pocket with its piping and lacing, a dark gusset down the left."""
    S = spots(425, 425, 440); hide, flapm, strap, brown = _c('#bc822c', .16, dark='#40200a', amount=1.4), _c('#cc9840', .2, dark='#4a300c', amount=1.4), _c('#d0a044', .3, dark='#5a300a', amount=1.4), _c('#7c4c18', .15, dark='#241004', amount=1.4)
    silver, pipe = _c('#7e8486', 1.0, 'metal', 34, dark='#0e1114', edge=1.2), _c('#d8b468', .3, dark='#6a4414')
    body, gus = loop(S((130, -80), (112, 200), (85, 480), (50, 700), (110, 830), (300, 850), (600, 860), (920, 900), (960, 300), (900, -80)), 50), loop(S((170, -60), (115, 60), (85, 280), (55, 500), (15, 700), (60, 860), (160, 860), (190, 400), (215, 100)), 40)
    top, wing = loop(S((215, -80), (222, 150), (240, 260), (400, 290), (560, 230), (680, -80)), 40), S((505, 440), (520, 330), (560, 200), (640, 130), (740, 95), (800, 20), (960, 0), (960, 255), (840, 285), (700, 365), (600, 410)); pock = loop(S((960, 320), (850, 335), (740, 395), (670, 490), (630, 640), (608, 900), (960, 920)), 40)
    b = lambda p: slab(p, body, .3, .2) - .016 * np.sin(p[:, 0] * 6 + p[:, 1] * 4) * .8; g = lambda p: slab(p, gus, .2, .12, -.1); t = lambda p: slab(p, top, .2, .16, .2, 0, -.1); w = lambda p: slab(p, wing, .13, .05, .44, 0, -.1); k = lambda p: slab(p, pock, .24, .1, .3)
    F = lambda p: np.minimum(b(p), t(p)); run = lambda f, q, n=0, lift=.0: on(f, S(*q), lift, n or None)
    lip = run(w, [(512, 428), (610, 400), (705, 355), (840, 280), (930, 255)], 16, .02); fold = run(w, [(572, 205), (690, 262), (800, 290)], 10); ppipe = run(k, [(930, 332), (845, 345), (745, 402), (677, 495), (638, 640), (615, 870)], 20, .02); gp = run(b, [(205, 20), (212, 250), (170, 480)], 12)
    lace = run(F, [(590, 575), (560, 640), (545, 705), (580, 770)], 0, .02); lac2 = run(k, [(705, 500), (690, 575), (690, 650), (680, 730)], 0, .01); tabs = run(g, [(125, 115), (95, 290), (75, 420), (60, 560)], 0, .0)
    BK = V2 = [np.array(q) for q in S((262, 218), (518, 322), (402, 588), (176, 486))]; r4 = (.13, .05, .05, .13); BK = [tuple(q + (o - q) / np.linalg.norm(o - q) * r * (1 - t) ** 2 + (n - q) / np.linalg.norm(n - q) * r * t ** 2) for q, o, n, r in zip(V2, V2[-1:] + V2[:-1], V2[1:] + V2[:1], r4) for t in np.linspace(0, 1, 6)]  # (four straight sides, its corners rounded: Steve, no D)
    up = loop(S((455, 60), (560, 15), (650, 90), (600, 180), (520, 330), (420, 480), (330, 520), (270, 440), (330, 290), (400, 150)), 40); tip = loop(S((250, 505), (330, 520), (345, 580), (300, 640), (205, 675), (130, 655), (112, 595), (160, 530)), 32); z = .56
    lo = run(lambda p: slab(p, tip, .11, .1, .5), [(122, 600), (150, 655), (215, 665), (300, 632), (340, 585)], 12)
    P0, P1 = V(*S((222, 540))[0], z + .16), V(*S((300, 435))[0], z + .16)
    def parts(p):
        ring = np.hypot(poly(p, BK), (p[:, 2] - z - .05) * .85); bar = rod(p, V(*S((512, 332))[0], z + .06), V(*S((406, 578))[0], z + .06), .074, .078); pin = np.minimum(rod(p, P0, P1, .05, .042), ball(p, P1, .06))
        s = slab(p, up, .14, .12, .42, .05, -.05); inside = poly(p, BK) < 0
        return [(b(p), hide), (t(p), flapm), (g(p), brown), (np.where(inside, 9, s), strap), (np.where(inside, s, 9), _c('#b85a1c', .2, dark='#3c1804', amount=1.5)), (w(p), flapm), (k(p), brown), (slab(p, tip, .11, .1, .5), strap),
                (np.minimum.reduce([cord(p, lip, .024), cord(p, ppipe, .026), cord(p, fold, .01), cord(p, gp, .014)] + [ball(p, a, (.06, .04, .05)) for a in tabs]), pipe), (np.minimum(sewn(p, lace, .022, .06, .03), sewn(p, lac2, .02, .055, .03)), _c('#5a2c0c', .3, dark='#1c0a02')), (cord(p, lo, .02), _c('#a04c14', .3, dark='#3c1404')), (np.minimum(np.minimum((ring - .058) * .8, bar), pin), silver)]
    return show(parts, ('#1c1406', '#060402'), 715, '#ffe070', '#ffe0a0', '#604010', 1.0, (.0, .0), (11,), over=(1, 3, 5, 7, 11), tints=((.6, .55, .5, .3, 20, '#ffe8a0', .55, (5,)), (.05, .72, .25, .25, 0, '#ffe890', .4, (3,)), (.2, .5, .1, .3, -25, '#8a4010', .4, (1, 3)), (-.3, -.75, .6, .3, 0, '#ffb848', .5, (0,))))



def mooncloth():
    """Mooncloth Bag: a stiff box of shining turquoise tipped to its side, a flap over a lower panel, each piped in white with a dark
    seam inside, a zigzag dart down it and a pearl at its corners; an indigo side with a rolled pocket banded and marked in lilac."""
    S = spots(480, 460, 540); up, low = S((300, 15), (510, 40), (730, 28), (655, 215), (580, 398), (350, 402), (125, 386), (215, 200)), S((140, 415), (545, 415), (447, 704), (235, 692), (25, 665))
    sidep, base = S((728, 30), (955, 240), (905, 580), (735, 905), (445, 704), (560, 400)), S((25, 660), (447, 700), (735, 905), (480, 925), (190, 890)); lpock = S((150, 330), (55, 410), (15, 560), (30, 640), (120, 420))
    aqua, deepq, pale = _c('#3cb8d0', .3, dark='#10406c', amount=1.3), _c('#2478b0', .25, dark='#0c2858', amount=1.3), _c('#c4c8f0', .4, dark='#5a62a8'); indigo, roll, plum, lil = _c('#2a2468', .2, dark='#0a0624', amount=1.3), _c('#3454b0', .2, dark='#0c1448', amount=1.4), _c('#5c3478', .2, dark='#1c0a30', amount=1.3), _c('#8c84d0', .3, dark='#3a307c')
    U = lambda p: slab(p, up, .16, .07, .32, 0, -.32); L = lambda p: slab(p, low, .16, .07, .22, 0, .05); D = lambda p: slab(p, sidep, .14, .06, .32, -.75, 0); G = lambda p: slab(p, base, .12, .06, .3, -.3, .55); F = lambda p: np.minimum(U(p), L(p))
    def run(f, q, n=0, lift=.0): return on(f, S(*q), lift, n or None)
    def ring(q, k): c = np.mean(np.array(q), 0); return [tuple(c + (np.array(a) - c) * k) for a in q] + [tuple(c + (np.array(q[0]) - c) * k)]
    e1, e2 = on(U, ring(up, .97), .0), on(L, ring(low, .97), .0); g1, g2 = on(U, ring(up, .87), .005), on(L, ring(low, .85), .005)
    ZU, ZL = [(482, 45), (350, 222), (446, 216), (292, 380)], [(318, 432), (228, 552), (318, 560), (238, 682)]; z1, z2 = run(U, ZU, 0, .004), run(L, ZL, 0, .004)
    left = lambda p, Z, a: poly(p, S(*(Z + a))) < 0; LU, LL = [(125, 400), (100, 380), (300, 0)], [(20, 700), (0, 660), (140, 410)]
    pearls = np.concatenate([on(U, S((198, 330), (523, 335)), .015), on(L, S((108, 612), (405, 642)), .015)]); a, b = V(*S((830, 300))[0], .12), V(*S((672, 745))[0], .3); ax = (b - a) / np.linalg.norm(b - a)
    tube = lambda p: rod(p, a, b, .21); hoops = [a + (b - a) * t for t in (.0, .24, .93)]; far = on(D, S((735, 40), (945, 243), (897, 578), (733, 890)), .0); far[:, 2] = np.maximum(far[:, 2], -.15); foot = on(G, S((30, 668), (190, 880), (480, 915), (725, 900)), .0)
    across = np.cross(ax, V(0, 0, 1)); across /= np.linalg.norm(across)
    def band(p, o, r): q = p - o; h = q @ ax; return np.hypot(np.linalg.norm(q - h[:, None] * ax, axis=1) - .215, h) - r
    runes = [a + (b - a) * .12 + across * t + V(0, 0, 1) * math.sqrt(max(0, .215 ** 2 - t * t)) for t in (-.13, -.07, 0, .07, .13)]
    def parts(p):
        u, l = cut(U(p), cord(p, g1, .016), .015), cut(L(p), cord(p, g2, .016), .015); su, sl = left(p, ZU, LU), left(p, ZL, LL)
        return [(np.where(su, 9, u), aqua), (np.minimum(cord(p, e1, .024), cord(p, e2, .024)), pale), (np.minimum(np.where(su, u, 9), np.where(sl, l, 9)), deepq), (np.where(sl, 9, l), aqua), (np.minimum(cord(p, z1, .013), cord(p, z2, .012)), _c('#a0e8f4', .3, dark='#2c7ca0')),
                (np.minimum.reduce([ball(p, q, .036) for q in pearls]), _c('#ffffff', 1.5, 'none', 30, dark='#7088b0')), (D(p), indigo), (tube(p), roll), (np.minimum.reduce([band(p, h, .022) for h in hoops] + [cord(p, far, .018), cord(p, foot, .018)]), lil),
                (np.minimum.reduce([rod(p, r - ax * .035, r + ax * .035, .012) for r in runes]), _c('#c8c0ff', .3, dark='#443a8c')), (G(p), plum), (slab(p, lpock, .12, .06, .05), roll)]
    return show(parts, ('#3c1478', '#0c0320'), 716, '#80f0ff', '#d0b0ff', '#7030e0', 1.06, (.0, .0), (4, 5, 8, 9), over=(0, 1, 7, 8), scuff=.5, heat=.6, grain=.8, tints=((.1, .75, .45, .22, 0, '#a8fff0', .5, (0,)), (-.45, .2, .4, .3, 0, '#4060c8', .5, (2,)), (-.1, -.35, .3, .3, 0, '#80f4ff', .4, (3,))))


def netherweave():
    """Netherweave Bag: a full violet belly under a deep purple flap, the flap worked in a pattern of gold and lilac thread, its halves alike; a
    gold crescent and pin hung from it on a loop, gold thread laced round the belly's edge, a burst of cord loops with hanging ends;
    its side open at the top, a bronze tube and a dark stone in silver there; a blue-violet strap behind, sparks in the dark."""
    S = spots(515, 505, 545); body = loop(S((120, 110), (255, 70), (640, 60), (800, 260), (905, 400), (945, 560), (905, 690), (770, 800), (560, 870), (330, 900), (190, 870), (140, 700), (125, 350)), 60)
    def on_flap(*q):  # (spots on the flap by its own width and depth, 0 to 1 each, so its two halves mirror each other: Steve 2026-12-29)
        c = [np.array(a, float) for a in ((252, 78), (652, 26), (362, 430), (884, 330))]; return [tuple(c[0] * (1 - u) * (1 - v) + c[1] * u * (1 - v) + c[2] * (1 - u) * v + c[3] * u * v) for u, v in q]
    both = lambda q: [q, [(1 - u, v) for u, v in q]]; half = [(.5, -.01), (.25, -.03), (.0, -.05), (.015, .3), (.02, .6), (.0, 1.0), (.25, 1.02), (.42, 1.05), (.5, 1.09)]; flap = S(*on_flap(*(half + [(1 - u, v) for u, v in half[-2:0:-1]])))
    mag, pale, inlay, dark, gold = _c('#9a14c8', .25, dark='#2c0448', amount=1.4), _c('#4c067e', .1, dark='#160228', amount=1.5), _c('#54088a', .12, dark='#180330', amount=1.5), _c('#440c78', .12, dark='#100220', amount=1.4), _c('#986428', .4, 'metal', 22, dark='#2c1406', edge=.9)
    B0 = lambda p: puff(side(p, *S((262, 60))[0], *S((372, 880))[0], .85), body, .36, .28) - .014 * np.sin(p[:, 0] * 8 + p[:, 1] * 5)
    F = lambda p: slab(p, flap, .13, .06, .4, 0, -.16, .75)
    def run(f, q, n=0, lift=.0): return on(f, S(*q), lift, n or None)
    def egg(x, y, w, d, n=2.0): return [(x + w * math.copysign(abs(math.cos(t)) ** (2 / n), math.cos(t)), y + d * math.copysign(abs(math.sin(t)) ** (2 / n), math.sin(t))) for t in np.linspace(0, 2 * math.pi, 33)]  # (curved all the way round: Steve 2026-12-29)
    way = np.cumsum([(math.sin(1.9 * math.cos(t)), math.cos(1.9 * math.cos(t))) for t in np.linspace(-math.pi / 2, 5.5 * math.pi, 90)], 0); way = (way - way.min(0)) / np.ptp(way, 0); wave = [(.05 + .36 * x, .03 + .9 * y) for x, y in way]  # (one thread winding down each half, never closed: closed rings look like holes)
    rows = [.03 + .9 * k / 6 for k in (1, 3, 5)]; waves = [S(*on_flap(*q)) for q in both(wave)]; ovals = [S(*on_flap(*q)) for q in both([(.0, .0)] + wave + [(.0, .96)])]; inner = [S(*on_flap(*q)) for y in rows for q in both([(.19 + .15 * math.sin(t), y - .05 * math.cos(t)) for t in np.linspace(0, math.pi, 15)])]; gems = [S(*on_flap(*egg(.5, y, .014, .05))) for y in rows]
    g0 = np.linspace(-1.6, 1.6, 320); gx, gy = np.meshgrid(g0, g0); gd = np.min([poly(np.stack([gx.ravel(), gy.ravel()], -1), o) for o in ovals], 0).reshape(320, 320)
    def oval(p): c = (p[:, :2] + 1.6) / 3.2 * 319; return ndi.map_coordinates(gd, [c[:, 1], c[:, 0]], order=1, mode='nearest')
    scroll = [on(F, o, .006) for o in waves + gems]; fine = [on(F, o, .02) for o in inner]
    edge = on(F, [tuple(np.mean(flap, 0) + (np.array(q) - np.mean(flap, 0)) * .975) for q in flap + flap[:1]], .006); edge[:, 2] = np.maximum(edge[:, 2], .28)
    mouth = loop(S((108, 112), (150, 62), (262, 48), (268, 100), (235, 165), (140, 170)), 28); mz = lambda p: slab(p, mouth, .1, .04, .2); rim = on(mz, mouth + mouth[:1], .015)
    lside = run(B0, [(122, 160), (130, 340), (132, 560), (142, 720), (185, 860)], 16, .0); lside[:, 2] = np.maximum(lside[:, 2], -.1); corner = run(B0, [(330, 420), (352, 560), (372, 720), (380, 850)], 12, .0)
    lace = run(B0, [(866, 385), (905, 470), (925, 560), (905, 640), (850, 690), (770, 725), (680, 750), (590, 768)], 16, .012); lace[:, 2] = np.maximum(lace[:, 2], .08); foot = run(B0, [(335, 838), (270, 850), (205, 860)], 4, .015); line = on(B0, [tuple(q[:2]) for q in lace], -.005); line[:, 2] = np.maximum(line[:, 2], .05)
    C = run(B0, [(640, 500)], 0, .08)[0]; crescent = [C + V(math.cos(t) * .125, math.sin(t) * .155, 0) for t in np.linspace(math.radians(-140), math.radians(95), 20)]; hang = [C + V(x, y, z) for x, y, z in ((.0, .15, .0), (-.05, .2, .06), (.02, .25, .08), (.07, .19, .05), (.0, .15, .0))]
    N = run(B0, [(470, 640)], 0, .05)[0]; W = lambda *q: curve([N + V(x, y, z) for x, y, z in q], 14)
    bow = [W((0, 0, 0), (-.1, .06, .07), (-.2, -.06, .06), (-.2, -.2, .04), (-.14, -.18, .05), (0, 0, .03)), W((0, 0, 0), (.05, .1, .07), (.15, .08, .06), (.23, -.02, .04), (.13, .0, .05), (0, 0, .03)), W((0, 0, 0), (-.08, .12, .06), (-.09, .2, .05), (.0, .14, .05), (0, 0, .03)), W((0, 0, 0), (-.05, -.14, .07), (-.07, -.24, .05), (-.13, -.3, .03), (-.05, -.26, .04), (0, 0, .03))]
    tails = [W((0, 0, 0), (.03, -.16, .08), (.02, -.38, .05), (.03, -.58, .02)), W((0, 0, 0), (.09, -.14, .08), (.15, -.34, .05), (.19, -.6, .02)), W((0, 0, 0), (.12, -.08, .07), (.18, -.22, .06), (.18, -.36, .04))]
    low = [curve([V(*S(q)[0], z) for q, z in zip(P, (.3, .3, .24, .2))], 12) for P in (((240, 845), (228, 900), (252, 950), (258, 1010)), ((290, 842), (312, 890), (300, 945), (304, 1010)), ((215, 850), (200, 890), (212, 930), (196, 975)))]
    t0, t1 = run(B0, [(255, 545), (280, 745)], 0, .03); gem = run(B0, [(238, 462)], 0, .03)[0]; sa, sb = V(*S((690, 170))[0], -.25), V(*S((1080, 20))[0], -.4)
    golds, seams, ends = threads((edge, .019), (rim, .017), *[(l, .0135) for l in scroll]), threads((lside, .014), (corner, .009)), threads(*[(t, .013) for t in bow + tails + low])
    thick = lambda i: .014 + .032 * math.sin(math.pi * i / 19); moon = threads(*[(np.array([u, v]), round((thick(i) + thick(i + 1)) / 2, 3)) for i, (u, v) in enumerate(zip(crescent, crescent[1:]))], (hang, .017)); under = threads((line, .009)); lilac = threads(*[(l, .012) for l in fine])
    def stitch(P, long, lean): return [np.array([a - m - (0, 0, .013), a + (0, 0, .015), a + m - (0, 0, .013)]) for i, a in enumerate(P) for t in [P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]] for t in [t / np.linalg.norm(t)] for m in [np.array([-t[1], t[0], 0]) * long + t * lean * long]]
    laced = threads(*[(q, .017) for q in stitch(lace, .055, .5) + stitch(foot, .045, .5)])
    def parts(p):
        q = rot(p - (sa + sb) / 2, z=21); st = box(q, (0, 0, 0), (.44, .15, .03), .03); se = np.minimum(rod(q, (-.44, .15, .03), (.44, .15, .03), .012), rod(q, (-.44, -.15, .03), (.44, -.15, .03), .012))
        A, Z = S((262, 60), (372, 880)); left = p[:, 0] < A[0] + (A[1] - p[:, 1]) * (Z[0] - A[0]) / (A[1] - Z[1]); b = B0(p); f = F(p); o = oval(p); f = f - .008 * smooth(.01, -.04, o)
        tq = rot(p - (t0 + t1) / 2, z=-7); rr = np.hypot(tq[:, 0], tq[:, 2]); tb = np.hypot(np.maximum(rr - .115, 0), np.maximum(np.abs(tq[:, 1]) - .215, 0)) - .015
        pin = np.minimum(rod(p, C + (-.19, .02, .05), C + (-.03, .07, .07), .02, .042), rod(p, C + (.1, .07, .03), C + (.19, .1, .02), .026, .014))
        g2 = rot(p - gem, z=8); stone = ball(g2, (0, 0, 0), (.068, .1, .06)); leaf = np.minimum.reduce([horn(g2, [V(x, -.03, .03), V(x * 1.15, .07, .05), V(x * .3, .15, .02)], .014, .003, 6, .01) for x in (-.07, .0, .07)])
        return [(np.where(left, 9, b), mag), (np.where(o < 0, 9, f), pale), (np.where(left, b, 9), dark), (np.where(o < 0, f, 9), inlay), (golds(p), gold), (seams(p), _c('#9a6440', .4, dark='#34140c')),
                (laced(p), _c('#b07448', .4, 'metal', 20, dark='#3c1412')), (np.minimum(moon(p), pin), _c('#a8742c', .8, 'metal', 28, dark='#2c1404', edge=1.1)), (np.minimum(ends(p), ball(p, N + (0, 0, .03), .03)), gold),
                (tb * .8, _c('#5c3e20', .25, 'metal', 14, dark='#1a0c06')), (stone, _c('#101c1c', 1.6, 'none', 34, dark='#020406')), (leaf * .8, _c('#606c70', .7, 'metal', 24, dark='#141a1c')), (mz(p), _c('#0c0610', 0, dark='#020104')), (under(p), _c('#400868', .1, dark='#14021c')), (st, _c('#4c34b0', .2, dark='#120838', amount=1.4)), (se, _c('#7c6288', .3, dark='#2c1c38')), (lilac(p), _c('#a050c8', .3, dark='#401060'))]
    p = show(parts, ('#2c0e5c', '#0a0218'), 717, '#ff90ff', '#ffb8ff', '#7018b0', .97, (.0, .0), (4, 5, 6, 7, 8, 9, 10, 11), over=(1, 3, 7, 8, 9), scuff=.5, heat=.6, tilt=(1, 2), tints=((.0, .8, .4, .25, 0, '#9030d8', .4, (1, 3)), (-.5, -.4, .3, .8, 0, '#280450', .5, (2,)), (.4, -.1, .6, .45, 20, '#d010dc', .8, (0,)), (.3, -.55, .6, .25, 20, '#8a28c8', .4, (0,))))
    for x, y, r in ((-.78, .97, .07), (-.92, -.5, .06), (-.8, -.88, .06), (.86, -.86, .1), (-.25, .98, .05)): p.c = p.c + rgb('#f0a8f0') * (np.exp(-np.hypot(X - x, Y - y) / (r * .35)) * .9)[..., None]
    return p


ICONS = {f'bags/bag{i}': f for i, f in enumerate((pouch, leather, sack, knapsack, backpack, mooncloth, netherweave))}
