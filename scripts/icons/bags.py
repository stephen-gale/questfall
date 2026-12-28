"""The bags (public/bags/bag0..4.webp: the one you start with, then each the merchant sells, BAG in tuning.ts), each one of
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
KEY = (-.18, .62, .95)  # (lit more from the front than the other icons: a bag shows its face)


def pouch():
    """Small Red Pouch: on a brown belt, a round flap with a pearl stud, a front gusset, its edges piped."""
    body = loop([(-.5, .42), (-.55, -.1), (-.4, -.62), (0, -.8), (.42, -.64), (.58, -.1), (.52, .42), (0, .55)])
    flap = loop([(-.64, .14), (-.46, .56), (0, .8), (.42, .66), (.62, .22), (.52, -.12), (.22, -.24), (-.14, -.12), (-.44, .04)]); LIP = [(-.6, .2), (-.44, .09), (-.14, -.06), (.2, -.18), (.47, -.08), (.57, .14)]
    red, dark, pipe = _c('#cc1a1c', .22, dark='#40040c', amount=1.6), None, _c('#f0644c', .5, dark='#8a1820')
    def b(p): q = p; d = puff(q, body, .36, .3); return d - .02 * np.sin(q[:, 0] * 9 + q[:, 1] * 3) * smooth(.1, -.5, q[:, 1])
    def f(p): return join(puff(p, flap, .26, .22, .33), np.maximum(puff(p, flap, .36, .3), .16 - p[:, 1]), .05)
    lip = on(f, LIP, .0, 26); lip[:, 2] = np.maximum(lip[:, 2], .4); seam = on(b, [(-.32, .1), (-.22, -.2), (-.08, -.48), (-.05, -.78)], -.005, 14); side = on(b, [(.56, .1), (.55, -.2), (.4, -.6), (.1, -.77)], .02, 14); stud = on(f, [(.3, .04)], .01)[0]
    def parts(p):
        q = rot(p, z=30); belt = box(q - np.stack([0 * q[:, 0], 0 * q[:, 0], -.38 * q[:, 0] ** 2], -1), (0, -.02, -.12), (1.5, .23, .06), .05); rib = np.minimum(np.abs(q[:, 1] + .02 - .17), np.abs(q[:, 1] + .02 + .17))
        g = np.maximum(b(p), -(cord(p, seam + (.05, 0, .02), .04)))
        return [(g, red), (f(p), red), (np.minimum(cord(p, lip, .03), cord(p, side, .026)), pipe), (cord(p, seam, .03), pipe), (ball(p, stud, .105), _c('#f4ecdc', 1.4, 'none', 30)), (hoop(p, stud - (0, 0, .03), .11, .026), _c('#7a5a38', .9, 'metal')), (belt * .7, _c('#7a4018', .4, dark='#1e0c04')), (np.maximum(belt - .012, .02 - rib + .0) * .7 + 0 * rib, _c('#a86428', .4, dark='#2c1406'))]
    p = Pic('#4a2010', '#140604', seed=701); p.lay(solid(parts, key=KEY, rim='#ffb080', zoom=.96, at=(.0, .0), spin=-8, tilt=(4, 13), seed=3), halo='#e03a18', halok=.13, wide=.2, shadow=.8); return p


def leather():
    """Blue Leather Bag: a boxy bag, a wide flap with sharp shoulders, a round button on a toggle, great stitches along its foot."""
    blue, side, pale = _c('#2c58b8', .22, dark='#0a1440', amount=1.6), _c('#1c3a80', .15, dark='#060c28', amount=1.6), _c('#5c86d4', .2, dark='#1a3070', amount=1.6)
    flap = [(-.7, .72), (-.68, .4)] + [(x, -.06 + .5 * (x / .68) ** 2 * .9) for x in np.linspace(-.6, .6, 13)] + [(.68, .4), (.7, .72)]
    def b(p): q = p.copy(); q[:, 0] = q[:, 0] / (1 - .1 * np.clip(q[:, 1], -1, 1)); return box(q, (0, -.06, -.1), (.66, .7, .4), .13) * .85 - .018 * np.sin(q[:, 0] * 5 + 2 * q[:, 1])
    def f(p): z = p[:, 2] - .3 - .07 * (1 - (p[:, 0] / .7) ** 2) + .1 * smooth(.45, .8, p[:, 1]); d = poly(p, flap); return (np.maximum(d, np.abs(z) - .065) * .75) - .012
    top = lambda p: box(p, (0, .66, -.08), (.7, .08, .42), .06)
    F = lambda p: np.minimum(f(p), b(p)); edge = on(F, [(-.66, .4)] + [flap[i] for i in range(2, 15)] + [(.66, .4)], .0); edge[:, 2] = np.maximum(edge[:, 2], .33); foot = on(b, [(x, -.5 + .03 * math.sin(x * 4)) for x in np.linspace(-.52, .52, 7)], .015); seam = on(b, [(x, -.5 + .03 * math.sin(x * 4)) for x in np.linspace(-.56, .6, 14)], .005); but = on(f, [(0, .3)], .06)[0]
    def parts(p):
        q = rot(p - but, z=16); bar = np.minimum(rod(q, (-.33, 0, .02), (.33, 0, .02), .045), np.minimum(ball(q, (-.35, 0, .03), (.085, .075, .075)), ball(q, (.35, 0, .03), (.085, .075, .075))))
        body = np.maximum(b(p), -cord(p, seam, .03)); s = p[:, 0] < -.6
        return [(np.where(s, 9, body), blue), (np.where(s, body, 9), side), (np.minimum(f(p), top(p)), pale), (cord(p, edge, .03), _c('#a8c8ff', .5, dark='#3458a0')), (ball(p, but + V(0, 0, .02), (.215, .2, .11)), _c('#58b4f4', 1.4, 'none', 30, dark='#103c80')), (hoop(p, but, .215, .035), _c('#1c2c58', .6)), (bar, _c('#d8f0ee', .9, 'bone')), (sewn(p, foot, .04, .12, .035), _c('#7ce8e4', .5, dark='#1c6070'))]
    p = Pic('#142c60', '#040818', seed=702); p.lay(solid(parts, key=KEY, rim='#a0d0ff', zoom=.9, at=(.0, .01), spin=13, tilt=(14, 26), seed=4), halo='#3a78f0', halok=.13, wide=.2, shadow=.8); return p


def sack():
    """Large Green Sack: fat and round, gathered to a neck at its upper right, tied in twisted gold rope, its mouth ruffled."""
    green, cloth = _c('#14a84c', .25, dark='#03341c', amount=1.4, edge=.9), _c('#20b45c', .2, dark='#053c20', edge=.9); N = V(.44, .5, .1); U = V(.52, .84, .1); U /= length(U); A = np.cross(U, V(0, 0, 1)); A /= length(A); B = np.cross(U, A)
    def around(p): q = p - N; h = q @ U; a, b = q @ A, q @ B; return h, np.hypot(a, b), np.arctan2(b, a)
    def b(p):
        h, r, t = around(p); d = ball(p, (-.12, -.2, 0), (.8, .68, .62)); d = join(d, rod(p, (.24, .16, .05), N, .26, .12), .34); g = np.exp(-np.clip(-h, 0, 9) * 2.7)
        return (d + g * (.1 * np.sin(t * 7 + .8 * np.sin(h * 4)) + .025 * np.sin(t * 13 + 1)) - .012 * np.sin(p[:, 0] * 6 - p[:, 1] * 5)) * .72
    def m(p):
        h, r, t = around(p); R = .1 + .52 * np.clip(h, 0, 1) + .05 * np.sin(t * 6 + 1) * smooth(.02, .25, h) * (1 + h); top = .34 + .06 * np.sin(t * 5) + .04 * np.sin(t * 9 + 2)
        return np.maximum(np.abs(r - R) - .035, np.maximum(h - top, -h - .05)) * .5
    ring = lambda o, R: [N + U * (o + .015 * math.sin(a * 2)) + (A * math.cos(a) + B * math.sin(a)) * R for a in np.linspace(0, math.tau, 26)]
    r1, r2 = ring(-.035, .195), ring(.05, .185); S0 = N + (A * .1 + V(0, 0, .19)); tail = curve([S0, S0 + V(.16, -.1, .08), S0 + V(.27, -.36, .08), S0 + V(.22, -.62, .1)], 22); tail2 = curve([S0, S0 + V(.02, -.16, .12), S0 + V(-.03, -.34, .16)], 14); knot = S0
    rope = _c('#dca638', .6, dark='#5a340a')
    def parts(p): return [(b(p), green), (m(p), cloth), (np.minimum(twist(p, r1, .05, 9), twist(p, r2, .048, 9)), rope), (np.minimum(np.minimum(twist(p, tail, .042, 9), twist(p, tail2, .038, 6)), np.minimum(ball(p, knot, .085), np.minimum(ball(p, tail[-1], .062), ball(p, tail2[-1], .055)))), rope)]
    p = Pic('#123c22', '#031008', seed=703); p.lay(solid(parts, key=KEY, rim='#c0ffc8', zoom=.9, at=(-.03, -.04), seed=5), halo='#28c060', halok=.13, wide=.2, shadow=.8); return p


def backpack():
    """Traveler's Backpack: golden hide, a great silver buckle on the strap that holds its flap, a pocket at its side, saddle stitched."""
    hide, flapm, strap = _c('#a87420', .2, dark='#341a06', amount=1.6), _c('#c89636', .2, dark='#48280a', amount=1.6), _c('#a4541a', .3, dark='#401a06', amount=1.4); silver = _c('#7c8898', .8, 'metal', 30, dark='#1c222c', edge=1.0); thread = _c('#ffe2a0', .3, dark='#8a5a20')
    body = loop([(-.68, .5), (-.74, -.2), (-.62, -.76), (0, -.86), (.62, -.76), (.74, -.2), (.68, .5), (0, .62)]); flap = loop([(-.76, .3), (-.66, .7), (0, .86), (.66, .7), (.76, .3), (.66, -.02), (.2, -.14), (-.3, -.16), (-.68, -.02)], 40); pocket = loop([(.14, -.26), (.12, -.62), (.3, -.76), (.56, -.7), (.68, -.4), (.62, -.2), (.38, -.18)])
    def b(p): return puff(p, body, .42, .32) - .014 * np.sin(p[:, 0] * 7 + p[:, 1] * 4)
    def f(p): return puff(p, flap, .53, .3) - .012 * np.sin(p[:, 0] * 5 - p[:, 1] * 6)
    def k(p): return puff(p, pocket, .53, .16)
    F = lambda p: np.minimum(b(p), f(p)); line = on(F, [(.3, .8), (.2, .5), (.02, .12), (-.12, -.16), (-.24, -.46)], .03, 16); lip = on(f, flap[-1:] + flap, .0); lip[:, 2] = np.maximum(lip[:, 2], .2)
    c = np.mean(np.array(flap), 0); hem = on(f, [tuple(c + (np.array(q) - c) * .86) for q in flap[22:] + flap[:2]], .002); inp = [tuple(np.array((.4, -.46)) + (np.array(q) - (.4, -.46)) * .8) for q in pocket]; ph = on(k, inp[::2], .002); pl = on(k, pocket + pocket[:1], 0); pl[:, 2] = np.maximum(pl[:, 2], .36); mid = V(-.02, .02, line[8][2] + .07)
    def parts(p):
        s = None
        for a, e in zip(line, line[1:]):
            u = e - a; L = np.linalg.norm(u); q = rot(p - V(*((a + e) / 2)), z=math.degrees(math.atan2(u[1], u[0])), y=0); q = q.copy(); q[:, 2] -= q[:, 0] * (u[2] / max(.02, math.hypot(u[0], u[1]))); d = box(q, (0, 0, 0), (L / 2 + .02, .15, .045), .03); s = d if s is None else np.minimum(s, d)
        s = np.minimum(s, ball(p, line[-1], (.15, .15, .05))); q = rot(p - mid, z=-24); ringd = np.hypot(poly(q, BUCK), q[:, 2] * .9) - .062
        prong = rod(q, (0, .25, .06), (.0, -.27, .1), .036, .03); keep = np.maximum(np.maximum(s - .035, -(s + .1)), np.abs(q[:, 1] + .42) - .06)
        return [(b(p), hide), (f(p), flapm), (k(p), flapm), (s * .8, strap), (np.minimum(cord(p, lip, .028), cord(p, pl, .024)), _c('#e8c070', .3, dark='#643c10')), (np.minimum(sewn(p, hem, .016, .0, .035), sewn(p, ph, .015, .0, .032)), thread), (np.minimum(ringd * .8, prong), silver), (keep * .8, _c('#d88a34', .3, dark='#5a2808'))]
    p = Pic('#4c2e10', '#140a04', seed=704); p.lay(solid(parts, key=KEY, rim='#ffe0a0', zoom=.98, at=(0, .0), spin=-6, tilt=(4, 16), seed=6), halo='#f0a030', halok=.13, wide=.2, shadow=.8); return p
