"""Paints the ability icons (public/abilities/<move>.webp): see kit.py for the brushes, subjects.py for the things painted and
casts/ for the game's own models. Each shows what WoW's own icon for that move shows, in its colours, painted afresh in our
style (Steve 2026-12-28: "make them close to their originals as they are recognisable. I like our textures and art style
though"); never WoW's picture itself. Every one faces up and to the left (Steve 2026-12-15) and reads inside a circle, as the buttons
are round. No clenched fists (Steve 2026-12-26), so the few that are fists in WoW show something else in its colours. paint.py paints them."""
import math
import numpy as np
from kit import *
from subjects import *
from kit import _line, _zig

ICONS = {}
def icon(f): ICONS[f.__name__] = f; return f
def kinds(ws):
    """A move that shows what's in hand: a picture for each kind of weapon its class fights with."""
    def put(f):
        for w in ws: ICONS[f'{f.__name__[1:]}_{w}'] = (lambda w=w: f(w))
        return f
    return put
ANYW = ('sword', 'axe', 'mace', 'spear', 'dagger', 'fist')


# ---- what several of them share ----

def inside(pts): return -poly(np.stack([X.ravel(), Y.ravel()], -1), pts).reshape(S, S)

def _loop(pts, n=8):
    """A closed outline bent smoothly through its corners."""
    a = np.array(pts, float); b, c, e = np.roll(a, 1, 0), np.roll(a, -1, 0), np.roll(a, -2, 0); t = np.linspace(0, 1, n, False)[:, None, None]
    return (.5 * (2 * a + (c - b) * t + (2 * b - 5 * a + 4 * c - e) * t ** 2 + (3 * a - b - 3 * c + e) * t ** 3)).transpose(1, 0, 2).reshape(-1, 2)
def _both(half): return half + [(-x, y) for x, y in half[::-1] if x > 0]  # (the right half, top to bottom, and its mirror)
# A skull is its bone (skull and jaw), the holes in it (sockets, nose), the open mouth, and its teeth across that: (root x, y, tip x, y, how wide), upper then lower.
SKULLS = {
    'front': dict(bone=[_both([(0, .92), (.3, .88), (.57, .72), (.72, .44), (.7, .2), (.74, .04), (.7, -.13), (.54, -.23), (.48, -.36), (.48, -.58), (.39, -.81), (.22, -.94), (0, -.96)])],
        holes=[[(s * x, y) for x, y in ((.13, .1), (.26, .24), (.48, .31), (.59, .17), (.55, -.02), (.38, -.1), (.2, -.05))] for s in (1, -1)] + [_both([(0, .08), (.055, -.02), (.13, -.21), (.08, -.27), (0, -.2)])],
        mouth=_both([(0, -.39), (.16, -.4), (.29, -.42), (.33, -.55), (.29, -.7), (.15, -.76), (0, -.77)]),
        teeth=[(x, -.36, x * .97, -.36 - L, w) for x, L, w in ((-.265, .2, .036), (-.165, .21, .042), (-.055, .23, .047), (.055, .21, .047), (.165, .23, .042), (.265, .18, .036))] + [(x, -.82, x * 1.04, -.82 + L, w) for x, L, w in ((-.23, .15, .034), (-.115, .17, .04), (0, .15, .04), (.115, .17, .04), (.23, .14, .034))]),
    'death': dict(bone=[_both([(0, .95), (.3, .9), (.58, .7), (.7, .42), (.71, .24), (.82, .1), (.76, -.1), (.64, -.18), (.62, -.4), (.55, -.64), (.34, -.9), (.14, -.99), (0, -1.0)])],
        holes=[[(s * x, y) for x, y in ((.13, .08), (.26, .22), (.5, .33), (.64, .23), (.58, .02), (.4, -.07), (.22, -.03))] for s in (1, -1)] + [_both([(0, .1), (.055, .0), (.13, -.13), (.07, -.18), (0, -.12)])],
        mouth=_both([(0, -.31), (.3, -.27), (.56, -.24), (.74, -.34), (.7, -.52), (.46, -.62), (.24, -.77), (0, -.81)]),
        teeth=[(x, y, x * k, y - L, w) for x, y, k, L, w in ((-.52, -.2, .78, .42, .075), (-.33, -.25, .9, .24, .05), (-.19, -.27, .95, .17, .045), (-.065, -.27, 1, .2, .045), (.065, -.27, 1, .2, .045), (.19, -.27, .95, .17, .045), (.33, -.25, .9, .24, .05), (.52, -.2, .78, .42, .075))] + [(x, -.88 + abs(x) * .5, x, -.88 + abs(x) * .5 + L, w) for x, L, w in ((-.26, .22, .046), (-.09, .24, .044), (.09, .24, .044), (.26, .22, .046))]),
    'side': dict(bone=[[(-.2, .9), (-.5, .74), (-.66, .5), (-.72, .3), (-.66, .16), (-.74, .02), (-.7, -.12), (-.76, -.28), (-.72, -.46), (-.7, -.66), (-.62, -.88), (-.4, -.96), (-.1, -.86), (.22, -.66), (.36, -.4), (.44, -.18), (.7, -.12), (.9, .1), (.94, .4), (.78, .72), (.42, .92), (.1, .96)]],
        holes=[[(-.24, .1), (-.2, .28), (.02, .36), (.2, .24), (.18, .04), (.0, -.06), (-.16, -.02)], [(-.64, .16), (-.6, .32), (-.47, .28), (-.42, .1), (-.48, -.0), (-.6, .02)], [(-.44, .02), (-.36, -.1), (-.32, -.22), (-.42, -.23), (-.54, -.22), (-.52, -.1)], [(.3, -.06), (.24, -.16), (.06, -.24), (.06, -.4), (.16, -.46), (.28, -.3)]],
        mouth=[(-.72, -.36), (-.4, -.42), (-.08, -.34), (.02, -.42), (-.06, -.58), (-.3, -.72), (-.56, -.74), (-.72, -.66)],
        teeth=[(x, y, x + .01, y - L, w) for x, y, L, w in ((-.65, -.34, .19, .038), (-.53, -.37, .2, .05), (-.39, -.38, .2, .052), (-.25, -.36, .19, .048), (-.12, -.32, .17, .042))] + [(x, y, x, y + L, w) for x, y, L, w in ((-.62, -.76, .13, .036), (-.5, -.78, .14, .044), (-.37, -.76, .14, .044), (-.24, -.71, .13, .042), (-.12, -.64, .12, .036))]),
}
def deadhead(p, cols, edge, seed=3, at=(0, 0), k=1.0, hot=None, dark=.55, rag=.03, flames=1.0, turned=False, view='side'):
    """WoW's rotted skull: a dark head, everything hollow in it (sockets, nose, the open mouth behind its teeth, holes worn through) alight, and burning round
    its edge. `cols`: from its darkest to its lightest; `edge`: the burning, dark to white; `view`: which of SKULLS."""
    x, y = (X - at[0]) / k, (Y - at[1]) / k; x = -x if turned else x; q = np.stack([x.ravel(), y.ravel()], -1); n = fbm(x * 5, y * 5, seed, 4) - .5; inn = lambda pts: -poly(q, _loop(pts)).reshape(S, S); K = SKULLS[view]
    d = np.maximum.reduce([inn(b) for b in K['bone']]) + rag * 2 * n; holes = np.maximum.reduce([inn(h) for h in K['holes']]) + .03 * n
    teeth = np.full((S, S), -9.)
    for a, b, c, e, w in K['teeth']: t = np.clip(((x - a) * (c - a) + (y - b) * (e - b)) / ((c - a) ** 2 + (e - b) ** 2), 0, 1); teeth = np.maximum(teeth, w * (1 - .5 * t ** 2) - np.hypot(x - a - (c - a) * t, y - b - (e - b) * t) + .012 * n)
    maw = inn(K['mouth']) + .02 * n; holes = np.maximum(holes, np.minimum(maw, -teeth))
    w = fbm(x * 4.2, y * 4.2, seed + 7, 3); holes = np.maximum(holes, (w - .74) * .6 - .3 * smooth(.6, .2, y))
    e = np.clip(-d, 0, 9); fl = fbm(X * 3.2, Y * 1.7 - .0, seed + 2, 5); p.add(ramp(np.clip((1.15 - e / (.05 + .42 * fl * flames)) * (.55 + .8 * fl), 0, 1), *edge) * 1.15 * smooth(-.02, .02, -d)[..., None])
    b = fbm(x * 6, y * 4, seed + 4, 4); h = np.minimum(np.minimum(d, -holes), .2) + .07 * b; gy, gx = np.gradient(ndi.gaussian_filter(h, S / 200), 2 / S); f = np.clip((.6 * gx + .66 * gy) * .55 + .35, 0, 1)
    body = ramp(np.clip(f * .7 + .35 * (b - .45), 0, 1), *cols); a = smooth(-.012, .012, d); lit = ramp(np.clip(.45 + (holes + np.clip(maw, 0, .05)) * 5 + .3 * n, 0, 1), *edge); m = smooth(-.012, .012, holes)
    body = body + rgb((hot or edge[-2][1])) * ((np.exp(-np.clip(-holes, 0, 9) * 16) * .3 + smooth(.035, .0, d) * .4) * a)[..., None]; body = body * (dark * (1 - m))[..., None] + lit * 1.25 * m[..., None]; l = Layer(body * a[..., None], a); p.lay(l, shadow=0); return l

TEETH, GUMS = ((0, '#3c2c1c'), (.35, '#a89068'), (.65, '#ecdcb4'), (1, '#fffdf0')), ((0, '#1c0204'), (.4, '#6c1014'), (.7, '#c03830'), (1, '#ff9880'))
def fang(p, at, ang, L, w, bend=.2, cols=TEETH, seed=3):
    """A tooth, its root at `at`, pointing along `ang` (0 up)."""
    c = [(bend * L * (t ** 2), t * L) for t in (0, .35, .7, 1)]; q = [(x - w * h, y) for (x, y), h in zip(c, (1, .85, .45, 0))] + [(x + w * h, y) for (x, y), h in list(zip(c, (1, .85, .45, 0)))[::-1][1:]]
    steel(p, _at(q, at, ang), ang, cols, w * .8, '#fffbe8', .5, seed, nick=0, shadow=.7)

def pelt(p, pts, cols, ang, seed=3, bevel=.25, k=1.9, rag=.11, rim='#ffe0c0', **kw):
    l, d = steel(p, pts, ang, cols, bevel, rim, 0, seed, nick=0, lay=False); l = furry(Layer(l.col, l.a), ang, k, seed, rag); p.lay(l, shadow=.7, **kw); return l, d

def roarer(p, fur, eye='#ffd040', seed=3, k=1.0, at=(0, 0), sabre=0, horns=None, rim='#ffd0a0', nose='#141010', ang=0):
    """A beast's head from the side, facing left, roaring with its jaws wide."""
    o = lambda q: _at(q, at, ang, k); kw = dict(rim=rim)
    pelt(p, o([(.36, .74), (.3, 1.16), (.5, 1.1), (.74, .8), (.6, .5)]), fur, -25, seed + 5, .1, **kw)
    steel(p, o([(-.72, .3), (.1, .2), (.5, .0), (.5, -.6), (.1, -.8), (-.5, -.8), (-.2, -.4), (-.1, -.1)]), 90, ((0, '#080102'), (.6, '#2c0608'), (1, '#6c1414')), .2, '#a03028', seed=seed, nick=0); steel(p, o([(.4, -.2), (.1, -.24), (-.24, -.4), (-.52, -.56), (-.56, -.68), (-.3, -.7), (.1, -.62), (.4, -.5)]), 70, GUMS, .12 * k, '#ffc0b0', .4, seed + 1, nick=0)
    for x, y, L, w in ((.24, -.62, .16, .06), (.06, -.66, .17, .06), (-.12, -.68, .18, .06), (-.3, -.7, .17, .055), (-.52, -.74, .42, .1), (-.66, -.78, .16, .045)): fang(p, *o([(x, y)]), 8, L * k, w * k, .1, seed=seed + int(x * 10) + 20)
    pelt(p, o([(1.5, -.1), (.62, -.12), (.44, -.36), (.3, -.6), (-.1, -.66), (-.5, -.7), (-.74, -.74), (-.76, -.92), (-.5, -1.06), (.1, -1.2), (.6, -1.6), (1.5, -1.6)]), fur, 100, seed + 2, .2, **kw)
    for x, y, L, w in ((.2, .1, .18, .065), (.02, .16, .2, .065), (-.16, .2, .2, .06), (-.34, .24, .2, .055), (-.62, .28, .46 + sabre, .11 + .04 * bool(sabre)), (-.8, .32, .17, .045)): fang(p, *o([(x, y)]), 176, L * k, w * k, -.12, seed=seed + int(x * 10) + 40)
    pelt(p, o([(1.5, 1.2), (.9, .98), (.5, .9), (.16, .86), (-.1, .7), (-.42, .7), (-.7, .74), (-.92, .62), (-.96, .4), (-.8, .24), (-.45, .18), (-.05, .1), (.24, -.02), (.42, -.24), (.6, -.36), (1.5, -.3)]), fur, 105, seed + 3, .26, **kw)
    for i in range(4): e = curve([(-.62 + .13 * i, .62, 0), (-.52 + .13 * i, .46, 0), (-.56 + .15 * i, .3, 0)], 8)[:, :2]; h, t = _line(np.array(o(e)), (1, .3)); p.dim(smooth(.028 * k, .0, h), .6)  # (the snarl's folds)
    steel(p, o([(-1.0, .6), (-.84, .7), (-.72, .58), (-.78, .42), (-.94, .4)]), 20, ((0, '#020202'), (.6, nose), (1, '#786860')), .09 * k, '#c0b0b0', .4, seed + 4, nick=0)
    ex, ey = o([(.02, .47)])[0]; e = inside(o([(-.14, .42), (.02, .54), (.2, .52), (.1, .4)])); p.dim(np.exp(-np.clip(-e, 0, 9) * 13 / k), .85); p.paint(rgb(eye) * (1.1 + .4 * (Y > ey))[..., None], smooth(-.01, .015, e)); p.dim(smooth(.03 * k, .015 * k, np.hypot(X - ex + .01, (Y - ey) * .5)), .9); p.add(rgb(eye) * (np.exp(-np.clip(-e, 0, 9) * 14) * .4)[..., None])
    pelt(p, o([(-.22, .52), (-.06, .64), (.26, .74), (.34, .62), (.08, .56)]), fur, 75, seed + 6, .06, rag=.03, **kw)
    if horns: steel(p, o([(.3, .62), (.42, .84), (.36, 1.1), (.1, 1.3), (-.2, 1.34), (.2, 1.46), (.66, 1.3), (.84, .9), (.7, .5), (.46, .44)]), 60, horns, .14 * k, seed=seed + 8, nick=0, shadow=1.0)

def gape(p, fur, throat, tongue=True, seed=3, tilt=8, few=False, rim='#ffe0e0'):
    """Great jaws, close to: the snarling muzzle, and the teeth from edge to edge."""
    o = lambda q: _at(q, (0, 0), tilt); n = 24 * (fbm(X * 2, Y * 2, seed) - .5); a = np.arctan2(Y - .1, X * .8) + np.radians(n); r = np.hypot(X, Y); st = .6 * noise(a * 16, r * 3, seed + 1) + .4 * noise(a * 36, r * 6, seed + 2); b = noise(a * 5, r * 1.6, seed + 3); p.c = ramp(np.clip(.05 + .62 * st + .4 * (b - .35) + .14 * (Y - X), 0, 1), *fur)
    M = o([(-1.02, .02), (-.78, .4), (-.34, .52), (0, .4), (.34, .52), (.78, .4), (1.02, .02), (.86, -.5), (.44, -.82), (0, -.9), (-.44, -.82), (-.86, -.5)]); d = inside(M); p.dim(smooth(-.22, 0, d), .7); steel(p, M, 0, GUMS, .1, '#ffb0a0', .5, seed, nick=0, shadow=0)
    i = inside(o([(x * .86, y * .84 - .03) for x, y in ((-1.02, .02), (-.78, .4), (-.34, .52), (0, .4), (.34, .52), (.78, .4), (1.02, .02), (.86, -.5), (.44, -.82), (0, -.9), (-.44, -.82), (-.86, -.5))])); p.paint(ramp(np.clip(.7 - i * 1.6 + .3 * (fbm(X * 4, Y * 4, 3) - .5), 0, 1), *throat), smooth(-.01, .02, i))
    if tongue: steel(p, o([(-.5, -.5), (-.36, -.2), (-.06, -.12), (0, -.18), (.06, -.12), (.36, -.2), (.5, -.5), (.3, -.74), (-.3, -.74)]), 0, GUMS, .2, '#ffd0c0', .4, seed + 4, light=1.15, nick=0)
    T = [(-.66, .42, .66, .13), (.66, .42, .66, .13)] + ([(-.08, .42, .5, .1), (.3, .46, .34, .09)] if few else [(x, .42, .24, .068) for x in (-.4, -.24, -.08, .08, .24, .4)]); B = [(-.6, -.7, .5, .11), (.6, -.7, .5, .11)] + [(x, -.84, .2, .06) for x in (-.36, -.2, -.04, .12, .28)]
    for x, y, L, w in B: fang(p, *o([(x, y)]), tilt + 6 * (1 if x < 0 else -1), L, w, .12 if x < 0 else -.12, seed=seed + int(x * 20) + 30)
    for x, y, L, w in T: fang(p, *o([(x, y)]), 180 + tilt + 6 * (-1 if x < 0 else 1), L, w, -.14 if x < 0 else .14, seed=seed + int(x * 20) + 60)

def icepeaks(p, seed, cols, line, lean=-.35, n=(5, 6, 6), snow='#ffffff'):
    """Jagged peaks of ice in rows, each cut in faces, the nearer ones lower and brighter, snow caught on their shoulders."""
    g = np.random.default_rng(seed)
    for r, c in enumerate(n):
        for i in g.permutation(c):
            x = -1.15 + 2.4 * (i + g.uniform(.1, .9)) / c; top = (.95, .4, -.15)[r] + g.uniform(-.22, .16); w = g.uniform(.2, .32) * (1 + .1 * r); sx = x + lean * (top + 1.3) * .5
            q = [(sx, top), (sx + w * .32, top - .34), (sx + w * .72, top - .5), (x + w * 1.0, -1.4), (x - w * 1.1, -1.4), (sx - w * .5, top - .62), (sx - w * .3, top - .3)]
            l, d = steel(p, q, 90 + lean * 25, cols, w * .62, line, .8, seed + r * 9 + i, light=.62 + .22 * r, shadow=.9, nick=.02); cap = smooth(.52, .66, fbm(X * 5, Y * 5, seed + i + r) + .1 * (X < sx)) * smooth(top - .55, top - .1, Y) * l.a; p.tint(cap, snow, .75)

IRON, WRAP, GILT = ((0, '#0c0c10'), (.3, '#30323a'), (.55, '#686a74'), (.8, '#a8aab4'), (1, '#f0f0f2')), ((0, '#0c0818'), (.5, '#3c3468'), (1, '#9c94c8')), ((0, '#2c1604'), (.35, '#8a5a18'), (.65, '#d8a040'), (1, '#fff0b0'))
def _at(pts, at=(0, 0), ang=0, k=1.0, flip=False):
    """An outline turned, sized and moved."""
    t = math.radians(ang); c, s = math.cos(t) * k, math.sin(t) * k; return [(at[0] + (-x if flip else x) * c - y * s, at[1] + (-x if flip else x) * s + y * c) for x, y in pts]

def blade(p, tip, ang, long, w=.3, cols=IRON, seed=3, point=.55, fuller=.4, **kw):
    """A sword's blade, its point at `tip`, `w` half its breadth, a groove down its middle."""
    t = math.radians(ang); at = (tip[0] + math.sin(t) * long, tip[1] - math.cos(t) * long); q = [(0, long), (w * .62, long - point * .5), (w, long - point), (w * .92, 0), (-w * .92, 0), (-w, long - point), (-w * .62, long - point * .5)]
    l, d = steel(p, _at(q, at, ang), ang, cols, w * .45, seed=seed, **kw)
    if fuller: g = w * fuller * .5; steel(p, _at([(0, long - point * 1.05), (g, long - point * 1.45), (g, -.1), (-g, -.1), (-g, long - point * 1.45)], at, ang), ang, ((0, '#08080c'), (.5, '#3a3c46'), (1, '#9a9caa')), g * .8, seed=seed + 1, shadow=0, nick=0, rim='#9090a0')
    return l, d

AXHEAD = [(.0, .3), (-.3, .42), (-.62, .78), (-.9, .98), (-1.06, .55), (-1.1, .1), (-1.02, -.35), (-.8, -.78), (-.6, -.42), (-.3, -.14), (.0, -.08)]
def axe(p, at, ang, k=1.0, cols=IRON, haft=WRAP, seed=4, back=True, **kw):
    """A great axe, its head at `at`, haft running down from it, the edge to its left."""
    steel(p, _at([(-.1, .55), (.1, .55), (.1, -3), (-.1, -3)], at, ang, k), ang, haft, .07 * k, seed=seed + 1, nick=0)
    if back: steel(p, _at([(0, .26), (.3, .34), (.62, .6), (.5, .12), (.56, -.36), (.28, -.1), (0, -.06)], at, ang, k), ang + 90, cols, .1 * k, seed=seed + 3, **kw)
    l = steel(p, _at(AXHEAD, at, ang, k), ang + 90, cols, .15 * k, seed=seed, **kw); steel(p, _at([(-.16, .36), (.16, .36), (.18, -.14), (-.18, -.14)], at, ang, k), ang, cols, .06 * k, seed=seed + 2, nick=0); return l

def _venom(p, l, seed, col='#6ae020', k=1.0):
    """Something coated: a wet colour lying over the subject in patches, brighter where it's thick."""
    n = smooth(.42, .62, fbm(X * 3, Y * 3, seed, 4)) * l.a; p.tint(n * smooth(.05, .9, l.col @ V(.3, .59, .11) + .35), col, .75 * k); p.add(rgb(col) * (n * .18)[..., None])

def _eye(p, iris, at=(0, 0), k=1.0, skin=SKIN, slit=False, wide=1.0, look=(-.08, .05)):
    """An eye wide open, looking up and to the left."""
    x, y = (X - at[0]) / k, (Y - at[1]) / k; hu, hl = .42 * wide, .34 * wide; t = np.clip(1 - (x / .78) ** 2, 0, 1); up, lo = hu * t ** .75 + .06 * x, -hl * t ** .9 + .06 * x; ins = np.minimum(up - y, y - lo) * (np.abs(x) < .78)
    m = smooth(0, .03, ins); r = np.hypot(x - look[0], y - look[1]); a = np.arctan2(y - look[1], x - look[0]); white = rgb('#e8dcd0') * (.28 + .75 * smooth(0, .22, ins))[..., None]
    f = noise(a * 10 / math.tau * 3.2, r * 3, 5); ir = rgb(iris) * (.35 + 1.1 * f * smooth(.34, .1, r) + .3)[..., None]; col = np.where((r < .29)[..., None], ir, white); col = col * (1 - .8 * smooth(.03, 0, np.abs(r - .29)))[..., None]; pup = smooth(.12, .1, np.hypot((x - look[0]) * (3 if slit else 1), (y - look[1]) * (.55 if slit else 1))); col = col * (1 - pup)[..., None]
    def lids(q):
        x2, y2 = q[:, 0], q[:, 1]; t2 = np.clip(1 - (x2 / .78) ** 2, 0, 1); a, b = hu * t2 ** .75 + .06 * x2, -hl * t2 ** .9 + .06 * x2; d = np.where(np.abs(x2) < .78, np.maximum(y2 - a, b - y2), np.hypot(np.abs(x2) - .78, y2 - .06 * x2))
        fade = smooth(1.05, .6, np.abs(x2)); z = .02 + .16 * fade * np.exp(-((d - .08) / .06) ** 2) + .2 * smooth(.34, .75, y2 - .12 * x2) - .06 * fade * np.exp(-((d - .2) / .04) ** 2); return [(np.where(d < 0, .06, (q[:, 2] - z) * .55), skin)]
    l = solid(lids, iris, zoom=k, at=at); fall = np.clip(1.35 - np.hypot(X, Y) * .95, 0, 1); p.lay(Layer(l.col * fall[..., None], l.a * smooth(0, .5, fall)), shadow=0); p.paint(col, m); p.add(np.exp(-(((x - look[0] + .1) / .05) ** 2 + ((y - look[1] - .12) / .06) ** 2))[..., None] * 1.6)
    p.dim(smooth(.045, 0, np.abs(ins)) * (np.abs(x) < .78) * (y > .06 * x), .85)

def _cracks(p, l, cols, seed=4, scale=2.6, k=1.0, wide=.05):
    c = np.abs(fbm(X * scale, Y * scale, seed, 3) - .5); e = np.clip(1.1 - c / wide, 0, 1) * smooth(.5, 1, l.a); p.add(ramp(e, *cols) * 1.2 * k + rgb(cols[3][1]) * (np.exp(-c / wide * .6) * l.a * .35 * k)[..., None])

def _runes(ang, at, n=4, size=.13, seed=3):
    """A row of cut runes, for `add`."""
    g = np.random.default_rng(seed); out = np.zeros((S, S), np.float32); x, y = turn(X - at[0], Y - at[1], ang)
    for i in range(n):
        yy = (i - (n - 1) / 2) * size * 2.3
        for a, b in [((0, -1), (0, 1))] + [((0, g.uniform(-.6, .9)), (g.choice((-.7, .7)), g.uniform(-.9, .9))) for _ in range(2)]:
            a, b = np.array(a) * size, np.array(b) * size; e = b - a; t = np.clip(((x - a[0]) * e[0] + (y - yy - a[1]) * e[1]) / max(1e-9, e @ e), 0, 1); out = np.maximum(out, smooth(.024, .01, np.hypot(x - a[0] - e[0] * t, y - yy - a[1] - e[1] * t)))
    return out

def _totem(p, col, rim, zoom=.94, at=(0, -.08), k=.5): p.lay(model('totem', zoom, at, rim=rim, tint=col, tintk=k, light=1.25, sat=1.1), halo=rim, halok=.7)

def _marks(p, xs, hot, deep='#2a0204', w=.1, lean=.5, s0=1, glow=.9, top=.82, bot=-.82): rents(p, [((x + lean * .5, top - .06 * abs(i - 1)), (x - lean * .5, bot + .1 * abs(i - 1)), w, s0 + i) for i, x in enumerate(xs)], hot, deep, glow=glow)

_HELD = {'sword': ('moonsteel_broadsword', 1.3, .04), 'axe': ('arced_war_axe', 1.42, .2), 'mace': ('blackrock_mace', 1.5, .24), 'spear': ('relentless_edge', 1.7, .42), 'dagger': ('deadly_kris', 1.35, .06), 'fist': ('muggs_crosser', 1.14, .04)}
_GREAT = {'sword': ('icefall', 1.35, .06), 'axe': ('gorehowl', 1.55, .24), 'mace': ('volcanic_hammer', 1.6, .3), 'spear': ('vigil_maul', 1.75, .42), 'dagger': ('deadly_kris', 1.45, .06), 'fist': ('hurd_smasher', 1.05, .04)}

def _held(p, w, ang, great=False, rim='#ffe0b0', at=(0, 0), halo=None, k=1.0, flip=False):
    n, z, s = (_GREAT if great else _HELD)[w]; t = math.radians(ang); p.lay(model(n, z * k, (at[0] + math.sin(t) * s, at[1] - math.cos(t) * s), ang, flip, rim=rim, shine=.65, light=1.1), halo=halo, halok=.6)

def _arm(p, w, ang, tip, own={}, great=False, k=1.0, at=(0, 0), flip=False, halo=None, halok=.6, shadow=.55, rim='#ffe0b0', shine=.7, light=1.1, **kw):
    """What's in hand, its top end `tip` from the middle (`at`), so long hafts and short blades strike the same spot. `own`: this move's own model and size for a kind."""
    n, z = own.get(w) or (_GREAT if great else _HELD)[w][:2]; z *= 1 if w in own else k; tip = min(tip, .98) if w in ('axe', 'mace') and w not in own else tip; t = math.radians(ang); s = .93 * z - tip
    l = model(n, z, (at[0] + math.sin(t) * s, at[1] - math.cos(t) * s), ang, flip, rim=rim, shine=shine, light=light, **kw); p.lay(l, halo=halo, halok=halok, shadow=shadow); return l

