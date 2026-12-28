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
KEY = (-.3, .55, .9)  # (lit more from the front than the other icons: a bag shows its face)


def side(p, x0, y0, x1, y1, k):
    """The bag turned a little: what's left of this line falls away behind the front, `k` steep."""
    q = p.copy(); q[:, 2] += k * np.maximum(0, x0 + (y0 - p[:, 1]) * (x1 - x0) / (y0 - y1) - p[:, 0]); return q
def aged(l, hot, seed, k=1.0, at=(-.35, .45), scuff=1.0):
    """The hide's own painting over the light's: mottled, warm where the lamp falls and deep away from it, rubbed and scratched."""
    n, f = fbm(X * 3.2, Y * 3.2, seed, 5), fbm(X * 9, Y * 9, seed + 3, 4); g = np.clip(1 - np.hypot(X - at[0], Y - at[1]) / 1.7, 0, 1); lum = np.clip(l.col @ V(.3, .59, .11), 0, 1)
    c = l.col * (.12 + .75 * n + .5 * (f - .5) + .62 * g ** 1.3)[..., None]; c = c + rgb(hot) * (k * lum * smooth(.4, .95, g) * (.35 + 1.1 * n) * .8)[..., None]
    a, b = turn(X, Y, 28); w = smooth(.72, .84, noise(a * 5, b * 34, seed + 5)) * smooth(.45, .7, fbm(X * 2.5, Y * 2.5, seed + 8)); return Layer(c * (1 + (.55 * w - .3 * np.roll(w, (3, 1), (0, 1))) * scuff)[..., None], l.a)
def show(parts, ground, seed, hot, rim, halo, zoom, at, extra=(), scuff=1.0, over=(), **k):
    """The bag aged and laid on its ground; `extra`: what's metal, bone or thread, laid on again unworn; `over`: what throws a shadow on the rest."""
    p = Pic(*ground, seed=seed); a = solid(lambda q: parts(q), key=KEY, rim=rim, zoom=zoom, at=at, seed=seed % 9, **k); w = aged(a, hot, seed, scuff=scuff)
    def only(those): t = solid(lambda q: [(d, stuff('#ffffff' if i in those else '#000000', 0, 9, 'none', glow=1, edge=0)) for i, (d, _) in enumerate(parts(q))], zoom=zoom, at=at, rimk=0, keyk=0, under='#000000', **k); return smooth(.12, .3, t.col[..., 0])
    if extra: m = only(extra)[..., None]; w.col = w.col * (1 - m) + a.col * m
    if over: m = only(over); d = np.maximum(blur(np.roll(m, (15, 5), (0, 1)), .045), .8 * blur(np.roll(m, (6, 2), (0, 1)), .015)) * (1 - m) * (1 - (only(extra) if extra else 0)); w.col = w.col * (1 - .8 * np.clip(d * 1.25, 0, 1))[..., None]
    p.lay(w, halo=halo, halok=.1, wide=.2, shadow=.85); return p