BUCK = loop([(-.27, .26), (-.28, .0), (-.2, -.24), (0, -.32), (.2, -.24), (.28, .0), (.27, .26), (0, .28)], 28)


def netherweave():
    """Imbued Netherweave Bag: violet cloth full of light, its flap laced across in gold, a gold hook, whipped edges, a bow with
    hanging cords, a vial at its side, the Nether curling behind it."""
    cloth, flapm = _c('#4216b4', .25, dark='#0e0338', amount=1.5), _c('#5a3ce0', .3, dark='#1c0868', glow=.1, amount=1.5); gold = _c('#cc9a34', .8, 'metal', 20, dark='#5a320a')
    body = loop([(-.64, .5), (-.68, -.2), (-.6, -.66), (0, -.76), (.62, -.66), (.7, -.2), (.62, .5), (0, .62)]); flap = [(-.52, .78), (.5, .8), (.66, .3), (.5, .06), (.12, -.1), (-.3, .0), (-.6, .26)]
    def b(p): return puff(p, body, .4, .28) - .014 * np.sin(p[:, 0] * 8 + p[:, 1] * 3)
    def f(p): return puff(p, flap, .5, .2)
    F = lambda p: np.minimum(b(p), f(p)); rim = []
    for i in range(7): rim += [tuple(np.array(flap[i]) + (np.array(flap[(i + 1) % 7]) - flap[i]) * t) for t in np.linspace(0, 1, 5)[:-1]]
    mid = np.mean(np.array(flap), 0); lip = on(f, [tuple(mid + (np.array(q) - mid) * .95) for q in rim + rim[:1]], .0); lip[:, 2] = np.maximum(lip[:, 2], .41); side = lambda y: (np.interp(y, [.0, .26, .78], [-.3, -.6, -.52]) + .05, np.interp(y, [.06, .3, .8], [.5, .66, .5]) - .05)
    rungs = [on(f, [(side(y)[0], y), (0, y - .05), (side(y + .04)[1], y + .04)], .012, 9) for y in (.62, .46, .3, .14)]; cross = [on(f, [(side(.62)[0], .62), (.0, .52), (side(.5)[1], .5)], .01, 9), on(f, [(side(.3)[0], .3), (.0, .2), (side(.18)[1] - .02, .18)], .01, 9)]
    hem = on(b, [(-.6, -.3), (-.55, -.58), (-.3, -.68), (0, -.7), (.32, -.68), (.57, -.57), (.63, -.28), (.62, .0)], .0, 19); hem[:, 2] = np.maximum(hem[:, 2], .12)
    K = on(F, [(.0, -.2)], .06)[0]; bow = [curve([K, K + V(s * .2, .15, .05), K + V(s * .32, .03, .04), K + V(s * .18, -.05, .06), K], 14) for s in (-1, 1)]; tails = [curve([K, K + V(s * .06, -.2, .05), K + V(s * .13 + .02, -.42, .04), K + V(s * .1, -.62, .0)], 10) for s in (-1, 1)]
    H = on(f, [(.18, .2)], .06)[0]; hook = curve([H + V(-.17, .1, 0), H + V(.02, .15, .03), H + V(.16, .03, .04), H + V(.1, -.13, .04), H + V(-.06, -.12, .03)], 12); W = on(b, [(-.47, -.22)], .09)[0]
    def parts(p):
        g = np.minimum.reduce([cord(p, r, .022) for r in rungs + cross]); t = np.minimum.reduce([cord(p, q, .032) for q in bow + tails] + [ball(p, K, .075)] + [horn(p, [q[-1] + V(0, .04, 0), q[-1] - V(0, .06, 0), q[-1] - V(0, .13, 0)], .035, .06, 4) for q in tails])
        glass = join(box(p, W - V(0, .06, 0), (.1, .16, .08), .06), rod(p, W, W + V(0, .17, 0), .055), .04); cap = np.minimum(rod(p, W + V(0, .15, 0), W + V(0, .22, 0), .06), np.maximum(np.abs(glass) - .02, np.abs(p[:, 1] - W[1] + .06) - .022))
        return [(b(p), cloth), (f(p), flapm), (cord(p, lip, .034), gold), (g, gold), (sewn(p, hem, .022, .055, .02), gold), (t, gold), (horn(p, hook, .05, .035, 12, .002), gold), (glass, _c('#b8d0f0', 1.6, 'none', 34, dark='#38406c', glow=.25)), (cap, _c('#c8a050', .9, 'metal'))]
    p = Pic('#501490', '#0c0226', seed=705); p.add(swirl(ARCANE, (0, 0), 3, 1.7, R=1.5, k=.6, eye=.01, seed=12)); p.lay(solid(parts, key=KEY, rim='#f0a8ff', zoom=.92, at=(.0, .0), spin=-5, tilt=(4, 16), seed=7, rimk=2.0, under='#6050e0'), halo='#a030ff', halok=.3, wide=.2, shadow=.8); return p


ICONS = {f'bags/bag{i}': f for i, f in enumerate((pouch, leather, sack, backpack, netherweave))}