def streaks(col, ang=45, seed=5, k=1.0, n=9, at=(0, 0), lo=.5):
    """Speed lines the whole picture across, lying along `ang`."""
    x, y = turn(X - at[0], Y - at[1], ang); m = smooth(lo, .95, noise(x * .7, y * n, seed) * .6 + noise(x * 1.3, y * n * 2.7, seed + 1) * .45); return rgb(col) * (m * k)[..., None]

def blaze(seed=180, at=(-.98, .98), k=1.0):
    """Light bursting from a corner in hard streaks, dark red between them, as behind WoW's Heroic Strike."""
    p = Pic('#7a1c08', '#1c0402', seed=seed, glow=(-.3, .3), size=1.6); dx, dy = X - at[0], Y - at[1]; r = np.hypot(dx, dy); a = np.arctan2(dy, dx); n = .6 * noise(a * 9, r * .5, seed) + .4 * noise(a * 26, r * .7, seed + 1); m = smooth(.4, .72, n)
    p.add(ramp(np.clip(m * (.95 - .16 * r), 0, 1), (0, '#000000'), (.25, '#7a1a04'), (.5, '#e85a10'), (.75, '#ffb040'), (1, '#fff0c0')) * k); p.dim(smooth(.5, .3, n) * smooth(.2, .8, r), .6); return p
def mottle(p, col, seed=3, k=.8, ring=.7):
    """Billows of a deeper colour in a bright ground, and more of it round the rim, so that what's before it stands off it."""
    p.tint(np.clip(smooth(.42, .68, fbm(X * 2.1, Y * 2.1, seed + 40)) * k + smooth(.5, 1.05, np.hypot(X, Y)) * ring, 0, .92), col); return p
def burst(at, n, r0, r1, seed=4, ang=0):
    """A jagged star's outline, for `poly2`: how far inside each spot is."""
    g = np.random.default_rng(seed); pts = []
    for i in range(n * 2): a = math.radians(ang) + i / (n * 2) * math.tau; r = (r1 if i % 2 == 0 else r0) * (.8 + .4 * g.random()); pts.append((at[0] + math.cos(a) * r, at[1] + math.sin(a) * r))
    return -poly(np.stack([X.ravel(), Y.ravel()], -1), pts).reshape(S, S)

def split(p, l, pts, w=.09, seed=3, hot='#c0d8ff', deep='#04060e', rough=.35):
    """A jagged crack through something, dark inside, its broken lips catching the light."""
    g = np.random.default_rng(seed); z = [np.array(pts[0], float)]
    for a, b in zip(pts, pts[1:]): z += list(_zig(a, b, rough, g, 3))[1:]
    d, t = _line(np.array(z), (1.35, .15)); d = d / t; m = smooth(w, w * .8, d) * l.a; lit = smooth(w * 1.75, w * 1.05, d) * l.a * (1 - m); s = np.gradient(blur(d, .01), axis=0) + np.gradient(blur(d, .01), axis=1)
    p.paint(rgb(hot) * (.55 + .5 * (s > 0))[..., None], lit * .85); p.paint(np.broadcast_to(rgb(deep), (S, S, 3)), m)

def pauldron(m, trim):
    """A shoulder plate: a domed cap, three lames overlapping below it, each with a rolled rim, and a raised guard by the neck."""
    def parts(p):
        x, y, z = p.T; body = rims = None; dome = .62 * np.sqrt(np.clip(1.12 - (x / .98) ** 2 - ((y + .1) / 1.15) ** 2, .02, 2))
        for i, (hi, lo, w) in enumerate(((.86, -.02, .74), (.2, -.36, .84), (-.14, -.7, .9))):
            top = hi - .95 * x * x if i == 0 else hi - .3 * x * x + .1; bot = lo - .34 * x * x; face = dome - .1 * i + .1 * np.exp(-((y - bot) / .09) ** 2)
            e = np.maximum(np.maximum(y - top, bot - y) * .75, np.abs(x) - w); d = np.maximum(e, np.abs(z - face + .05) - .055) * .6; r = np.maximum(np.maximum(np.abs(y - bot - .035) - .045, np.abs(x) - w - .02), np.abs(z - face + .01) - .07) * .6
            body = d if body is None else np.minimum(body, d); rims = r if rims is None else np.minimum(rims, r)
        g = np.maximum(np.maximum(np.abs(y - .62 + .95 * (x - .0) ** 2 - .2) - .05, np.abs(x) - .7), np.abs(z - .3) - .2) * .6; s = np.minimum.reduce([ball(p, (sx, .1 - .3 * sx * sx, .62 - .3 * sx * sx), .055) for sx in (-.5, 0, .5)])
        return [(body, m), (np.minimum.reduce([rims, g, s]), trim)]
    return parts

def boulder(m, at=(0, 0, 0), r=.75, seed=5, n=16):
    """A great stone, all broad flat faces."""
    g = np.random.default_rng(seed); A = g.normal(size=(n, 3)); A[:, 2] = np.abs(A[:, 2]) * .8; A /= np.linalg.norm(A, axis=1)[:, None]; k = r * g.uniform(.74, .95, n)
    def parts(p): q = p - V(*at); return [(np.maximum(length(q) - r, np.max(q @ A.T.astype(np.float32) - k, 1)) * .9 + .012 * (fbm(q[:, 0] * 6, q[:, 1] * 6 + q[:, 2] * 3, seed, 3) - .5), m)]
    return parts

def shieldplate(m, trim, O=((-.78, .72), (-.3, .8), (0, .92), (.3, .8), (.78, .72), (.76, .05), (.5, -.55), (0, -.98), (-.5, -.55), (-.76, .05))):
    """A plain shield, gently bowed, with a raised border."""
    def parts(p):
        x, y, z = p.T; e = poly(p, O); f = .28 - .3 * x * x - .12 * y * y; d = np.maximum(e, np.abs(z - f + .05) - .06) * .7; r = np.maximum(np.abs(e + .07) - .07, np.abs(z - f + .0) - .07) * .7; return [(d, m), (r, trim)]
    return parts

def raised(d, cols, bevel=.16, rim='#ffffff', rimk=.8, grain=.35, seed=3, shine=.5, light=1.0, soft=.012):
    """A flat shape stood up off the ground: `d` is how far inside its outline each spot is. Its edges slope up over `bevel`, meeting in
    ridges, and it's lit from the upper left, hammered and worn, so nothing drawn as an outline is a flat patch (Steve 2026-12-28)."""
    a = smooth(-soft, soft, d); t = np.clip(d / bevel, 0, 1); n = fbm(X * 5, Y * 5, seed, 5); h = bevel * t * (1 - .25 * t) + grain * .05 * n; e = 2 / S; gy, gx = np.gradient(ndi.gaussian_filter(h, 1.1), e); N = np.stack([-gx, gy, np.full_like(gx, .75)], -1); N /= length(N)[..., None]
    L = V(-.55, .62, .55); L /= np.sqrt(L @ L); f = N @ L; H = L + V(0, 0, 1); H /= np.sqrt(H @ H); c = ramp(np.clip(.12 + .5 * smooth(-.1, .95, f) + .34 * (n - .5) * grain * 2 + .22 * smooth(.35, .95, f), 0, 1), *cols) * (.45 + .75 * smooth(-.3, .9, f))[..., None]
    c = c + (shine * np.clip(N @ H, 0, 1) ** 26)[..., None] * rgb(rim) + rgb(rim) * (rimk * smooth(.045, .01, np.abs(d - .014)) * np.clip(f + .1, 0, 1) ** 1.5)[..., None]; return Layer(c * light * a[..., None], a)
def backlit(l, inner, edge, w=.03, k=1.0, body=.8):
    """`shade`, but the shape keeps its own modelling: chest, limbs and folds show in the dark by the light behind it."""
    s = shade(l, inner, edge, w, k); g = (l.col @ V(.3, .59, .11)); g = np.clip(g / max(1e-3, np.percentile(g[l.a > .5], 97)), 0, 1.3) if (l.a > .5).any() else g; return Layer(s.col + rgb(edge) * (g ** 1.3 * body * .55)[..., None] * l.a[..., None], l.a)
def outline(p, l, col, r=7, k=1.0):
    """A bright line round something, as WoW draws round its arrowheads."""
    p.paint(np.broadcast_to(rgb(col) * k, (S, S, 3)), np.clip(ndi.gaussian_filter(ndi.maximum_filter(l.a, r), .8) - l.a, 0, 1))

def spikes(seed=5, lean=-.5, n=36, m=ICE):
    """A field of ice standing up from the foot of the picture, nearer ones lower."""
    g = np.random.default_rng(seed); s = []
    for i in range(n): z = i / n; x = g.uniform(-1.25, 1.35); h = g.uniform(.8, 1.5) * (1 - .25 * z); s.append(((x, -1.2 - .1 * z, z), (x + lean * h, -1.05 + .95 * (1 - z) + h * .55, z + .1), g.uniform(.14, .24)))
    return shards(s, m, 5)

BLUEICE = stuff('#4a90f0', 1.2, 36, 'ice', glow=.2, dark='#10289a', edge=1.2)

def frostfield(seed):  # (WoW's: broken peaks of ice under a violet sky)
    p = Pic('#3a34c8', '#120c50', seed=seed, glow=(0, .5), size=1.5); p.add(sparks('#c0b0ff', 26, 4, (0, .7), 1.1, .02)); icepeaks(p, seed, ((0, '#0c2070'), (.35, '#2458c0'), (.6, '#4c94e8'), (.85, '#a8dcff'), (1, '#ffffff')), '#d0f0ff'); return p

def feline(m, teeth=FANG, throat='#a01018', nose='#2a1418', tongue='#d84048'):
    """A great cat's open jaws, close to: muzzle, nose, fangs, tongue."""
    def parts(p):
        x, y, z = p.T; up = join(ball(p, (-.36, .5, .0), (.52, .36, .5)), ball(p, (.36, .5, .0), (.52, .36, .5)), .06); up = join(up, ball(p, (0, .95, -.1), (.5, .5, .5)), .2); up = up + .02 * np.sin((y - .5 * np.abs(x)) * 34) * smooth(.6, .85, y)
        lip = join(ball(p, (0, -.86, -.05), (.62, .34, .5)), join(rod(p, (-.6, -.75, -.1), (-.88, .3, -.4), .2, .22), rod(p, (.6, -.75, -.1), (.88, .3, -.4), .2, .22), .02), .12)
        no = np.maximum(ball(p, (0, .78, .42), (.24, .16, .2)), -99); mouth = ball(p, (0, -.2, -.45), (.82, .75, .35)); tong = ball(p, (0, -.52, -.05), (.32, .3, .4)); t = None
        for x0, L, r, u in ((-.44, .62, .115, 1), (.44, .62, .115, 1), (-.27, .2, .06, 1), (-.13, .17, .055, 1), (0, .16, .055, 1), (.13, .17, .055, 1), (.27, .2, .06, 1), (-.4, .46, .1, -1), (.4, .46, .1, -1), (-.24, .15, .055, -1), (-.08, .14, .055, -1), (.08, .14, .055, -1), (.24, .15, .055, -1)):
            y0 = .3 - .1 * abs(x0) if u > 0 else -.66 + .1 * abs(x0); f = horn(p, [(x0, y0 + .08 * u, .34), (x0 * 1.03, y0 - u * L * .5, .42), (x0 * .95, y0 - u * L, .36)], r, .008, 6); t = f if t is None else np.minimum(t, f)
        return [(np.minimum(up, lip), m), (no, stuff(nose, .7, 16)), (mouth, stuff(throat, .2, 10)), (t, teeth)] + ([(tong, stuff(tongue, .7, 18))] if tongue else [])
    return parts

def face(m=SKIN, eyes=None, mouth=0.0, beard=None, hair=None, ears=0.0, brow=0.0):
    """A man's face, towards you: `mouth` how wide it's open, `ears` how long, `eyes` their glow."""
    ey = stuff(eyes, 0, 8, 'none', glow=2.8) if eyes else stuff('#f0e8e0', .6, 20, 'none')
    def parts(p):
        x, y, z = p.T; ax = np.abs(x); q = np.stack([ax, y, z], -1); d = ball(q, (0, .3, -.1), (.6, .66, .62)); d = join(d, ball(q, (0, -.2, .04), (.47, .56, .5)), .16); d = join(d, ball(q, (0, -.62 - .16 * mouth, .24), (.24, .2, .22)), .14); d = join(d, ball(q, (.33, .0, .33), (.17, .13, .14)), .1)
        d = join(d, rod(q, (.08, .27 - .05 * brow, .55), (.42, .29 + .1 * brow, .36), .09, .07), .06); d = join(d, rod(q, (0, .24, .52), (0, -.06, .7), .06, .1), .05); d = join(d, ball(q, (.08, -.08, .57), .065), .04); d = cut(d, ball(q, (.24, .14, .6), (.155, .085, .16)), .04)
        e = ball(q, (.23, .145, .4), (.115, .07, .1)); lips = None
        if mouth: h = ball(q, (0, -.4 - .08 * mouth, .5), (.22, .26 * mouth, .42)); lips = np.maximum(np.abs(h) - .035, -(z - .2)); d = cut(d, h, .04); inside = ball(q, (0, -.4, .02), (.28, .32, .3))
        else: d = join(d, np.minimum(rod(q, (0, -.32, .53), (.17, -.34, .44), .04, .025), rod(q, (0, -.4, .53), (.14, -.39, .45), .05, .025)), .025)
        if ears: d = join(d, horn(q, [(.52, .1, -.05), (.75, .25, -.12), (.75 + .4 * ears, .3 + .5 * ears, -.25)], .12, .01, 7), .05)
        else: d = join(d, ball(q, (.6, .08, -.08), (.07, .18, .12)), .04)
        d = join(d, rod(q, (0, -.6, -.2), (0, -1.6, -.3), .34, .44), .1); out = [(d, m), (e, ey)]
        if mouth: out.append((inside, stuff('#38040a', .1, 8, 'none')))
        if beard:
            b = join(ball(q, (0, -.72, .22), (.5, .42, .4)), rod(q, (.5, .1, .02), (.44, -.5, .16), .1, .2), .1); b = join(b, rod(q, (0, -.23, .62), (.3, -.38, .46), .07, .06), .05); b = cut(b, ball(q, (0, -.41, .7), (.17, .08 + .1 * mouth, .3)), .03) + .03 * np.sin(x * 26 + 3 * np.sin(y * 9)); out.append((b * .8, beard))
        if hair: h2 = np.maximum(ball(q, (0, .42, -.16), (.68, .66, .68)), -(y - .42 + .9 * (z - .3) + 0 * x)); out.append((h2 + .015 * np.sin(x * 30), hair))
        return out
    return parts

def warhead(kind, m, inlay=None, shaft=WOOD):
    """An arrowhead with an outline of its own: 'leaf' long and inlaid, 'spear' broad with lugs, 'fang' slim with swept barbs."""
    H = dict(leaf=[(0, 1.02), (.2, .6), (.27, .2), (.2, -.12), (.3, -.3), (.1, -.24)], spear=[(0, 1.0), (.4, .34), (.36, .12), (.24, .12), (.24, -.02), (.36, -.1), (.22, -.24), (.1, -.2)], fang=[(0, 1.05), (.13, .55), (.2, .1), (.44, -.02), (.5, -.42), (.3, -.18), (.1, -.22)])[kind]
    O = H + [(-x, y) for x, y in H[::-1] if x]
    def parts(q):
        out = [(plate(q, O, .1, .5), m), (rod(q, (0, -.1, 0), (0, -1.8, 0), .065), shaft), (np.minimum(hoop(rot(q, x=90), (0, 0, .24), .07, .035), hoop(rot(q, x=90), (0, 0, .34), .07, .035)), GOLD)]
        if inlay: out.append((plate(q, [(x * .45, y * .62 + .1) for x, y in O[:3]] + [(0, -.05)] + [(-x * .45, y * .62 + .1) for x, y in H[2:0:-1]], .125, .9), inlay))
        return out
    return parts

def bowman(q):
    d = join(ball(q, (-.02, .58, 0), .15), rod(q, (0, .28, 0), (.12, -.15, 0), .19, .15), .06); d = join(d, rod(q, (.12, -.15, 0), (-.12, -.55, 0), .15, .11), .05); d = join(d, rod(q, (-.12, -.55, 0), (-.02, -1.05, 0), .1, .07), .04); d = join(d, rod(q, (.12, -.15, 0), (.42, -.55, 0), .15, .1), .05); d = join(d, rod(q, (.42, -.55, 0), (.72, -1.0, 0), .1, .06), .04)
    d = join(d, rod(q, (-.12, .34, 0), (-.7, .46, 0), .09, .06), .04); d = join(d, rod(q, (.14, .34, 0), (.52, .5, 0), .09, .07), .04); d = join(d, rod(q, (.52, .5, 0), (.12, .5, 0), .07, .05), .03); c = curve([(-.5, 1.12, 0), (-.74, .82, 0), (-.76, .44, 0), (-.62, .06, 0), (-.34, -.18, 0)], 5)
    for a, b in zip(c, c[1:]): d = np.minimum(d, rod(q, tuple(a), tuple(b), .04))
    for a, b in (((-.5, 1.12, 0), (.12, .5, 0)), ((-.34, -.18, 0), (.12, .5, 0)), ((.2, .5, 0), (-1.0, .47, 0))): d = np.minimum(d, rod(q, a, b, .018))
    return [(d, BLACK)]

def catjaws(seed):
    p = Pic('#a03040', '#1c0408', seed=seed); gape(p, ((0, '#140810'), (.35, '#5c4450'), (.65, '#b090a0'), (1, '#fff0f4')), ((0, '#1c0204'), (.5, '#7c0c12'), (1, '#d02420')), True, seed, 9); return p

VIOLET = ((0, '#000000'), (.2, '#160a50'), (.45, '#4a34c8'), (.68, '#8a80ff'), (.86, '#d0d0ff'), (1, '#ffffff'))

def molten(seed):
    p = Pic('#d05010', '#5a1402', seed=seed, streak=45, size=1.5); p.add(comet(FIRE, (-.3, .3), 135, .85, 2.6, seed % 13, .75, 1.7)); x, y = turn(X, Y, 45); n = np.abs(fbm(x * 1.6, y * 4 + 2 * fbm(X * 2, Y * 2, 3), seed, 5) - .5); p.dim(smooth(.03, .16, n) * smooth(-.4, .8, x), .55); p.add(rgb('#ffb040') * (np.exp(-n * 30) * .8)[..., None]); p.add(flare('#ffc050', (-.36, .36), .36, .8)); return p

AQUA = ((0, '#000000'), (.2, '#003a38'), (.45, '#0c9a88'), (.68, '#30e8c0'), (.86, '#b0ffe8'), (1, '#ffffff'))

def _man(arms=1):
    def man(q): d = join(ball(q, (0, .5, 0), .19), rod(q, (0, .22, 0), (0, -.2, 0), .26, .19), .05); d = join(d, rod(q, (-.24, .28, 0), (-.56, .52, 0), .1, .075), .05); d = join(d, rod(q, (-.56, .52, 0), (-.42, .9, 0), .075, .06), .03); d = join(d, rod(q, (.24, .28, 0), (.58, .1, 0), .1, .075), .05); d = join(d, rod(q, (.58, .1, 0), (.72, .4, 0), .075, .06), .03); d = join(d, rod(q, (-.1, -.2, 0), (-.34, -.95, 0), .15, .1), .05); return [(join(d, rod(q, (.1, -.2, 0), (.3, -.95, 0), .15, .1), .05), BLACK)]
    return man

def pillars(seed, men):
    p = Pic('#ffa020', '#b03806', seed=seed, size=1.7); n = fbm(X * 6, Y * .9, 5, 5); p.add(ramp(np.clip(.55 + (n - .5) * 1.4 + .35 * smooth(.2, -1, Y) - .2 * np.abs(X), 0, 1), *FIRE) * .95); p.dim(smooth(.5, .72, fbm(X * 2.6, Y * 1.3, seed + 3)), .6)
    for s in (-1, 1): p.dim(smooth(.45, 1.0, s * X + .25 * (fbm(X * 3, Y * 3, 7) - .5)), .55)
    for x, y, z, a in men: l = solid(_man(), zoom=z, at=(x, y), spin=a); p.dim(blur(l.a, .03), .3); p.lay(backlit(l, '#0a0101', '#ff7010', .03, 1.2, .08), shadow=.5)
    p.add(fire(at=(0, -1.1), h=.8, w=1.3, seed=seed % 9, k=.9)); return p

def helm(m, trim):
    """A knight's closed helm: a round crown, a T of dark for eyes and breath, cheek plates."""
    def parts(p):
        x, y, z = p.T; sh = np.maximum(join(ball(p, (0, .32, 0), (.62, .62, .66)), rod(p, (0, .2, .02), (0, -.7, .04), .6, .56), .05), -(y + .82 - .28 * np.abs(x))); slit = np.minimum(np.maximum(np.maximum(np.abs(y - .12 - .1 * np.abs(x)) - .085, np.abs(x) - .46), -(z - .1)), np.maximum(np.maximum(np.abs(x) - .075, y - .12), -(z - .1)))
        d = np.maximum(sh, -slit); ridge = np.maximum(np.abs(x) - .06, np.maximum(np.abs(sh) - .06, -(y - .22))) * .7; brow = np.maximum(np.maximum(np.abs(y - .28 - .1 * np.abs(x)) - .06, np.abs(sh) - .05), -(z - .0)) * .7; ed = np.maximum(np.abs(y + .76 - .28 * np.abs(x)) - .055, np.abs(sh) - .045) * .7
        return [(d * .8, m), (np.minimum.reduce([ridge, brow, ed]), trim), (sh + .12, stuff('#04060c', 0, 8, 'none'))]
    return parts

def hammerlight(seed):  # (WoW's: no hammer of metal but one of light, its edge a line of gold, bursting out of a glare on red; Steve 2026-12-31: Smite is light)
    p = Pic('#ff5a14', '#a80c04', seed=seed, glow=(.3, -.3), size=1.9); n = fbm(X * 2.2, Y * 2.2, seed); p.dim(smooth(.42, .75, n) * smooth(.5, 1.5, np.hypot(X - .8, Y + .8)), .55); src = (.86, -.86)
    q = np.arctan2((X - src[0]) + (Y - src[1]), (Y - src[1]) - (X - src[0])); r = np.hypot(X - src[0], Y - src[1]); q = q + .03 * (noise(r * 3, q * 2, seed) - .5); beam = sum(k * np.exp(-((q - c) / w) ** 2) for c, w, k in ((-.76, .05, 1.0), (-.56, .035, .7), (-.42, .055, 1.0), (-.22, .025, .55), (.2, .03, .6), (.36, .05, 1.0), (.53, .03, .65), (.7, .06, 1.05)))
    p.dim(np.clip(1 - beam, 0, 1) * smooth(.4, 1.2, r) * .55, .7); p.add(rgb('#ffb860') * (beam * 1.05 * np.exp(-r * .3))[..., None]); p.add(rgb('#fff4d0') * (beam ** 2 * .9 * np.exp(-r * .75))[..., None]); p.add(rgb('#ffe090') * (np.exp(-(r / .62) ** 2) * 1.5)[..., None])
    x, y = turn(X + .19, Y - .19, 45); a = np.abs(x); wob = .014 * (noise(X * 7, Y * 7, seed + 1) - .5)
    head = np.minimum(.56 - a, .3 - np.abs(y - .3) - .05 * smooth(.34, .1, a)); haft = np.minimum(.13 + .03 * smooth(0, -1.6, y) - a, .5 - np.abs(y + .1) + 1.4 * (y < 0)); d = np.maximum(head, haft) + wob
    fade = smooth(-1.25, -.35, y); p.dim(smooth(.3, 0, -d) * (d < 0) * fade, .35)  # (it runs out into the glare it comes from)
    p.add(rgb('#ff9a18') * (np.exp(-np.clip(-d, 0, 9) * 9) * (d < 0) * .95 * fade)[..., None]); inside = smooth(0, .02, d)
    grain = .5 + .95 * fbm(x * 7, y * 1.3, seed + 5); body = np.clip((.62 + .5 * smooth(.02, .24, d)) * grain, 0, 1.15); p.add(rgb('#fff2b8') * (inside * body * (.45 + .55 * fade))[..., None])
    p.add(rgb('#ffd21e') * (np.exp(-((d - .03) / .026) ** 2) * 1.15 * fade)[..., None]); p.add(rgb('#ffffff') * (np.exp(-((d - .075) / .018) ** 2) * .5 * fade)[..., None])
    p.dim(np.exp(-((d - .115) / .02) ** 2) * inside * .22, .6); p.add(sparks('#ffe8a0', 26, 5, src, 1.5, inner=.5)); p.add(star('#ffffff', (-.72, .5), .3, .8)); return p

def fireskull(seed, view, k=1.0, at=(0, 0)):
    """A rotted skull, fire in its sockets and between its teeth."""
    p = Pic('#d86008', '#5a1402', seed=seed, size=1.4); p.add(fire(h=2.3, w=1.4, seed=seed % 7, k=.6)); deadhead(p, ((0, '#080000'), (.35, '#2a0402'), (.7, '#8a1806'), (1, '#e05a18')), FIRE, seed, at, k, view=view); return p

def breath(seed, cols, eye, hot, dark):
    """A bearded man, his mind or his life streaming from him in smoke."""
    p = Pic(hot, dark, seed=seed); l = solid(face(stuff('#b89070', .3, 12, dark='#2c1a14', edge=1), eye, .55, stuff('#5a4434', .2, 10, 'fur', dark='#140c08'), stuff('#4a3628', .2, 10, 'fur', dark='#100a06'), 0, .5), eye, zoom=1.12, at=(.14, .04), tilt=(0, 22), spin=6); p.lay(l)
    n = fbm(X * 3, Y * 3, seed)
    for pts, w in ((((-.02, -.42, 0), (-.4, -.5, 0), (-.55, -.1, 0), (-.9, .05, 0), (-1.1, .5, 0)), .15), (((-.06, .2, 0), (-.4, .42, 0), (-.5, .8, 0), (-.9, 1.0, 0)), .1), (((.32, .22, 0), (.3, .55, 0), (.05, .75, 0), (.1, 1.1, 0)), .08), (((-.1, -.46, 0), (-.35, -.8, 0), (-.8, -.72, 0), (-1.1, -.95, 0)), .12)):
        q = curve(pts, 10)[:, :2]; d, t = _line(q, (.6, 1.5)); e = np.clip(1.2 - d / (w * t) * .8 + (n - .5) * 1.2, 0, 1); p.dim(e, .7); p.add(ramp(e, *cols) * .95)
    return p

def healinghand(seed):
    p = Pic('#ffa060', '#e06030', seed=seed, size=1.9); p.add(smoke('#fff0c0', 5, k=.9)); r = np.hypot(X, Y + .12); p.add(rgb('#fff0c0') * (np.exp(-r * 1.6) * .8)[..., None]); l = solid(hand(stuff('#b080a0', .25, 12, dark='#5a3868'), .8, .05), '#ffffff', zoom=1.0, at=(.0, -.18), spin=6); p.lay(l, halo='#ffffff', halok=.7, shadow=.2); p.add(flare('#fff0d0', (0, -.24), .42, 1.35)); return p

def shadowfel(seed):
    p = Pic('#5a1080', '#0c0214', seed=seed); p.add(comet(((0, '#000000'), (.25, '#3a0660'), (.6, '#9020c8'), (1, '#e060ff')), (-.36, .36), 135, .6, 2.2, seed % 9, .75, 1.7)); e = comet(((0, '#000000'), (1, '#ffffff')), (-.4, .4), 135, .4, 2.2, seed % 7 + 3, 1.0, 2.2)[..., 0]; e = np.clip(e, 0, 1); n = fbm(X * 5, Y * 5, seed); p.paint(ramp(np.clip(e * (.55 + .7 * n), 0, 1), (0, '#1c5a10'), (.35, '#48c820'), (.75, '#b0ff50'), (1, '#f8ffd8')) * 1.1, smooth(.03, .3, e * (.4 + n))); g = np.random.default_rng(seed)
    for _ in range(26): t, o = g.uniform(-.9, 1.1), g.normal() * .3; x, y = t * .707 + o * .707, -t * .707 + o * .707; p.add(flare('#60f030' if g.random() < .5 else '#d040ff', (x, y), g.uniform(.03, .07), .8))
    return p