def pouch():
    """Small Brown Pouch: on its belt, a slanting flap with a pearl stud, a gusset seam, every edge piped in pale hide."""
    flap = loop([(-.62, .26), (-.38, .55), (-.02, .77), (.28, .8), (.53, .67), (.65, .42), (.62, .1), (.48, -.09), (.22, -.09), (-.04, .05), (-.33, .17)], 44); LIP = [(-.58, .26), (-.32, .19), (-.04, .08), (.22, -.05), (.45, -.05), (.58, .1), (.61, .34)]
    body = loop([(-.54, .3), (-.46, -.2), (-.3, -.66), (.04, -.9), (.46, -.86), (.74, -.54), (.84, -.08), (.8, .24), (.5, .45), (0, .5)], 44)
    hide, flapm, pipe, belt = _c('#94521c', .18, dark='#2c1002', amount=1.3), _c('#a8642a', .22, dark='#3a1604', amount=1.3), _c('#c88a44', .3, dark='#5a2c0c'), _c('#7c3c10', .3, dark='#200a02', amount=1.3)
    def b(p): return puff(side(p, -.28, .1, .12, -.86, .7), body, .34, .26)
    def f(p): return join(puff(p, flap, .25, .21, .33), np.maximum(puff(p, flap, .36, .28), .2 - p[:, 1]), .05)
    lip = on(f, LIP, 0, 30); lip[:, 2] = np.maximum(lip[:, 2], .4); seam = on(b, [(-.3, .14), (-.2, -.12), (-.05, -.42), (.1, -.86)], .0, 16); edge = on(b, [(.8, .16), (.81, -.1), (.71, -.52), (.45, -.82), (.12, -.87)], .0, 18); edge[:, 2] = np.maximum(edge[:, 2], .05); stud = on(f, [(.4, .13)], .02)[0]
    def parts(p):
        q = rot(p, z=36); q = q.copy(); q[:, 1] += .16 * q[:, 0] ** 2 - .06; q[:, 2] += .3 * q[:, 0] ** 2; w = .19 + .06 * np.abs(q[:, 0]); B = np.hypot(np.maximum(np.abs(q[:, 1]) - w, 0), np.maximum(np.abs(q[:, 2] + .2) - .03, 0)) - .045; E = np.hypot(np.abs(q[:, 1]) - w - .01, q[:, 2] + .14) - .035
        g = cut(b(p), cord(p, seam + (.05, 0, .03), .045), .03)
        return [(g, hide), (f(p), flapm), (np.minimum(cord(p, lip, .027), np.minimum(cord(p, edge, .026), cord(p, seam, .024))), pipe), (B * .6, belt), (E * .6, _c('#9a5c24', .3, dark='#3a1a06')), (ball(p, stud, (.1, .1, .085)), _c('#f6f0e4', 1.5, 'none', 30, dark='#8a7a6a')), (hoop(p, stud - (0, 0, .03), .105, .024), _c('#4a2a14', .6, 'metal'))]
    return show(parts, ('#3a200e', '#0e0603'), 711, '#ffc070', '#ffc890', '#a05a20', .93, (-.1, .05), (5, 6), over=(1, 2), tilt=(3, 4))


def leather():
    """Green Leather Bag: tipped towards you, its dark side showing, a pale flap with sharp shoulders, a round amber button on a
    rosewood toggle, great red stitches along its foot."""
    body = [(-.9, .42), (-.86, .5), (.4, .82), (.62, .52), (.96, .1), (1.0, .02), (.98, -.52), (.92, -.6), (-.3, -.94), (-.4, -.9)]
    CUR = [tuple(a) for a in curve([(-.88, .52), (-.76, .32), (-.46, .1), (-.1, .02), (.2, .12), (.41, .36), (.47, .68)], 18)]; flap = [(-.95, .58), (.45, .97)] + CUR[::-1]
    hide, pale = _c('#6e8a34', .16, dark='#1a2408', amount=1.3), _c('#8cc49a', .2, dark='#2c4c30', amount=1.3)
    def turned(p): return side(p, -.62, .14, -.28, -.92, 1.5)
    def b(p): return puff(turned(p), body, .3, .1) * .72 - .012 * np.sin(p[:, 0] * 6 + p[:, 1] * 4)
    def f(p): z = p[:, 2] - .4 - .1 * np.exp(-((p[:, 0] + .1) ** 2 + (p[:, 1] - .4) ** 2) * 4) + .25 * np.maximum(0, p[:, 1] - .62 - .28 * p[:, 0]); d = flat(p, flap, .02); return (np.hypot(np.maximum(d + .03, 0), np.maximum(np.abs(z) - .035, 0)) - .035) * .8
    line = lambda x: -.6 + (x + .22) * .33; foot = on(b, [(x, line(x)) for x in np.linspace(-.14, .84, 7)], .015); groove = on(b, [(x, line(x)) for x in np.linspace(-.27, .94, 14)], .01)
    lip = on(f, [(x * .98 - .002, y + .03) for x, y in CUR], 0); lip[:, 2] = np.maximum(lip[:, 2], .4); but = on(f, [(-.14, .44)], .04)[0]; corner = on(b, [(-.56, .0), (-.45, -.36), (-.3, -.8)], -.005, 9); hem = on(b, [(-.28, -.89), (.3, -.74), (.93, -.56)], .0, 10)
    def parts(p):
        q = rot(p - but, z=17); bar = np.minimum(rod(q, (-.32, 0, .02), (.32, 0, .02), .05), np.minimum(ball(q, (-.34, 0, .03), (.1, .085, .085)), ball(q, (.34, 0, .03), (.1, .085, .085))))
        B = cut(b(p), cord(p, groove, .035), .02); s = p[:, 0] < -.62 + (.14 - p[:, 1]) * .321; return [(np.where(s, 9, B), hide), (f(p), pale), (cord(p, lip, .024), _c('#a4d4a8', .2, dark='#3c6444')), (np.minimum(cord(p, corner, .022), cord(p, hem, .018)), _c('#94a454', .2, dark='#38461a')), (ball(p, but + V(0, 0, .03), (.23, .2, .12)), _c('#e89a2c', 1.2, 'none', 26, dark='#6a2c06')), (hoop(p, but + V(0, 0, .01), .215, .03), _c('#4a2408', .5)), (bar, _c('#a04050', .7, 'wood', dark='#30080f')), (sewn(p, foot, .055, .1, .0), _c('#cc1420', .3, dark='#40030a')), (np.where(s, B, 9), _c('#2c3812', .05, dark='#0a0e03', amount=1.3))]
    return show(parts, ('#24380f', '#070c03'), 712, '#f0ffb0', '#e0ffb0', '#6a9a30', .86, (.0, .03), (4, 5, 6, 7), over=(1, 2, 4), tilt=(3, 3))