def felskull(seed, cols, hot, dark, glow):
    """WoW's Death Coil: a rotted black skull, green fire in it and round it."""
    p = Pic(hot, '#020401', seed=seed, size=.9); mottle(p, '#020501', seed, .8, .8); deadhead(p, ((0, '#010200'), (.4, '#040c02'), (.75, '#142808'), (1, '#4a7020')), cols, seed); return p

def brain(m, stem):
    """A brain from the side: one great mass wound all over with folds, the little brain and the stem tucked under it."""
    def parts(q):
        x, y, z = q.T; d = join(ball(q, (-.22, .12, 0), (.68, .62, .55)), ball(q, (.3, .16, 0), (.62, .56, .52)), .15); d = join(d, ball(q, (-.1, -.28, .1), (.5, .26, .42)), .06); a = fbm(x * 2.4 + 3, y * 2.4 + z, 12, 2); b = fbm(x * 2.4 - 4, y * 2.4 - z, 31, 2)
        f = np.abs(np.sin(11 * a + 18 * b + 6 * x)); fold = .05 * np.exp(-(f / .3) ** 2); c = ball(q, (.56, -.4, -.02), (.32, .24, .32)) + .02 * np.cos((y + .3 * x) * 44); return [(np.minimum(d + fold, c) * .6, m), (rod(q, (.3, -.42, -.15), (.42, -.95, -.2), .14, .1), stem)]
    return parts

def gale(seed, rim, more=False):
    """Wind rushing by, leaves caught up in it."""
    p = Pic('#a0a8b0', '#3c4450', seed=seed, streak=-25, size=1.8); x, y = turn(X, Y, -24); u = y + .16 * np.sin(x * 1.7 + .5); b = noise(x * .6, u * 5, seed) * .6 + noise(x * .8, u * 12, seed + 1) * .4; p.paint(ramp(np.clip(b * 1.5 - .25, 0, 1), (0, '#1c2834'), (.4, '#5c6c78'), (.75, '#b8c8d0'), (1, '#ffffff')), np.full((S, S), .9)); h = np.gradient(blur(b, .02), axis=0) * 26; p.add(rgb('#e8f4ff') * (np.clip(h, 0, 1) * .5)[..., None]); p.dim(np.clip(-h, 0, 1), .55); m = stuff('#58a030', .4, 14, 'brush', dark='#143808', edge=1)
    L = [(0, .55), (.17, .3), (.22, .0), (.14, -.3), (0, -.45), (-.14, -.3), (-.22, .0), (-.17, .3)]
    leaf = lambda q: [(np.maximum(poly(q, L), np.abs(q[:, 2] - .25 * np.abs(q[:, 0]) + .3 * q[:, 1] ** 2) - .025) * .8, m), (rod(q, (0, .4, .0), (0, -.72, -.06), .028, .02), stuff('#c0e070', .3, 12))]
    for X0, Y0, z, a, t in ((-.42, .42, .62, 62, 20), (.44, .1, .72, 100, -30), (-.36, -.52, .66, 38, 30), (.62, .78, .42, 80, 0), (.52, -.72, .46, 120, 20)): p.lay(solid(leaf, rim, zoom=z, at=(X0, Y0), spin=a, tilt=(10, t)), shadow=.6)
    if more: p.add(slash(FROST, (.1, -.2), 1.05, 60, 200, .14, k=.7, sq=.8, tilt=10)); p.add(slash(FROST, (.0, .1), .85, 240, 370, .12, k=.7, sq=.8, tilt=10))
    p.dim(smooth(.7, 1.3, np.hypot(X, Y)), .5); return p

WHITEFUR = stuff('#c8c8d8', .15, 10, 'fur', dark='#3a3c54', edge=.8)

def rips(p, col, n=4, k=1.0, lean=.55, w=.055):
    for i in range(n): x = -.9 + i * 1.8 / (n - 1); t = tear((x + lean, 1.1), (x - lean, -1.1), w, i + 3, .04, .2); p.paint(rgb(col) * (1.0 * k + .4 * np.clip(t, 0, 1))[..., None], smooth(0, .15, t))

def runecrest(seed, cols, hot, dark, metal, deep, glow):
    """The hilt of a runeblade: a horned death's head between two crescent blades, the blade below it, all burning with what the blow carries."""
    p = Pic(hot, dark, seed=seed, size=1.2); p.add(fire(cols, h=2.5, w=1.5, seed=seed % 9, k=.8)); mottle(p, dark, seed, .6, .6); M = ((0, '#030406'), (.35, deep), (.65, metal), (.88, glow), (1, '#ffffff')); kw = dict(rim=glow, halo=glow, halok=.45)
    steel(p, [(-.17, .1), (.17, .1), (.2, -1.4), (-.2, -1.4)], 0, M, .1, seed=seed, **kw); steel(p, [(-.05, -.3), (.05, -.3), (.04, -1.4), (-.04, -1.4)], 0, cols, .04, glow, seed=seed + 1, light=1.6, shadow=0)
    for s in (-1, 1):
        steel(p, [(s * x, y) for x, y in ((.2, .34), (.44, .4), (.58, .72), (.5, 1.06), (.86, .84), (1.02, .36), (.98, -.2), (.7, -.66), (.42, -.9), (.6, -.44), (.52, -.12), (.3, -.02))], 90, M, .15, seed=seed + 3 + s, **kw); steel(p, [(s * x, y) for x, y in ((.12, .5), (.34, .56), (.36, .84), (.24, 1.2), (.2, .84), (.06, .7))], 90, M, .07, seed=seed + 6 + s, **kw)
    steel(p, [(0, 1.2), (.1, .8), (.08, .5), (-.08, .5), (-.1, .8)], 0, M, .06, seed=seed + 8, **kw)
    steel(p, [(-.3, .6), (0, .68), (.3, .6), (.4, .3), (.3, .04), (.34, -.16), (.16, -.42), (0, -.5), (-.16, -.42), (-.34, -.16), (-.3, .04), (-.4, .3)], 20, M, .16, seed=seed + 9, light=1.15, **kw); q = lambda e, s: inside([(s * x, y) for x, y in e]); h = np.full((S, S), -9.)
    for s in (-1, 1): h = np.maximum(h, np.maximum(q([(.05, .16), (.3, .36), (.27, .14), (.12, .08)], s), q([(.02, .02), (.07, -.08), (.02, -.1)], s)))
    for x, L in ((-.2, .13), (-.1, .2), (0, .22), (.1, .2), (.2, .13)): h = np.maximum(h, inside([(x - .036, -.16), (x + .036, -.16), (x, -.16 - L)]))
    p.dim(np.exp(-np.clip(-h, 0, 9) * 22), .6); p.paint(ramp(np.clip(.65 + h * 9, 0, 1), *cols) * 1.5, smooth(-.01, .01, h)); p.add(rgb(glow) * (np.exp(-np.clip(-h, 0, 9) * 14) * .3)[..., None]); return p


# ---- the Warrior ----

@icon
def heroic(): return ambush()  # (one picture in WoW too: the end of a thick runed blade)

@icon
def charge():  # (WoW's: a broad steel blade on a ragged red arrow, driving on)
    p = Pic('#1c0403', '#080202', seed=181); p.add(streaks('#90140a', 135, 8, .55, 9, lo=.58)); x, y = turn(X, Y, 45); g = np.random.default_rng(6); T = [(-.62 + i * .155, (-1.35 if i % 2 else -.6) + .3 * g.random()) for i in range(9)]
    d = -poly(np.stack([x.ravel(), y.ravel()], -1), [(0, 1.24), (1.02, .16), (.62, .2)] + T[::-1] + [(-.62, .2), (-1.02, .16)]).reshape(S, S) + .05 * (fbm(X * 7, Y * 7, 4) - .5); p.add(rgb('#e01806') * (np.exp(-np.clip(-d, 0, 9) * 22) * .5)[..., None])
    p.lay(raised(d, ((0, '#4c0403'), (.3, '#b00c08'), (.6, '#f01c10'), (.85, '#ff4a2c'), (1, '#ff8a60')), .2, '#ff7050', .7, .9, 5, .15, 1.15), shadow=.9); blade(p, (-.6, .6), 45, 3, .33, seed=6, point=.62, fuller=0, rim='#ffe0d8', line='#200404', light=1.1, shadow=1.0); return p

@icon
def cleave():  # (WoW's: a great axe through a green sweep)
    p = Pic('#90b820', '#141e02', seed=182, glow=(.3, .3), size=1.2); p.add(slash(ROT, (.25, -.2), 1.3, 20, 190, .8, k=.9)); p.add(streaks('#c8f040', 135, 5, .35)); mottle(p, '#182602', 5, .5, .5); axe(p, (-.06, .1), 38, .98, IRON, WRAP, 6, rim='#f0ffc0', light=1.15, halo='#a0c820'); return p

@icon
def rend(): return gouge()  # (one picture in WoW too: a hooked blade and what it lets)

@icon
def thunderclap():
    p = Pic('#1c88b8', '#021420', seed=186, glow=(-.4, -.3)); p.add(rays('#50d8ff', (-.35, -.55), 16, k=1.4, reach=2))
    p.lay(model('volcanic_hammer', 1.7, (.36, .06), 68, rim='#80f0ff', tint='#c8e8e8', tintk=.85, shine=.8, light=1.7, wear=1.2), halo='#20b0e8', halok=1.0)
    for a, b, s in (((-.4, -.5), (-1.0, .1), 6), ((-.3, -.55), (.9, -.75), 9), ((-.4, -.5), (-.75, -1.05), 12), ((-.35, .5), (.1, 1.0), 15)): p.add(bolt(a, b, '#40d0ff', .035, s, .5, 3))
    p.add(flare('#80e8ff', (-.4, -.5), .3, 1.1)); return p

@icon
def overpower():  # (WoW's: a sword from its gilded hilt up, blue light along it)
    p = Pic('#102058', '#03040a', seed=184); p.add(streaks('#3a70ff', 135, 4, .7)); blade(p, (-.96, .9), 45, 2.15, .24, seed=5, point=.5, fuller=.6, rim='#d0e4ff', halo='#2860ff', halok=1.3, light=1.15)
    o = lambda q: _at(q, (.56, -.62), 45); steel(p, o([(-.1, 0), (.1, 0), (.1, -1), (-.1, -1)]), 45, WRAP, .07, nick=0)
    for f in (1, -1): steel(p, _at([(0, .16), (.2, .12), (.42, .26), (.66, .5), (.62, .12), (.46, -.1), (.24, -.2), (0, -.2)], (.56, -.62), 45, 1, f < 0), 135, GILT, .09, '#fff0c0', seed=7 + f, nick=0, shadow=.9)
    steel(p, o([(0, .4), (.17, .1), (0, -.26), (-.17, .1)]), 45, GILT, .08, '#fff0c0', seed=12, nick=0); p.lay(solid(lambda q: [(ball(q, (0, 0, 0), .1), stuff('#40a0ff', 1.4, 30, 'ice', glow=.4, dark='#082060'))], '#c0e8ff', at=(.54, -.6))); return p

@icon
def execute():  # (WoW's: the dark head of a headsman's axe, gilded, its edge still hot)
    p = Pic('#a81008', '#140202', seed=185, size=1.3); blood(p, splat(9, (.2, -.2), 0, 1.15, 90, 360, 1.5)); mottle(p, '#1c0202', 8, .6, .5)
    q = [(.5, 1.3), (.1, .84), (-.38, .96), (-.7, .5), (-.88, .0), (-.92, -.5), (-.8, -1.0), (-.3, -.74), (.12, -.62), (.4, -.86), (.62, -.5), (1.3, -.7), (1.3, 1.3)]; l, d = steel(p, q, 80, ((0, '#060404'), (.35, '#1e1a1a'), (.6, '#3c3432'), (.85, '#7c6c62'), (1, '#e8d8c8')), .24, '#ffd0a0', seed=5, halo='#ff3010', halok=.8, shadow=.9)
    hot = np.clip(1.2 - np.hypot(X + .95, Y + .55) * .95, 0, 1) * l.a * (.55 + .6 * fbm(X * 4, Y * 4, 4)); p.tint(np.clip(hot, 0, 1), '#ff5a14', .95); p.add(rgb('#ff7020') * (hot ** 1.5 * .9)[..., None]); gm = stuff('#dca040', 1.1, 22, 'metal', dark='#4a2404', amount=1.4)
    def scroll(z):
        x = None
        for c, r, a0, a1 in (((.36, .34), .3, 0, 330), ((.36, .34), .13, 60, 400), ((-.12, .52), .17, -40, 230), ((.04, -.16), .22, 60, 330), ((.62, -.18), .2, 100, 380), ((.86, .5), .26, 90, 330)):
            a = np.radians(np.linspace(a0, a1, 12)); e = [V(c[0] + r * math.cos(t), c[1] + r * math.sin(t), .1) for t in a]
            for u, v in zip(e, e[1:]): h = rod(z, u, v, .042); x = h if x is None else np.minimum(x, h)
        return [(x, gm)]
    p.lay(worn(solid(scroll, '#fff0b0'), 30, .8, 4, 10), shadow=.9); return p

@kinds(ANYW)
def _pummel(w):
    p = Pic('#8a5a28', '#140a04', seed=12, glow=(-.4, .4)); p.add(rays('#e0a050', (-.42, .42), 17, k=1.2)); a = dict(rim='#ffc080', shine=.9, light=1.0, halo='#a06020', halok=.5)
    if w == 'fist': _arm(p, w, 45, .72, k=1.1, **a)
    else: n, z = {'sword': ('worn_sword', 2.1), 'dagger': ('deadly_kris', 2.1), 'axe': ('arced_war_axe', 2.7), 'mace': ('blackrock_mace', 2.5), 'spear': ('vigil_maul', 2.9)}[w]; d = (.93 * z - .567) * .7071; p.lay(model(n, z, (d, -d), 225, rim=a['rim'], shine=a['shine']), halo=a['halo'], halok=.5)
    p.add(flare('#ffd080', (-.5, .5), .3, 1.1)); p.add(star('#ffffff', (-.58, .58), .5, .9)); return p

@icon
def whirlwind():  # (WoW's: a sword swung round inside a gold ring, the air blue behind it)
    p = Pic('#142838', '#04080c', seed=5); r = np.hypot(X, Y); a = (np.degrees(np.arctan2(Y, X)) + 720) % 360; f = ((135 - a) % 360) / 235; m = (f < 1) * smooth(.84, .8, r); s = .5 + .5 * np.sin(f * 60 + 3 * fbm(X * 3, Y * 3, 3)); p.paint(ramp(np.clip((1 - f) * .75 + .3 * s, 0, 1), (0, '#0a2838'), (.5, '#2a90c8'), (1, '#c0f4ff')), m * (.95 - .3 * f)); e = np.gradient(blur(s, .008), axis=1) * 9; p.add(rgb('#d0f4ff') * (np.clip(e, 0, 1) * m * (1 - f).clip(0, 1) * .8)[..., None]); p.dim(smooth(.55, .82, r) * smooth(.84, .8, r), .5)
    p.lay(worn(solid(lambda q: [(hoop(q, (0, 0, 0), .86, .085), stuff('#c89048', .8, 18, 'metal', dark='#4a2408', amount=1.5))], '#ffd890'), 45, 1.2, 4, 40)); blade(p, (-.8, .8), 45, 1.5, .19, seed=5, point=.4, fuller=.5, rim='#d0f4ff', halo='#40b0e0', halok=.4, light=1.15)
    steel(p, _at([(-.42, .04), (-.3, .12), (.3, .12), (.42, .04), (.3, -.06), (-.3, -.06)], (.26, -.26), 45), 135, GILT, .06, nick=0); steel(p, _at([(-.08, 0), (.08, 0), (.08, -.6), (-.08, -.6)], (.3, -.3), 45), 45, ((0, '#1c0606'), (.5, '#7a2c20'), (1, '#e08868')), .05, nick=0); p.lay(solid(lambda q: [(ball(q, (0, 0, 0), .13), stuff('#c89048', 1.0, 20, 'metal', dark='#4a2408'))], '#ffd890', at=(.76, -.76))); return p

@icon
def victoryrush():  # (WoW's: a blue-edged axe held up against red; the fist left out)
    p = Pic('#c81c14', '#2c0406', seed=6, glow=(-.1, .2)); p.add(rays('#ff5038', (0, .1), 16, k=1.6)); mottle(p, '#3c0204', 9); B = ((0, '#06101c'), (.35, '#28506c'), (.65, '#78b0cc'), (1, '#f0fcff')); axe(p, (.1, .16), 18, .95, B, ((0, '#140a04'), (.5, '#5a3a1c'), (1, '#c89860')), 9, rim='#e0f8ff', halo='#ff4020', halok=.6)
    for y in (-.46, -.62, -.78): steel(p, _at([(-.14, .05), (.14, .05), (.14, -.05), (-.14, -.05)], (.1 - math.sin(math.radians(18)) * y, .16 + math.cos(math.radians(18)) * y), 18), 100, GILT, .04, nick=0)
    return p

@icon
def mortalstrike():  # (WoW's: the head of a great axe coming down through blue)
    p = Pic('#2034b0', '#04050e', seed=7); p.add(streaks('#6080ff', 60, 8, .9)); p.add(slash(STORM, (.3, -.1), 1.3, 60, 200, .6, k=.6)); mottle(p, '#04061c', 6, .6, .4); o = lambda q: _at(q, (.36, .42), 62, 1.12)
    steel(p, o([(-.17, .9), (.17, .9), (.17, -2), (-.17, -2)]), 62, ((0, '#0c0804'), (.5, '#4c3820'), (1, '#b89868')), .1, seed=4, nick=0); steel(p, o(AXHEAD), 150, IRON, .2, '#e0e8ff', seed=8, halo='#4060ff', halok=.8, light=1.15, shadow=1.0)
    steel(p, o([(-.3, .5), (.26, .5), (.26, -.2), (-.3, -.2)]), 62, ((0, '#0c0c14'), (.5, '#3c4460'), (1, '#98a8d8')), .08, seed=9, nick=0)
    for x in (-.3, .2): steel(p, o([(x - .045, .54), (x + .045, .54), (x + .045, -.24), (x - .045, -.24)]), 62, GILT, .035, nick=0)
    return p

@icon
def heroicleap():  # (WoW's: an armoured foot coming down, fire trailing up from it)
    p = Pic('#c84020', '#280604', seed=8, glow=(.1, -.5)); p.add(comet(FIRE, (-.05, .3), 118, .75, 2.2, 6, .95)); mottle(p, '#3c0406', 7, .5, .4); m = ((0, '#1c080c'), (.35, '#74383c'), (.6, '#b87874'), (.85, '#f0c0b4'), (1, '#fff4ec'))
    for i, q in enumerate(([(.1, .98), (.86, 1.2), (.7, .1), (.2, -.02)], [(-.0, .16), (.3, .34), (.84, .22), (.86, -.52), (.4, -.6)], [(-.36, -.02), (.06, .22), (.46, -.1), (.42, -.62), (-.1, -.62)], [(-.66, -.2), (-.3, .04), (.04, -.26), (.04, -.66), (-.5, -.66)], [(-1.02, -.6), (-.62, -.18), (-.26, -.36), (-.22, -.7), (-.96, -.74)])): steel(p, q, 20 + i * 14, m, .11, '#ffe0d0', seed=i + 3, shadow=.8, halo='#ff5030', halok=.3)
    steel(p, [(-1.0, -.7), (.9, -.54), (.92, -.76), (-.96, -.88)], 90, m, .05, '#ffd0b0', seed=11, light=.6); p.add(flare('#ffb060', (-.5, -.9), .3, .9)); return p

@icon
def intimidatingshout():
    p = Pic('#6a28d0', '#0c0320', seed=9); p.add(smoke('#9040ff', 5, k=.8))
    for a, b, s in (((-.6, .55), (-1.0, 1.05), 3), ((.5, .6), (1.05, .9), 5), ((.7, -.4), (1.05, -.9), 8), ((-.6, -.5), (-1.0, -.95), 11), ((-.72, .1), (-1.1, -.1), 14)): p.add(bolt(a, b, '#a050ff', .04, s, .6, 3))
    m = stuff('#94949c', .15, 10, 'stone', dark='#24222c', edge=1.6); p.lay(solid(also(boulder(m, (-.08, -.08, .1), .78, 5), boulder(m, (.55, .55, -.25), .45, 9)), '#b060ff', rimk=2.5), halo='#9038ff', halok=1.3); return p

@icon
def concussionblow():  # (WoW's: a square stone hammer, a boss on its cheek, green light round it)
    p = Pic('#3a3a68', '#080816', seed=10, glow=(-.2, .2)); p.add(streaks('#80b0c0', 45, 7, .5)); st, dk = stuff('#c0ccc8', .8, 18, 'metal', dark='#344444', edge=1.4, amount=1.6), stuff('#3c4848', .6, 18, 'metal', dark='#0c1414', edge=1.2)
    def ham(q): h = box(q, (0, .42, 0), (.66, .4, .36), .05); return [(h, st), (np.minimum(box(q, (-.6, .42, 0), (.1, .46, .42), .04), box(q, (.6, .42, 0), (.1, .46, .42), .04)), st), (hoop(q, (0, .42, .37), .18, .05), GOLD), (ball(q, (0, .42, .33), .13), dk), (rod(q, (0, .1, 0), (0, -2.4, 0), .12), stuff('#6a4028', .3, 12, 'wood', dark='#241008')), (np.minimum.reduce([hoop(rot(q - V(0, y, 0), x=90), (0, 0, 0), .12, .04) for y in (-.06, -.3, -.54, -.78, -1.02)]), dk)]
    p.lay(worn(solid(ham, '#a0fff0', zoom=.96, at=(-.1, .06), spin=45, tilt=(16, 26)), 45, 1.3, 4, 40), halo='#50d0c0', halok=.9); p.add(star('#d0fff8', (-.62, .6), .4, .9)); return p

@icon
def bladestorm():  # (WoW's: dark blades fanned out from a gold boss, before a blaze)
    p = Pic('#ffb020', '#a04808', seed=11, glow=(.3, -.3), size=1.7); p.add(streaks('#ffd050', 135, 3, .5)); mottle(p, '#8a2404', 11, .9, .4); c = (.72, -.72)
    for i, a in enumerate((100, 78, 56, 34, 12, -10)): t = math.radians(a); blade(p, (c[0] - math.sin(t) * 1.62, c[1] + math.cos(t) * 1.62), a, 1.6, .16, ((0, '#0c0c14'), (.35, '#2c2e3c'), (.6, '#5c6074'), (.85, '#a4a8bc'), (1, '#fff4e0')), i + 3, .5, .5, rim='#ffd8a0', line='#180a04')
    p.lay(worn(solid(lambda q: [(join(ball(q, (0, 0, 0), (.34, .34, .2)), hoop(q, (0, 0, .1), .3, .07), .03), GOLD), (ball(q, (0, 0, .16), .13), stuff('#a02010', 1.2, 30, 'ice', glow=.2))], '#fff0b0', at=c), 45, 1, 5, 14), shadow=1.0); return p

@icon
def sunder():  # (WoW's: steel torn through, a dark red burst in the gap)
    p = Pic('#5a2c28', '#0c0404', seed=3); mottle(p, '#0c0304', 5, .7, .4)
    for a0, R in ((190, 1.15),): c = [(-1.2 + 1.1 * math.cos(t), -1.35 + 1.1 * math.sin(t)) for t in np.linspace(.1, 1.5, 9)]; steel(p, c + [(x * .8 - .26, y * .8 - .3) for x, y in c[::-1]], 45, GILT, .08, '#fff0b0')
    steel(p, [(-1.3, .56), (-.62, .5), (-.3, .66), (-.4, .4), (-.16, .3), (-.34, .08), (-.2, -.12), (-.44, -.16), (-.5, -.4), (-.8, -.26), (-1.3, -.34)], 90, IRON, .14, '#ffd8d0', seed=4, light=1.15); steel(p, [(1.3, .72), (.72, .68), (.5, .84), (.5, .54), (.24, .5), (.4, .24), (.22, .04), (.5, .02), (.62, -.2), (.86, -.04), (1.3, -.1)], 90, IRON, .14, '#ffd8d0', seed=8, light=1.15)
    b = burst((.04, .14), 13, .32, .92, 7, 10) + .12 * (fbm(X * 5, Y * 5, 8) - .5); p.dim(smooth(-.16, 0, b), .6); p.paint(ramp(np.clip(.2 + b * 2.4 + .3 * (fbm(X * 6, Y * 6, 6) - .5), 0, 1), (0, '#24070a'), (.4, '#7a2420'), (.75, '#d06048'), (1, '#ffd0a8')), smooth(-.015, .015, b)); return p


# ---- the Hunter ----

@icon
def arcane():  # (WoW's: a gilded arrowhead, a yellow-green light all round it)
    p = Pic('#3a1c98', '#0a0428', seed=13); p.add(streaks('#6a40e0', 135, 5, .5)); mottle(p, '#080318', 5, .5, .5); o = lambda q: _at(q, (.1, -.1), 45, 1.08); H = [(0, 1.16), (.3, .62), (.4, .1), (.3, -.24), (.5, -.44), (.2, -.42), (.14, -.6), (-.14, -.6), (-.2, -.42), (-.5, -.44), (-.3, -.24), (-.4, .1), (-.3, .62)]
    steel(p, o([(-.09, -.5), (.09, -.5), (.09, -1.7), (-.09, -1.7)]), 45, ((0, '#0c1430'), (.5, '#3c5890'), (1, '#b0d0ff')), .06, line='#c8f020', nick=0); d = inside(o(H)); p.add(rgb('#b8f010') * (np.exp(-np.clip(-d, 0, 9) * 14) * .6)[..., None]); steel(p, o(H), 45, IRON, .14, '#fffce0', seed=5, line='#d8f838', light=1.2)
    steel(p, o([(0, .72), (.17, .36), (.2, .04), (.0, -.22), (-.2, .04), (-.17, .36)]), 45, ((0, '#140c04'), (.5, '#4c3818'), (1, '#a88848')), .05, seed=7, nick=0, shadow=0); gm = stuff('#e0b050', 1.2, 24, 'metal', dark='#5a3808')
    p.lay(solid(lambda q: [(np.minimum.reduce([hoop(q, (0, .28, 0), .1, .03), horn(q, [(0, .6, 0), (.08, .46, 0), (0, .38, 0)], .03, .02, 5), horn(q, [(.0, .16, 0), (-.12, .02, 0), (.0, -.14, 0)], .035, .02, 5), horn(q, [(.0, .16, 0), (.12, .02, 0), (.0, -.14, 0)], .035, .02, 5)]), gm)], '#fff0a0', zoom=1.08, at=(.1, -.1), spin=45), shadow=.7); return p

@icon
def concussive():  # (WoW's: a whirl of pale blue light, turn within turn)
    p = Pic('#0a3040', '#010406', seed=14); r = np.hypot(X, Y); a = np.arctan2(Y, X); n = fbm(X * 5, Y * 5, 4) - .5; w = .5 + .5 * np.cos(3 * a + 19 * r ** .8 + 1.2 * n); fade = smooth(1.02, .72, r); b = np.clip(w ** 2.4 * (.86 + .9 * n) * fade, 0, 1); p.dim(fade * (1 - w), .5)
    p.add(ramp(b, (0, '#000000'), (.25, '#0a4a60'), (.55, '#38a8c8'), (.8, '#a8f0ff'), (1, '#ffffff')) * 1.1); s = noise(a * 14, r * 16 + a * 2, 6); p.add(rgb('#a0f0ff') * (smooth(.7, .95, s) * w * fade * .35)[..., None]); p.add(flare('#a0f0ff', (0, 0), .1, .7)); return p

@icon
def multishot():
    p = Pic('#a0207a', '#1c0418', seed=15); p.add(streaks('#e040b0', 45, 5, .7)); m = stuff('#d0d0d8', 1.0, 24, 'metal', dark='#40303c', edge=1.1)
    B = [(.1, .16), (.16, .5), (.34, .98), (.02, .82), (-.16, .5), (-.2, .16)]
    def glaive(q):
        d = None
        for a in (0, 120, 240): e = plate(rot(q, z=a), B, .08, .5); d = e if d is None else np.minimum(d, e)
        return [(d, m), (np.minimum(hoop(q, (0, 0, .04), .24, .07), hoop(q, (0, 0, .08), .1, .035)), GOLD), (ball(q, (0, 0, 0), (.22, .22, .1)), stuff('#28242c', .8, 18, 'metal'))]
    l = solid(glaive, '#ff80e0', zoom=1.05, at=(0, -.04), spin=28, tilt=(0, 0)); p.dim(blur(l.a, .05), .5); outline(p, l, '#ff70d0', 9, .9); p.lay(l, shadow=0); return p