def sack():
    """Large Blue Sack: fat and squat, gathered to a neck at its upper right, deep folds running into it, tied in russet cord with
    a hanging end, its mouth ruffled."""
    blue, cloth = _c('#3450d0', .22, dark='#050b34', amount=1.2, edge=.8), _c('#4068cc', .2, dark='#0a1648', edge=.9); N = V(.42, .44, .12); U = V(.6, .78, .12); U /= length(U); A = np.cross(U, V(0, 0, 1)); A /= length(A); B = np.cross(U, A)
    def around(p): q = p - N; h = q @ U; a, b = q @ A, q @ B; return h, np.hypot(a, b), np.arctan2(b, a)
    def raw(p): d = ball(p, (-.08, -.28, 0), (.86, .62, .62)); return join(d, rod(p, (.2, .1, .1), N, .3, .11), .3)
    folds = [(on(raw, q, .0, 12), r) for q, r in (([(.38, .36), (.2, .14), (.1, -.16)], .085), ([(.42, .34), (.38, .06), (.42, -.3)], .1), ([(.33, .4), (.02, .24), (-.34, .15)], .08), ([(.46, .36), (.56, .1), (.66, -.2)], .07))]
    def b(p):
        d = raw(p)
        for P, r in folds: n = len(P); e = np.minimum.reduce([rod(p, P[i], P[i + 1], r * (1 - i / n), r * (1 - (i + 1) / n)) for i in range(n - 1)]); d = cut(d, e, .13)
        h, r, t = around(p); return (d + .03 * np.exp(-np.clip(-h, 0, 9) * 5) * np.sin(t * 9)) * .8
    def m(p):
        h, r, t = around(p); R = .1 + .5 * np.clip(h, 0, 1) + .055 * np.sin(t * 5 + 1) * smooth(.02, .25, h) * (1 + h); top = .36 + .07 * np.sin(t * 4 + 1) + .04 * np.sin(t * 9 + 2); return np.maximum(np.abs(r - R) - .035, np.maximum(h - top, -h - .05)) * .5
    ring = lambda o, R: [N + U * (o + .015 * math.sin(a * 2)) + (A * math.cos(a) + B * math.sin(a)) * R for a in np.linspace(0, math.tau, 26)]
    r1, r2 = ring(-.04, .185), ring(.05, .175); K = N + A * .08 + V(0, 0, .19); tail = curve([K, K + V(.2, -.04, .06), K + V(.36, -.3, .02), K + V(.38, -.6, .0)], 24); tail2 = curve([K, K + V(.08, -.16, .1), K + V(.05, -.34, .12)], 14)
    cordm = _c('#c06a34', .4, dark='#401404')
    def parts(p): return [(b(p), blue), (m(p), cloth), (np.minimum(twist(p, r1, .05, 9), twist(p, r2, .048, 9)), cordm), (np.minimum(np.minimum(twist(p, tail, .042, 10), twist(p, tail2, .038, 6)), np.minimum(ball(p, K, .085), np.minimum(ball(p, tail[-1], .06), ball(p, tail2[-1], .052)))), cordm)]
    return show(parts, ('#14224a', '#03050f'), 713, '#c8b8ff', '#a8c8ff', '#3050c0', .92, (-.02, .04), (2, 3), scuff=.3, over=(2, 3))