@icon
def sting():
    p = Pic('#2c2824', '#040404', seed=16, glow=(.2, -.2)); p.add(streaks('#8c8074', 135, 6, .55)); m = stuff('#b4b2ac', 1.2, 26, 'metal', dark='#2a2724', edge=1.2, amount=1.4)
    H = [(0, 1.14), (.36, .02), (.27, -.2), (.13, -.5), (-.13, -.5), (-.27, -.2), (-.36, .02)]; I = [(0, .62), (.17, .02), (.09, -.18), (-.09, -.18), (-.17, .02)]
    def head(q): return [(cut(plate(q, H, .13, .55), plate(q - V(0, 0, .14), I, .07, .3), .01), m), (plate(q, I, .085, .8), stuff('#8c867c', 1.0, 26, 'metal', dark='#2a2622')), (rod(q, (0, -.36, 0), (0, -.72, 0), .13, .115), stuff('#b8b4ac', 1.3, 30, 'metal')), (rod(q, (0, -.6, 0), (0, -2.2, 0), .1), stuff('#a8641c', .4, 12, 'wood'))]
    l = solid(head, '#fff4e0', zoom=1.12, at=(.1, -.1), spin=45, tilt=(0, 14)); p.dim(blur(l.a, .09), .8); p.lay(l, shadow=.8)
    k = np.clip(((X + .8) * .6 - (Y - .8) * 1.15) / 1.68, 0, 1); d = np.hypot(X + .8 - .6 * k, Y - .8 + 1.15 * k); p.add(rgb('#ffffff') * (np.exp(-(d / .028) ** 2) * 1.1 + np.exp(-d / .06) * .3)[..., None])  # (its honed edge, catching the light)
    return p

@icon
def trap(): return frostfield(19)

@icon
def rapidfire():
    p = Pic('#e01810', '#500404', seed=21, streak=0, size=1.4); p.add(streaks('#ff3018', 0, 9, .9)); l = solid(bowman, zoom=.92, at=(.08, -.02)); p.add(rgb('#ff4020') * (blur(l.a, .06) * 1.2)[..., None]); p.lay(backlit(l, '#0c0203', '#ff5030', .02, 1.7, .3), shadow=.5); return p

@icon
def killshot():
    p = Pic('#b81018', '#1c0206', seed=22); p.add(streaks('#ff2838', 135, 7, .9, lo=.45)); l = solid(warhead('spear', stuff('#c8ccd4', 1.1, 26, 'metal', dark='#383c48'), None, stuff('#6a3a78', .3, 12, 'wood')), '#ff6050', zoom=1.25, at=(.2, -.22), spin=45, tilt=(0, 16)); p.lay(l, halo='#ff1020', halok=.4, shadow=.8); return p

@icon
def scatter():
    p = Pic('#2030a0', '#04061c', seed=30, glow=(.3, -.3)); p.add(streaks('#4060e8', 135, 6, .9)); m = stuff('#b0b2ba', .4, 14, 'stone', dark='#34364a', edge=1.4); g = np.random.default_rng(3); A = g.normal(size=(60, 3)); A /= np.linalg.norm(A, axis=1)[:, None]
    def shot(q): t = np.sort(q @ A.T.astype(np.float32), 1); n = np.maximum(length(q), 1e-3); return [((n - .72 + .05 * smooth(.09, .0, (t[:, -1] - t[:, -2]) / n)) * .8, m)]
    p.lay(solid(shot, '#a0b8ff', zoom=1.1, at=(-.12, .12)), halo='#4060ff', halok=.4); return p

@icon
def aimedshot():  # (WoW's: a barbed spearhead, silver at its edges and bronze within)
    p = Pic('#103448', '#010305', seed=23, size=.8); o = lambda q: _at(q, (.12, -.12), 45, 1.12); H = [(0, 1.14), (.16, .66), (.22, .1), (.38, -.12), (.62, -.2), (.5, -.42), (.56, -.7), (.3, -.52), (.14, -.6), (-.14, -.6), (-.3, -.52), (-.56, -.7), (-.5, -.42), (-.62, -.2), (-.38, -.12), (-.22, .1), (-.16, .66)]
    steel(p, o([(-.09, -.5), (.09, -.5), (.09, -1.7), (-.09, -1.7)]), 45, ((0, '#140a04'), (.5, '#5a3a1c'), (1, '#c89860')), .06, nick=0); steel(p, o(H), 45, IRON, .1, '#e0f4ff', seed=5, light=1.25, halo='#40b0f0', halok=1.2)
    steel(p, o([(0, .84), (.1, .4), (.13, .02), (.28, -.2), (.4, -.28), (.24, -.36), (.1, -.44), (-.1, -.44), (-.24, -.36), (-.4, -.28), (-.28, -.2), (-.13, .02), (-.1, .4)]), 45, ((0, '#241004'), (.35, '#6c3c10'), (.65, '#b87830'), (1, '#ffe0a0')), .08, '#ffe0a0', seed=8, nick=0, shadow=.4); return p

@icon
def explosiveshot():
    p = Pic('#ffa818', '#8a4004', seed=24, glow=(.2, -.2), size=1.6); p.add(rays('#ffe040', (.4, -.4), 40, k=2.4, reach=2.6)); r = stuff('#b02418', .4, 14, 'brush', dark='#3a0604'); b = stuff('#c8c8d8', .5, 14, 'metal')
    def stick(q): return [(np.minimum.reduce([rod(q, (sx, -.5, sz), (sx, .22, sz), .15) for sx, sz in ((-.15, 0), (.15, 0), (0, .2))]), r), (np.minimum.reduce([np.maximum(np.minimum.reduce([rod(q, (sx, -.5, sz), (sx, .22, sz), .18) for sx, sz in ((-.15, 0), (.15, 0), (0, .2))]), np.abs(q[:, 1] - h) - .05) for h in (.04, -.36)]), b)]
    p.lay(solid(also(arrow(STEEL, big=1.15, fletch=False, barbs=.4), stick), '#ffd060', zoom=1.08, at=(.1, -.12), spin=45, tilt=(0, 12)), shadow=.7); q = curve([(.42, -.6, 0), (.75, -.5, 0), (.7, -.85, 0), (.95, -.95, 0)], 8)[:, :2]; p.add(sparks('#fff0a0', 26, 5, (.2, -.2), 1.1)); return p

@icon
def killcommand():
    p = Pic('#a02c10', '#1c0402', seed=25); p.add(slash(FIRE, (0, .1), 1.0, 170, 400, .34, k=.95)); p.add(slash(FIRE, (0, .1), 1.02, 10, 150, .2, k=.7, seed=4)); l = model('wolf', 1.28, (.1, -.06)); p.dim(blur(l.a, .08), .5); p.lay(backlit(l, '#0c0403', '#ff9040', .018, 2.0, .75), shadow=.4); p.add(sparks('#ffb050', 24, 5, (-.2, 0), 1.1, inner=.45)); return p

@icon
def volley():
    p = Pic('#3a0808', '#080202', seed=26); r = np.hypot(X + .22, Y - .16); n = .75 + .5 * fbm(X * 5, Y * 5, 4)
    for a, b in ((-1, .2), (.42, .68), (.92, 1.2)): p.lay(raised(np.minimum(r - a, b - r) + .02 * (fbm(X * 6, Y * 6, 2) - .5), ((0, '#2c0404'), (.4, '#9c0c08'), (.7, '#e02014'), (1, '#ff7050')), .11, '#ffa080', .6, .9, 4, .3), shadow=.9)
    for x, y, z, a in ((.42, .3, .62, 60), (-.02, -.5, .62, 30), (.2, -.2, .98, 45)): p.lay(solid(arrow(stuff('#e0dcd0', 1.0, 24, 'metal'), big=1.4), '#ffe0c0', zoom=z, at=(x, y), spin=a, tilt=(0, 14)), shadow=.8)
    return p

@icon
def disengage():  # (WoW's: a blue cloak whipping away from a dark floor)
    p = Pic('#1c4a6c', '#01050a', seed=27); p.dim(smooth(.95, .4, np.hypot(X * .8, (Y + .75) * 1.5)), .85); C = ((0, '#061828'), (.35, '#1c5488'), (.6, '#4090cc'), (.85, '#a0dcff'), (1, '#f4ffff'))
    for i, (a0, w, L) in enumerate(((174, .42, 2.1), (157, .5, 1.95), (139, .52, 2.1), (120, .54, 1.95), (100, .56, 2.0), (80, .6, 1.9))):
        t = math.radians(a0); c, s = math.cos(t), math.sin(t); f = lambda u, v: (1.05 + u * c - v * s, -.72 + u * s + v * c + .1 * u * u * 0); steel(p, [f(0, -.1), f(L * .5, -w * .8), f(L * .8, -w * .9), f(L, -w * .1), f(L * .84, w * .2), f(L * .5, w * .5), f(0, .1)], a0 - 90, C, .15, '#d0f4ff', .35, seed=i + 4, nick=0, light=.75 + .1 * i, shadow=.9)
    d, t = _line(curve([(-1.1, -.72, 0), (-.4, -.5, 0), (.4, -.6, 0), (1.1, -.95, 0)], 14)[:, :2], (1, .3)); p.add(rgb('#60c0ff') * (np.exp(-(d / .03) ** 2) * .9 + np.exp(-d / .08) * .3)[..., None]); return p

@icon
def bestialwrath(): return catjaws(28)

@icon
def chimerashot():  # (WoW's: a dark head split into three fangs, violet fire round it)
    p = Pic('#7a18d8', '#10022c', seed=29); p.add(smoke('#c040ff', 5, k=.9)); mottle(p, '#0c0220', 5, .6, .6); o = lambda q: _at(q, (.1, -.1), 45, 1.1); C = ((0, '#080c14'), (.3, '#28343e'), (.55, '#5c7480'), (.8, '#a4bcc4'), (1, '#f0ffff'))
    steel(p, o([(-.08, -.5), (.08, -.5), (.08, -1.8), (-.08, -1.8)]), 45, ((0, '#1c0c04'), (.5, '#6a3818'), (1, '#d89058')), .05, nick=0)
    for q, sd in (([(-.62, .92), (-.36, .5), (-.24, .0), (-.1, -.56), (-.34, -.5), (-.6, -.7), (-.54, -.3), (-.7, .1), (-.6, .4)], 4), ([(.62, .92), (.36, .5), (.24, .0), (.1, -.56), (.34, -.5), (.6, -.7), (.54, -.3), (.7, .1), (.6, .4)], 7), ([(0, 1.12), (.2, .56), (.24, .06), (.16, -.6), (-.16, -.6), (-.24, .06), (-.2, .56)], 9)): steel(p, o(q), 45, C, .12, '#d8f8ff', seed=sd, line='#1c0840', halo='#a030ff', halok=.4, light=1.15)
    for y in (.3, .08, -.14, -.34): steel(p, o([(-.15, y), (0, y + .1), (.15, y), (0, y + .02)]), 45, ((0, '#04060a'), (1, '#28343e')), .02, seed=3, nick=0, shadow=0)
    return p

@icon
def mark():  # (WoW's: an orc's black shape against the moon, in a red sight)
    p = Pic('#300406', '#060102', seed=17); r = np.hypot(X, Y); p.lay(raised(.8 - r, ((0, '#38343c'), (.4, '#88868e'), (.7, '#c0bec4'), (1, '#f4f0f0')), .3, '#ffffff', .3, 1.4, 4, .2)); half = [(0, .56), (.18, .6), (.34, .48), (.4, .22), (.52, .28), (.8, .56), (.72, .16), (.5, -.02), (.38, -.08), (.4, -.26), (.32, -.42), (.5, -.54), (.86, -.62), (1.0, -.95), (0, -1.1)]
    d = np.minimum(inside(half + [(-x, y) for x, y in half[::-1]]) + .05 * (fbm(X * 8, Y * 8, 4) - .5), .82 - r); n = fbm(X * 6, Y * 7, 9); gy, gx = np.gradient(ndi.gaussian_filter(np.minimum(d, .16) + .1 * n, 1.4), 2 / S); f = np.clip(.3 + .5 * (.6 * gx + .66 * gy), 0, 1); p.paint(ramp(f, (0, '#020202'), (.5, '#141014'), (1, '#5a4448')), smooth(-.012, .012, d))
    for s in (-1, 1):
        e = np.minimum(.1 - np.hypot(X - s * .17, (Y - .16) * 1.25), .16 + .2 - Y + .35 * s * X * 0); p.paint(np.broadcast_to(rgb('#e8e4dc'), (S, S, 3)), smooth(0, .02, e)); p.dim(smooth(.045, .025, np.hypot(X - s * .15, Y - .15)), 1); p.dim(smooth(.03, .0, np.abs(Y - .27 - .22 * (np.abs(X) - .17))) * (np.abs(np.abs(X) - .18) < .14), 1)
        steel(p, [(s * .1, -.38), (s * .27, -.36), (s * .24, -.2), (s * .19, -.02), (s * .12, -.2)], 0, ((0, '#3a3020'), (.5, '#c8b890'), (1, '#fffcf0')), .06, seed=5, nick=0, shadow=.3)
    k = np.minimum(np.abs(X), np.abs(Y)); p.add(rgb('#ff1810') * (np.exp(-np.abs(r - .84) / .1) * .5)[..., None]); p.lay(raised(np.maximum(np.minimum(r - .77, .9 - r), np.minimum(np.where((r > .62) & (r < 1.0), .035, np.where(r < .15, .03, -1)), .035 - k)), ((0, '#5a0604'), (.4, '#d81810'), (.7, '#ff2c1c'), (1, '#ff5a44')), .06, '#ff7060', .35, 1.0, 3, .25, 1.15), shadow=.7); return p

@icon
def pet():
    p = Pic('#3a2c1c', '#080604', seed=18); w = stuff('#f0bc80', .4, 14, 'wood', dark='#7a4a20', edge=1.0, amount=.7)
    def whistle(q):
        b = join(np.maximum(np.hypot(q[:, 0] - .22, q[:, 1] + .12) - .56, np.abs(q[:, 2]) - .26), box(q, (-.36, .2, 0), (.66, .24, .26), .05), .03); b = cut(b, plate(q, [(-.3, .6), (-.24, .26), (.0, .34), (.0, .6)], .6, 9), .02)
        return [(b * .85, w), (box(q, (-.9, .2, 0), (.07, .28, .3), .04), GOLD), (hoop(q, (.62, .5, 0), .16, .05), STEEL), (hoop(rot(q - V(.84, .72, 0), y=62), (0, 0, 0), .17, .05), STEEL)]
    p.lay(solid(whistle, '#ffe0b0', zoom=.95, at=(-.02, -.02), spin=-28, tilt=(8, 20)), halo='#a07040', halok=.5); return p

@icon
def pierce():  # (WoW's: an arrow going through a knight's plate, everything green)
    p = Pic('#2c6a50', '#04100e', seed=20); C = ((0, '#08140f'), (.3, '#24443a'), (.55, '#5a8474'), (.8, '#a8ccb8'), (1, '#f0fff4')); kw = dict(rim='#d0ffe0')
    steel(p, [(-1.3, -.1), (-.8, -.02), (-.3, -.12), (.2, -.02), (.6, -.3), (.56, -1.3), (-1.3, -1.3)], 90, C, .2, seed=4, **kw); steel(p, [(-1.3, .1), (-.96, .22), (-.66, -.02), (-.58, -.46), (-.86, -.7), (-1.3, -.7)], 90, C, .14, seed=7, light=1.1, **kw); steel(p, [(.28, .12), (.62, .16), (.9, -.14), (.92, -.56), (.6, -.72), (.32, -.4)], 90, C, .14, seed=8, light=1.1, **kw)
    steel(p, [(-.62, .5), (-.48, .86), (-.14, 1.0), (.2, .86), (.32, .5), (.24, .1), (-.02, -.24), (-.2, -.24), (-.5, .08)], 90, C, .2, seed=9, light=1.2, **kw)
    for q in ([(-.5, .48), (-.2, .4), (.18, .48), (.16, .34), (-.2, .26), (-.48, .34)], [(-.22, .34), (-.15, .34), (-.13, -.12), (-.2, -.12)]): d = inside(q); p.dim(smooth(-.012, .012, d), 1); p.add(rgb('#c0ffd0') * (smooth(.03, .0, np.abs(d + .015)) * .3)[..., None])
    p.lay(solid(arrow(stuff('#d0d8d0', 1, 24, 'metal'), stuff('#a07028', .2, 10, 'wood'), wing=stuff('#60c818', .2, 8, 'fur'), big=1.1, long=1.9), '#c0ff80', zoom=.9, at=(.36, -.5), spin=45, tilt=(0, 12)), shadow=.9, halo='#90ff30', halok=.6); p.add(flare('#c0ff60', (-.2, .06), .16, .9)); return p


# ---- the Mage ----

@icon
def fireblast():
    p = Pic('#f07020', '#6a2004', seed=31, glow=(-.3, .3), size=1.4); p.add(fire(at=(-.1, -.8), h=2.0, w=1.2, seed=5, k=.6)); p.lay(solid(hand(stuff('#b04a18', .3, 12, dark='#3a0c02'), 1.2, .75, cuff=None, claws=stuff('#401008', .4, 14)), '#ffd060', zoom=.95, at=(.28, -.38), spin=24, tilt=(-6, 0)), halo='#ff9020', halok=.5)
    r = np.hypot(X + .3, Y - .36); p.add(ramp(np.clip(1.35 - r * 1.15 + (fbm(X * 3, Y * 3, 7) - .5) * .9, 0, 1), *FIRE) * 1.0); return p

@icon
def frostbolt():
    p = Pic('#2a2890', '#04041c', seed=32); p.add(comet(VIOLET, (-.34, .34), 135, .42, 2.0, 6, 1.0, 1.6)); p.add(comet(FROST, (-.4, .4), 135, .26, 1.5, 9, .8, 1.6)); p.lay(solid(shards([((.0, .0, 0), (-.72, .72, .1), .17), ((-.1, .1, 0), (-.78, .34, .1), .09), ((-.1, .1, 0), (-.34, .78, .1), .09)]), '#e8fbff'), halo='#7080ff', halok=.8); p.add(sparks('#b0b8ff', 34, 3, (-.1, .1), 1.1, .024)); return p

@icon
def missiles():
    p = Pic('#3a1890', '#04010e', seed=33)
    for a in range(9): t = math.radians(a * 40 + 12); L = .75 + .3 * ((a * 5) % 3) / 2; p.add(comet(ARCANE, (math.cos(t) * L, math.sin(t) * L), a * 40 + 12, .05, L, a, .7))
    r = np.hypot(X, Y); p.add(ramp(np.clip(1.25 - r * 1.7 + (fbm(X * 3.5, Y * 3.5, 5) - .5) * 1.0, 0, 1), *VIOLET) * 1.3); p.add(star('#e0d0ff', (0, 0), 1.0, 1.1, 20)); p.add(star('#c080ff', (0, 0), 1.0, 1.0, 65)); p.add(sparks('#e0c0ff', 40, 6, (0, 0), 1.0, .022)); return p

@icon
def ignite():
    p = Pic('#ffb030', '#c84808', seed=34, size=1.6); p.add(fire(at=(0, -1.1), h=2.4, w=1.3, seed=8, k=.55)); p.lay(solid(face(stuff('#d83c10', .5, 14, dark='#4a0602', edge=1.4, amount=1.8), '#ffe060', 1.0, None, stuff('#5a1404', .3, 12, 'fur', dark='#180201'), 0, 1), '#ffc040', zoom=1.2, at=(.02, .0), tilt=(2, 26), spin=6), halo='#ffd050', halok=.7); return p

@icon
def nova(): return frostfield(37)

@icon
def icelance():
    p = Pic('#1c60b0', '#030c20', seed=38); x, y = turn(X, Y, 135); w = .3 + .22 * smooth(1.1, -1.1, x); n = fbm(x * 1.5, y * 6, 5); p.add(ramp(np.clip(1.25 - np.abs(y) / w * .95 + (n - .5) * 1.1, 0, 1), *FROST) * 1.2); p.lay(solid(shards([((.75, -.75, 0), (-.92, .92, .1), .15)]), '#f0fcff'), halo='#90d8ff', halok=.9); p.add(star('#ffffff', (-.7, .7), .5, 1.0)); p.add(sparks('#ffffff', 34, 4, (0, 0), 1.2, .022)); return p

@icon
def pyroblast(): return molten(39)

@icon
def counterspell():
    p = Pic('#1c1450', '#04030c', seed=48); p.add(fire(VIOLET, (0, -1.0), 2.0, .8, 6, k=.95, lick=1.2)); p.add(smoke('#7058f0', 9, (0, .1), 1.0, k=1.3, lo=.3)); p.add(flare('#90a0ff', (0, -.42), .36, 1.0)); p.add(sparks('#c0c0ff', 16, 3, (0, .1), .8, .016)); return p

@icon
def coneofcold():  # (WoW's: a wall of ice driving at you)
    p = Pic('#4a98c8', '#082c4c', seed=40, size=1.4); icepeaks(p, 44, ((0, '#0c3a60'), (.35, '#2c78ac'), (.6, '#6cb4dc'), (.85, '#c4ecff'), (1, '#ffffff')), '#e8fbff', -.75, (4, 5, 4)); p.add(streaks('#e0f8ff', 135, 6, .25)); return p

@icon
def manashield():
    p = Pic('#20c0a0', '#065048', seed=41, size=1.6); r = np.hypot(X, Y); n = fbm(X * 3, Y * 3, 5); p.add(ramp(np.clip(1.1 - np.abs(r - .72) * 2.4 + (n - .5) * 1.1, 0, 1), *AQUA) * .9); d = stuff('#103848', .8, 24, 'ice', dark='#020c14', edge=1.2)
    p.lay(solid(shards([((0, -.1, .1), (0, .92, .1), .2), ((0, .1, .1), (0, -.95, .1), .2), ((.05, 0, .2), (.5, .32, .2), .13), ((-.05, 0, .2), (-.5, .26, .2), .13), ((.05, -.1, .2), (.42, -.42, .2), .11), ((-.05, -.1, .2), (-.42, -.42, .2), .11)], d), '#60ffe0', rimk=2.4), halo='#a0ffe8', halok=.9); p.add(flare('#a0ffe8', (0, .0), .16, 1.1)); return p

@icon
def blizzard():  # (WoW's: cut shards of ice streaming by)
    p = Pic('#2a4cc0', '#0a1650', seed=43, streak=45, size=1.5); p.add(streaks('#5080f0', 135, 5, .8)); mottle(p, '#081240', 4, .5, .4); I = ((0, '#0c2c78'), (.35, '#2c6cc8'), (.6, '#68b0f0'), (.85, '#c8ecff'), (1, '#ffffff'))
    for i, (x, y, L, w) in enumerate(((.62, .74, .34, .11), (-.62, -.62, .34, .11), (.84, -.2, .26, .09), (.14, .9, .2, .07), (-.5, .52, .5, .17), (.3, -.36, .66, .21))): p.add(comet(FROST, (x - L * .3, y + L * .3), 135, w * 1.6, L * 2.6, i + 3, .5)); steel(p, _at([(0, L), (w * .7, L * .55), (w, -.1 * L), (w * .5, -L * .8), (-w * .2, -L), (-w * .8, -L * .5), (-w, .2 * L), (-w * .5, L * .7)], (x, y), 45), 45, I, w * .6, '#f0fcff', .7, i + 5, line='#0c2468', light=1.1)
    return p

@icon
def scorch():  # (WoW's: a clawed hand clenched on a gout of white fire)
    p = Pic('#d83008', '#6a0802', seed=43, glow=(.2, -.2), size=1.6); mottle(p, '#5a0802', 5, .8, .6); d = stuff('#8a2410', .5, 14, dark='#2a0402', edge=1.5)
    l = solid(hand(d, .8, 1.0, .25, claws=stuff('#4a0c04', .5, 16)), '#ffb030', zoom=1.3, at=(-.16, .1), spin=52, tilt=(-14, 26)); p.dim(blur(l.a, .05), .4); p.lay(l, halo='#ffb020', halok=1.0, shadow=.5)
    x, y = turn(X + .1, Y - .08, -50); w = .13 + .22 * np.clip(x, 0, 2); n = fbm(x * 1.6, y * 5, 5); p.add(ramp(np.clip(1.5 - np.abs(y) / w + (n - .5) * 1.2, 0, 1) * smooth(-.12, .16, x), *FIRE) * 1.1); p.add(flare('#fff4b0', (-.02, 0), .2, .9)); p.add(sparks('#ffe080', 14, 5)); return p

@icon
def blink():
    p = Pic('#4a2a90', '#180828', seed=44, size=1.3); m = stuff('#5a48b0', .4, 14, 'brush', dark='#1a0c40', edge=1.1)
    def hood(q): f = face(stuff('#8a70c8', .4, 14, dark='#241048'))(q); d = join(ball(q, (0, .36, -.14), (.78, .74, .72)), rod(q, (0, .7, -.4), (.1, .95, -.8), .3, .08), .2); d = cut(d, ball(q, (0, .0, .5), (.52, .66, .62)), .05); d = join(d, ball(q, (0, -1.05, -.3), (1.1, .5, .5)), .3); return f[:1] + [(d, stuff('#8a2a58', .4, 14, 'brush', dark='#2a0820', edge=1.1))]
    p.lay(solid(hood, '#c0a0ff', zoom=1.0, at=(.08, 0), tilt=(0, 34)), halo='#7050e0', halok=.6); p.add(star('#ffffff', (-.3, .16), .95, 1.4)); p.add(flare('#c0b0ff', (-.3, .16), .2, 1.2)); return p

@icon
def flamestrike(): return pillars(45, ((-.3, -.22, 1.0, -14), (.42, .02, .8, 18)))

@icon
def presence():
    p = Pic('#1c4cb0', '#040c24', seed=46); l = solid(helm(stuff('#b0a890', .7, 20, 'metal', dark='#3a3428', edge=1), stuff('#8a94a4', .9, 22, 'metal', dark='#2a303c')), '#80c0ff', zoom=1.0, at=(0, -.02), tilt=(-4, 24), spin=4); p.dim(blur(l.a, .08), .4); p.add(rgb('#2080ff') * (np.clip(blur(l.a, .07) * 1.6, 0, 1) * 1.3)[..., None]); outline(p, l, '#40a0ff', 9); p.lay(l, shadow=0); return p

@icon
def meteor():
    p = Pic('#6a2408', '#120401', seed=47); p.add(comet(FIRE, (-.4, .4), 135, .44, 2.3, 8, 1.0, 1.1)); l = solid(rock(stuff('#4a2414', .1, 8, 'stone'), .74, 5, .4), '#ffb040', zoom=.5, at=(-.42, .42), key=(-.6, .5, .5)); p.lay(l, shadow=.6); _cracks(p, l, FIRE, 5, 3.4, 1.0, .05); p.add(sparks('#ffa040', 34, 4, (.1, -.1), 1.1)); return p

@icon
def weakness():
    p = Pic('#e02808', '#5a0602', seed=35, size=1.4); p.add(fire(h=1.8, w=1.2, k=.35, seed=4)); q = np.abs(X + .05) / (.2 + .28 * smooth(.3, -1, Y)); n = fbm(X * 7, Y * 1.4, 5); p.add(ramp(np.clip(1.25 - q * .8 + (n - .5) * .9 - 2 * np.clip(Y - .1, 0, 1), 0, 1), *FIRE) * 1.3)
    p.lay(solid(hand(stuff('#a01c08', .4, 14, dark='#2a0402', edge=1.1), 1.35, .35, .3, claws=stuff('#300602', .6, 18)), '#ffc040', zoom=1.0, at=(.12, -.3), spin=20), shadow=.7, halo='#ffa020', halok=.5); p.add(fire(HOLY, at=(-.02, -.45), h=1.5, w=.5, seed=9, k=1.0)); return p

@icon
def wandspec():
    p = Pic('#1c5a60', '#030a0c', seed=36, glow=(-.3, .3)); l = model('mana_wand', 2.1, (.62, -.62), 45, rim='#80fff0', tint='#50d0c8', tintk=.45, shine=.8, light=1.15); p.lay(l, halo='#20a8a0', halok=.7); p.add(flare('#60f0e0', (-.34, .34), .2, .9)); p.add(star('#e0fffa', (-.34, .34), .6, 1.0)); return p


# ---- the Rogue ----

@icon
def sinister():  # (WoW's: a broad curved dagger, its back cut into teeth and its edge scooped, a gold guard curling both ways; its gauntlet left out, as no fists)
    p = Pic('#7a18e0', '#10022c', seed=50, streak=90); p.add(streaks('#8a30ff', 90, 6, .9)); mottle(p, '#12042c', 5)
    steel, edge, gold, grip = stuff('#74767e', 1.0, 26, 'metal', dark='#20202a', edge=1.2, amount=1.5), stuff('#d0d2da', 1.4, 30, 'metal', dark='#50525e', edge=1.2), stuff('#d8a048', 1.2, 26, 'metal', dark='#5a3008', edge=1.0), stuff('#3a3040', .4, 12, 'wood')
    back = [(.24, -.5), (.27, -.3), (.42, -.24), (.31, -.08), (.33, .04), (.46, .1), (.33, .25), (.34, .37), (.45, .43), (.3, .57), (.29, .68), (.38, .74), (.21, .87), (.17, .98), (.23, 1.04), (.02, 1.2)]
    belly = [(-.4, 1.56), (-.36, 1.24), (-.36, .98), (-.32, .76), (-.2, .56), (-.17, .4), (-.24, .22), (-.31, .04), (-.27, -.12), (-.16, -.26), (-.15, -.5)]
    inner = [(.15, -.5), (.19, -.1), (.21, .3), (.15, .65), (0, .98), (-.26, 1.28), (-.24, .98), (-.19, .74), (-.08, .54), (-.05, .38), (-.12, .2), (-.18, .04), (-.14, -.12), (-.05, -.28), (-.05, -.5)]
    def dagger(q): return [(plate(q, back + belly, .1, .8), edge), (plate(q, inner, .13, .5), steel), (horn(q, [(0, -.58, .06), (.26, -.6, .08), (.48, -.48, .08), (.56, -.26, .06)], .085, .03), gold), (horn(q, [(0, -.58, .06), (-.26, -.56, .08), (-.48, -.68, .08), (-.56, -.9, .06)], .085, .03), gold), (ball(q, V(0, -.58, .1), .13), gold), (rod(q, (0, -.6, 0), (0, -2.2, 0), .11), grip)]
    p.lay(worn(solid(dagger, '#d8b0ff', zoom=.93, at=(.24, -.26), spin=41, tilt=(0, 10)), 41, 1.25, 8, 44), halo='#8020ff', halok=1.0, shadow=.7); return p

@icon
def cheapshot():  # (WoW's Rupture: a barbed silver blade thrust through torn red on black. Steve 2026-12-29: "Change cheap shot icon for rupture"; its fist left out, as no fists)
    p = Pic('#1c0203', '#030101', seed=60, size=.9); x, y = turn(X, Y, 45); n = .55 * noise(x * 9, y * 1.5, 27) + .45 * noise(x * 19, y * 3.4, 22); r = np.hypot(X + .55, Y - .55); m = (n - .62 + .16 * smooth(1.3, .0, r)) * .42
    p.add(rgb('#ff1008') * (np.exp(-np.clip(-m, 0, 9) * 34) * .22)[..., None]); p.lay(raised(m, ((0, '#4c0204'), (.35, '#b00404'), (.7, '#f00a06'), (1, '#ff3020')), .08, '#ff4030', .4, 1.1, 5, .3, 1.15), shadow=.6)
    o = lambda q: _at(q, (.06, -.06), 45, 1.02); S1 = ((0, '#101016'), (.3, '#5c5e68'), (.55, '#b4b6be'), (.8, '#ececf0'), (1, '#ffffff')); kw = dict(rim='#ffffff', shadow=1.0)
    steel(p, o([(-.1, -.3), (.1, -.3), (.12, -1.5), (-.12, -1.5)]), 45, ((0, '#08080a'), (.5, '#34323a'), (1, '#94909c')), .07, seed=4, nick=0, **kw)
    for i in range(5): steel(p, o([(-.13, -.5 - .16 * i), (.13, -.42 - .16 * i), (.13, -.49 - .16 * i), (-.13, -.57 - .16 * i)]), 135, ((0, '#141216'), (.5, '#54505c'), (1, '#c0bcc8')), .03, seed=5 + i, nick=0, shadow=.6)
    H = [(0, 1.26), (.14, .86), (.27, .42), (.44, -.06), (.24, .06), (.15, .2), (.12, -.1), (.13, -.34), (-.13, -.34), (-.12, -.1), (-.15, .2), (-.24, .06), (-.44, -.06), (-.27, .42), (-.14, .86)]; steel(p, o(H), 45, S1, .12, seed=8, line='#0c0406', light=1.2, k=1.15, **kw)
    steel(p, o([(0, .96), (.045, .6), (.05, -.16), (-.05, -.16), (-.045, .6)]), 45, ((0, '#060608'), (.5, '#34363e'), (1, '#8c8e9a')), .035, seed=9, nick=0, shadow=0, rim='#a0a0b0')
    steel(p, o([(-.27, -.3), (0, -.24), (.27, -.3), (.24, -.42), (0, -.38), (-.24, -.42)]), 135, GILT, .05, '#fff0c0', seed=11, nick=0, shadow=.9); return p

@icon
def bladeflurry():  # (WoW's: a barbed blade wreathed in fire)
    p = Pic('#7a1808', '#140302', seed=51); p.add(smoke('#ff7030', 5, k=.7)); l = model('kingsfall', 1.5, (.24, -.24), 45, rim='#ffd0a0', tint='#a88078', tintk=.45, light=1.05, wear=1.1)
    o = np.clip(blur(l.a, .05) * 2, 0, 1) - l.a; n = fbm(X * 4, Y * 4, 6); e = np.clip(blur(l.a, .15) * 1.9 * (.05 + 1.7 * n), 0, 1) * (1 - l.a); p.add(ramp(np.clip(e * 1.3, 0, 1), (0, '#000000'), (.3, '#a82808'), (.6, '#ff8a28'), (.85, '#ffe090'), (1, '#ffffff')) * 1.5); p.lay(l, shadow=0); return p

@icon
def garrote():  # (WoW's: a strand of barbed wire, wet)
    p = Pic('#340608', '#030101', seed=52); g = stuff('#a8a0a4', 1.2, 24, 'metal', dark='#2a1014', edge=1.2, amount=1.6); c = curve([(-1.25, -1.05, 0), (-.62, -.42, 0), (.1, .2, 0), (1.25, 1.02, 0)], 16)
    knots = [(-.72, -.52), (.02, .13), (.74, .66)]
    def wire(q):
        d = None
        for s in (0, math.pi):
            pts = [V(x + .05 * math.cos(i * 1.5 + s), y - .05 * math.cos(i * 1.5 + s), .05 * math.sin(i * 1.5 + s)) for i, (x, y, _) in enumerate(c)]
            for a, b in zip(pts, pts[1:]): e = rod(q, a, b, .046); d = e if d is None else join(d, e, .015)
        for i, (x, y) in enumerate(knots):
            for a, L in ((100, .36), (-62, .36), (28, .3), (-140, .3), (155, .26)): t = math.radians(a + i * 13); d = np.minimum(d, rod(q, (x, y, .05), (x + L * math.cos(t), y + L * math.sin(t), .16), .058, .004))
            for k in (-.055, 0, .055): d = np.minimum(d, hoop(rot(q - V(x + k, y + k * .8, 0), z=-40, y=90), (0, 0, 0), .075, .03))
        return [(d, g)]
    l = worn(solid(wire, '#ff9088'), 40, 1.2, 6, 20); p.lay(l, halo='#d01014', halok=.9); m = smooth(.44, .6, fbm(X * 3.2, Y * 3.2, 8)) * l.a; p.tint(m, '#c80c12', .85)
    for i, (x, y) in enumerate(knots): t = tear((x + .03, y), (x + .0, y - (.62, .75, .5)[i]), .035, i + 3, .0, .5); blood(p, smooth(0, .3, t)); drops(p, [(x, y - (.6, .74, .5)[i], .07)])
    return p

@icon
def fanofknives():  # (WoW's: leaf-bladed throwing knives, spread, each drawn round with a pale line)
    p = Pic('#a01878', '#1c0418', seed=55); p.add(rays('#ff50c0', (.95, -.95), 26, 8, k=1.6)); mottle(p, '#1c0318', 6, .6, .3); br = ((0, '#14100a'), (.3, '#4a4030'), (.55, '#8c8060'), (.8, '#d0c494'), (1, '#fff8d8')); dk = ((0, '#120606'), (.5, '#5a2018'), (1, '#c87858'))
    for i, (a, L) in enumerate(((84, 1.5), (6, 1.5), (45, 1.62))):
        t = math.radians(a); f = lambda pts: [(.78 + x * math.cos(t) - y * math.sin(t), -.78 + x * math.sin(t) + y * math.cos(t)) for x, y in pts]
        steel(p, f([(-.055, -.1), (.055, -.1), (.055, .42), (-.055, .42)]), a, dk, .05, '#ffb090', seed=i, line='#ffc8f0'); steel(p, f([(0, L + .06), (.13, L - .3), (.25, .78), (.09, .46), (-.09, .46), (-.25, .78), (-.13, L - .3)]), a, br, .12, '#fff8d0', seed=i + 5, line='#ffd0f4'); steel(p, f([(-.2, .38), (.2, .38), (.14, .5), (-.14, .5)]), a, dk, .05, '#ffb090', seed=i + 3)
    return p

@icon
def riposte():  # (WoW's: two broad blades locked across each other, close up)
    p = Pic('#ff5a14', '#7a0c04', seed=54, size=1.5); p.add(rays('#ffc050', (0, .1), 15, 5, k=1.7)); mottle(p, '#4a0402', 4, .7, .5)
    blade(p, (.94, .96), -45, 3, .38, seed=5, point=.75, rim='#ffe0b0', line='#1c0804', light=.95); l, d = blade(p, (-.94, .96), 45, 3, .38, seed=9, point=.75, rim='#fff0d0', line='#1c0804', light=1.25); return p

@icon
def eviscerate():  # (WoW's: a dark pointed blade drawn across a man, red slashes behind it; the man left out)
    p = Pic('#2a0304', '#040102', seed=56)
    for i, y in enumerate((1.25, .62, -.02, -.66, -1.3)): t = tear((-1.5, y - .75), (1.5, y + .75), .2, i + 3, .02, .16); p.lay(raised(t * .15, ((0, '#3c0204'), (.4, '#b00c0a'), (.7, '#ec1c14'), (1, '#ff5040')), .11, '#ff6040', .5, 1.0, i, .3, 1.15), shadow=.8)
    steel(p, [(-.98, .8), (-.5, .78), (.12, .42), (1.3, -.62), (1.3, -1.35), (.92, -1.3), (.1, -.52), (-.42, .1)], 45, ((0, '#0c0c12'), (.3, '#34363e'), (.55, '#6c6e78'), (.8, '#b8bac4'), (1, '#fdf6f0')), .15, '#ffd0c0', seed=7, halo='#ff1810', halok=.35, shadow=1.0); return p

@icon
def kick():  # (WoW's: the sole of a boot, coming at you)
    p = Pic('#3a4654', '#050608', seed=64, glow=(.2, -.2)); p.add(streaks('#7090b0', -45, 4, .3)); lea, cuff = ((0, '#08080c'), (.4, '#22232c'), (.7, '#444854'), (1, '#98a0b0')), ((0, '#20160a'), (.5, '#7c6438'), (1, '#e0c890'))
    steel(p, [(-.3, .62), (.1, .5), (.42, .62), (1.3, 1.0), (1.3, -.1), (.72, -.34), (.36, -.7), (.02, -.92), (-.25, -.6)], 20, lea, .26, '#a0c0e0', .8, 5, nick=0, shadow=.9); steel(p, [(.52, .78), (.72, .84), (.98, -.24), (.8, -.36)], 100, cuff, .07, '#fff0c0', .8, 7, shadow=.8)
    q = [(-.34, .98), (-.1, .86), (-.06, .6), (-.2, .3), (-.22, 0), (-.06, -.3), (.06, -.62), (-.02, -.92), (-.26, -1.0), (-.5, -.86), (-.62, -.4), (-.72, .1), (-.76, .58), (-.62, .9)]
    l, d = steel(p, q, 80, ((0, '#2c2010'), (.35, '#8a7448'), (.6, '#d0b880'), (1, '#fff4d0')), .1, '#fff8e0', .7, 9, nick=0, line='#140e08', shadow=1.0); r = np.sin((Y * .97 + X * .25) * 34); p.dim(smooth(.2, .8, r) * smooth(.1, .13, d), .6); p.add(rgb('#ffe8b0') * (smooth(-.55, -.95, r) * smooth(.1, .13, d) * .14)[..., None]); return p

@icon
def sliceanddice():  # (WoW's: the red and yellow zigzag of the cuts, and the gilt-edged blade that made it)
    p = Pic('#1c0604', '#040101', seed=62); q = [(-1.3, .92), (1.2, .74), (.02, .2), (.42, .06), (-1.3, -.62), (-1.3, -.2), (-.5, .08), (-.9, .22), (.2, .58), (-1.3, .62)]
    d = -poly(np.stack([X.ravel(), Y.ravel()], -1), q).reshape(S, S) + .05 * (fbm(X * 7, Y * 7, 4) - .5); u = np.clip((.95 - Y) / 1.35, 0, 1); n = noise(X * 3 + Y * 20, Y * 3, 5); g = ramp(np.clip(u + .25 * (n - .5), 0, 1), (0, '#a80c08'), (.35, '#f03c10'), (.65, '#ff9a10'), (1, '#ffe040')); p.add(g * (np.exp(-np.clip(-d, 0, 9) * 9) * .3)[..., None]); p.paint(g * (.6 + .9 * smooth(0, .16, d) * n + .2)[..., None], smooth(-.01, .02, d))
    steel(p, [(-.8, -.3), (-.1, -.2), (.5, -.12), (1.3, -.1), (1.3, -1.3), (.72, -1.3), (.0, -.86)], 28, bevel=.2, seed=11, rim='#ffe890', line='#e8b830', spine=.35, shadow=1.0); return p

@icon
def ambush():  # (WoW's: the end of one thick straight blade, a dark panel down it cut with pale runes, driving out of the light)
    p = blaze(58, (.98, -.98)); edge, face = stuff('#dcdce4', 1.4, 30, 'metal', dark='#666874', edge=1.2), stuff('#84868e', 1.0, 26, 'metal', dark='#2c2e38', amount=1.5)
    def blade(q): return [(plate(q, [(0, 1.24), (.26, .56), (.44, -.12), (.5, -2.4), (-.5, -2.4), (-.44, -.12), (-.26, .56)], .13, .9), edge), (plate(q, [(0, .88), (.16, .46), (.3, -.14), (.35, -2.4), (-.35, -2.4), (-.3, -.14), (-.16, .46)], .16, .5), face)]
    p.lay(worn(solid(blade, '#fff0d0', zoom=1.0, spin=45), 45, 1.25, 5, 44), halo='#ffb040', halok=1.1, shadow=.6)
    x, y = turn(X, Y, 45); d = np.abs(x) - np.clip((.46 - y) * .4, -1, .215); p.paint(np.broadcast_to(rgb('#e8e8f0'), (S, S, 3)), smooth(.03, .015, d) * (x > 0)); p.paint(np.broadcast_to(rgb('#1c1816'), (S, S, 3)), smooth(.008, -.008, d))
    p.paint(np.broadcast_to(rgb('#f4e4b4'), (S, S, 3)), _runes(45, (.36, -.36), 4, .13, 11) * smooth(-.02, -.05, d)); return p

@icon
def instantpoison():
    p = Pic('#246a14', '#041002', seed=71); p.add(streaks('#60d020', 60, 6, .55)); l = model('toxic_revenger', 1.9, (.5, -.5), 45, rim='#c0ff70', shine=.8, tint='#90a080', tintk=.35, light=1.05); p.lay(l, halo='#50d810', halok=1.1); _venom(p, l, 9, '#60e818', 1.1); drops(p, [(-.5, -.12, .15), (-.18, -.48, .13), (-.7, .2, .09)], '#4cc010', '#e8ffb0'); return p

@icon
def vanish():
    p = Pic('#4a5264', '#1c2028', seed=57, glow=(0, .1), size=1.2); p.add(smoke('#a8b4c8', 6, (0, -.1), 1.4, k=.7)); p.add(smoke('#c0c8d8', 14, (0, -.7), 1.0, k=.6, lo=.3))
    for s in (-1, 1):
        x, y = (X - s * .36) * s, Y - .3; br = np.exp(-((y - .17 - .28 * x) / .045) ** 2) * smooth(.34, .2, np.abs(x)); p.dim(br, .75); u = np.clip(1 - (x / .23) ** 2, 0, 1); m = smooth(0, .03, np.minimum(.0 + .34 * x + .05 * u - y, y + .085 * u - .2 * x) * (u > 0)); p.dim(blur(m, .06), .6)
        p.paint(np.broadcast_to(rgb('#f0f4ff'), (S, S, 3)), m); p.paint(np.broadcast_to(rgb('#10141c'), (S, S, 3)), smooth(.06, .045, np.hypot(X - s * .36 + .04, y - .0)) * m); p.add(rgb('#c0d8ff') * (blur(m, .05) * .7)[..., None])
    return p

@icon
def envenom():  # (WoW's: two hooked blades, one behind the other, venom crackling off them)
    p = Pic('#1c5a10', '#040c02', seed=59)
    for a, b, s in (((-.7, .9), (.5, -.9), 4), ((-.95, .1), (-.1, -.95), 7), ((.0, 1.0), (.9, -.1), 9)): p.add(bolt(a, b, '#50e020', .03, s, .5, 4))
    for a, z, x, y, k in ((64, 1.3, .3, -.5, .5), (24, 1.45, .3, -.24, .3)): p.lay(model('gutgore_ripper', z, (x, y), a, rim='#c0ff70', shine=.9, light=1.05, tint='#b0c8a0', tintk=k, wear=1.1), halo='#40c010', halok=.7)
    drops(p, [(-.62, -.55, .11), (-.1, -.72, .1)], '#4cc010', '#e8ffb0'); return p

@icon
def gouge():
    p = Pic('#380408', '#080102', seed=83); blood(p, splat(6, (.35, -.35), 60, 1.25, 110, 50, 4)); blood(p, splat(15, (-.1, .1), 75, 1.0, 50, 60, 4)); p.lay(model('gutgore_ripper', 1.7, (.42, -.42), 42, rim='#ff9080', shine=.8, light=1.1)); blood(p, splat(24, (-.1, .15), -60, .45, 24, 90)); return p

@icon
def shadowstep():  # (WoW's: a ridged dark cowl going by, leaving streaks from blue to red)
    p = Pic('#5a1070', '#0c0418', seed=61, streak=0, glow=(.4, 0), size=1.4); u = np.clip((X + .3) / 1.3, 0, 1); n = smooth(.42, .85, .6 * noise(X * .8, Y * 9, 7) + .4 * noise(X * 1.6, Y * 24, 9)); p.add(ramp(u, (0, '#3040ff'), (.45, '#a030e0'), (.75, '#ff2878'), (1, '#ff3040')) * (n * 1.5 + .12)[..., None])
    c = curve([(-.36, -1.3, 0), (-.5, -.78, 0), (-.74, -.52, 0), (-.7, -.2, 0), (-.86, .04, 0), (-.72, .44, 0), (-.42, .82, 0), (.1, 1.0, 0), (.62, .82, 0)], 34)[:, :2]; q = [tuple(v) for v in c] + [(1.0, 1.0), (.86, .4), (1.3, .1), (1.3, -1.3)]
    l, d = steel(p, q, 70, ((0, '#010106'), (.4, '#060a24'), (.7, '#16225c'), (1, '#6078d8')), .3, '#90a8ff', .8, 4, line='#c0b0ff', halo='#7040ff', halok=.9, nick=0)
    for i, (dx, dy, k) in enumerate(((.26, -.14, .86), (.46, -.26, .72), (.66, -.38, .58), (.86, -.5, .44))):  # (its ridges, one inside the next)
        e = c[6:] * k + (dx * .8, dy * .5); h, t = _line(e, (.4, 1)); p.dim(smooth(.06 * t, .01, h) * smooth(0, .06, d), .85); h, t = _line(e - (.045, -.045), (.4, 1)); p.add(rgb('#6888ff') * (smooth(.035 * t, .004, h) * smooth(0, .06, d) * .9)[..., None])
    e = [(-.62, .1), (-.3, .2), (-.12, .08), (-.36, .02)]; g = -poly(np.stack([X.ravel(), Y.ravel()], -1), e).reshape(S, S); p.dim(np.exp(-np.clip(-g, 0, 9) * 16), .7); p.add(rgb('#ff70d0') * (smooth(-.01, .02, g) * 1.6 + np.exp(-np.clip(-g, 0, 9) * 20) * .5)[..., None]); return p

@icon
def killingspree():  # (WoW's: blade after blade sweeping by, red and blue steel edged in fire)
    p = Pic('#7a1008', '#0c0302', seed=63); p.add(streaks('#ff3010', 0, 8, .8)); R, B = ((0, '#200404'), (.4, '#7c1a14'), (.7, '#c84a34'), (1, '#ffc0a0')), ((0, '#0a1016'), (.4, '#34506a'), (.7, '#7ca0bc'), (1, '#f0f8ff'))
    for i, (dx, dy, c) in enumerate(((.12, .62, R), (.0, .2, B), (.06, -.24, R), (.2, -.68, B))):
        q = [(-1.0, .3), (-.6, .3), (-.1, .16), (.5, .04), (1.3, .06), (1.3, -.3), (.6, -.34), (-.1, -.2), (-.6, .06)]; steel(p, [(x + dx, y + dy - .06 * i) for x, y in q], 12, c, .09, '#ffd0a0', seed=i + 4, line='#ff9a28', light=1.1)
    return p

@icon
def expose():
    p = Pic('#24408c', '#060a1c', seed=53); m = stuff('#5f86dc', .9, 20, 'metal', dark='#101c50', edge=1.1)
    l = solid(pauldron(m, stuff('#a8b4cc', .95, 24, 'metal', edge=1)), '#90b8ff', zoom=1.0, at=(.0, -.04), spin=12, tilt=(-8, -14)); p.lay(l, halo='#4070e0', halok=.5)
    split(p, l, [(-.3, .95), (-.12, .3), (.12, .05), (.05, -.35), (.3, -.95)], .1, 4); split(p, l, [(-.02, .18), (-.4, -.02), (-.85, -.1)], .05, 6); split(p, l, [(.1, .02), (.45, .15), (.9, .05)], .05, 9)
    p.add(sparks('#c0d8ff', 16, 4, inner=.1, spread=.7)); return p


# ---- the Priest ----

@icon
def mindblast():
    p = Pic('#d8a8c8', '#5a3050', seed=70, size=1.5); _eye(p, '#e08020', (.0, .0), 1.3, stuff('#e8c8d8', .3, 12, dark='#7a4c6c'), look=(-.04, .02)); r = np.hypot(X + .05, Y - .03) / 1.3; a = np.arctan2(Y - .03, X + .05); w = .5 + .5 * np.sin(a + r * 48); m = smooth(.33, .3, r); p.paint(ramp(np.clip(w * (1.1 - r * 1.2), 0, 1), (0, '#5a1c04'), (.5, '#e07818'), (1, '#ffe8a0')), m * .95); p.add(rgb('#ffa040') * (np.exp(-(r / .2) ** 2) * .3)[..., None]); return p

@icon
def smite(): return hammerlight(77)

@icon
def holynova():
    p = Pic('#f0b030', '#6a3a04', seed=72, glow=(0, .6), size=1.5); p.add(rays('#ffe070', (0, .62), 34, k=2.6, reach=2.8))
    def priest(q):
        d = join(ball(q, (0, .22, 0), (.17, .2, .16)), rod(q, (0, -.1, 0), (0, -1.3, 0), .24, .52), .1); d = join(d, rod(q, (-.16, -.12, 0), (-.5, .3, 0), .1, .08), .05); d = join(d, rod(q, (.16, -.12, 0), (.5, .3, 0), .1, .08), .05); d = join(d, rod(q, (-.5, .3, 0), (-.34, .66, 0), .12, .06), .05); d = join(d, rod(q, (.5, .3, 0), (.34, .66, 0), .12, .06), .05); return [(d, BLACK)]
    l = solid(priest, zoom=1.05, at=(0, -.1)); p.lay(backlit(l, '#1c0c02', '#ffc040', .03, 1.7, .4), shadow=.4); p.add(flare('#ffd860', (0, .68), .3, 1.5)); p.add(star('#ffffff', (0, .68), .6, 1.0)); return p

@icon
def swpain():
    p = fireskull(73, 'front', .92); return p

@icon
def psychicscream():
    p = Pic('#1c50a0', '#040c28', seed=76, glow=(-.3, 0), size=1.3); p.add(smoke('#3070c0', 5, (-.3, .2), 1.0, k=.7)); l = solid(face(stuff('#2c5a98', .5, 14, dark='#040a20', edge=1), '#e0f8ff', .9), '#50c0e0', zoom=1.02, at=(-.28, 0), tilt=(0, -34)); p.lay(l, halo='#2060c0', halok=.5)
    for x, y, r, f in ((.72, .72, .36, 1), (.5, .2, .24, -1), (.82, .02, .34, 1), (.5, -.4, .3, -1), (.88, -.68, .4, 1), (.4, -.84, .22, 1)):
        d = np.hypot(X - x, Y - y); a = np.arctan2(Y - y, (X - x) * f); s = .5 + .5 * np.sin(a + d / r * 11); m = smooth(1, .94, d / r); p.dim(m, .7); p.paint(ramp(np.clip(s * 1.05, 0, 1), (0, '#0c4a68'), (.55, '#30a8b8'), (1, '#d0fff8')), m)
    return p

@icon
def mindflay(): return breath(71, FROST, '#60c8ff', '#1c5a88', '#040c14')

@icon
def holyfire():
    p = Pic('#d07838', '#3a1430', seed=78, glow=(-.3, .3), size=1.4); p.add(smoke('#a05080', 5, (.4, -.3), 1.1, k=.6)); p.add(comet(HOLY, (-.35, .35), 135, .5, 1.9, 6, 1.1, 1.3)); p.lay(solid(hand(stuff('#c88878', .3, 12, dark='#4a2040'), .25, .5, cuff=stuff('#6a3060', .3, 10)), '#ffe0a0', zoom=.72, at=(.5, -.52), spin=42), halo='#ffb050', halok=.5); p.add(flare('#fff0b0', (-.35, .36), .36, 1.0)); p.add(sparks('#ffe0a0', 20, 4, (-.2, .2), 1.0)); return p

@icon
def silence():
    p = Pic('#d0a040', '#5a3018', seed=80, size=1.5); p.add(smoke('#ffe080', 5, k=1.0)); mottle(p, '#3a1450', 5, .9); m = stuff('#3a1c48', .5, 16, 'brush', dark='#0c0414', edge=1.2)
    def bat(q):
        x, y, z = q.T; k = np.stack([np.abs(x), y, z], -1); d = join(ball(k, (0, .22, .1), (.22, .27, .24)), ball(k, (0, -.25, 0), (.24, .42, .22)), .1); d = join(d, horn(k, [(.12, .4, .05), (.28, .65, 0), (.22, .92, 0)], .08, .01, 6), .03)
        w = plate(k, [(.1, .02), (.5, .5), (.98, .82), (.92, .3), (1.05, -.12), (.72, -.14), (.62, -.5), (.4, -.28), (.18, -.5)], .06, .3); d = np.minimum(d, w); d = join(d, horn(k, [(.14, -.55, 0), (.34, -.75, .1), (.26, -1.0, .1)], .12, .06, 6), .05); return [(d, m), (ball(k, (.09, .24, .32), (.05, .035, .05)), stuff('#ffe040', 0, 8, 'none', glow=2.6))]
    p.lay(solid(bat, '#ffd060', zoom=.98, at=(0, .0)), halo='#ffe080', halok=.7); return p

@icon
def devouringplague():
    return weaving()  # (one picture in WoW too: dead faces in a violet murk)