def knapsack():
    """Large Knapsack: a tall red pack turned to its side, its lid glowing orange on top and folded over to a cream stud, a pale
    seam down its corner with stitches by it, a pocket on each side."""
    red, deep, lid, pipe = _c('#b81420', .2, dark='#30020c', amount=1.3), _c('#9c1018', .18, dark='#28020a', amount=1.3), _c('#c8241c', .22, dark='#4a060c', amount=1.3), _c('#d86058', .3, dark='#6a1822')
    flap = loop([(-.84, .5), (-.6, .73), (-.2, .9), (.24, .95), (.56, .9), (.66, .62), (.62, .3), (.44, .1), (.12, .03), (-.22, .15), (-.52, .33)], 44); LIP = [(-.8, .5), (-.5, .37), (-.21, .19), (.12, .07), (.42, .14), (.58, .32), (.62, .58)]
    body = loop([(-.78, .5), (-.74, .0), (-.72, -.5), (-.5, -.84), (-.1, -.94), (.42, -.86), (.76, -.56), (.8, .0), (.68, .5), (0, .7)], 44)
    pock = loop([(-.92, -.3), (-.78, -.24), (-.6, -.42), (-.3, -.42), (-.17, -.5), (-.16, -.88), (-.4, -.95), (-.72, -.84), (-.9, -.6)], 36); far = loop([(.62, .3), (.84, .3), (.93, .1), (.88, -.3), (.66, -.4)], 24)
    turned = lambda p: side(p, -.4, .3, -.12, -.92, .85)
    def b(p): return puff(turned(p), body, .36, .24) - .014 * np.sin(p[:, 0] * 7 + p[:, 1] * 5)
    def f(p): q = p.copy(); q[:, 2] += .55 * np.maximum(0, (p[:, 1] - .36 - .48 * (p[:, 0] + .45)) * .9); return join(puff(q, flap, .24, .17, .34), np.maximum(puff(p, flap, .3, .24), .36 - p[:, 1]), .05)
    def k(p): return puff(turned(p), pock, .42, .12)
    lip = on(f, LIP, .0, 28); lip[:, 2] = np.maximum(lip[:, 2], .33); lip[0, 2] = lip[1, 2]; seam = on(b, [(-.38, .3), (-.24, .0), (-.16, -.4), (-.11, -.9)], .01, 16); mouth = on(k, [(-.88, -.29), (-.76, -.28), (-.6, -.45), (-.32, -.46), (-.2, -.52)], .0, 16); edge = on(b, [(.77, .1), (.75, -.5), (.42, -.82), (.0, -.9)], .0, 16); edge[:, 2] = np.maximum(edge[:, 2], .05)
    st = lambda dx: on(b, [(x + dx, y) for x, y in ((-.23, -.04), (-.2, -.16), (-.18, -.28), (-.16, -.4), (-.15, -.52), (-.14, -.64))], .008); s1 = st(.12); stud = on(f, [(.28, .34)], .02)[0]
    def parts(p):
        q = rot(p - stud, z=22); L = f(p); T = p[:, 1] > .37 + (p[:, 0] + .46) * .47 - .07 * np.sin((p[:, 0] + .46) * 2.8); return [(cut(b(p), cord(p, seam + (.05, 0, .02), .035), .03), red), (np.minimum(k(p), puff(p, far, .16, .12, -.12)), deep), (np.where(T, 9, L), lid), (np.minimum.reduce([cord(p, lip, .027), cord(p, seam, .027), cord(p, mouth, .024), cord(p, edge, .02)]), pipe), (np.where(T, L, 9), _c('#ee7a1c', .25, dark='#8c200c', amount=1.3)), (sewn(p, s1, .017, .045, .0), _c('#3a040c', .1)), (ball(q, (0, 0, 0), (.115, .085, .07)), _c('#f2ecc8', 1.2, 'none', 26, dark='#8a7a50'))]
    return show(parts, ('#48100c', '#110303'), 714, '#ffb040', '#ff9080', '#b02018', .86, (-.01, .01), (6,), over=(2, 3, 4), tilt=(2, 3))