@icon
def flashheal(): return healinghand(82)

@icon
def mindsear():
    p = Pic('#4a3a98', '#0c0824', seed=84); m = stuff('#3a3060', .4, 14, 'brush', dark='#080614', edge=1.1); h = stuff('#b0a8d0', .4, 14, 'fur', dark='#28204a')
    def elf(q): f = face(stuff('#7868a8', .45, 14, dark='#140c30', edge=1), '#d0c8ff', 0, None, None, .9)(q); hd = np.maximum(ball(q, (0, .38, -.18), (.7, .7, .7)), .9 * (q[:, 2] - .22 + .6 * np.abs(q[:, 1] - .3) ** 2)); hd = join(hd, np.minimum(rod(q, (-.58, .3, -.1), (-.62, -1.2, .0), .14, .2), rod(q, (.58, .3, -.1), (.62, -1.2, .0), .14, .2)), .1); cir = np.maximum(np.maximum(np.abs(ball(q, (0, .3, -.1), (.63, .69, .65))) - .03, np.abs(q[:, 1] - .52 + .25 * np.abs(q[:, 0])) - .035), -q[:, 2]); return f + [(hd * .9, h), (cir, STEEL), (ball(q, (0, .5, .5), (.07, .09, .07)), stuff('#e060ff', .5, 20, 'ice', glow=1.6))]
    p.lay(solid(elf, '#a080ff', zoom=1.0, at=(.04, .0), tilt=(0, 30), spin=4), halo='#6040d0', halok=.8); p.add(rays('#a060ff', (-.2, .5), 10, k=.5)); return p

@icon
def swdeath():
    return fireskull(79, 'death', .94)

@icon
def penance():
    p = Pic('#1c5890', '#031020', seed=85); p.add(sparks('#80d0ff', 20, 8, (0, 0), 1.2, .018)); q = curve([(1.1, -.9, 0), (.62, -.72, 0), (.5, -.28, 0), (.85, -.2, 0), (.75, -.62, 0), (.2, -.5, 0), (-.3, .2, 0)], 14)[:, :2]; d, t = _line(q, (.4, 1.6)); p.add(ramp(np.clip(1.2 - d / (.1 * t) * .8, 0, 1), *FROST) * .9)
    r = np.hypot(X + .38, Y - .36); p.add(ramp(np.clip(1.3 - r * 1.4 + (fbm(X * 3, Y * 3, 6) - .5) * .4, 0, 1), (0, '#000000'), (.2, '#4a4a04'), (.45, '#d0a018'), (.68, '#ffe040'), (.86, '#fff8a0'), (1, '#ffffff')) * 1.3); return p

@icon
def powerinfusion():
    p = Pic('#ffb020', '#d05006', seed=86, size=1.7); p.add(fire(h=2.4, w=1.4, seed=5, k=.75)); mottle(p, '#a02404', 7); p.lay(solid(face(stuff('#a07858', .35, 14, dark='#3a2018', edge=1), '#ffe060', 0, None, None, 0, .6), '#ffe060', zoom=1.02, at=(.0, .06), tilt=(2, 14)), halo='#ffd040', halok=1.0, shadow=.3)
    for x in (-.31, .13): p.add(flare('#ffc030', (x, .23), .12, 1.0))
    return p

@icon
def halo():
    p = Pic('#7a5410', '#120a02', seed=87); g = stuff('#c89428', .9, 20, 'metal', dark='#3a2204', edge=1.1); r = np.hypot(X - .75, Y + .75); a = np.arctan2(Y + .75, X - .75)
    for q, w in ((1.42, .05), (.92, .05)): p.paint(ramp(np.clip(.75 - (r - q) / w * .4 + .2 * (fbm(X * 6, Y * 6, 3) - .5), 0, 1), (0, '#4a2c06'), (.6, '#d09a2c'), (1, '#fff0a0')), smooth(w, w * .8, np.abs(r - q)))
    band = smooth(.2, .19, np.abs(r - 1.17)); p.paint(rgb('#5a3c0c') * (.6 + .7 * fbm(X * 5, Y * 5, 8))[..., None], band); ru = (noise(a * 11, r * 11, 6) > .56) & (np.abs(r - 1.17) < .13) & (np.abs(((a * 7) % 1) - .5) < .36); u = ndi.gaussian_filter(ru.astype(np.float32), 1); p.add(rgb('#ffd050') * (u * 1.1 + blur(u, .04))[..., None])
    for x, y, z in ((-.42, .46, .62), (-.86, -.62, .3), (.78, .86, .3)):
        rr = np.hypot(X - x, Y - y) / z; aa = np.arctan2(Y - y, X - x); sp = np.clip(1 - (rr - .5) / (.42 * (.5 + .5 * np.cos(aa * 8)) + .02), 0, 1) * (rr > .4); p.add(ramp(sp * .75, *HOLY)); p.lay(solid(lambda q: [(np.minimum(hoop(q, (0, 0, 0), .5, .08), 9), g), (ball(q, (0, 0, 0), .4), stuff('#ffb820', .8, 20, 'ice', glow=.7))], '#fff0a0', zoom=z, at=(x, y)), halo='#ffb020', halok=.6)
    return p

@icon
def pwshield():
    p = Pic('#ff8a30', '#a03008', seed=75, size=1.6); p.add(rays('#ffd890', (0, 0), 16, k=2.0)); mottle(p, '#a83810', 6, .8, .5); r = np.hypot(X, Y); p.add(rgb('#fff0d0') * (np.exp(-((r - .86) / .07) ** 2) * .7)[..., None]); l = solid(shieldplate(stuff('#f4f0ff', .6, 20, 'metal', dark='#a890b8'), stuff('#b87848', .8, 20, 'metal', dark='#5a2c18', edge=1), ((-.62, .62), (-.4, .74), (-.2, .66), (0, .95), (.2, .66), (.4, .74), (.62, .62), (.6, .0), (.4, -.6), (0, -.98), (-.4, -.6), (-.6, .0))), '#ffffff', zoom=.98); p.lay(l, halo='#ffffff', halok=.8)
    p.add(rgb('#ffffff') * (np.exp(-np.abs(X) * 9) * l.a * smooth(.9, .3, np.abs(Y)) * .3)[..., None]); k = np.hypot(X, Y - .06); p.add(rgb('#ffd890') * (np.exp(-((np.abs(X) + np.abs(Y - .06) * .6 - .2) / .02) ** 2) * l.a * .5)[..., None]); p.dim(np.exp(-((np.abs(X) + np.abs(Y - .06) * .6 - .235) / .018) ** 2) * l.a, .35); p.dim(l.a * smooth(-.1, .5, X) * smooth(.9, .2, k), .3); p.add(star('#ffffff', (-.42, .56), .35, .8)); return p

@icon
def weaving():
    p = Pic('#7a48b8', '#200c40', seed=74, size=1.4); p.add(smoke('#a070e0', 5, k=.9)); m = stuff('#c0a0e0', .35, 14, 'bone', dark='#2c1050', edge=1.2)
    for x, y, z, j, a, t in ((.5, .6, .52, .3, -16, -20), (.42, -.62, .58, .0, 14, -26), (-.42, .02, .8, .45, 12, 26)): p.lay(solid(skull(m, j), '#e0b0ff', zoom=z, at=(x, y), spin=a, tilt=(2, t)), halo='#8040d0', halok=.5, shadow=.7)
    p.add(smoke('#c090ff', 12, (0, -.2), 1.3, k=.5)); return p


# ---- the Warlock ----

@icon
def shadowbolt(): return shadowfel(88)

@icon
def deathcoil(): return felskull(89, FEL, '#40b020', '#0a3806', '#d8ff60')

@icon
def rainoffire():
    p = Pic('#7a1c06', '#1c0402', seed=90, streak=60)
    for x, y, z, s in ((-.55, .45, .95, 3), (.28, .62, .8, 5), (.1, -.25, 1.25, 7), (.85, -.1, .7, 9), (-.75, -.55, .8, 11), (.55, -.85, .8, 13)): p.add(comet(FIRE, (x, y), 128, .17 * z, 1.35 * z, s, 1.05, .8))
    p.add(sparks('#ffb050', 18, 4)); return p

@icon
def corruption():
    p = Pic('#7a1c30', '#1c040a', seed=190); m = stuff('#8a8498', .5, 16, 'brush', dark='#1c1828', edge=1.3); r = stuff('#a81c30', .8, 20, 'brush', dark='#30040c', edge=1.2)
    def jaw(q):
        x, y, z = q.T; pts = [(math.cos(a) * 1.02 + .1, .28 + .42 * math.sin(a), .1 + .3 * math.sin(a)) for a in np.linspace(.0, math.pi, 8)]; g = horn(q, pts, .24, .22, 12, .06) + .02 * np.sin(x * 22); t = None
        for i, a in enumerate(np.linspace(.35, math.pi - .2, 8)): f = horn(q, [(math.cos(a) * .92 + .1, .2 + .38 * math.sin(a), .22 + .28 * math.sin(a)), (math.cos(a) * .9 + .1, -.02 + .36 * math.sin(a), .3 + .28 * math.sin(a)), (math.cos(a) * .86 + .1, -.2 + .36 * math.sin(a), .22 + .28 * math.sin(a))], .125, .05, 5); t = f if t is None else np.minimum(t, f)
        return [(g, m), (t, FANG)]
    a, r = np.arctan2(Y - .5, X - .5), np.hypot(X - .5, Y - .5); n = noise(a * 7 + .5 * np.sin(r * 5), r * 1.4, 4) * .7 + noise(a * 16, r * 2, 6) * .3; p.paint(ramp(np.clip(n * 1.3 - .2, 0, 1), (0, '#38040c'), (.5, '#a81828'), (.85, '#e85060'), (1, '#ffc0c0')), smooth(.5, .3, Y - .1 * np.sin(X * 4)) * smooth(1.5, 1.0, np.hypot(X, Y)))
    p.lay(solid(jaw, '#ffb0c0', zoom=.96, at=(0, .06), spin=-8, tilt=(0, 8)), halo='#a02040', halok=.4); drops(p, [(.42, -.3, .1), (.62, .0, .08)], '#90a020', '#f0ffa0'); return p

@icon
def howl():
    p = Pic('#7a0c08', '#160202', seed=93); b = stuff('#c8b8a0', .4, 16, 'bone', dark='#2c140c', edge=1.3)
    def beast(q):
        k = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], -1); d = join(ball(k, (0, .55, 0), (.46, .36, .45)), ball(k, (0, .28, .25), (.28, .2, .3)), .12); d = join(d, rod(k, (.12, .56, .4), (.46, .72, .2), .09, .1), .06); d = cut(d, ball(k, (.2, .48, .5), (.13, .09, .2)), .04); d = cut(d, ball(k, (.06, .28, .56), (.05, .08, .12)), .03); d = join(d, horn(k, [(.42, .65, 0), (.68, .78, 0), (.8, 1.05, 0)], .12, .01, 6), .05)
        j = join(rod(k, (.0, -.82, .3), (.38, -.74, .1), .17, .17), rod(k, (.38, -.74, .1), (.52, .1, -.2), .17, .12), .1); t = None
        for x, L, u in ((.26, .46, 1), (.13, .2, 1), (.04, .16, 1), (.38, .52, -1), (.24, .26, -1), (.09, .24, -1)): y = .2 if u > 0 else -.7; f = horn(k, [(x, y, .3), (x * 1.05, y - u * L * .5, .38), (x, y - u * L, .34)], .085 if L > .3 else .05, .006, 5); t = f if t is None else np.minimum(t, f)
        return [(np.minimum(d, j), b), (t, FANG), (ball(k, (.19, .47, .3), .07), stuff('#ff4020', 0, 8, 'none', glow=2.6)), (ball(k, (0, -.25, -.4), (.44, .6, .2)), stuff('#4a0404', .2, 8, 'none', glow=.4))]
    p.lay(solid(beast, '#ff7050', zoom=1.0, at=(0, -.04), tilt=(2, 12)), halo='#c01808', halok=.6); return p

@icon
def shadowburn():
    p = Pic('#30364c', '#080a12', seed=94); st = stuff('#8a8478', .3, 14, 'stone', dark='#24222a', edge=1.2)
    p.lay(solid(lambda q: [(np.maximum(box(q, (0, 0, -.3), (1.2, 1.2, .1)), -np.maximum(np.abs(np.max(np.abs(q[:, :2]), 1) - .84) - .04, -(q[:, 2] + .24))), stuff('#38363a', .3, 14, 'stone', dark='#0c0c14', edge=1.2))], '#8090c0')); p.lay(solid(hand(st, .9, .75, .55, claws=stuff('#b8b0a0', .5, 16, 'bone')), '#a0c0ff', zoom=.86, at=(0, -.28), tilt=(-8, 0)), shadow=.8); p.add(rays('#5090ff', (0, .16), 14, k=.7, reach=1.2)); p.add(flare('#5090ff', (0, .16), .18, 1.0)); p.add(star('#b0d0ff', (0, .16), .8, 1.0, 20)); return p

@icon
def drainsoul():
    p = Pic('#206a88', '#041824', seed=95, streak=0, size=1.4); p.add(streaks('#40c0e0', 0, 9, .7)); m = stuff('#70d0e8', .3, 14, 'bone', dark='#0c4058', edge=1.2)
    for x, y, z, s in ((.42, .58, .46, 3), (-.32, .1, .66, 5), (.42, -.52, .54, 8)): l = solid(skull(m, .3), '#c0f8ff', zoom=z, at=(x, y), tilt=(0, 40), spin=8); p.add(spirit(l, FROST, s, 1.7, .5, (.8, .0), .55)); p.lay(l, shadow=.5)
    p.add(streaks('#60d8f0', 0, 14, .35, 9)); return p

@icon
def spelllock():
    p = Pic('#7a1c40', '#14040c', seed=103); p.add(smoke('#c03060', 5, k=.6)); m = stuff('#e8b8d0', .7, 18, 'brush', dark='#6a2440', edge=1.2); p.lay(solid(brain(m, stuff('#b87890', .5, 16, dark='#4a1428')), '#ffb0d0', zoom=1.02, at=(0, .06)), halo='#d04070', halok=.6); drops(p, [(-.5, -.5, .12), (-.12, -.7, .14), (.62, -.76, .1)]); return p

@icon
def immolate():
    p = Pic('#ff9020', '#b83404', seed=96, size=1.6); p.add(fire(h=2.5, w=1.4, seed=5, k=.85, lick=1.3)); p.dim(smooth(.48, .72, fbm(X * 2.6, Y * 1.4, 8)), .6); l = solid(_man(), zoom=1.18, at=(.02, -.1), spin=-6); p.dim(blur(l.a, .04), .5); p.lay(backlit(l, '#040101', '#ff7018', .03, 1.2, .04), shadow=.6); f = fire(at=(0, -1.1), h=1.1, w=1.2, seed=12, k=.8); p.add(f); p.add(sparks('#ffd070', 22, 4)); return p

@icon
def drainlife(): return breath(97, FEL, '#60ff50', '#1c7a20', '#041004')

@icon
def curseofagony():
    p = Pic('#ff6a20', '#7a1404', seed=98, size=1.5); p.add(rays('#ffc070', (0, 0), 18, k=1.6)); mottle(p, '#5c1002', 5); l = solid(shieldplate(stuff('#a8acb4', .9, 22, 'metal', dark='#30343c', edge=1), stuff('#c8c8cc', .9, 22, 'metal', dark='#44444c'), ((-.55, .82), (0, .98), (.55, .82), (.72, .3), (.66, -.3), (.42, -.75), (0, -.98), (-.42, -.75), (-.66, -.3), (-.72, .3))), '#ffb080', zoom=.98, spin=0, tilt=(0, 10)); p.lay(l, halo='#fff0c0', halok=.7)
    g = np.random.default_rng(4); d, _ = _line(np.concatenate([_zig((-1.05, -.8), (-.1, -.08), .22, g, 4), _zig((-.1, -.08), (.12, .1), .5, g, 2), _zig((.12, .1), (1.05, .85), .22, g, 4)])); d = d - .05 - .26 * fbm(X * 4, Y * 4, 6) * smooth(.9, .0, np.hypot(X, Y)); p.add(rgb('#ff6020') * (np.exp(-np.clip(d, 0, 9) * 14) * .8)[..., None]); p.paint(np.broadcast_to(rgb('#080304'), (S, S, 3)), smooth(.015, -.01, d)); return p

@icon
def seedofcorruption():
    p = Pic('#3aa820', '#0c3008', seed=99, size=1.4); g = np.random.default_rng(6); p.add(smoke('#70e040', 5, k=.7))
    for _ in range(16): x, y, r = g.uniform(-1, 1), g.uniform(-.2, 1), g.uniform(.04, .11); p.dim(smooth(r, r * .8, np.hypot(X - x, Y - y)), .6); p.add(rgb('#90ff50') * (np.exp(-((np.hypot(X - x, Y - y) - r) / .02) ** 2) * .5)[..., None])
    m = stuff('#6a1c98', 1.0, 24, 'brush', dark='#14021c', edge=1.3)
    def pod(q): x, y, z = q.T; d = ball(q, (0, 0, 0), (.98, .55, .6)); u = y + .16 * np.cos(x * 1.4); return [((d + .035 * np.cos(u * 24) * smooth(1.0, .4, np.abs(x))) * .85, m), (np.maximum(np.abs(u - .06) - .035, np.abs(d) - .02), stuff('#c0ff60', 0, 8, 'none', glow=1.8))]
    p.lay(solid(pod, '#e080ff', zoom=.96, at=(0, -.24), spin=6, tilt=(-12, 0)), halo='#80ff50', halok=.9); return p

@icon
def chaosbolt():
    p = Pic('#2a7a18', '#061c04', seed=100); p.add(comet(FEL, (-.1, .1), 135, .85, 2.3, 7, .7, 1.7)); g = stuff('#48902c', .5, 16, 'brush', dark='#081c04', edge=1.3); fg = stuff('#e8d060', .6, 20, 'bone', dark='#6a4a08')
    def drake(q):
        x, y, z = q.T; k = np.stack([x, y, np.abs(z)], -1); d = join(ball(k, (.12, .2, 0), (.48, .36, .36)), rod(k, (0, .22, 0), (-.68, .12, 0), .25, .16), .12); d = join(d, rod(k, (-.1, .4, .2), (.3, .5, .25), .1, .1), .06); d = join(d, rod(k, (.35, .15, 0), (1.3, -.35, -.3), .34, .5), .15); j = join(rod(k, (.2, -.12, 0), (-.52, -.5, 0), .16, .1), ball(k, (.28, -.05, 0), .22), .1); d = np.minimum(d, j)
        h = np.minimum.reduce([horn(k, [(.3, .45, .2), (.65, .75, .3), (1.1, .82, .35)], .12, .01, 7), horn(k, [(.42, .12, .3), (.75, .3, .45), (1.05, .28, .5)], .09, .01, 6), horn(k, [(-.62, .22, .05), (-.68, .4, .05), (-.6, .52, .05)], .06, .01, 5)]); t = None
        for i in range(5): f = horn(k, [(-.66 + i * .15, .0, .13), (-.67 + i * .15, -.1, .14), (-.65 + i * .15, -.2 - .05 * (i % 2), .12)], .045, .005, 4); f = np.minimum(f, horn(k, [(-.46 + i * .13, -.4 + i * .06, .09), (-.47 + i * .13, -.3 + i * .06, .1), (-.45 + i * .13, -.2 + i * .06, .09)], .04, .005, 4)); t = f if t is None else np.minimum(t, f)
        return [(d, g), (np.minimum(h, t), fg), (ball(k, (-.12, .33, .27), (.1, .06, .08)), stuff('#ffb020', 0, 8, 'none', glow=2.8))]
    p.lay(solid(drake, '#c0ff50', zoom=1.02, at=(-.02, .0), spin=-20, tilt=(0, 24)), halo='#50d020', halok=.7); p.add(comet(FEL, (-.62, -.1), 160, .16, .7, 4, .8)); p.add(sparks('#c0ff60', 18, 4)); return p

@icon
def soulfire(): return molten(101)

@icon
def inferno():  # (WoW's: an infernal's squat stone head, a slab over it, in a green glare)
    p = Pic('#c8f050', '#4a6a08', seed=102, size=1.7); p.add(smoke('#f0ffa0', 6, k=.9)); mottle(p, '#2c4404', 5, .6, .5); m = ((0, '#040501'), (.35, '#16180a'), (.6, '#36381a'), (.85, '#7c7e3c'), (1, '#e0f090')); kw = dict(rim='#e0ff80', nick=.03)
    for i, q in enumerate(([(-.5, .3), (-.2, .36), (-.16, -.9), (-.5, -.84), (-.62, -.3)], [(.1, .34), (.52, .3), (.6, -.3), (.46, -.86), (.14, -.94)], [(-.2, .34), (.14, .36), (.18, -.96), (-.2, -.98)])): steel(p, q, 0, m, .12, seed=i + 4, shadow=.9, halo='#d0ff40', halok=.5, **kw)
    steel(p, [(-.98, .42), (-.7, .74), (-.24, .94), (.4, .9), (.86, .66), (.98, .36), (.62, .2), (.5, .02), (.1, .1), (-.16, -.02), (-.5, .1), (-.72, .24)], 90, m, .2, seed=9, light=1.05, shadow=1.0, halo='#e0ff60', halok=.6, **kw)
    for s in (-1, 1): e = inside([(s * x, y) for x, y in ((.1, -.02), (.4, .1), (.42, -.02), (.2, -.12))]); p.dim(np.exp(-np.clip(-e, 0, 9) * 14), .8); p.paint(np.broadcast_to(rgb('#f0ff60'), (S, S, 3)) * 1.4, smooth(-.01, .015, e)); p.add(rgb('#c0ff20') * (np.exp(-np.clip(-e, 0, 9) * 10) * .6)[..., None])
    for q in ([(-.6, .62), (-.3, .5), (-.1, .66), (.2, .46)], [(.3, .7), (.5, .5), (.76, .5)], [(-.02, -.3), (.06, -.55), (-.06, -.8)], [(.34, -.3), (.3, -.6)]): h, t = _line(np.array(q), (1.2, .4)); p.add(rgb('#b0ff20') * (np.exp(-(h / .018) ** 2) * 1.2 + np.exp(-h / .05) * .35)[..., None])
    return p

@icon
def shadowvuln():
    p = shadowfel(91); r = np.hypot(X, Y); p.add(rgb('#d060ff') * (np.exp(-((r - .82) / .035) ** 2) * .9 + np.exp(-np.abs(r - .82) / .09) * .3)[..., None]); return p

@icon
def demon():
    p = Pic('#c83c18', '#2a0602', seed=92); p.lay(model('imp', 2.7, (.46, .12), rim='#c0ff80', tint='#2c9a50', tintk=.8, light=1.4, sat=1.2), halo='#e05020', halok=.6); return p


# ---- the Paladin ----

@icon
def judgement():  # (WoW's: a gold hammer, blazing)
    p = Pic('#c87808', '#1c0c02', seed=121, glow=(-.3, .3)); p.add(rays('#ffc040', (-.4, .4), 20, 5, k=1.5)); mottle(p, '#1c0a02', 4, .6, .5); g, si = stuff('#d09428', 1.1, 22, 'metal', dark='#402004', edge=1.3, amount=1.8), stuff('#a8a8b4', 1.1, 24, 'metal', dark='#2c2c38', edge=1.2)
    def ham(q): return [(np.minimum(box(q, (-.44, .44, 0), (.2, .32, .3), .05), box(q, (.44, .44, 0), (.2, .32, .3), .05)), g), (np.minimum.reduce([box(q, (x, .44, 0), (.05, .37, .35), .03) for x in (-.64, -.26, .26, .64)]), GOLD), (box(q, (0, .44, 0), (.24, .22, .22), .04), si), (ball(q, (0, .44, .24), .13), stuff('#5a3080', 1.4, 30, 'ice', dark='#180828', glow=.2)), (hoop(q, (0, .44, .24), .15, .035), si), (rod(q, (0, .2, 0), (0, -2.4, 0), .1), stuff('#8a5c30', .4, 12, 'wood', dark='#2c1404')), (np.minimum.reduce([hoop(rot(q - V(0, y, 0), x=90), (0, 0, 0), .1, .04) for y in (.08, -.2, -.48, -.76)]), si)]
    p.lay(worn(solid(ham, '#fff0a0', zoom=1.0, at=(-.04, .04), spin=45, tilt=(14, 18)), 45, 1.1, 4, 36), halo='#ffb020', halok=.9); return p

@icon
def hammerjustice():  # (WoW's: a heavy bronze hammer standing before a dark ring, lightning off either side)
    p = Pic('#5070d0', '#0c1240', seed=122, size=1.4)
    for a, b, s in (((-1.0, .9), (-.7, .2), 3), ((1.0, .8), (.8, .1), 5), ((-1.0, -.4), (-.6, -1.0), 8), ((.6, -1.0), (1.0, -.5), 11)): p.add(bolt(a, b, '#a0d0ff', .04, s, .5, 4))
    r = np.hypot(X, Y + .04); p.paint(ramp(np.clip(.3 + .7 * fbm(X * 3, Y * 3, 3) - .3 * r, 0, 1), (0, '#080618'), (.5, '#201a4c'), (1, '#4a3c8c')), smooth(.84, .82, r)); BR = ((0, '#160c0c'), (.3, '#5a3c34'), (.55, '#a07868'), (.8, '#dcb8a0'), (1, '#fff4e4')); p.lay(worn(solid(lambda q: [(hoop(q, (0, -.04, 0), .84, .07), stuff('#8a7068', .9, 20, 'metal', dark='#241818'))], '#c0d8ff'), 0, 1, 4, 30))
    for s in (-1, 1): steel(p, [(s * x, y) for x, y in ((.06, .3), (.5, .18), (.44, -.1), (.74, -.14), (.66, -.4), (1.0, -.74), (.36, -.38), (.42, -.2), (.14, -.12), (.2, .02), (.06, .04))], 30 * s, GILT, .07, '#fff8d0', seed=6 + s, nick=0, halo='#ffd060', halok=.4)
    steel(p, [(-.14, .4), (.14, .4), (.12, -1.04), (-.12, -1.04)], 0, BR, .1, '#ffe8d0', seed=8, nick=.02, shadow=1.0)
    for y in (.12, -.14, -.4, -.66): steel(p, [(-.18, y + .02), (.18, y + .1), (.18, y + .0), (-.18, y - .08)], 100, BR, .04, '#ffe8d0', seed=5, nick=0, light=1.15)
    steel(p, [(-.66, .92), (.66, .92), (.7, .78), (.62, .4), (.22, .36), (.16, .28), (-.16, .28), (-.22, .36), (-.62, .4), (-.7, .78)], 90, BR, .13, '#fff0e0', seed=11, light=1.15, shadow=1.0); return p

@icon
def sealcommand():  # (WoW's: a red blade between dark wings, before a blaze)
    p = Pic('#ff9010', '#a02c04', seed=123, size=1.6); p.add(rays('#ffd040', (0, -.1), 18, k=2.0)); mottle(p, '#8a1c02', 5, .7, .3); D = ((0, '#060101'), (.35, '#1c0504'), (.6, '#481008'), (.85, '#9c3818'), (1, '#ffb060'))
    for s in (-1, 1):
        for i, q in enumerate(([(.2, .16), (.46, .4), (.66, .98), (.96, 1.2), (1.2, .5), (1.2, -.2), (.8, -.5), (.56, -1.2), (.16, -1.2)], [(.3, -.02), (.52, .2), (.74, .72), (.86, .2), (.7, -.3), (.46, -.9), (.26, -1.1)])): steel(p, [(s * x, y) for x, y in q], 20 * s, D, .1, '#ffb040', seed=i * 3 + s + 4, light=1.0 + .12 * i, line='#ff8c20' if i == 0 else None)
        steel(p, [(s * x, y) for x, y in ((.8, -.3), (1.04, -.2), (1.2, -.7), (.8, -1.1), (.62, -.86))], 20 * s, GILT, .06, '#fff0a0', seed=9 + s, nick=0)
    steel(p, [(-.34, .34), (0, .56), (.34, .34), (.3, .2), (.14, .28), (.14, -.8), (0, -1.05), (-.14, -.8), (-.14, .28), (-.3, .2)], 0, ((0, '#3c0202'), (.4, '#b01408'), (.7, '#f03c18'), (1, '#ffc080')), .1, '#ffc060', seed=12, nick=0, shadow=1.0, halo='#ff5010', halok=.5); return p

@icon
def consecration():
    p = Pic('#d08018', '#2e1204', seed=124, glow=(0, -.4)); q = np.hypot(X, (Y + .52) / .34); n = noise(X * 9, Y * .7, 5); up = np.clip(1.1 - (Y + .52) / 1.6 * .9 + (n - .5) * 1.5, 0, 1) * smooth(.95, .85, np.abs(X)) * (Y > -.52 - .32 * np.sqrt(np.clip(1 - X * X, 0, 1))); p.add(ramp(np.clip(up, 0, 1), *HOLY) * .7); p.paint(rgb('#f09010') * (.8 + .5 * fbm(X * 4, Y * 8, 4))[..., None], smooth(.78, .7, q) * .85); p.add(ramp(np.clip(1.3 - np.abs(q - .9) * 5, 0, 1), *HOLY) * 1.3); p.add(sparks('#ffe8a0', 16, 4, (0, .2))); return p

@icon
def holywrath():
    p = Pic('#a87818', '#2c1a04', seed=127, streak=0, size=1.4); p.add(streaks('#ffd040', 0, 5, .8)); l = solid(skull(stuff('#e8b848', .5, 16, 'bone', dark='#4a2804', edge=1.3), .5), '#fff0a0', zoom=.9, at=(-.1, .06), tilt=(0, 38), spin=6); p.add(spirit(l, HOLY, 7, 1.7, .5, (1.0, .0), .7)); p.lay(l, shadow=.5); return p

@icon
def reckoning():  # (WoW's: two black swords crossed before a pink light)
    p = Pic('#e060d0', '#5a0c68', seed=126, size=1.35); p.add(rays('#ffb0ff', (0, 0), 22, k=1.6)); p.add(smoke('#ffd0ff', 5, k=.9)); mottle(p, '#4a0858', 9, .8, .5); D = ((0, '#030208'), (.4, '#120c2c'), (.7, '#2c1c60'), (1, '#8068d0')); W = [(0, 1.36), (.12, 1.2), (.17, .0), (.2, -.2), (.46, -.12), (.5, -.3), (.36, -.46), (.12, -.44), (.1, -1.0), (-.1, -1.0), (-.12, -.44), (-.36, -.46), (-.5, -.3), (-.46, -.12), (-.2, -.2), (-.17, .0), (-.12, 1.2)]
    for s in (-1, 1): q = _at(W, (s * -.04, -.06), 45 * s, .96); d = inside(q); p.add(rgb('#ffe0ff') * (np.exp(-np.clip(-d, 0, 9) * 11) * .8)[..., None]); steel(p, q, 45 * s, D, .1, '#c080ff', seed=6 + s, line='#ffd8ff'); steel(p, _at([(-.025, 1.1), (.025, 1.1), (.03, -.1), (-.03, -.1)], (s * -.04, -.06), 45 * s, .96), 45 * s, ((0, '#3c0c4c'), (1, '#d060e0')), .02, seed=3, nick=0, shadow=0)
    return p

@icon
def hammerwrath():
    p = Pic('#2a8088', '#031214', seed=128, glow=(-.3, .3)); p.add(rays('#80fff0', (-.4, .3), 18, k=1.3)); p.lay(model('volcanic_hammer', 1.85, (.4, -.36), 48, rim='#c0fff8', tint='#b0d8d0', tintk=.85, shine=.7, light=1.2), halo='#40c8c0', halok=.8)
    for a, b, s in (((-.7, .1), (-1.0, -.7), 4), ((-.2, .75), (.7, 1.0), 9)): p.add(bolt(a, b, '#50e8e0', .03, s, .4, 3))
    p.add(star('#ffffff', (-.62, .48), .5, 1.0)); return p

@icon
def rebuke():
    p = Pic('#ffa820', '#a84c04', seed=136, size=1.6); p.add(rays('#ffe080', (0, 0), 18, k=1.8)); g = stuff('#f0b040', 1.0, 22, 'metal', dark='#6a2c04', edge=1.1); p.lay(solid(hand(g, .45, .1, cuff=stuff('#b86820', .9, 20, 'metal', dark='#4a1c04')), '#fff0a0', zoom=.94, at=(0, -.22), spin=8), halo='#fff0a0', halok=.8); p.add(sparks('#fff0b0', 20, 4)); return p

@icon
def flashoflight(): return healinghand(129)

@icon
def divinestorm():  # (WoW's: a gold and steel sword through a whirl of light)
    p = Pic('#5a3a08', '#0a0601', seed=130); r = np.hypot(X, Y); a = np.arctan2(Y, X); n = fbm(X * 6, Y * 6, 5) - .5; w = .5 + .5 * np.cos(4 * a - 9 * r + 1.4 * n); w = np.clip(w ** 2 * smooth(1.05, .7, r) * smooth(.0, .3, r) * (1 + n), 0, 1); p.add(ramp(w, (0, '#000000'), (.3, '#6a3c04'), (.6, '#e0a020'), (.85, '#ffe890'), (1, '#ffffff')) * 1.15)
    blade(p, (-.92, .92), 45, 2.1, .2, seed=5, point=.6, fuller=.55, rim='#fff4c0', halo='#ffb020', halok=.5, light=1.25); p2 = _at([(-.5, .1), (-.24, .14), (0, .24), (.24, .14), (.5, .1), (.4, -.1), (.12, -.06), (.1, -.2), (-.1, -.2), (-.12, -.06), (-.4, -.1)], (.54, -.54), 45); steel(p, p2, 45, GILT, .08, '#fff8d0', seed=8, nick=0); steel(p, _at([(-.09, -.18), (.09, -.18), (.09, -1), (-.09, -1)], (.54, -.54), 45), 45, WRAP, .06, nick=0); return p

@icon
def avengersshield():
    p = Pic('#ff9a20', '#8a3404', seed=131, size=1.5)
    for R, k in ((1.05, .9), (.86, .7)): p.add(slash(FIRE, (0, 0), R, 30, 200, .16, k=k)); p.add(slash(FIRE, (0, 0), R, 210, 380, .16, k=k, seed=5))
    p.lay(solid(shieldplate(stuff('#e0b050', .9, 20, 'metal', dark='#6a3c0c', edge=1.1), stuff('#ffe090', 1, 22, 'metal', dark='#8a5814')), '#fff0a0', zoom=.86, spin=10, tilt=(0, 12)), halo='#ffd050', halok=.8); l = model('highguard_heater', .8, (0, .02), 10, rim='#ffe080', tint='#f8c860', tintk=.9, light=1.0); p.paint(l.col, l.a * smooth(.42, .36, np.hypot(X, Y - .06)) * .95); return p

@icon
def exorcism():  # (WoW's: a rotted skull burning up in holy fire)
    p = Pic('#ff9010', '#c04c04', seed=132, size=1.8); deadhead(p, ((0, '#5a1802'), (.35, '#b84c06'), (.7, '#ec8410'), (1, '#ffd050')), ((0, '#a03004'), (.35, '#ff9c10'), (.7, '#ffe860'), (1, '#fffff0')), 9, hot='#fff080', dark=1.0); return p

@icon
def crusaderstrike():  # (WoW's: a sword of gold light between feathered wings)
    p = Pic('#e8a010', '#5a3804', seed=133, size=1.3); p.add(rays('#fff080', (-.2, .2), 22, k=1.6)); mottle(p, '#5a3002', 6, .8, .5); F = ((0, '#5a2c04'), (.35, '#c07c10'), (.6, '#f0c030'), (.85, '#fff098'), (1, '#ffffff')); c = (.36, -.36)
    for s in (-1, 1):
        for i in range(6): a = 45 + s * (112 - i * 17); L = .8 + .1 * i; steel(p, _at([(0, L), (.1, L - .16), (.13, L * .5), (.05, 0), (-.05, 0), (-.13, L * .5), (-.1, L - .16)], c, a), a, F, .07, '#ffffe0', seed=i + 20 + 10 * s, shadow=.8)
    blade(p, (-.9, .9), 45, 1.9, .2, ((0, '#8a4c04'), (.35, '#e8a020'), (.6, '#ffdc60'), (.85, '#fffad0'), (1, '#ffffff')), 5, .6, .4, rim='#ffffff', halo='#fff0a0', halok=1.0, shadow=.4); steel(p, _at([(-.42, .16), (0, .06), (.42, .16), (.34, -.08), (.1, -.14), (-.1, -.14), (-.34, -.08)], c, 45), 135, GILT, .07, '#fff8d0', seed=8, nick=0); steel(p, _at([(-.08, -.1), (.08, -.1), (.08, -1), (-.08, -1)], c, 45), 45, ((0, '#2c0c04'), (.5, '#8a3c14'), (1, '#ffb070')), .05, nick=0); return p

@icon
def divineshield():  # (WoW's: a clear block of light held up in the hand; an open one here)
    p = Pic('#ffb0a0', '#a03c38', seed=134, size=1.5); p.add(rays('#fff0e0', (0, .3), 18, k=1.2)); mottle(p, '#a84440', 6, .6, .5); p.lay(solid(hand(stuff('#c08878', .35, 14, dark='#4a2028', edge=1), .75, .3, cuff=stuff('#8a4038', .4, 12)), '#ffe0d0', zoom=.78, at=(.02, -.62), tilt=(-10, 0)), halo='#ffd0c0', halok=.4)
    A, B, C2, D2, E, F, G = (-.72, .72), (.26, .92), (.74, .62), (-.2, .4), (-.62, .0), (.72, -.04), (-.16, -.36)
    for q, k, sd in (((A, B, C2, D2), .62, 3), ((A, D2, G, E), .42, 6), ((D2, C2, F, G), .28, 9)): d = inside(q); n = fbm(X * 3 + Y * 4, Y * 5 - X * 3, sd, 4); p.paint(ramp(np.clip(.5 + .7 * (n - .5) + .3 * k, 0, 1), (0, '#d88878'), (.5, '#ffd8c8'), (1, '#ffffff')) * 1.1, smooth(-.01, .01, d) * k); p.add(rgb('#ffffff') * (smooth(.035, .005, np.abs(d)) * .9 + np.exp(-np.abs(d) * 18) * .22)[..., None])
    p.add(star('#ffffff', (-.68, .7), .34, .9)); return p

@icon
def avengingwrath():
    p = Pic('#f09030', '#8a3c08', seed=135, size=1.6)
    for i in range(3): p.add(rgb('#ffd070') * (np.exp(-((np.hypot(X, Y) - .55 - .28 * i + .05 * np.sin(np.arctan2(Y, X) * 5 + i)) / .035) ** 2) * .5)[..., None])
    mottle(p, '#8a2c08', 6); p.add(rays('#ffe090', (0, .3), 18, k=.7))
    b = stuff('#d8a050', .9, 20, 'metal', dark='#4a2408', edge=1.1); f = lambda q: [(np.minimum(box(q, (0, .42, 0), (.64, .36, .34), .07), 9), b), (np.minimum(np.maximum(np.abs(np.abs(q[:, 0]) - .5) - .07, box(q, (0, .42, 0), (.7, .4, .38), .07)), hoop(rot(q, x=90), (0, 0, 0), .13, .06)), GOLD), (rod(q, (0, .2, 0), (0, -1.7, 0), .11), stuff('#8a5030', .3, 12, 'wood', dark='#2a1008')), (np.minimum.reduce([rod(q, (0, .6, .34), (-.2, .3, .34), .04), rod(q, (0, .6, .34), (.2, .3, .34), .04), rod(q, (-.2, .3, .34), (.2, .3, .34), .04)]), stuff('#fff0a0', 0, 8, 'none', glow=2.0))]
    p.lay(solid(f, '#ffe0a0', zoom=.98, at=(.08, -.1), spin=42, tilt=(6, 24)), halo='#ffd060', halok=.8); return p

@icon
def crusader(): return hammerlight(125)


# ---- the Shaman ----

@icon
def lightningbolt():
    p = Pic('#1c3cc0', '#02051c', seed=104, size=1.2); p.add(bolt((-1.1, .75), (1.1, -.5), '#3a80ff', .065, 11, .55, 5)); p.add(bolt((-.2, .3), (.3, 1.1), '#3a80ff', .04, 5, .5, 2)); p.add(bolt((.2, -.1), (-.5, -1.05), '#3a80ff', .04, 8, .5, 2)); return p

@icon
def frostshock():  # (WoW's: a great white star of frost, eight-armed)
    p = Pic('#1878d0', '#031c44', seed=105, size=1.2); p.add(rays('#80d0ff', (0, 0), 30, 5, k=2.0, reach=1.7)); r = np.hypot(X, Y); a = np.arctan2(Y, X); n = noise(a * 9, r * 7, 4) - .5
    k = np.abs(((a / math.tau * 8) + .5) % 1 - .5) * 2; long = (np.round(a / math.tau * 8) % 2 == 0); R = np.where(long, .98 - .62 * k ** 1.0, .9 - .54 * k ** 1.0); d = (R - r + .12 * n) * .5; p.add(rgb('#50b0ff') * (np.exp(-np.clip(-d, 0, 9) * 14) * .9)[..., None])
    p.lay(raised(d, ((0, '#1868c0'), (.35, '#68c0f8'), (.65, '#d0f0ff'), (1, '#ffffff')), .22, '#ffffff', .9, 1.2, 6, .6, 1.25), shadow=.2); p.add(flare('#c0f0ff', (0, 0), .3, .8)); return p

@icon
def chainlightning():
    p = Pic('#1c50a0', '#030a1c', seed=106, glow=(-.3, .3)); m = stuff('#3c8a78', .4, 14, 'brush', dark='#062020', edge=1.2); p.lay(solid(hand(m, 1.2, .5, .1, cuff=stuff('#2c5a4c', .3, 10), claws=stuff('#d0f0d0', .5, 16, 'bone')), '#80e0ff', zoom=.86, at=(.36, -.4), spin=44, tilt=(0, 10)), halo='#2080d0', halok=.6)
    for b, s in (((-1.1, .1), 3), ((-.5, 1.1), 6), ((-1.05, 1.0), 9), ((.6, .9), 13)): p.add(bolt((-.42, .42), b, '#50a8ff', .042, s, .5, 2))
    p.add(flare('#90c8ff', (-.42, .42), .3, 1.4)); p.add(star('#ffffff', (-.42, .42), .55, 1.0)); return p

@icon
def flameshock():
    p = Pic('#ff9a10', '#b83c04', seed=107, size=1.6); p.add(fire(h=2.4, w=1.5, seed=4, k=.7)); x, y = X + .04, Y + .18; n = .12 * (fbm(X * 4, Y * 4, 3) - .5); body = np.hypot(x / .64, y / .62) - 1
    for a, b, r in (((-.42, -.05), (-.5, .75), .19), ((-.12, .1), (-.18, 1.0), .22), ((.2, .1), (.22, .85), .2), ((.46, -.05), (.62, .6), .16)): t = np.clip(((X - a[0]) * (b[0] - a[0]) + (Y - a[1]) * (b[1] - a[1])) / ((b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2), 0, 1); body = np.minimum(body, (np.hypot(X - a[0] - t * (b[0] - a[0]) - .1 * np.sin(t * 3), Y - a[1] - t * (b[1] - a[1])) - r * (1 - t) - .01) * 1.6)
    d = body + n; p.add(rgb('#ffe040') * (np.exp(-np.abs(d) * 7) * 1.1)[..., None]); p.paint(ramp(np.clip(-d * 1.1, 0, 1), (0, '#6a1c04'), (.25, '#200804'), (1, '#0a0202')), smooth(.02, -.03, d)); l = raised(-d, ((0, '#0c0202'), (.55, '#280a04'), (.85, '#6a2006'), (1, '#c85010')), .5, '#ff9030', .5, 1.2, 7, .2); p.paint(l.col, l.a * .85); v = np.abs(fbm(X * 3, Y * 3, 12) - .5); p.add(rgb('#ff6010') * (np.exp(-(v / .018) ** 2) * smooth(.0, .15, -d) * .8)[..., None]); p.add(sparks('#ffd060', 22, 6, inner=.5)); return p

@icon
def earthbind():
    p = Pic('#4a50d0', '#0c0e3c', seed=110, size=1.2); p.add(smoke('#7080ff', 5, k=.7)); l = solid(lambda q: [(d * .95, m) for d, m in boulder(stuff('#7a6c60', .2, 10, 'stone', dark='#1c1818', edge=1.5), (0, 0, 0), .84, 21, 9)(q)], '#a0b0ff', zoom=.9, at=(0, .0)); p.lay(l, halo='#a0b8ff', halok=1.0); p.lay(solid(chain([(-1.25, -1.05), (-.6, -.5), (-.2, -.16)], STEEL, .34, .085), '#ffffff', zoom=1), shadow=.8); p.lay(solid(chain([(.62, .62), (.95, .9), (1.3, 1.2)], STEEL, .34, .085), '#ffffff'), shadow=.8); return p

@icon
def earthshock():
    p = Pic('#c89c10', '#4a3404', seed=111, size=1.5); p.add(rays('#ffe040', (0, -.9), 24, k=1.8, reach=2.6)); T = lambda x, y, s: np.maximum(np.maximum(-(Y - y + .55 * s), (Y - y) * .55 + (X - x) * .85 - .32 * s), (Y - y) * .55 - (X - x) * .85 - .32 * s)
    d = np.minimum.reduce([T(-.12, -.05, 1.25), T(.5, -.28, .85), T(-.72, -.4, .62)]) + .03 * (fbm(X * 7, Y * 7, 4) - .5); p.add(rgb('#ffe030') * (np.exp(-np.abs(d) * 14) * 1.3)[..., None]); p.lay(raised(-d, ((0, '#0c0802'), (.4, '#4a3408'), (.7, '#a87c1c'), (1, '#ffe070')), .55, '#ffe060', .8, 2.2, 8, .15), shadow=.3); g = np.random.default_rng(4)
    for i in range(4): a = (-1.1, -.72 - .09 * i); p.add(bolt(a, (1.1, -.74 - .1 * i), '#ffd020', .02, 30 + i, .12, 0, .8))
    p.add(bolt((-.1, .62), (.35, -.7), '#ffe040', .03, 5, .3, 2)); return p

@icon
def elemastery():
    p = Pic('#2c30a0', '#060620', seed=112, glow=(-.3, .3)); r = np.hypot(X - .75, Y + .72); n = fbm(X * 3, Y * 3, 5); p.add(ramp(np.clip(1.35 - r * .95 + (n - .5) * .8, 0, 1), *FIRE) * 1.0); p.add(bolt((-1.1, 1.0), (.55, -.55), '#90a0ff', .06, 6, .5, 3)); p.add(flare('#c0c8ff', (-.62, .6), .2, .7)); p.add(sparks('#ffe0a0', 26, 5, (.5, -.5), .9, .024)); return p

@icon
def windshear(): return gale(120, '#c0dce8')

@icon
def magmatotem(): return pillars(113, ((.3, -.16, .95, 16), (-.4, -.02, .72, -16)))

@icon
def healingstream():
    p = Pic('#1c78b8', '#03182c', seed=114, size=1.2); p.add(swirl(FROST, (0, 0), 2, 1.4, R=1.4, k=.55, eye=.01)); T = [(0, 1.0), (.17, .62), (.12, .1), (-.12, .1), (-.17, .62)]; C = [(.12, .16), (.42, .3), (.52, .78), (.7, .2), (.42, -.12), (.1, -.1)]
    def spear(q): k = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], -1); return [(np.minimum(plate(q, T, .1, .6), plate(k, C, .09, .5)), stuff('#b8c8d4', 1.0, 24, 'metal', dark='#28405a', edge=1.1)), (np.minimum(rod(q, (0, .1, 0), (0, -1.8, 0), .085), np.minimum.reduce([hoop(rot(q, x=90), (0, 0, h), .1, .045) for h in (.04, .16, .3, .44)])), DARKSTEEL)]
    p.lay(solid(spear, '#a0e8ff', zoom=1.05, at=(.12, -.14), spin=45, tilt=(0, 14)), halo='#40c0ff', halok=1.0); drops(p, [(-.62, -.2, .11), (.5, .56, .1), (-.2, -.62, .09)], '#40b8e8', '#ffffff'); return p

@icon
def lavaburst():
    p = Pic('#c82c08', '#280402', seed=115); p.add(comet(FIRE, (-.2, .2), 135, .85, 2.3, 5, .85, 1.9)); g = np.random.default_rng(9); m = stuff('#3a1c14', .2, 10, 'stone', edge=1.3); f = []
    for i in range(17): t, o = g.uniform(-.8, 1.0), g.normal() * .34; f.append(moved(rock(m, g.uniform(.07, .2), i + 4), (t * .707 + o * .707, -t * .707 + o * .707, .1)))
    l = solid(also(*f), '#ffa030'); p.lay(l, halo='#ff5010', halok=.5); _cracks(p, l, FIRE, 9, 5, .8, .05); p.add(sparks('#ffb040', 26, 4)); return p

@icon
def windfury(): return gale(116, '#b0f0c0', True)

@icon
def thunderstorm():
    p = Pic('#1c30b0', '#04082c', seed=117, glow=(0, .4), size=1.2); p.add(rgb('#ff9040') * (np.exp(-((Y + 1.0) / .5) ** 2) * .8 * (.7 + .6 * fbm(X * 2, Y * 5, 3)))[..., None]); p.add(rgb('#ffd080') * (np.exp(-((Y + .8) / .08) ** 2) * np.exp(-(X / .5) ** 2) * .8)[..., None]); q = '#4a88ff'
    for a, b, w, s in (((.02, -.9), (0, -.2), .06, 3), ((0, -.2), (-.45, .3), .05, 5), ((0, -.2), (.42, .28), .05, 8), ((-.45, .3), (-1.0, .5), .036, 11), ((-.45, .3), (-.3, 1.05), .036, 14), ((.42, .28), (1.0, .42), .036, 17), ((.42, .28), (.5, 1.05), .036, 20)): p.add(bolt(a, b, q, w, s, .4, 1))
    p.add(flare('#ffd0a0', (.02, -.86), .2, .9)); return p

@icon
def healingwave():
    p = Pic('#4a3a90', '#0a0824', seed=118); m = stuff('#6ab040', .4, 14, 'brush', dark='#0c2c0c', edge=1.3); p.add(fire(FEL, at=(-.1, -.5), h=1.7, w=.7, seed=8, k=.7)); l = solid(hand(m, 1.3, .5, .45, claws=stuff('#d8f890', .6, 18, 'bone')), '#d0ff60', zoom=1.0, at=(.12, -.24), spin=24, tilt=(-6, 0)); outline(p, l, '#a0f040', 5, .9); p.lay(l, halo='#70e030', halok=.6); p.add(flare('#c0ff80', (-.04, .02), .2, 1.0)); p.add(sparks('#d0ffa0', 20, 4)); return p

@icon
def earthquake():  # (WoW's: cracked ground running away to a dusty sky)
    p = Pic('#a87038', '#28160a', seed=119); v = np.clip(.82 - Y, .02, 3); w = 1.35 / (v + .1); gx, gy = X * w * 1.5, w * 2.6; G = np.random.default_rng(12); P = np.stack([G.uniform(-5, 5, 170), G.uniform(1, 12, 170)], -1); n = .5 * (fbm(gx * 1.2, gy * 1.2, 5) - .5)
    D = np.sort(np.stack([np.hypot(gx + n - a, (gy + n - b) * .8) for a, b in P]), 0); c = (D[1] - D[0]) / w * 1.3; f = fbm(gx * 2, gy * 2, 9); g = np.gradient(ndi.gaussian_filter(np.minimum(c, .12) + .1 * f, 1.2), axis=0) * -30
    p.c = ramp(np.clip(.22 + .5 * f - g * .5, 0, 1), (0, '#5a3614'), (.4, '#a87434'), (.75, '#e0b068'), (1, '#fff0c0')) * (.75 + .3 * smooth(.6, -.6, Y))[..., None]; p.dim(smooth(.12, .02, c), .5); p.paint(np.broadcast_to(rgb('#140902'), (S, S, 3)), smooth(.052, .03, c - .012 * v)); sky = smooth(.5, .74, Y + .12 * (fbm(X * 3, Y * 3, 4) - .5)); p.paint(ramp(fbm(X * 2, Y * 3, 8), (0, '#3a2c20'), (.6, '#8c7458'), (1, '#e0c8a0')), sky * .95); p.add(smoke('#e0c090', 5, (0, .6), 1.0, k=.4)); return p

@icon
def stormstrike():  # (WoW's: a spiked mace head of steel, lightning all round it)
    p = Pic('#1850d0', '#020818', seed=113, glow=(-.2, .2))
    for a, b, s in (((-1.0, .1), (-.2, -.9), 4), ((-.2, 1.0), (1.0, .5), 7), ((-.7, -.5), (.7, -1.0), 9)): p.add(bolt(a, b, '#4090ff', .04, s, .5, 5))
    st, wd = stuff('#a8b4c8', 1.2, 24, 'metal', dark='#28304a', edge=1.4, amount=1.5), stuff('#6a4c34', .3, 12, 'wood', dark='#1c100c')
    def mace(q):
        k = q - V(0, .42, 0); sp = np.minimum.reduce([rod(k, V(*u) * .3, V(*u) * .74, .19, .01) for u in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1))]); return [(box(k, (0, 0, 0), (.36, .34, .34), .05), st), (sp, st), (rod(q, (0, .2, 0), (0, -2.4, 0), .12), wd), (np.minimum.reduce([hoop(rot(q - V(0, y, 0), x=90), (0, 0, 0), .12, .045) for y in (.0, -.16, -.6, -.76)]), st)]
    p.lay(worn(solid(mace, '#c0e0ff', zoom=1.02, at=(.02, -.02), spin=45, tilt=(18, 30)), 45, 1.2, 4, 36), halo='#4090ff', halok=.9)
    for a, b, s in (((-.9, -.1), (.1, -.5), 12), ((.0, .9), (.9, -.1), 15)): p.add(bolt(a, b, '#50a0ff', .03, s, .5, 3))
    return p

@icon
def searing():
    p = Pic('#f08a18', '#5a1c04', seed=109, size=1.3); p.add(fire(h=2.2, w=1.3, seed=4, k=.7)); m = stuff('#f09028', 1.1, 26, 'ice', dark='#7a2404', edge=1.3, glow=.25); H = [(0, 1.05), (.36, .5), (.3, .02), (.12, -.12), (-.12, -.12), (-.3, .02), (-.36, .5)]
    p.lay(solid(lambda q: [(plate(q, H, .16, .55), m), (np.minimum.reduce([hoop(rot(q, x=90), (0, 0, h), .1, .06) for h in (.16, .3, .44)]), stuff('#f0e0c0', .4, 14)), (rod(q, (0, -.1, 0), (0, -1.8, 0), .1), stuff('#8a4418', .3, 12, 'wood', dark='#2a0c04'))], '#fff0a0', zoom=1.1, at=(.12, -.14), spin=45, tilt=(0, 16)), halo='#ffd040', halok=.9); p.add(sparks('#ffe080', 24, 4)); return p


# ---- the Druid ----

@icon
def claw():
    p = Pic('#5a0c14', '#0c0204', seed=137); rips(p, '#e01828', 5); p.lay(furry(solid(paw(WHITEFUR, stuff('#fff4e0', .8, 20, 'bone', dark='#8a7060')), '#ffd0d0', zoom=.95, at=(.22, -.18), spin=-138, tilt=(8, 14)), 45, 1.7, 5, .1), halo='#d02030', halok=.4); return p