def backpack():
    """Traveler's Backpack: golden hide, a great silver buckle on the strap that holds its flap, a pocket at its side, saddle stitched."""
    hide, flapm, strap = _c('#9c7a24', .2, dark='#2c1c06', amount=1.3), _c('#b8943a', .2, dark='#402a0a', amount=1.3), _c('#d8a444', .3, dark='#6a3c0c', amount=1.3); silver = _c('#7c8696', 1.1, 'metal', 34, dark='#12161e', edge=1.2); thread = _c('#ffe2a0', .3, dark='#8a5a20')
    body = loop([(-.68, .5), (-.74, -.2), (-.62, -.76), (0, -.86), (.62, -.76), (.74, -.2), (.68, .5), (0, .62)]); flap = loop([(-.76, .3), (-.66, .7), (0, .86), (.66, .7), (.76, .3), (.66, -.02), (.2, -.14), (-.3, -.16), (-.68, -.02)], 40); pocket = loop([(.14, -.26), (.12, -.62), (.3, -.76), (.56, -.7), (.68, -.4), (.62, -.2), (.38, -.18)])
    def b(p): return puff(p, body, .42, .32) - .014 * np.sin(p[:, 0] * 7 + p[:, 1] * 4)
    def f(p): return puff(p, flap, .53, .3) - .012 * np.sin(p[:, 0] * 5 - p[:, 1] * 6)
    def k(p): return puff(p, pocket, .53, .16)
    F = lambda p: np.minimum(b(p), f(p)); line = on(F, [(.3, .8), (.2, .5), (.02, .12), (-.12, -.16), (-.27, -.5)], .03, 16); lip = on(f, flap[-1:] + flap, .0); lip[:, 2] = np.maximum(lip[:, 2], .2)
    c = np.mean(np.array(flap), 0); hem = on(f, [tuple(c + (np.array(q) - c) * .86) for q in flap[22:] + flap[:2]], .002); inp = [tuple(np.array((.4, -.46)) + (np.array(q) - (.4, -.46)) * .8) for q in pocket]; ph = on(k, inp[::2], .002); pl = on(k, pocket + pocket[:1], 0); pl[:, 2] = np.maximum(pl[:, 2], .36); mid = V(-.02, .02, line[8][2] + .07)
    def parts(p):
        s = None
        for a, e in zip(line, line[1:]):
            u = e - a; L = np.linalg.norm(u); q = rot(p - V(*((a + e) / 2)), z=math.degrees(math.atan2(u[1], u[0])), y=0); q = q.copy(); q[:, 2] -= q[:, 0] * (u[2] / max(.02, math.hypot(u[0], u[1]))); d = box(q, (0, 0, 0), (L / 2 + .02, .165, .06), .03); s = d if s is None else np.minimum(s, d)
        s = np.minimum(s, ball(p, line[-1], (.18, .18, .07))); q = rot(p - mid, z=-24); ringd = np.hypot(poly(q, BUCK), q[:, 2] * .9) - .068
        prong = rod(q, (.27, -.02, .06), (-.3, -.02, .1), .045, .036); tongue = np.maximum(np.maximum(s - .012, -(s + .1)), poly(q, BUCK) + .02)
        return [(b(p), hide), (f(p), flapm), (k(p), flapm), (s * .8, strap), (np.minimum(cord(p, lip, .028), cord(p, pl, .024)), _c('#d8b060', .3, dark='#5a3810')), (np.minimum(sewn(p, hem, .016, .0, .035), sewn(p, ph, .015, .0, .032)), thread), (np.minimum(ringd * .8, prong), silver), (tongue * .8, _c('#c4581c', .3, dark='#4a1604'))]
    return show(parts, ('#3c2c0e', '#0f0a03'), 715, '#ffe890', '#ffe0a0', '#c09030', 1.06, (.0, -.02), (5, 6), over=(1, 2, 3, 4, 6), spin=-6, tilt=(4, 16))
BUCK = [(.27, .3), (.27, -.3)] + [tuple(a) for a in curve([(.24, -.33), (-.04, -.31), (-.24, -.16), (-.29, 0), (-.24, .16), (-.04, .31), (.24, .33)], 16)]  # (a D, its bar to the right)


ICONS = {f'bags/bag{i}': f for i, f in enumerate((pouch, leather, sack, knapsack, backpack))}