@icon
def pounce():
    p = Pic('#5a4a78', '#1c1434', seed=138, size=1.6); f = .5 + .7 * noise(X * 22 + 3 * noise(X * 4, Y * 4, 3), Y * 6, 5); p.paint(rgb('#6a5890') * f[..., None], np.full((S, S), .75)); g0 = fbm(X * 5, Y * 5, 9); p.dim(smooth(.62, .7, g0) * (np.abs(X) > .15), .6); p.dim(np.exp(-(X / .22) ** 2) * smooth(.9, -.4, Y), .3)
    for s in (-1, 1):
        x, y = (X - s * .47) * s, Y - .38 - .22 * (X * s - .47); u = np.clip(1 - (x / .33) ** 2, 0, 1); ins = .2 * u ** .8 - np.abs(y); p.dim(smooth(-.12, .0, ins), .85); m = smooth(0, .03, ins); r = np.hypot(x, y); p.paint(ramp(np.clip(1 - r * 2.6, 0, 1), (0, '#a06008'), (.5, '#ffc820'), (1, '#fff8a0')), m); p.paint(np.broadcast_to(rgb('#050408'), (S, S, 3)), m * smooth(1, .8, np.hypot(x / .055, y / .17))); p.add(rgb('#ffe060') * (blur(m, .06) * .4)[..., None]); p.add(np.exp(-(((X - s * .47 + .08) / .04) ** 2 + ((Y - .38) / .04) ** 2))[..., None] * 1.2)
    g = np.random.default_rng(7); m = stuff('#3c9a80', .3, 12, 'brush', dark='#062820', edge=1)
    p.lay(solid(also(*[(lambda q, x=x, t=t, h=h, z=z: [(horn(q, [(x, -1.3, z), (x + t * .4, -.9 + h * .4, z + .05), (x + t, -.9 + h, z)], .12, .006, 7), m)]) for x, t, h, z in [(g.uniform(-1.1, 1.1), g.uniform(-.45, .35), g.uniform(.4, 1.05), g.uniform(.4, .9)) for _ in range(22)]]), '#a0ffe0')); return p

@icon
def swipe():  # (WoW's: long fangs in a golden maw)
    p = Pic('#d87010', '#2c0c02', seed=139); gape(p, ((0, '#1c0a02'), (.35, '#8a4408'), (.65, '#dc8c1c'), (1, '#ffe088')), ((0, '#020101'), (.6, '#0c0402'), (1, '#3c1404')), False, 139, -8, True); return p

@icon
def rake():
    p = Pic('#8a0c10', '#120204', seed=140); m = stuff('#a8a0a0', .9, 24, 'bone', dark='#1c1418', edge=1.1); f = stuff('#8a8a98', .1, 8, 'fur', dark='#24242c')
    p.lay(solid(lambda q: [(horn(q, [(.55, .55, 0), (.1, .72, .15), (-.35, .35, .2), (-.5, -.25, .1), (-.42, -.72, 0)], .3, .008, 12, power=.8), m), (join(ball(q, (.75, .55, -.1), (.42, .4, .4)), ball(q, (1.0, .9, -.2), (.6, .5, .5)), .15) + .02 * np.sin(q[:, 0] * 30 + q[:, 1] * 18), f)], '#ff6050', zoom=1.0, at=(.04, .02)), halo='#e01010', halok=.7); drops(p, [(-.4, -.9, .1), (-.1, -.55, .12), (.22, -.75, .08)]); return p

@icon
def roar():  # (WoW's: a bear's head, the roar coming out of it in a pink blast)
    p = Pic('#e06070', '#5a1420', seed=143, glow=(-.5, -.1), size=1.4); p.add(streaks('#ffb0b0', 8, 4, .8)); mottle(p, '#6a1824', 5, .6, .3); roarer(p, ((0, '#0c0a02'), (.35, '#443c0e'), (.65, '#84782a'), (1, '#dcd080')), '#ffffff', 5, .98, (.06, .02), rim='#ffd0b0')
    p.add(comet(((0, '#000000'), (.3, '#a03040'), (.7, '#ff90a0'), (1, '#fff0f0')), (-.1, -.12), 8, .34, 1.4, 4, .65)); return p

@icon
def shred():  # (WoW's: one bloody fang before a dark sunburst)
    p = Pic('#f07818', '#3a1004', seed=142, size=1.2); p.dim(np.full((S, S), .55)); p.add(rays('#ff8a20', (0, 0), 20, k=3.0)); mottle(p, '#2c0c02', 5, .5, .5); c, a = (.42, -.52), 32
    steel(p, _at([(-.34, -.34), (.34, -.34), (.36, .1), (.24, .22), (.1, .1), (0, .24), (-.12, .1), (-.26, .2), (-.37, .06)], c, a), a, GUMS, .12, '#ffc0a0', seed=4, nick=0, shadow=1.0); l, d = steel(p, _at([(-.29, 0), (.29, 0), (.27, .5), (.2, .92), (.02, 1.4), (-.14, 1.0), (-.25, .5)], c, a), a, TEETH, .2, '#fffbe8', seed=5, nick=0, shadow=1.0, halo='#ffb040', halok=.5)
    x, y = turn(X - c[0], Y - c[1], a); n = fbm(x * 9, y * 1.6, 5); blood(p, smooth(0, .12, (.78 * n - .02) - np.abs(y - .1) * .5 - .1 * smooth(.0, -.2, x)) * l.a * .97); drops(p, [(.02, -.5, .12), (-.2, -.24, .09), (-.3, -.68, .1)]); return p

@icon
def bite(): return catjaws(144)

@icon
def bash():
    p = Pic('#18a0f0', '#042c5a', seed=152, glow=(0, .2), size=1.4); p.add(rays('#50d0ff', (.4, -.7), 26, k=2.4, reach=2.8)); p.lay(furry(solid(paw(stuff('#a08450', .1, 8, 'fur', dark='#2c200c', edge=.6), stuff('#e8e0d0', .9, 22, 'bone', dark='#40383c')), '#c0f0ff', zoom=1.05, at=(.2, -.2), spin=-130, tilt=(10, 14)), 45, 1.7, 5, .1), halo='#40b0ff', halok=.3); return p

@icon
def mangle():
    p = Pic('#5a0c08', '#0c0202', seed=145); p.add(slash(BLOOD, (.1, -.1), 1.0, 30, 200, .3, k=.95)); m = stuff('#e0c890', .8, 20, 'bone', dark='#5a3014', edge=1.2)
    p.lay(solid(lambda q: [(horn(q, [(.5, -.55, -.1), (.35, -.05, .2), (-.1, .28, .3), (-.82, .42, .1)], .36, .01, 12, power=.75), m), (join(ball(q, (.55, -.7, -.05), (.52, .44, .45)), ball(q, (.95, -.95, -.1), (.6, .55, .5)), .15), stuff('#9a7a50', .2, 10, 'fur', dark='#2c1a0c'))], '#ff7050', zoom=1.0, at=(.06, .04)), halo='#e02010', halok=.4); drops(p, [(-.35, -.35, .11), (-.62, -.62, .08)]); return p

@icon
def rip():
    p = Pic('#3a0c06', '#080202', seed=146)
    for i, o in enumerate((-.5, 0, .5)):
        x, y = .5 * o * .9, .5 * o * .9; p.add(comet(((0, '#000000'), (.3, '#7a1804'), (.65, '#f05a18'), (1, '#ffc080')), (-.42 + o * .75, .32 + o * .75), 135, .13, 1.6, i + 4, 1.0, .7)); p.lay(solid(lambda q: [(horn(q, [(.3, -.3, -.1), (.1, -.02, .1), (-.2, .2, .1), (-.52, .3, 0)], .15, .006, 9, power=.8), stuff('#d8d0c8', .9, 22, 'bone', dark='#3a2c30', edge=1.1))], '#ffa070', zoom=1.05, at=(-.18 + o * .75, .1 + o * .75), spin=-8), shadow=.7)
    return p

@icon
def frenziedregeneration():  # (WoW's: a horned, maned beast roaring out of the dark)
    p = Pic('#7a1810', '#080101', seed=147); p.add(smoke('#a02818', 5, k=.7)); roarer(p, ((0, '#060404'), (.35, '#2c2420'), (.65, '#6c5c50'), (1, '#c8b49c')), '#ffb040', 9, .84, (.04, -.12), ang=6, horns=((0, '#141014'), (.5, '#6c6468'), (1, '#e0d8d4')), rim='#ff8050'); return p

@icon
def thrash():
    p = Pic('#7a0c10', '#180204', seed=148, size=1.4); rips(p, '#e8d0d0', 6, .55, .4, .05); rips(p, '#e01820', 5, 1, .4, .06); p.lay(furry(solid(paw(stuff('#6a4a34', .1, 8, 'fur', dark='#180c08', edge=.6), stuff('#e4e4e8', .9, 22, 'bone', dark='#484858'), 1.9), '#ffb0a0', zoom=1.08, at=(.12, -.1), spin=-150, tilt=(4, 12)), 45, 1.7, 5, .1), halo='#c01018', halok=.3, shadow=.8); return p

@icon
def wildcharge():
    p = Pic('#6a30c0', '#140630', seed=149); p.add(streaks('#a060ff', 45, 5, .6))
    for n, z, x, y, t, r in (('tiger', .82, .14, .44, '#3070ff', '#a0c8ff'), ('lion', .82, -.38, -.4, '#e0b060', '#ffe0a0'), ('bear', .85, .3, -.45, '#28a070', '#80ffc0')): p.lay(model(n, z, (x, y), rim=r, tint=t, tintk=1, light=1.45), halo=t, halok=.4, shadow=.8)
    return p

@icon
def savageroar():  # (WoW's: a sabretooth roaring before gold)
    p = Pic('#ffc020', '#b06004', seed=150, size=1.9); p.add(rays('#fff080', (0, 0), 14, k=.9)); mottle(p, '#8a3406', 8); roarer(p, ((0, '#0c0502'), (.35, '#4c2a14'), (.65, '#946034'), (1, '#f0c080')), '#ff8010', 13, 1.12, (.16, .04), sabre=.34, ang=8, rim='#ffe090'); return p

@icon
def berserk():  # (WoW's: a bear roaring against a pale moon)
    p = Pic('#5a1810', '#0a0202', seed=151, glow=(-.5, .3)); d = np.hypot(X + .55, Y - .3); p.paint(rgb('#ffdcc0') * (.7 + .5 * fbm(X * 3, Y * 3, 5))[..., None], smooth(.62, .59, d)); p.add(rgb('#ffa080') * (np.exp(-np.clip(d - .6, 0, 9) * 5) * .6)[..., None]); roarer(p, ((0, '#060202'), (.35, '#301008'), (.65, '#6c2c1a'), (1, '#c87850')), '#fff0c0', 17, .95, (.12, -.1), ang=-34, rim='#ffb090'); return p

@icon
def faeriefire():
    p = Pic('#d02090', '#2a0428', seed=141, size=1.3); p.add(smoke('#ff50c0', 5, (.2, .3), 1.1, k=.9)); p.add(smoke('#80b0ff', 9, (-.4, -.6), .9, k=1.0)); p.lay(solid(hand(stuff('#e0a8e8', .4, 14, dark='#5a2080', edge=1), 1.5, .15), '#ffd0ff', zoom=.95, at=(.12, -.2), spin=48, tilt=(0, 10)), halo='#f060ff', halok=.8); p.add(sparks('#ffd0ff', 34, 4, (-.2, .1), 1.1, .024)); p.add(flare('#ffb0ff', (-.3, .32), .22, 1.0)); return p


# ---- the Death Knight ----

@icon
def rimestrike(): return runecrest(153, FROST, '#50b8f0', '#0c3c80', '#2c88a8', '#041c34', '#b0f8ff')

@icon
def gravegrip():
    p = Pic('#5a2890', '#0a0218', seed=154)
    for a, b, s in (((-1.1, .5), (1.1, .85), 3), ((-1.1, -.35), (1.1, -.75), 6), ((.9, 1.1), (.7, -1.1), 9), ((-.8, 1.1), (-.95, -1.1), 12)): p.add(bolt(a, b, '#c050ff', .035, s, .35, 3, .8))
    l = solid(hand(BLACK, 1.35, .55, .8, claws=BLACK), zoom=1.0, at=(.1, -.2), spin=32, tilt=(-10, -6)); p.add(rgb('#c060ff') * (np.clip(blur(l.a, .06) * 1.6, 0, 1) * .8)[..., None]); outline(p, l, '#e8a0ff', 7); p.lay(shade(l, '#0c0418', '#a040f0', .025, 1.0), shadow=0); return p

@icon
def marrowcleave():  # (WoW's: the spiked red hilt of a runeblade, streaked steel above it)
    p = Pic('#5a0808', '#080101', seed=155); p.add(streaks('#c02820', 135, 7, .7)); mottle(p, '#0c0202', 5, .5, .5); R = ((0, '#1c0202'), (.35, '#6c100c'), (.6, '#c03020'), (.85, '#ff8060'), (1, '#ffe8d8')); c = (.3, -.3); blade(p, (-1.0, 1.0), 45, 2.0, .26, ((0, '#140606'), (.35, '#4c2826'), (.6, '#a07470'), (.85, '#e8d0c8'), (1, '#ffffff')), 5, .5, .5, rim='#ffc0b0', halo='#ff2010', halok=.4)
    steel(p, _at([(-.1, 0), (.1, 0), (.12, -1.2), (-.12, -1.2)], c, 45), 45, ((0, '#0c0404'), (.5, '#3c1c1c'), (1, '#a07068')), .07, nick=0)
    for f in (False, True): steel(p, _at([(0, .3), (.2, .16), (.36, .34), (.42, .1), (.7, .22), (1.0, .56), (.92, .1), (.7, -.2), (.44, -.24), (.46, -.52), (.26, -.3), (0, -.34)], c, 45, .92, f), 135, R, .1, '#ffc0a0', seed=7 + f, halo='#ff2010', halok=.4, shadow=1.0)
    steel(p, _at([(0, .42), (.2, .06), (.1, -.4), (-.1, -.4), (-.2, .06)], c, 45), 45, R, .09, '#ffd0b0', seed=11); p.lay(solid(lambda q: [(ball(q, (0, 0, 0), .1), stuff('#ff5030', 1.4, 30, 'ice', glow=.5, dark='#400404'))], '#ffd0a0', at=(c[0], c[1])), halo='#ff4020', halok=.8); return p

@icon
def blightstrike(): return runecrest(156, FEL, '#90d828', '#24500a', '#7a7a28', '#1c1c04', '#e8ff60')

@icon
def gravechill():
    p = Pic('#5a60a0', '#0c0e20', seed=160, streak=45); p.add(smoke('#c0c8e0', 5, k=.7)); m = stuff('#6a78e0', 1.2, 36, 'ice', dark='#181c60', edge=1.4, glow=.1); l = solid(shards([((.95, -.95, 0), (-.9, .9, .1), .44), ((.7, -.2, -.1), (.0, .85, .0), .2), ((.1, -.75, -.1), (-.85, -.05, .0), .2)], m, 5), '#e0e8ff'); p.lay(l, halo='#c0d0ff', halok=.8); c = np.abs(fbm(X * 2.4, Y * 2.4, 7, 4) - .5); p.add(rgb('#e0e8ff') * (np.exp(-c * 34) * l.a * .9)[..., None])
    for a, b, s in (((-.95, .3), (.4, -1.05), 3), ((-.2, 1.0), (1.05, -.3), 7)): p.add(bolt(a, b, '#a0b0ff', .03, s, .35, 3, .8))
    return p

@icon
def grimanswer():  # (WoW's: a dark runeblade alight with green runes, rings of blue-green light behind)
    p = Pic('#146a60', '#010c0c', seed=159)
    for R in (.95, .7): r = np.hypot(X, Y); p.add(rgb('#50ffe0') * (np.exp(-((r - R + .05 * (fbm(X * 3, Y * 3, 3) - .5)) / .03) ** 2) * .7 + np.exp(-np.abs(r - R) / .08) * .25)[..., None])
    q = _at([(-.1, 1.3), (.02, .98), (.16, 1.12), (.2, .7), (.32, .56), (.2, .4), (.24, .06), (.36, -.1), (.22, -.3), (.24, -.9), (.12, -1.6), (-.16, -1.6), (-.24, -.9), (-.36, -.7), (-.22, -.46), (-.24, -.1), (-.36, .1), (-.22, .3), (-.24, .8)], (.02, -.02), 45); d = inside(q); p.add(rgb('#60ffd8') * (np.exp(-np.clip(-d, 0, 9) * 12) * .8)[..., None]); steel(p, q, 45, ((0, '#020606'), (.35, '#0e2420'), (.6, '#2c5a4c'), (.85, '#80c0a0'), (1, '#e8fff0')), .11, '#c0ffe8', seed=6, line='#a8fff0'); m = np.maximum(_runes(45, (-.3, .3), 3, .13, 11), _runes(45, (.4, -.4), 3, .13, 5)) * smooth(0, .04, d); p.paint(np.broadcast_to(rgb('#e0ff70'), (S, S, 3)) * 1.2, m); p.add(rgb('#a0ff40') * (blur(m, .04) * 1.2)[..., None]); return p

@icon
def reap():  # (WoW's: a soul coiling, a skull at the head of it, all drawn in pale blue light)
    p = Pic('#143c4c', '#010609', seed=161); a0 = np.linspace(.9, 6.0, 60); c = np.stack([-.04 + .74 * np.cos(a0) * (1 - .04 * a0), -.02 + .8 * np.sin(a0) * (1 - .03 * a0)], -1); d, t = _line(c, (1.0, .2)); u = d / (t * .3); n = fbm(X * 5, Y * 5, 4); p.paint(ramp(np.clip((1 - u) * .7 + .5 * (n - .5), 0, 1), (0, '#041018'), (.5, '#0c3444'), (1, '#2c7088')), smooth(1, .9, u))
    for w in (0, .34, .66, 1.0): e = np.abs(u - w + .16 * (n - .5)); p.add(rgb('#80e8ff') * (np.exp(-(e / .055) ** 2) * (.6 if w < 1 else .95) + np.exp(-e / .2) * .16)[..., None] * smooth(1.4, 1.0, u)[..., None])
    deadhead(p, ((0, '#020a10'), (.4, '#0c3444'), (.75, '#2c7890'), (1, '#a0e8f8')), ((0, '#02141c'), (.35, '#187898'), (.7, '#80e8ff'), (1, '#ffffff')), 6, (.3, .42), .56, flames=.6, turned=True); return p

@icon
def throttle():
    p = Pic('#3aa0d0', '#062438', seed=162, size=1.3); p.lay(solid(brain(stuff('#d8a8d0', .8, 20, 'brush', dark='#3a4080', edge=1.2), stuff('#8080b0', .5, 16, dark='#202850')), '#c0f8ff', zoom=1.02, at=(0, .14)), halo='#60d0ff', halok=1.0)
    s = [((x, -1.2, .4), (x * .95, -.98 + h, .55), w) for x, h, w in ((-.92, .75, .15), (-.6, .4, .16), (-.25, .62, .15), (.1, .35, .16), (.45, .55, .15), (.85, .85, .16))]; p.lay(solid(shards(s, stuff('#90d8ff', 1.2, 36, 'ice', glow=.2, dark='#1c5a90')), '#f0fcff'), shadow=.5, halo='#80d8ff', halok=.4); r = np.hypot(X, Y - .1); p.add(rgb('#a0e8ff') * (np.exp(-((r - .98) / .06) ** 2) * .5)[..., None]); return p

@icon
def gravehunger():  # (WoW's: a butcher's great square blade, dripping)
    p = Pic('#3a0406', '#060101', seed=163); blood(p, splat(21, (.2, .1), -90, 1.3, 90, 150, 4)); o = lambda q: _at(q, (.0, .06), 38); steel(p, o([(-.1, .2), (.1, .2), (.1, -2), (-.1, -2)]), 38, ((0, '#0c0604'), (.5, '#4c3428'), (1, '#b89880')), .07, nick=0)
    l, d = steel(p, o([(-.86, .72), (-.5, .6), (-.4, .78), (.34, .74), (.5, .9), (.56, .5), (.44, .3), (.5, -.24), (.2, -.3), (.14, -.16), (-.5, -.2), (-.98, -.3), (-.9, .2)]), 128, IRON, .2, '#ffe0d8', seed=6, light=1.2, shadow=1.0, halo='#c01018', halok=.5); steel(p, o([(-.2, .5), (0, .6), (.2, .5), (.28, .1), (.14, -.34), (-.14, -.34), (-.28, .1)]), 38, GILT, .09, '#fff0c0', seed=9, nick=0)
    x, y = turn(X, Y, 38); n = fbm(X * 9, Y * 2, 5); m = smooth(-.0, .14, .02 - (x + .42) - .5 * (n - .4)) * l.a; blood(p, m * .96)
    for i, (a, b, L) in enumerate(((-.86, -.42, .4), (-.62, -.6, .3), (-.42, -.62, .42), (-.18, -.58, .26))): t = tear((a + .02, b + .16), (a, b - L), .06, i + 3, 0, .4); blood(p, smooth(0, .3, t)); drops(p, [(a, b - L + .02, .06)])
    return p

@icon
def defiledground():
    p = Pic('#5a2c18', '#0e0504', seed=164); p.add(smoke('#804020', 5, k=.6)); m = stuff('#d84830', .4, 14, 'brush', dark='#4a0808', edge=1.3); gr = stuff('#5a8a28', .4, 14, 'brush', dark='#142808', edge=1)
    def rose(q):  # (petals wound round its heart, each lip standing over the next)
        x, y, z = q.T; r = np.hypot(x, y * 1.08); a = np.arctan2(y, x); u = r * 4.6 - a / math.tau + .22 * np.sin(a * 2.5 + r * 5) + .08 * np.sin(a * 7); f = u - np.floor(u); return [((ball(q, (0, 0, -.1), (.8, .76, .62)) - .04 * np.sin(a * 5) - .13 * f ** 2.5 + .05) * .5, m)]
    stem = lambda q: [(np.minimum(horn(q, [(0, -.1, -.3), (.35, -.6, -.3), (.75, -1.2, -.3)], .08, .08, 8), np.minimum(plate(rot(q - V(.55, -.35, -.2), z=-50), [(0, .5), (.17, .15), (0, -.3), (-.17, .15)], .05, .4), plate(rot(q - V(.1, -.72, -.2), z=60), [(0, .42), (.15, .12), (0, -.25), (-.15, .12)], .05, .4))), gr)]
    p.lay(solid(also(rose, stem), '#ffa080', zoom=1.12, at=(-.12, .16), tilt=(-10, 10)), halo='#a02c18', halok=.5)
    for x, y, z, a in ((-.7, -.55, .3, 30), (-.28, -.82, .24, 100), (.72, .72, .2, 60)): p.lay(solid(lambda q: [(np.maximum(np.abs(ball(q, (0, 0, -.4), (.7, .9, .6))) - .05, -q[:, 2] - .1), m)], '#ff9070', zoom=z, at=(x, y), spin=a), shadow=.7)
    return p

@icon
def boneward():  # (WoW's: old bones turning in the dark, a green light on them)
    p = Pic('#1c2a08', '#020301', seed=165, size=.9); b = stuff('#a8c058', .5, 14, 'bone', dark='#1c2c08', edge=1.4, amount=1.7)
    for x, y, z, L, k in ((.56, -.56, -52, .62, .62), (-.52, -.52, 30, .46, .66), (-.1, .26, 58, .82, 1.0)): p.lay(solid(moved(bone(b, L, .11), (0, 0, 0), z=z), '#e0ff90', zoom=k, at=(x, y), tilt=(0, 14)), halo='#80c020', halok=.55, shadow=.9)
    return p

@icon
def hoarblast():  # (WoW's: curls of freezing wind, one over another)
    p = Pic('#1468c8', '#021c58', seed=166, size=1.4); mottle(p, '#02143c', 5, .8, .6); C = ((0, '#04205c'), (.3, '#0c58b8'), (.55, '#2c9cf0'), (.8, '#90e0ff'), (1, '#ffffff'))
    for cx, cy, R, f, s, w in ((.7, .74, .5, -1, 1, .16), (-.7, -.66, .5, -1, 4, .16), (.62, -.5, .62, 1, 2, .2), (-.16, .32, .8, 1, 0, .26)):
        a = np.linspace(0, 9, 70); r = R * np.exp(-a * .17); q = np.stack([cx + f * r * np.cos(a + s), cy + r * np.sin(a + s)], -1); q = np.concatenate([[q[0] + (q[0] - q[2]) * 9], q]); d, t = _line(q, (1.3, .22)); u = d / (t * w); n = fbm(X * 7, Y * 7, int(s) + 3); p.dim(smooth(1.5, .7, u), .5); p.paint(ramp(np.clip(1.05 - u * .8 + (n - .5) * .7, 0, 1), *C), smooth(1.02, .86, u))
    p.add(smoke('#60b0ff', 6, k=.3)); p.add(sparks('#ffffff', 14, 4, inner=.1, spread=1.1, size=.016)); return p

@icon
def runebreaker():  # (WoW's: a great double axe, a gold death's head on its boss)
    p = Pic('#5a6cb0', '#0c1020', seed=167, size=1.2); mottle(p, '#0c1024', 5, .7, .5); c = (-.06, .08); B = ((0, '#0a0c1c'), (.3, '#343c64'), (.55, '#7884b4'), (.8, '#c4d0f0'), (1, '#ffffff')); steel(p, _at([(-.11, .9), (0, 1.1), (.11, .9), (.11, -2), (-.11, -2)], c, 45), 45, GILT, .08, '#fff0c0', nick=0)
    for f in (False, True): steel(p, _at([(0, .3), (-.3, .36), (-.5, .7), (-.86, .94), (-1.0, .46), (-1.04, 0), (-.98, -.46), (-.8, -.86), (-.48, -.62), (-.28, -.34), (0, -.3)], c, 45, .95, f), 135, B, .17, '#e0ecff', seed=5 + f, light=1.15, halo='#8090ff', halok=.4)
    st = [(math.sin(i * math.pi / 8) * (.46 if i % 2 == 0 else .3), math.cos(i * math.pi / 8) * (.46 if i % 2 == 0 else .3)) for i in range(16)]; steel(p, _at(st, c, 22), 45, GILT, .1, '#fff0c0', seed=9, nick=0, shadow=1.0, halo='#ffb040', halok=.3); p.lay(solid(skull(BONE, 0, '#ffd060'), '#fff0c0', zoom=.27, at=(c[0], c[1] + .02)), shadow=.9); return p

@icon
def plaguebolt(): return felskull(168, FEL, '#58b818', '#143c04', '#f0ff70')

@icon
def barrowlegion():
    p = Pic('#9a40e0', '#2a0850', seed=169, size=1.6); m = stuff('#c8b0d8', .35, 14, 'bone', dark='#3a1c58', edge=1.2); h = stuff('#b8a0d0', .2, 10, 'fur', dark='#3a2058')
    def dead(q): k = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], -1); s = skull(m, .25, '#201028')(q); hr = np.minimum.reduce([horn(k, [(x, .8, z), (x * 1.5 + .1, .4, z - .05), (x * 1.6 + .14, -.75, z)], .13, .03, 7) for x, z in ((.35, .1), (.48, -.1), (.42, -.35))]); return s + [(hr, h), (rod(q, (0, -.6, -.4), (0, -1.6, -.5), .4, .7), m)]
    for x, y, z, t, a in ((-.62, .5, .5, 20, 8), (.62, .56, .5, -10, -6), (.08, -.16, .98, 14, 5)): p.lay(solid(dead, '#f0c0ff', zoom=z, at=(x, y), tilt=(2, t), spin=a), halo='#7020c0', halok=.4, shadow=.8)
    return p

@icon
def creepingrot():  # (WoW's: a rotted skull burning violet)
    p = Pic('#7a1890', '#08010c', seed=157, size=.9); mottle(p, '#060108', 7, .8, .8); deadhead(p, ((0, '#060108'), (.4, '#280a40'), (.75, '#5c2478'), (1, '#b070d0')), ((0, '#1c0230'), (.3, '#a010c0'), (.6, '#ff40e0'), (.85, '#c0c8ff'), (1, '#ffffff')), 12, hot='#e040e0'); return p

@icon
def thrall():
    p = Pic('#1c3850', '#04080c', seed=158, glow=(0, .15), size=.9); d = np.hypot(X, Y - .16); m = smooth(.78, .75, d); p.paint((rgb('#c0d8e8') * (.45 + .75 * noise(X * 1.2, Y * 7, 6))[..., None]) * .95, m); p.add(rgb('#80d0f0') * (np.exp(-np.clip(d - .76, 0, 9) * 5) * (1 - m) * .5)[..., None])
    l = solid(hand(BLACK, 1.9, .45, .85, claws=BLACK), zoom=.92, at=(.0, -.22), spin=14); g = solid(ground(-.72)); u = Layer(l.col * 0, np.maximum(l.a, g.a)); p.add(rgb('#20e060') * (np.clip(blur(u.a, .06) * 1.6, 0, 1) * .75)[..., None]); outline(p, u, '#40ff80', 5, .7); p.lay(Layer(backlit(l, '#040806', '#30c868', .025, 1.3, .8).col + rgb('#0a1c10') * (g.a * (1 - l.a))[..., None], u.a), shadow=.4); return p
