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
ANYW, ROG, KN = ('sword', 'axe', 'mace', 'spear', 'dagger', 'fist'), ('dagger', 'sword', 'axe', 'mace', 'fist'), ('sword', 'axe', 'mace', 'spear')


# ---- what several of them share ----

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

def _dread(p, w, ang, tip, sword, axe=('gorehowl', 1.5), mace=('infused_warmaul', 1.6), spear=('relentless_edge', 1.75), **kw):
    """The Death Knight's: a runeblade, or something as grim."""
    return _arm(p, w, ang, tip if w == 'sword' else min(tip, 1.0), {'sword': sword, 'axe': axe, 'mace': mace, 'spear': spear}, light=kw.pop('light', 1.0 if w == 'sword' else 1.15), **kw)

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

def frostfield(seed):
    p = Pic('#4030c8', '#140a58', seed=seed, glow=(0, .5), size=1.5); p.add(sparks('#c0b0ff', 26, 4, (0, .7), 1.1, .02)); p.lay(solid(spikes(m=BLUEICE), '#c0e8ff'), halo='#5070ff', halok=.4); return p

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
    p = Pic('#a03040', '#1c0408', seed=seed); p.lay(solid(feline(stuff('#b898a8', .25, 12, 'fur', dark='#3a2030', edge=.9)), '#ffd0d8', zoom=1.12, at=(0, .1), tilt=(6, 16), spin=14), halo='#c02030', halok=.4); return p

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
    for x, y, z, a in men: l = solid(_man(), zoom=z, at=(x, y), spin=a); p.dim(blur(l.a, .03), .3); p.lay(backlit(l, '#1a0302', '#ff7818', .035, 1.5, .22), shadow=.5)
    p.add(fire(at=(0, -1.1), h=.8, w=1.3, seed=seed % 9, k=.9)); return p

def helm(m, trim):
    """A knight's closed helm: a round crown, a T of dark for eyes and breath, cheek plates."""
    def parts(p):
        x, y, z = p.T; sh = np.maximum(join(ball(p, (0, .32, 0), (.62, .62, .66)), rod(p, (0, .2, .02), (0, -.7, .04), .6, .56), .05), -(y + .82 - .28 * np.abs(x))); slit = np.minimum(np.maximum(np.maximum(np.abs(y - .12 - .1 * np.abs(x)) - .085, np.abs(x) - .46), -(z - .1)), np.maximum(np.maximum(np.abs(x) - .075, y - .12), -(z - .1)))
        d = np.maximum(sh, -slit); ridge = np.maximum(np.abs(x) - .06, np.maximum(np.abs(sh) - .06, -(y - .22))) * .7; brow = np.maximum(np.maximum(np.abs(y - .28 - .1 * np.abs(x)) - .06, np.abs(sh) - .05), -(z - .0)) * .7; ed = np.maximum(np.abs(y + .76 - .28 * np.abs(x)) - .055, np.abs(sh) - .045) * .7
        return [(d * .8, m), (np.minimum.reduce([ridge, brow, ed]), trim), (sh + .12, stuff('#04060c', 0, 8, 'none'))]
    return parts

def hammerlight(seed):
    p = Pic('#ff9030', '#a82404', seed=seed, glow=(-.3, .3), size=1.5); p.add(rays('#ffd060', (-.45, .4), 22, k=1.8, reach=2.6)); p.dim(smooth(.45, .8, fbm(X * 2, Y * 2, seed)) * smooth(.3, 1, np.hypot(X + .4, Y - .4)), .6); x, y = turn(X + .2, Y - .22, 45); a = np.abs(x)
    head = np.minimum(.5 - a, .25 - np.abs(y - .32) - .04 * smooth(.3, .1, a)); caps = np.minimum(.11 - np.abs(a - .47), .3 - np.abs(y - .32)); haft = np.maximum(np.minimum(.085 - a, .98 - np.abs(y + .7)), np.minimum(.13 - a, .06 - np.abs(y - .02))); d = np.maximum.reduce([head, caps, haft]); p.dim(smooth(.5, .0, -d), .8); p.add(rgb('#ff9018') * (np.exp(-np.clip(-d, 0, 9) * 14) * .6)[..., None]); G = ((0, '#c86810'), (.3, '#ffb438'), (.55, '#ffe898'), (1, '#ffffff'))
    for q in (haft, head, caps): p.lay(raised(q, G, .08, '#ffffff', .5, .2, seed, .4, 1.4), shadow=.55)
    p.add(rgb('#ffe090') * (np.exp(-(np.abs(np.abs(y - .32) - .1) / .012) ** 2) * (a < .3) * .3)[..., None]); p.add(sparks('#ffe8a0', 22, 5, (-.4, .4), 1.0, inner=.4)); p.add(star('#ffffff', (-.62, .3), .3, .7)); return p

def fireskull(seed, jaw, z, m):
    """A skull of dark and flame: black bone, fire in its sockets and between its teeth."""
    p = Pic('#ffb018', '#c84006', seed=seed, size=1.6); p.add(fire(h=2.3, w=1.4, seed=seed % 7, k=.6)); l = solid(skull(m, jaw, '#ffe030'), '#ffd040', zoom=z, at=(0, .04), tilt=(4, 10), spin=5); p.dim(blur(l.a, .05), .4); p.lay(l, shadow=.4); return p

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
    """A skull black against green fire, its sockets and teeth alight."""
    p = Pic(hot, dark, seed=seed, size=1.4); p.add(fire(cols, h=2.4, w=1.4, seed=seed % 9, k=.95)); l = solid(skull(stuff('#1c3010', .5, 16, 'bone', dark='#040802', edge=1.2), .5, glow), glow, zoom=1.06, at=(.06, .08), tilt=(-2, 26), spin=10); p.dim(blur(l.a, .05), .5); p.lay(l, shadow=.3)
    t = solid(lambda q: [(np.minimum(box(q, (0, -.4, .46), (.3, .05, .06), .03), ball(q, (0, -.62, .1), (.26, .16, .2))), stuff(glow, 0, 8, 'none', glow=2.2))], zoom=1.06, at=(.06, .08), tilt=(-2, 26), spin=10); p.add(t.col * (l.col.sum(-1) < .05)[..., None] * .8); return p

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
    """The horned skull on a runeblade's hilt, two axe blades for wings, burning with what the blow carries."""
    p = Pic(hot, dark, seed=seed, size=1.5); p.add(fire(cols, h=2.5, w=1.4, seed=seed % 9, k=.8)); m = stuff(metal, .9, 22, 'metal', dark=deep, edge=1.3); g = stuff(glow, 0, 8, 'none', glow=2.6)
    W = [(.18, .3), (.42, .5), (.6, .95), (.92, .62), (.98, .05), (.8, -.42), (.52, -.18), (.3, -.1)]
    def crest(q):
        k = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], -1); d = join(ball(k, (0, .22, .12), (.32, .34, .32)), ball(k, (0, -.08, .22), (.22, .22, .24)), .1); d = cut(d, ball(k, (.14, .16, .42), (.1, .08, .14)), .03); d = cut(d, ball(k, (.03, .02, .5), (.04, .07, .1)), .02)
        d = join(d, horn(k, [(.2, .42, .1), (.36, .68, .1), (.28, 1.02, .1)], .11, .01, 7), .04); t = np.minimum.reduce([horn(k, [(x, -.2, .4), (x * 1.05, -.34, .43), (x, -.34 - L, .38)], .05, .006, 5) for x, L in ((.05, .12), (.15, .3))]); b = plate(q, [(-.17, -.3), (.17, -.3), (.2, -1.3), (-.2, -1.3)], .1, .5)
        return [(np.minimum(d, b), m), (plate(k, W, .09, .4), m), (t, FANG), (ball(k, (.14, .16, .34), .065), g), (np.maximum(np.abs(k[:, 0] - .0) - .03, np.maximum(np.abs(q[:, 1] + .8) - .4, np.abs(q[:, 2]) - .13)), g)]
    l = solid(crest, glow, zoom=.98, at=(0, .02)); p.lay(l, halo=glow, halok=.8); outline(p, l, glow, 5, .7); return p


# ---- the Warrior ----

@kinds(ANYW)
def _heroic(w):
    p = blaze(); _arm(p, w, 45, 1.28 if w == 'sword' else 1.1, k=1.15, rim='#ffc080', halo='#ff6010', halok=.5, light=.85, shine=.55, shadow=.9); p.add(sparks('#ffd890', 24, 8, (-.4, .4), 1.1, .022, inner=.4)); return p

@kinds(ANYW)
def _charge(w):  # (WoW's: the point of a blade before a ragged red arrow, driving on)
    p = Pic('#1c0403', '#080202', seed=181); p.add(streaks('#90140a', 135, 8, .55, 9, lo=.58)); x, y = turn(X, Y, 45); g = np.random.default_rng(6); T = [(-.5 + i * .125, (-1.25 if i % 2 else -.55) + .3 * g.random()) for i in range(9)]
    d = -poly(np.stack([x.ravel(), y.ravel()], -1), [(0, 1.04), (.86, .16), (.5, .2)] + T[::-1] + [(-.5, .2), (-.86, .16)]).reshape(S, S) + .04 * (fbm(X * 7, Y * 7, 4) - .5); p.add(rgb('#e01806') * (np.exp(-np.clip(-d, 0, 9) * 22) * .5)[..., None])
    p.lay(raised(d, ((0, '#4c0403'), (.3, '#b00c08'), (.6, '#f01c10'), (.85, '#ff4a2c'), (1, '#ff8a60')), .2, '#ff7050', .7, .5, 5, .15, 1.25), shadow=.9)
    _arm(p, w, 45, .84, k=.96, rim='#ff9080', light=.9, shine=.55, shadow=1.0); p.add(sparks('#ff7040', 14, 4, (.35, -.35), .9, .018, inner=.3)); return p

@kinds(ANYW)
def _cleave(w):
    p = Pic('#90b820', '#1a2804', seed=182, glow=(.3, .3), size=1.2); p.add(slash(ROT, (.25, -.2), 1.25, 20, 170, .75, k=.8)); p.add(streaks('#c8f040', 135, 5, .35)); _held(p, w, 38, True, rim='#e8ff90', halo='#a0c820', k=1.02); return p

@kinds(ANYW)
def _rend(w):
    p = Pic('#400408', '#080102', seed=183); blood(p, splat(5, (.35, -.3), 62, 1.25, 110, 45, 4)); blood(p, splat(15, (-.1, .1), 70, 1.0, 50, 60, 4)); _held(p, w, 45, rim='#ff7060', at=(.0, .0), k=1.12); blood(p, splat(23, (-.18, .12), -45, .5, 26, 90) * .95); return p

@icon
def thunderclap():
    p = Pic('#1c88b8', '#021420', seed=186, glow=(-.4, -.3)); p.add(rays('#50d8ff', (-.35, -.55), 16, k=1.4, reach=2))
    p.lay(model('volcanic_hammer', 1.7, (.36, .06), 68, rim='#80f0ff', tint='#70c0d8', tintk=.65, shine=.7, light=1.1), halo='#20b0e8', halok=1.0)
    for a, b, s in (((-.4, -.5), (-1.0, .1), 6), ((-.3, -.55), (.9, -.75), 9), ((-.4, -.5), (-.75, -1.05), 12), ((-.35, .5), (.1, 1.0), 15)): p.add(bolt(a, b, '#40d0ff', .035, s, .5, 3))
    p.add(flare('#80e8ff', (-.4, -.5), .3, 1.1)); return p

@kinds(ANYW)
def _overpower(w):
    p = Pic('#102058', '#04060e', seed=184); p.add(streaks('#3a70ff', 135, 4, .7)); _held(p, w, 45, True, rim='#90c0ff', halo='#2860ff', k=1.15); p.add(star('#c0dcff', (-.62, .62), .42, .9)); return p

@kinds(ANYW)
def _execute(w):
    p = Pic('#980c10', '#120203', seed=185); blood(p, splat(9, (.1, -.1), 0, 1.15, 90, 360, 1.5)); l = _arm(p, w, 40, 1.08, great=True, k=1.12, rim='#ffc060', halo='#ff2010'); g = np.clip(1.25 - np.hypot(X + .62, Y - .62) * .9, 0, 1) * l.a; p.tint(g * (.45 + .55 * fbm(X * 3, Y * 3, 4)), '#ff5a18', .85); p.add(rgb('#ff6018') * (g * .7)[..., None]); return p

@kinds(ANYW)
def _pummel(w):
    p = Pic('#8a5a28', '#140a04', seed=12, glow=(-.4, .4)); p.add(rays('#e0a050', (-.42, .42), 17, k=1.2)); a = dict(rim='#ffc080', shine=.9, light=1.0, halo='#a06020', halok=.5)
    if w == 'fist': _arm(p, w, 45, .72, k=1.1, **a)
    else: n, z = {'sword': ('worn_sword', 2.1), 'dagger': ('deadly_kris', 2.1), 'axe': ('arced_war_axe', 2.7), 'mace': ('blackrock_mace', 2.5), 'spear': ('vigil_maul', 2.9)}[w]; d = (.93 * z - .567) * .7071; p.lay(model(n, z, (d, -d), 225, rim=a['rim'], shine=a['shine']), halo=a['halo'], halok=.5)
    p.add(flare('#ffd080', (-.5, .5), .3, 1.1)); p.add(star('#ffffff', (-.58, .58), .5, .9)); return p

@kinds(ANYW)
def _whirlwind(w):
    p = Pic('#142838', '#04080c', seed=5); r = np.hypot(X, Y); a = (np.degrees(np.arctan2(Y, X)) + 720) % 360; f = ((135 - a) % 360) / 235; m = (f < 1) * smooth(.84, .8, r); s = .5 + .5 * np.sin(f * 60); p.paint(ramp(np.clip((1 - f) * .75 + .22 * s, 0, 1), (0, '#0a2838'), (.5, '#2a90c8'), (1, '#c0f4ff')), m * (.95 - .3 * f)); e = np.gradient(blur(s, .008), axis=1) * 9; p.add(rgb('#d0f4ff') * (np.clip(e, 0, 1) * m * (1 - f).clip(0, 1) * .8)[..., None]); p.dim(np.clip(-e, 0, 1) * m, .5); p.dim(smooth(.55, .82, r) * smooth(.84, .8, r), .5); g = solid(lambda q: [(hoop(q, (0, 0, 0), .87, .075), stuff('#c89048', .8, 18, 'metal', dark='#4a2408'))], '#ffd890'); p.lay(g)
    _arm(p, w, 45, .98, {'sword': ('moonsteel_broadsword', 1.12)}, k=.86, rim='#c0f0ff', halo='#40b0e0', halok=.4); return p

@kinds(ANYW)
def _victoryrush(w):
    p = Pic('#c81c14', '#2c0406', seed=6, glow=(-.1, .2)); p.add(rays('#ff5038', (0, .1), 16, k=1.6)); mottle(p, '#3c0204', 9); g = stuff('#e8b030', .9, 18, 'metal', dark='#5a3006')
    def wreath(q):
        d = None
        for s in (-1, 1):
            for i in range(9):
                a = math.radians(-82 + i * 17); x, y = s * .72 * math.cos(a), .72 * math.sin(a); o = a + 1.95
                for t, L in ((o, .3), (o - 1.0, .3)): u = V(s * math.cos(t), math.sin(t), .25); u /= np.sqrt(u @ u); h = q - V(x, y, 0); k = np.clip(h @ u, 0, L); e = length(h - k[:, None] * u) - .078 * np.sin(np.clip(k / L, 0, 1) * 2.7 + .4); d = e if d is None else np.minimum(d, e)
        return [(d, g)]
    p.lay(solid(wreath, '#fff0b0'), halo='#ff4020', halok=.4); _arm(p, w, 24, 1.1, {'sword': ('worn_sword', 1.3), 'fist': ('muggs_crosser', .92)}, k=.92, rim='#ffb0a0', shine=.8, light=1.0, halo='#ff3020', halok=.7); return p

@kinds(ANYW)
def _mortalstrike(w):
    p = Pic('#182468', '#05060e', seed=7); p.add(slash(STORM, (.3, -.3), 1.25, 50, 200, .6, k=.75)); p.add(streaks('#5078ff', 135, 8, .35)); _arm(p, w, 38, 1.05, great=True, k=1.08, rim='#a0b8ff', shine=.9, light=1.05, halo='#3050e0', halok=.5); return p

@icon
def heroicleap():
    p = Pic('#c84020', '#360806', seed=8, glow=(.1, -.5)); p.add(comet(FIRE, (-.15, .2), 125, .62, 2.0, 6, .95)); p.lay(solid(boot(stuff('#8a3428', .7, 18, 'metal', dark='#28060a', edge=1), trim=stuff('#e0a098', .8, 20, 'metal')), '#ffb0a0', zoom=.95, at=(-.02, .12), spin=-30, tilt=(0, 12)), halo='#ff5030', halok=.6); p.add(sparks('#ffc080', 22, 4, (.3, -.6), .9)); return p

@icon
def intimidatingshout():
    p = Pic('#6a28d0', '#0c0320', seed=9); p.add(smoke('#9040ff', 5, k=.8))
    for a, b, s in (((-.6, .55), (-1.0, 1.05), 3), ((.5, .6), (1.05, .9), 5), ((.7, -.4), (1.05, -.9), 8), ((-.6, -.5), (-1.0, -.95), 11), ((-.72, .1), (-1.1, -.1), 14)): p.add(bolt(a, b, '#a050ff', .04, s, .6, 3))
    m = stuff('#94949c', .15, 10, 'stone', dark='#24222c', edge=1.6); p.lay(solid(also(boulder(m, (-.08, -.08, .1), .78, 5), boulder(m, (.55, .55, -.25), .45, 9)), '#b060ff', rimk=2.5), halo='#9038ff', halok=1.3); return p

@icon
def concussionblow():
    p = Pic('#4a3a68', '#0c0818', seed=10, glow=(-.2, .2)); p.add(streaks('#80b0c0', 45, 7, .5)); p.lay(model('volcanic_hammer', 1.95, (.42, -.42), 45, rim='#a0fff0', tint='#a8c8c8', tintk=.8, shine=.8, light=1.15), halo='#50b0b0', halok=.6)
    p.add(star('#d0fff8', (-.62, .5), .5, 1.1)); return p

@kinds(ANYW)
def _bladestorm(w):
    p = Pic('#ffb020', '#a04808', seed=11, glow=(.3, -.3), size=1.7); z = {'sword': ('merc_sword', 1.15), 'fist': ('muggs_crosser', .72)}
    p.add(streaks('#ffd050', 135, 3, .5)); mottle(p, '#5a1404', 11)
    for a in (92, 70, 46, 22, 0): t = math.radians(a - 1); _arm(p, w, a, .86, z, k=1.0, at=(.72 - math.sin(t) * .78, -.72 + math.cos(t) * .78), rim='#ffc060', shine=.8, light=1.0, shadow=.8, flip=w == 'axe', chop=False)
    p.add(flare('#ffc050', (.62, -.62), .25, .9)); return p

@icon
def sunder():
    p = Pic('#6a3830', '#180808', seed=3); m = stuff('#a8a8b0', .9, 22, 'metal', dark='#383038', edge=1.1); l = solid(shieldplate(m, GOLD), '#ffb0a0', zoom=1.12, at=(0, 0), spin=8, tilt=(0, 8)); p.lay(l); b = burst((.03, 0), 8, .3, .62, 7, 10) + .16 * (fbm(X * 5, Y * 5, 8) - .5); m2 = smooth(-.015, .015, b) * l.a
    p.paint(ramp(np.clip(.25 + b * 1.6, 0, 1), (0, '#1c0606'), (.5, '#7a3028'), (1, '#d87058')) * (.7 + .6 * fbm(X * 4, Y * 4, 6))[..., None], smooth(-.015, .015, b)); p.paint(np.broadcast_to(rgb('#fff0e0'), (S, S, 3)), smooth(.035, .01, np.abs(b + .02)) * l.a * .8); p.add(sparks('#ffb090', 20, 4, inner=.2)); return p


# ---- the Hunter ----

@icon
def arcane():
    p = Pic('#3a1c98', '#0a0428', seed=13); p.add(streaks('#6a40e0', 135, 5, .5)); l = solid(warhead('leaf', stuff('#c8ccd8', 1.1, 26, 'metal'), GOLD), '#d0ff60', zoom=1.12, at=(.1, -.1), spin=45, tilt=(0, 14)); p.dim(blur(l.a, .06), .5); outline(p, l, '#c8f020', 9); p.lay(l, shadow=0); p.add(sparks('#c0a0ff', 18, 3, size=.02)); return p

@icon
def concussive():
    p = Pic('#0c4a60', '#02080c', seed=14); p.add(swirl(((0, '#000000'), (.2, '#04303c'), (.45, '#1080a0'), (.68, '#40d0e8'), (.86, '#b0f8ff'), (1, '#ffffff')), arms=4, twist=1.3, R=1.45, k=.95, thick=.55, eye=.05)); return p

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
def aimedshot():
    p = Pic('#184868', '#02080e', seed=23); l = solid(warhead('fang', stuff('#a8b8c8', 1.1, 26, 'metal', dark='#28384a'), GOLD), '#80d8ff', zoom=1.22, at=(.14, -.16), spin=45, tilt=(0, 14)); p.lay(l, halo='#40b0f0', halok=1.3, shadow=.4); outline(p, l, '#90e0ff', 5, .8); return p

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
def disengage():
    p = Pic('#184058', '#02080e', seed=27)
    for R, a0, a1, w, s in ((1.75, 85, 185, .5, 2), (1.35, 80, 190, .42, 5), (.98, 75, 195, .34, 8)): p.add(slash(FROST, (.75, -.75), R, a0, a1, w, seed=s, k=.8))
    m = stuff('#6ab0e0', .5, 16, 'brush', dark='#0c3058', edge=1.2)
    p.lay(solid(boot(m, stuff('#20384c', .2, 10), stuff('#c0e8ff', .6, 16)), '#c0f0ff', zoom=.66, at=(.06, -.04), spin=-50, tilt=(0, 10)), halo='#40a8f0', halok=.7); return p

@icon
def bestialwrath(): return catjaws(28)

@icon
def chimerashot():
    p = Pic('#9a28f0', '#1c0440', seed=29); p.add(smoke('#c040ff', 5, k=.9)); H = [(0, 1.0), (.3, .5), (.42, -.2), (.2, .02), (.24, -.42), (.06, .06), (-.06, .06), (-.24, -.42), (-.2, .02), (-.42, -.2), (-.3, .5)]
    l = solid(lambda q: [(plate(q, H, .1, .5), stuff('#b8c4c8', 1.1, 26, 'metal', dark='#38404c', edge=1.1)), (rod(q, (0, .1, 0), (0, -1.6, 0), .06), stuff('#a05a30', .2, 10, 'wood'))], '#e0b0ff', zoom=1.12, at=(.1, -.1), spin=45, tilt=(0, 14)); p.dim(blur(l.a, .06), .4); outline(p, l, '#28f0c0', 5, .7); p.lay(l, shadow=.3); return p

@icon
def mark():
    p = Pic('#300406', '#060102', seed=17); r = np.hypot(X, Y); p.lay(raised(.8 - r, ((0, '#38343c'), (.4, '#88868e'), (.7, '#c0bec4'), (1, '#f4f0f0')), .3, '#ffffff', .3, 1.4, 4, .2)); p.dim(smooth(.55, .1, np.hypot(X, Y + .05)), .35); q = lambda p: [(join(np.minimum.reduce([join(ball(p, (0, .12, 0), (.42, .5, .4)), ball(p, (0, -.22, 0), (.36, .3, .3)), .1), horn(p, [(.36, .1, 0), (.55, .22, 0), (.8, .5, 0)], .12, .01, 6), horn(p, [(-.36, .1, 0), (-.55, .22, 0), (-.8, .5, 0)], .12, .01, 6)]), rod(p, (-.6, -.95, 0), (.6, -.95, 0), .4), .15), BLACK)]
    l = solid(q, zoom=.92, at=(0, .0)); p.dim(blur(l.a, .04) * smooth(.8, .78, r), .6); f = backlit(l, '#080608', '#8a3a38', .025, .9, .4); p.paint(f.col, l.a * smooth(.8, .78, r))
    for s in (-1, 1): p.paint(np.broadcast_to(rgb('#f0f0f0'), (S, S, 3)), smooth(.095, .075, np.hypot((X - s * .17), (Y - .14) * 1.3))); p.dim(smooth(.045, .03, np.hypot(X - s * .16, Y - .13)), 1); p.paint(np.broadcast_to(rgb('#e8e0d0'), (S, S, 3)), smooth(0, .03, .07 - np.abs(X - s * .17) - .28 * np.clip(Y + .33, 0, 1)) * (Y > -.36) * (Y < -.12))
    c = np.exp(-((r - .82) / .04) ** 2) + np.exp(-((r - .82) / .13) ** 2) * .3; k = (np.minimum(np.abs(X), np.abs(Y)) < .028) & (((r > .68) & (r < .98)) | (r < .13)); c = c + ndi.gaussian_filter(k.astype(np.float32), 1.0) * 1.3; p.add(rgb('#ff1810') * (np.exp(-np.abs(r - .84) / .1) * .5)[..., None]); p.lay(raised(np.maximum(np.minimum(r - .77, .9 - r), np.minimum(np.where((r > .62) & (r < 1.0), .035, np.where(r < .15, .03, -1)), .035 - np.minimum(np.abs(X), np.abs(Y)))), ((0, '#5a0604'), (.4, '#d81810'), (.7, '#ff2c1c'), (1, '#ff5a44')), .06, '#ff7060', .35, .4, 3, .25, 1.15), shadow=.7); return p

@icon
def pet():
    p = Pic('#3a2c1c', '#080604', seed=18); w = stuff('#f0bc80', .4, 14, 'wood', dark='#7a4a20', edge=1.0, amount=.7)
    def whistle(q):
        b = join(np.maximum(np.hypot(q[:, 0] - .22, q[:, 1] + .12) - .56, np.abs(q[:, 2]) - .26), box(q, (-.36, .2, 0), (.66, .24, .26), .05), .03); b = cut(b, plate(q, [(-.3, .6), (-.24, .26), (.0, .34), (.0, .6)], .6, 9), .02)
        return [(b * .85, w), (box(q, (-.9, .2, 0), (.07, .28, .3), .04), GOLD), (hoop(q, (.62, .5, 0), .16, .05), STEEL), (hoop(rot(q - V(.84, .72, 0), y=62), (0, 0, 0), .17, .05), STEEL)]
    p.lay(solid(whistle, '#ffe0b0', zoom=.95, at=(-.02, -.02), spin=-28, tilt=(8, 20)), halo='#a07040', halok=.5); return p

@icon
def pierce():
    p = Pic('#2c5a50', '#04100e', seed=20); p.lay(solid(cuirass(stuff('#7a9890', .8, 20, 'metal', dark='#1c3430', edge=1), stuff('#a8c8b8', .9, 22, 'metal')), '#a0ffd0', zoom=1.1, at=(-.08, .02), tilt=(0, 12)), shadow=.4); p.lay(solid(arrow(stuff('#d0d8d0', 1, 24, 'metal'), stuff('#a07028', .2, 10, 'wood'), wing=stuff('#60c818', .2, 8, 'fur'), big=1.1, long=1.9), '#c0ff80', zoom=.95, at=(.16, -.18), spin=45, tilt=(0, 12)), shadow=.8, halo='#70d030', halok=.4); p.add(star('#f0ffd0', (-.45, .42), .45, 1.0)); return p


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
    p = Pic('#ffb030', '#c84808', seed=34, size=1.6); p.add(fire(at=(0, -1.1), h=2.4, w=1.3, seed=8, k=.55)); p.lay(solid(face(stuff('#d83c10', .5, 14, dark='#6a0a04', edge=1.2), '#ffe060', 1.0, None, None, 0, 1), '#ffc040', zoom=1.2, at=(.02, .0), tilt=(2, 26), spin=6), halo='#ffd050', halok=.7); return p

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
def coneofcold():
    p = Pic('#5ab0e0', '#0c3a60', seed=40, size=1.4); s = [((.9, -.95, 0), (-.9 + .1 * i, y, .3 + .12 * i), w) for i, (y, w) in enumerate(((-.2, .26), (.35, .32), (.75, .34), (1.0, .3)))] + [((1.1, -1.1, .2), (.55, .95, .4), .32), ((.6, -1.3, .3), (-.75, -.75, .7), .28), ((1.2, -1.0, .5), (.15, .3, .9), .3)]
    p.lay(solid(shards(s, stuff('#78c0ec', 1.2, 36, 'ice', glow=.1, dark='#154a78', edge=1.4), 5), '#e8fbff'), halo='#a0e0ff', halok=.4); p.add(sparks('#ffffff', 18, 4, size=.02)); return p

@icon
def manashield():
    p = Pic('#20c0a0', '#065048', seed=41, size=1.6); r = np.hypot(X, Y); n = fbm(X * 3, Y * 3, 5); p.add(ramp(np.clip(1.1 - np.abs(r - .72) * 2.4 + (n - .5) * 1.1, 0, 1), *AQUA) * .9); d = stuff('#103848', .8, 24, 'ice', dark='#020c14', edge=1.2)
    p.lay(solid(shards([((0, -.1, .1), (0, .92, .1), .2), ((0, .1, .1), (0, -.95, .1), .2), ((.05, 0, .2), (.5, .32, .2), .13), ((-.05, 0, .2), (-.5, .26, .2), .13), ((.05, -.1, .2), (.42, -.42, .2), .11), ((-.05, -.1, .2), (-.42, -.42, .2), .11)], d), '#60ffe0', rimk=2.4), halo='#a0ffe8', halok=.9); p.add(flare('#a0ffe8', (0, .0), .16, 1.1)); return p

@icon
def blizzard():
    p = Pic('#2a4cc0', '#0a1650', seed=43, streak=45, size=1.5); p.add(streaks('#5080f0', 135, 5, .7)); s = []
    for x, y, L, w in ((-.45, .5, 1.05, .15), (.5, .68, .8, .11), (.08, -.1, 1.35, .18), (.8, .0, .7, .09), (-.72, -.42, .8, .11), (-.05, -.82, .7, .09), (.66, -.62, .95, .12)): h = L * .36; p.add(comet(FROST, (x - h, y + h), 135, w * .7, L * 1.7, int(L * 50), .5)); s += [((x + h * .2, y - h * .2, 0), (x - h, y + h, .05), w), ((x - h * .1, y + h * .1, 0), (x + h, y - h, 0), w)]
    p.lay(solid(shards(s, stuff('#70b8f8', 1.2, 36, 'ice', glow=.2, dark='#143a90')), '#f0fcff'), halo='#60a0ff', halok=.5); return p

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
    p.lay(solid(dagger, '#d8b0ff', zoom=.93, at=(.24, -.26), spin=41, tilt=(0, 10)), halo='#8020ff', halok=1.0, shadow=.7); return p

@icon
def cheapshot():  # (WoW's own is a blade at a staring eye, too odd to have as the biggest button (Steve 2026-12-29): the studded cudgel of its Sap, the Rogue's other stun, as it lands)
    p = Pic('#a85c20', '#1c0a04', seed=60, glow=(-.35, .35), size=1.3); p.add(rays('#ffb050', (-.5, .5), 15, 9, .1, .75)); mottle(p, '#1c0a04', 7, .5, .5)
    iron, stud, brass, wood = stuff('#5c6470', 1.1, 26, 'metal', dark='#181c24', edge=1.1, amount=1.4), stuff('#c0c8d4', 1.4, 30, 'metal', dark='#404854'), stuff('#c89444', 1.2, 26, 'metal', dark='#4c2c08', edge=1.0), stuff('#7a4820', .4, 12, 'wood', dark='#2c1406')
    def drum(q, y0, y1, r, sides=0):  # (a flat-ended barrel about its length, eight-sided if asked)
        rad = np.hypot(q[:, 0], q[:, 2]) if not sides else np.max([q[:, 0] * math.sin(a) + q[:, 2] * math.cos(a) for a in np.arange(sides) * math.tau / sides], 0)
        return np.maximum(rad - r, np.maximum(y0 - q[:, 1], q[:, 1] - y1)) - .015
    def cosh(q):
        out = [(drum(q, a, b, r, 8), iron) for a, b, r in ((-.5, -.06, .27), (-.02, .4, .3), (.44, .84, .33))] + [(drum(q, -.6, .8, .25), wood), (rod(q, (0, -.4, 0), (0, -2.4, 0), .15), wood)]
        out += [(drum(q, a, b, r), brass) for a, b, r in ((-.64, -.52, .31), (.86, .94, .37), (.96, 1.02, .3))]
        return out + [(ball(q, V(math.sin(a) * r, y, math.cos(a) * r), .062), stud) for y, r in ((-.28, .285), (.19, .315), (.64, .345)) for a in np.arange(8) * math.tau / 8]
    p.lay(solid(cosh, '#ffe0b0', zoom=1.0, at=(.1, -.1), spin=45, tilt=(-14, 12)), halo='#ffa040', halok=.6, shadow=.7); p.add(star('#ffffff', (-.62, .5), .4, 1.1)); return p

@kinds(ROG)
def _bladeflurry(w):
    p = Pic('#c83020', '#38060a', seed=51); p.add(smoke('#ff8060', 5, k=.7)); l = _arm(p, w, 42, 1.08, {'dagger': ('kingsfall', 1.4), 'fist': ('muggs_crosser', 1.0)}, k=1.05, rim='#ffc0b0', tint='#c8a0a0', tintk=.4, light=1.0, shadow=0)
    o = np.clip(blur(l.a, .05) * 2, 0, 1) - l.a; n = fbm(X * 4, Y * 4, 6); e = np.clip(blur(l.a, .13) * 1.7 * (.1 + 1.5 * n) , 0, 1) * (1 - l.a); p.add(ramp(np.clip(e * 1.25, 0, 1), (0, '#000000'), (.3, '#a01810'), (.6, '#ff6040'), (.85, '#ffd0a0'), (1, '#ffffff')) * 1.4); return p

@icon
def garrote():
    p = Pic('#400a0c', '#050102', seed=52); g = stuff('#8a4048', .9, 20, 'metal', dark='#200406', edge=1)
    c = curve([(-.95, -1.0, 0), (-.62, -.2, 0), (.05, .28, 0), (1.0, .85, 0)], 14); tw = []
    def wire(q):
        d = None
        for k in (0, math.pi):
            pts = [(c[i][0] + .035 * math.cos(i * .9 + k), c[i][1] + .035 * math.sin(i * .9 + k), .04 * math.sin(i * .9 + k)) for i in range(len(c))]
            for a, b in zip(pts[::2], pts[2::2]): e = rod(q, a, b, .034); d = e if d is None else np.minimum(d, e)
        for i in range(4, len(c) - 3, 7):
            for a in (35, 125, 215, 305): t = math.radians(a + i * 9); e = rod(q, tuple(c[i]), (c[i][0] + .24 * math.cos(t), c[i][1] + .24 * math.sin(t), .12), .05, .004); d = np.minimum(d, e)
        return [(d, g)]
    p.lay(solid(wire, '#ff6060'), halo='#c01018', halok=.6); drops(p, [(-.3, -.42, .13), (.32, .0, .11), (-.62, -.72, .1), (.7, .3, .08)]); return p

@icon
def fanofknives():
    p = Pic('#a02068', '#280418', seed=55); p.add(streaks('#e050a0', 45, 5, .8))
    for a, x, y in ((68, -.05, .52), (22, .52, -.05), (45, .0, .0)): t = math.radians(a); l = model('kingsfall', 1.15 if a == 45 else 1.0, (x + math.sin(t) * .1, y - math.cos(t) * .1), a, rim='#ffc0e0', shine=.8, light=1.05); e = np.clip(ndi.maximum_filter(l.a, 7) - l.a, 0, 1); p.dim(blur(l.a, .04), .7); p.paint(np.broadcast_to(rgb('#ffd0e8'), (S, S, 3)), e * .9); p.lay(l, shadow=0)
    return p

@kinds(ROG)
def _riposte(w):
    p = Pic('#e84a10', '#7a1404', seed=54, size=1.5); p.add(rays('#ffb040', (0, .05), 14, k=1.6)); mottle(p, '#3c0804', 4); z = {'dagger': ('elven_magi', 1.55), 'sword': ('worn_sword', 1.55), 'fist': ('muggs_crosser', .95)}; x, t = (.34, .74) if w == 'fist' else (-.1, 1.3)
    for s in (1, -1): _arm(p, w, 45 * s, t, z, k=1.05, at=(-x * s, -.06), flip=s < 0, rim='#ffd890', light=1.0, halo='#ffa030', halok=.5, shadow=.75)
    p.add(star('#fff8d0', (0, .1), .45, .8)); return p

@kinds(ROG)
def _eviscerate(w):
    p = Pic('#380406', '#060102', seed=56)
    for i, y in enumerate((.95, .52, .08, -.36)): t = tear((-1.2, y - .35), (1.2, y + .55), .15, i + 3, .1, .12); p.lay(raised(t * .15, ((0, '#3c0204'), (.4, '#b00c0a'), (.7, '#f02414'), (1, '#ff6040')), .11, '#ff6040', .5, 1.0, i, .3, 1.1), shadow=.8)
    _arm(p, w, 45, 1.12, {'dagger': ('gutgore_ripper', 1.55), 'sword': ('merc_sword', 1.5)}, k=1.05, rim='#ff9080', shine=.9, light=1.1, shadow=.85); return p

@icon
def kick():
    p = Pic('#3a5068', '#080c12', seed=64, glow=(-.3, .3)); p.add(streaks('#7090b0', 45, 4, .45)); m = stuff('#7a7f8c', .35, 14, 'brush', dark='#1c1e28', edge=.8); s = stuff('#d8d0b8', .3, 12, 'brush', dark='#5a5444')
    p.lay(solid(boot(m, s, stuff('#5a5f6c', .3, 14)), '#b0d0ff', zoom=1.0, at=(.14, -.1), spin=-62, tilt=(0, 26)), halo='#5080b0', halok=.5); p.add(flare('#d0e8ff', (-.66, .4), .2, 1.0)); return p

@kinds(ROG)
def _sliceanddice(w):
    p = Pic('#3a0a04', '#080202', seed=62)
    for a, b, h, i, c in (((-1.1, .62), (1.1, .78), .2, 2, BLOOD), ((1.1, .72), (-.8, -.3), .24, 5, FIRE), ((-1.1, -.42), (1.1, -.62), .24, 7, HOLY)): t = tear(a, b, h, i, .03, .1); p.paint(ramp(np.clip(.3 + t * .5 + .3 * (noise(X * 2, Y * 22, 4) - .5), 0, 1), *c) * 1.2, smooth(0, .12, t))
    _arm(p, w, 45, 1.05, {'dagger': ('kingsfall', 1.3)}, k=.95, rim='#ffe080', shine=.9, light=1.05, shadow=.85); return p

@icon
def ambush():  # (WoW's: the end of one thick straight blade, a dark panel down it cut with pale runes, driving out of the light)
    p = blaze(58, (.98, -.98)); edge, face = stuff('#dcdce4', 1.4, 30, 'metal', dark='#666874', edge=1.2), stuff('#84868e', 1.0, 26, 'metal', dark='#2c2e38', amount=1.5)
    def blade(q): return [(plate(q, [(0, 1.24), (.26, .56), (.44, -.12), (.5, -2.4), (-.5, -2.4), (-.44, -.12), (-.26, .56)], .13, .9), edge), (plate(q, [(0, .88), (.16, .46), (.3, -.14), (.35, -2.4), (-.35, -2.4), (-.3, -.14), (-.16, .46)], .16, .5), face)]
    p.lay(solid(blade, '#fff0d0', zoom=1.0, spin=45), halo='#ffb040', halok=1.1, shadow=.6)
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

@kinds(ROG)
def _envenom(w):
    p = Pic('#1c5a10', '#040c02', seed=59)
    for a, b, s in (((-.7, .9), (.5, -.9), 4), ((-.95, .1), (-.1, -.95), 7), ((.0, 1.0), (.9, -.1), 9)): p.add(bolt(a, b, '#50e020', .03, s, .5, 4))
    q = dict(rim='#c0ff70', shine=.9, light=1.05, halo='#40c010', halok=.7, tint='#c8d8b8', tintk=.4); o = {'dagger': ('gutgore_ripper', 1.35), 'fist': ('muggs_crosser', .8)}
    _arm(p, w, 62, .95, o, k=.82, at=(-.0, -.3), **q); l = _arm(p, w, 22, 1.08, o, k=.95, at=(.14, .0), **q); drops(p, [(-.62, -.45, .11), (-.1, -.62, .1)], '#4cc010', '#e8ffb0'); return p

@icon
def gouge():
    p = Pic('#380408', '#080102', seed=83); blood(p, splat(6, (.35, -.35), 60, 1.25, 110, 50, 4)); blood(p, splat(15, (-.1, .1), 75, 1.0, 50, 60, 4)); p.lay(model('gutgore_ripper', 1.7, (.42, -.42), 42, rim='#ff9080', shine=.8, light=1.1)); blood(p, splat(24, (-.1, .15), -60, .45, 24, 90)); return p

@icon
def shadowstep():
    p = Pic('#c0208a', '#28063a', seed=61, streak=0, glow=(.5, 0), size=1.4); p.add(streaks('#ff3080', 0, 7, .9)); p.add(streaks('#6a40ff', 0, 4, .6, 3))
    m = stuff('#3448a8', .6, 16, 'brush', dark='#0a0c30', edge=1.1); v = stuff('#04040c', 0, 8, 'none')
    def hood(q): d = join(ball(q, (0, .22, -.1), (.66, .72, .6)), rod(q, (.15, .6, -.3), (.55, .85, -.5), .3, .08), .2); d = cut(d, ball(q, (-.22, .08, .5), (.42, .46, .6)), .06); d = join(d, ball(q, (.15, -.95, -.25), (1.1, .6, .5)), .25); return [(d, m), (ball(q, (-.1, .08, .0), (.46, .5, .3)), v)]
    p.lay(solid(hood, '#ff60c0', zoom=.98, at=(-.08, -.02), tilt=(0, 18)), halo='#c040ff', halok=.9)
    for x in (-.42, -.14): p.add(flare('#80b0ff', (x, .12), .065, 1.1))
    return p

@kinds(ROG)
def _killingspree(w):
    p = Pic('#5a1008', '#0c0302', seed=63); p.add(streaks('#ff3010', 90 - 90, 8, .6)); o = {'sword': ('silverwrought_champion', 1.2), 'fist': ('muggs_crosser', .8)}
    for i, (a, x, y) in enumerate(((78, .1, .5), (60, .06, .16), (42, .06, -.1), (24, .12, -.22))):
        t = math.radians(a); n, z = o.get(w) or _HELD[w][:2]; tip = .98 if w not in ('dagger', 'sword') else 1.1; s = .93 * z - tip; l = model(n, z, (x + math.sin(t) * s, y - math.cos(t) * s), a, rim='#ff9040', tint=('#a02010', '#c84010', '#3a6a90', '#a0b8c8')[i], tintk=(.8, .7, .6, .2)[i], light=1.05); e = np.clip(ndi.maximum_filter(l.a, 9) - l.a, 0, 1); p.dim(blur(l.a, .03), .6); p.paint(np.broadcast_to(rgb('#ff9a30') * 1.2, (S, S, 3)), e); p.lay(l, shadow=0)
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
    p = fireskull(73, .1, 1.05, stuff('#c04808', .5, 14, 'bone', dark='#280602', edge=1.4)); return p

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
    p = Pic('#5a3080', '#10041c', seed=81); l = solid(skull(stuff('#8a88a0', .5, 16, 'bone', dark='#1c1430', edge=1.2), .0, '#ff40e0'), '#e060ff', zoom=1.22, at=(0, .12), tilt=(4, 6)); p.lay(l, halo='#a030d0', halok=.7); n = fbm(X * 4, Y * 1.4, 6); m = np.clip(smooth(-.2, -.9, Y + .5 * (n - .5)), 0, 1); p.add(ramp(np.clip(m * (.35 + n * .8), 0, 1), (0, '#000000'), (.4, '#6a1090'), (.7, '#e030c0'), (1, '#ffc0ff')) * 1.1); drops(p, [(-.4, -.62, .1), (.32, -.78, .12)], '#c020b0', '#ffc0ff'); return p

@icon
def flashheal(): return healinghand(82)

@icon
def mindsear():
    p = Pic('#4a3a98', '#0c0824', seed=84); m = stuff('#3a3060', .4, 14, 'brush', dark='#080614', edge=1.1); h = stuff('#b0a8d0', .4, 14, 'fur', dark='#28204a')
    def elf(q): f = face(stuff('#7868a8', .45, 14, dark='#140c30', edge=1), '#d0c8ff', 0, None, None, .9)(q); hd = np.maximum(ball(q, (0, .38, -.18), (.7, .7, .7)), .9 * (q[:, 2] - .22 + .6 * np.abs(q[:, 1] - .3) ** 2)); hd = join(hd, np.minimum(rod(q, (-.58, .3, -.1), (-.62, -1.2, .0), .14, .2), rod(q, (.58, .3, -.1), (.62, -1.2, .0), .14, .2)), .1); cir = np.maximum(np.maximum(np.abs(ball(q, (0, .3, -.1), (.63, .69, .65))) - .03, np.abs(q[:, 1] - .52 + .25 * np.abs(q[:, 0])) - .035), -q[:, 2]); return f + [(hd * .9, h), (cir, STEEL), (ball(q, (0, .5, .5), (.07, .09, .07)), stuff('#e060ff', .5, 20, 'ice', glow=1.6))]
    p.lay(solid(elf, '#a080ff', zoom=1.0, at=(.04, .0), tilt=(0, 30), spin=4), halo='#6040d0', halok=.8); p.add(rays('#a060ff', (-.2, .5), 10, k=.5)); return p

@icon
def swdeath():
    p = fireskull(79, .55, 1.0, stuff('#6a1408', .6, 14, 'bone', dark='#0c0202', edge=1.6)); p.add(flare('#ffe040', (0, -.42), .2, .7, '#ffff80')); return p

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
    p = Pic('#ff9020', '#b83404', seed=96, size=1.6); p.add(fire(h=2.5, w=1.4, seed=5, k=.85, lick=1.3)); p.dim(smooth(.48, .72, fbm(X * 2.6, Y * 1.4, 8)), .6); l = solid(_man(), zoom=1.18, at=(.02, -.1), spin=-6); p.dim(blur(l.a, .04), .5); p.lay(backlit(l, '#0c0302', '#ff8020', .035, 1.7, .12), shadow=.6); f = fire(at=(0, -1.1), h=1.1, w=1.2, seed=12, k=.8); p.add(f); p.add(sparks('#ffd070', 22, 4)); return p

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
def inferno():
    p = Pic('#c0e050', '#5a7a10', seed=102, size=1.7); p.add(smoke('#f0ffa0', 6, k=.9)); m = stuff('#6a6a28', .2, 10, 'stone', dark='#10120a', edge=1.5)
    f = also(boulder(m, (0, .34, .1), .68, 5, 18), boulder(m, (-.02, -.42, .05), .42, 9), boulder(m, (-.24, -.62, .1), .3, 11), boulder(m, (.26, -.66, .1), .3, 12)); l = solid(lambda q: f(q * V(.86, 1.12, 1)), '#d0ff50', zoom=.98, at=(0, .0), spin=8, tilt=(-6, 14)); p.lay(l, halo='#f0ffb0', halok=.6); _cracks(p, l, FEL, 5, 2.2, .7, .03)
    for x in (-.24, .02): p.add(flare('#f0ff60', (x, .26), .07, 1.3))
    return p

@icon
def shadowvuln():
    p = shadowfel(91); r = np.hypot(X, Y); p.add(rgb('#d060ff') * (np.exp(-((r - .82) / .035) ** 2) * .9 + np.exp(-np.abs(r - .82) / .09) * .3)[..., None]); return p

@icon
def demon():
    p = Pic('#c83c18', '#2a0602', seed=92); p.lay(model('imp', 1.75, (.05, -.22), rim='#c0ff80', tint='#2c9a50', tintk=.8, light=1.4, sat=1.2), halo='#e05020', halok=.6); return p


# ---- the Paladin ----

@icon
def judgement():
    p = Pic('#a86818', '#241002', seed=121); p.add(rays('#ffb840', (-.3, .3), 24, k=1.4)); p.lay(model('vigil_mace', 2.1, (.6, -.66), 42, rim='#fff0b0', tint='#ffc040', tintk=.35, shine=.8, light=1.15), halo='#ffa020', halok=.7); p.add(star('#fff4c0', (-.56, .6), .5, 1.1)); return p

@icon
def hammerjustice():
    p = Pic('#3a3a90', '#0a0a2c', seed=122, size=1.3); r = np.hypot(X, Y); p.paint(rgb('#38307a') * (.7 + .5 * fbm(X * 3, Y * 3, 3))[..., None], smooth(.86, .84, r)); p.add(rgb('#a0d0ff') * (np.exp(-((r - .88) / .03) ** 2) + .45 * np.exp(-np.abs(r - .88) / .07))[..., None]); b = stuff('#c89070', .8, 20, 'metal', dark='#3a1c1c', edge=1.1); Z = [(.12, .42), (.62, .1), (.42, .04), (.74, -.42), (.24, -.02), (.42, .06), (.12, .22)]
    p.lay(solid(lambda q: [(np.minimum.reduce([box(q, (0, .56, 0), (.5, .17, .16), .04), rod(q, (0, .5, 0), (0, -.92, 0), .085), ball(q, (0, -.92, 0), .12), hoop(rot(q, x=90), (0, 0, .28), .1, .035), hoop(rot(q, x=90), (0, 0, -.3), .1, .035)]), b), (np.minimum(plate(q, Z, .06, .6), plate(q * V(-1, 1, 1), Z, .06, .6)), stuff('#ffd890', .8, 20, 'metal', dark='#8a5020', glow=.25))], '#c0d8ff', zoom=.96), halo='#8060d0', halok=.6); return p

@icon
def sealcommand():
    p = Pic('#ff9010', '#a83004', seed=123, size=1.6); p.add(rays('#ffd040', (0, .2), 16, k=1.8)); m = stuff('#8a1408', .6, 18, 'metal', dark='#1c0202', edge=1.4)
    W = [(.05, .3), (.3, .55), (.62, 1.0), (.98, .95), (.92, .35), (.8, -.2), (.55, -.62), (.34, -.4), (.2, -.75), (.05, -.98)]
    def crest(q):
        k = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], -1); w = plate(k, W, .1, .35); f = np.minimum.reduce([rod(k, (.12, .22 - .28 * i, .1), (.88 - .1 * i, .72 - .42 * i, .08), .035, .025) for i in range(3)]); return [(w, m), (f, GOLD), (np.minimum.reduce([rod(k, (0, .32, .14), (0, -.95, .12), .07, .03), rod(k, (0, .34, .14), (.24, .26, .12), .06, .04)]), stuff('#ff5018', .8, 20, 'metal', glow=.5)), (ball(k, (0, .36, .14), .13), GOLD)]
    p.lay(solid(crest, '#ffd050', zoom=.98), halo='#ffc020', halok=.8); return p

@icon
def consecration():
    p = Pic('#d08018', '#2e1204', seed=124, glow=(0, -.4)); q = np.hypot(X, (Y + .52) / .34); n = noise(X * 9, Y * .7, 5); up = np.clip(1.1 - (Y + .52) / 1.6 * .9 + (n - .5) * 1.5, 0, 1) * smooth(.95, .85, np.abs(X)) * (Y > -.52 - .32 * np.sqrt(np.clip(1 - X * X, 0, 1))); p.add(ramp(np.clip(up, 0, 1), *HOLY) * .7); p.paint(rgb('#f09010') * (.8 + .5 * fbm(X * 4, Y * 8, 4))[..., None], smooth(.78, .7, q) * .85); p.add(ramp(np.clip(1.3 - np.abs(q - .9) * 5, 0, 1), *HOLY) * 1.3); p.add(sparks('#ffe8a0', 16, 4, (0, .2))); return p

@icon
def holywrath():
    p = Pic('#a87818', '#2c1a04', seed=127, streak=0, size=1.4); p.add(streaks('#ffd040', 0, 5, .8)); l = solid(skull(stuff('#e8b848', .5, 16, 'bone', dark='#4a2804', edge=1.3), .5), '#fff0a0', zoom=.9, at=(-.1, .06), tilt=(0, 38), spin=6); p.add(spirit(l, HOLY, 7, 1.7, .5, (1.0, .0), .7)); p.lay(l, shadow=.5); return p

@kinds(KN)
def _reckoning(w):
    p = Pic('#d058e0', '#4a0c68', seed=126, size=1.35); p.add(rays('#ff90ff', (0, 0), 22, k=1.6)); p.add(smoke('#ffc0ff', 5, k=.8)); p.dim(smooth(.45, .75, fbm(X * 2.4, Y * 2.4, 9)), .55); o = {'sword': ('moonsteel_broadsword', 1.4), 'mace': ('vigil_mace', 1.4)}
    for s in (1, -1):
        n, z = o.get(w) or _HELD[w][:2]; tip = 1.1 if w == 'sword' else .98; t = math.radians(45 * s); k = .93 * z - tip; l = model(n, z, (.05 * s + math.sin(t) * k, -.06 - math.cos(t) * k), 45 * s, s < 0, rim='#ff80ff'); p.add(rgb('#ffd0ff') * (np.clip(blur(l.a, .05) * 1.5, 0, 1) * .8)[..., None]); outline(p, l, '#ffe0ff', 5); p.lay(backlit(l, '#0e061e', '#9048e8', .02, 1.2, .9), shadow=.7)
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

@kinds(KN)
def _divinestorm(w):
    p = Pic('#7a5010', '#140a02', seed=130)
    for i in range(4): a = i * 90 + 20; t = math.radians(a); p.add(slash(HOLY, (math.cos(t) * .42, math.sin(t) * .42), .5, a - 70, a + 170, .17, seed=i + 3, k=.95)); p.add(slash(HOLY, (math.cos(t) * .3, math.sin(t) * .3), .3, a - 40, a + 200, .1, seed=i + 9, k=.7))
    _arm(p, w, 45, 1.14, {'sword': ('icefall', 1.45), 'mace': ('dawnmaul', 1.45)}, True, .95, rim='#fff0a0', light=1.1, halo='#ffb020', halok=.4, shadow=.9); return p

@icon
def avengersshield():
    p = Pic('#ff9a20', '#8a3404', seed=131, size=1.5)
    for R, k in ((1.05, .9), (.86, .7)): p.add(slash(FIRE, (0, 0), R, 30, 200, .16, k=k)); p.add(slash(FIRE, (0, 0), R, 210, 380, .16, k=k, seed=5))
    p.lay(solid(shieldplate(stuff('#e0b050', .9, 20, 'metal', dark='#6a3c0c', edge=1.1), stuff('#ffe090', 1, 22, 'metal', dark='#8a5814')), '#fff0a0', zoom=.86, spin=10, tilt=(0, 12)), halo='#ffd050', halok=.8); l = model('highguard_heater', .8, (0, .02), 10, rim='#ffe080', tint='#f8c860', tintk=.9, light=1.0); p.paint(l.col, l.a * smooth(.42, .36, np.hypot(X, Y - .06)) * .95); return p

@icon
def exorcism():
    p = Pic('#ffa010', '#c85004', seed=132, size=1.8); p.add(fire(HOLY, h=2.4, w=1.5, seed=4, k=.7)); l = solid(skull(stuff('#f08018', .4, 14, 'bone', dark='#7a2404', edge=1.4), .6, '#fff8c0'), '#fff0a0', zoom=1.12, at=(.04, .1), tilt=(-4, 26), spin=10); p.lay(l, halo='#ffe060', halok=.8, shadow=.35); p.add(flare('#fff0a0', (-.06, -.36), .2, .8)); return p

@kinds(KN)
def _crusaderstrike(w):
    p = Pic('#e0b010', '#4a3a04', seed=133, size=1.3); p.add(rays('#fff080', (-.2, .2), 22, k=1.8)); p.lay(solid(feathers(stuff('#ffe070', .5, 14, 'brush', dark='#a86c08', edge=1), (-1, 1), 7, long=1.1), '#fff8c0', zoom=.9, at=(.12, -.12), spin=45), halo='#ffd020', halok=.7); _arm(p, w, 45, 1.15, {'sword': ('flarethorn', 1.5), 'mace': ('dawnmaul', 1.5)}, rim='#fff0a0', tint='#ffe060', tintk=.35, light=1.05, halo='#ffc020', halok=.6, shadow=.8); p.add(star('#fff8d0', (-.55, .55), .5, 1.1)); return p

@icon
def divineshield():
    p = Pic('#ffb0a0', '#c04840', seed=134, size=1.7); p.add(rays('#fff0e0', (0, .3), 18, k=1.4)); c = stuff('#fff0e0', .7, 20, 'ice', dark='#d09080', edge=1.3, glow=.15); p.lay(solid(hand(stuff('#c08878', .35, 14, dark='#4a2028', edge=1), .75, .3, cuff=stuff('#8a4038', .4, 12)), '#ffe0d0', zoom=.72, at=(.02, -.62), tilt=(-10, 0)), halo='#ffd0c0', halok=.4)
    p.lay(solid(lambda q: [(box(rot(rot(q, y=-34), x=0), (0, 0, 0), (.6, .4, .45), .03), c)], '#ffffff', zoom=.96, at=(0, .42), tilt=(24, 0), spin=4), halo='#ffffff', halok=1.0, shadow=.4); p.add(star('#ffffff', (-.5, .72), .42, 1.0)); return p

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
def frostshock():
    p = Pic('#1c90e0', '#04244c', seed=105, size=1.3); p.add(rays('#a0e8ff', (0, 0), 44, k=2.6, reach=1.7)); a, b = np.abs(X), np.abs(Y); n = .16 * (noise(X * 9, Y * 9, 4) - .5); arm = np.minimum(np.maximum(a - .12 - .16 * b, b - .84 + a * .5), np.maximum(b - .12 - .16 * a, a - .84 + b * .5)) + n * .7; p.add(rgb('#40b0ff') * (np.exp(-np.clip(arm, 0, 9) * 9) * .7)[..., None]); p.lay(raised(-arm, ((0, '#2080d0'), (.35, '#80d0ff'), (.65, '#d8f6ff'), (1, '#ffffff')), .2, '#ffffff', .8, 1.0, 6, .7, 1.3), shadow=.3); p.add(flare('#a0e8ff', (0, 0), .22, .7)); p.add(sparks('#ffffff', 24, 3, inner=.6, spread=1.2, size=.022)); return p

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
def earthquake():
    p = Pic('#a87038', '#28160a', seed=119); h = blur(fbm(X * 3, Y * 4, 14), .02); g = np.gradient(h, axis=0) * 60; p.c = ramp(np.clip(.2 + .62 * fbm(X * 5, Y * 8, 9) + g * .25, 0, 1), (0, '#6a4418'), (.5, '#c08c48'), (1, '#f8d090')); G = np.random.default_rng(8); d = np.full((S, S), 9.)
    for a, b, k in (((-1.15, .42), (-.2, .28), .8), ((-.2, .28), (.35, .52), 1), ((.35, .52), (1.15, .35), .9), ((-.2, .28), (.1, -.25), .8), ((.1, -.25), (1.15, -.1), .8), ((.1, -.25), (-.5, -.55), .9), ((-.5, -.55), (-1.15, -.45), 1), ((-.5, -.55), (-.2, -1.1), .9), ((.35, .52), (.2, 1.1), 1.2), ((.55, -.2), (.62, -1.1), 1.0)): e, _ = _line(_zig(a, b, .35, G, 4)); d = np.minimum(d, e * k)
    p.paint(np.broadcast_to(rgb('#fff0c0'), (S, S, 3)), smooth(.1, .075, d) * (np.gradient(d, axis=0) > 0) * .7); p.dim(smooth(.16, .05, d), .5); p.paint(np.broadcast_to(rgb('#1c0e04'), (S, S, 3)), smooth(.07, .045, d)); p.dim(smooth(.6, 1.3, np.hypot(X, Y)), .5); return p

@icon
def stormstrike():
    p = Pic('#1c50b0', '#030a20', seed=108); p.lay(model('volcanic_hammer', 1.95, (.42, -.44), 45, rim='#c0e0ff', tint='#c0ccd8', tintk=.9, shine=.9, light=1.25), halo='#2080ff', halok=.8)
    for a, b, s in (((-1.0, .1), (.1, -.6), 4), ((-.9, -.5), (.3, -.95), 8), ((.2, .95), (.95, .3), 12), ((-.5, .5), (-1.05, 1.05), 15)): p.add(bolt(a, b, '#3a90ff', .042, s, .5, 3))
    p.add(flare('#80b8ff', (-.5, .5), .2, .7)); return p

@icon
def searing():
    p = Pic('#f08a18', '#5a1c04', seed=109, size=1.3); p.add(fire(h=2.2, w=1.3, seed=4, k=.7)); m = stuff('#f09028', 1.1, 26, 'ice', dark='#7a2404', edge=1.3, glow=.25); H = [(0, 1.05), (.36, .5), (.3, .02), (.12, -.12), (-.12, -.12), (-.3, .02), (-.36, .5)]
    p.lay(solid(lambda q: [(plate(q, H, .16, .55), m), (np.minimum.reduce([hoop(rot(q, x=90), (0, 0, h), .1, .06) for h in (.16, .3, .44)]), stuff('#f0e0c0', .4, 14)), (rod(q, (0, -.1, 0), (0, -1.8, 0), .1), stuff('#8a4418', .3, 12, 'wood', dark='#2a0c04'))], '#fff0a0', zoom=1.1, at=(.12, -.14), spin=45, tilt=(0, 16)), halo='#ffd040', halok=.9); p.add(sparks('#ffe080', 24, 4)); return p


# ---- the Druid ----

@icon
def claw():
    p = Pic('#5a0c14', '#0c0204', seed=137); rips(p, '#e01828', 5); p.lay(solid(paw(WHITEFUR, stuff('#fff4e0', .8, 20, 'bone', dark='#8a7060')), '#ffd0d0', zoom=.95, at=(.22, -.18), spin=-138, tilt=(8, 14)), halo='#d02030', halok=.4); return p

@icon
def pounce():
    p = Pic('#5a4a78', '#1c1434', seed=138, size=1.6); f = .5 + .7 * noise(X * 22 + 3 * noise(X * 4, Y * 4, 3), Y * 6, 5); p.paint(rgb('#6a5890') * f[..., None], np.full((S, S), .75)); g0 = fbm(X * 5, Y * 5, 9); p.dim(smooth(.62, .7, g0) * (np.abs(X) > .15), .6); p.dim(np.exp(-(X / .22) ** 2) * smooth(.9, -.4, Y), .3)
    for s in (-1, 1):
        x, y = (X - s * .47) * s, Y - .38 - .22 * (X * s - .47); u = np.clip(1 - (x / .33) ** 2, 0, 1); ins = .2 * u ** .8 - np.abs(y); p.dim(smooth(-.12, .0, ins), .85); m = smooth(0, .03, ins); r = np.hypot(x, y); p.paint(ramp(np.clip(1 - r * 2.6, 0, 1), (0, '#a06008'), (.5, '#ffc820'), (1, '#fff8a0')), m); p.paint(np.broadcast_to(rgb('#050408'), (S, S, 3)), m * smooth(1, .8, np.hypot(x / .055, y / .17))); p.add(rgb('#ffe060') * (blur(m, .06) * .4)[..., None]); p.add(np.exp(-(((X - s * .47 + .08) / .04) ** 2 + ((Y - .38) / .04) ** 2))[..., None] * 1.2)
    g = np.random.default_rng(7); m = stuff('#3c9a80', .3, 12, 'brush', dark='#062820', edge=1)
    p.lay(solid(also(*[(lambda q, x=x, t=t, h=h, z=z: [(horn(q, [(x, -1.3, z), (x + t * .4, -.9 + h * .4, z + .05), (x + t, -.9 + h, z)], .12, .006, 7), m)]) for x, t, h, z in [(g.uniform(-1.1, 1.1), g.uniform(-.45, .35), g.uniform(.4, 1.05), g.uniform(.4, .9)) for _ in range(22)]]), '#a0ffe0')); return p

@icon
def swipe():
    p = Pic('#d87010', '#2c0c02', seed=139); p.lay(solid(feline(stuff('#d89030', .3, 12, 'fur', dark='#4a1c04', edge=1), stuff('#fff0c0', .8, 20, 'bone', dark='#a05010'), '#0c0402', tongue=None), '#ffd060', zoom=1.35, at=(0, .06), tilt=(4, -12), spin=-6), halo='#ff9020', halok=.4); return p

@icon
def rake():
    p = Pic('#8a0c10', '#120204', seed=140); m = stuff('#a8a0a0', .9, 24, 'bone', dark='#1c1418', edge=1.1); f = stuff('#8a8a98', .1, 8, 'fur', dark='#24242c')
    p.lay(solid(lambda q: [(horn(q, [(.55, .55, 0), (.1, .72, .15), (-.35, .35, .2), (-.5, -.25, .1), (-.42, -.72, 0)], .3, .008, 12, power=.8), m), (join(ball(q, (.75, .55, -.1), (.42, .4, .4)), ball(q, (1.0, .9, -.2), (.6, .5, .5)), .15) + .02 * np.sin(q[:, 0] * 30 + q[:, 1] * 18), f)], '#ff6050', zoom=1.0, at=(.04, .02)), halo='#e01010', halok=.7); drops(p, [(-.4, -.9, .1), (-.1, -.55, .12), (.22, -.75, .08)]); return p

@icon
def roar():
    p = Pic('#d85060', '#5a1420', seed=143, glow=(-.5, -.1), size=1.4)
    for i, a in enumerate((150, 172, 194, 214)): p.add(comet(((0, '#000000'), (.3, '#8a2030'), (.7, '#ff8090'), (1, '#ffe0e0')), (-1.0 + .1 * i, .5 - .42 * i), a, .16, 1.0, i + 3, .7))
    p.lay(model('bear', 1.3, (.24, -.06), rim='#ffc0a0', light=1.4, tint='#8a8a38', tintk=.6), halo='#ff6070', halok=.4); return p

@icon
def shred():
    p = Pic('#f07818', '#3a1004', seed=142, size=1.2); p.dim(np.full((S, S), .5)); p.add(rays('#ff8a20', (0, 0), 20, k=3.0)); p.dim(smooth(.45, .75, fbm(X * 2.4, Y * 2.4, 5)), .5)
    for i, x in enumerate((-.55, -.18, .19, .56)):
        t = tear((x + .275, .82 - .06 * abs(i - 1)), (x - .275, -.82 + .1 * abs(i - 1)), .19, 5 + i); p.add(rgb('#ffd060') * (np.clip(blur(smooth(0, .1, t), .05) * 1.4, 0, 1) * .7)[..., None]); p.lay(raised((blur(np.clip(t * 4, 0, 1), .03) - .38) * .12, ((0, '#a83808'), (.5, '#f08020'), (1, '#ffc860')), .06, '#ffc060', .3, .8, i, .2), shadow=.6)
        p.paint(ramp(np.clip(1 - t * 1.2 + .5 * (fbm(X * 8, Y * 3, i) - .5), 0, 1), (0, '#1c0204'), (.5, '#7a060c'), (1, '#e81c1c')), smooth(.02, .14, t)); lit = np.gradient(blur(np.clip(t, 0, 1), .012), axis=1) * 30; p.add(rgb('#ff5030') * (np.clip(lit, 0, 1) * smooth(.05, .3, t) * .6)[..., None])
    drops(p, [(-.62, -.72, .13), (-.2, -.86, .1), (.3, -.74, .12)]); return p

@icon
def bite(): return catjaws(144)

@icon
def bash():
    p = Pic('#18a0f0', '#042c5a', seed=152, glow=(0, .2), size=1.4); p.add(rays('#50d0ff', (.4, -.7), 26, k=2.4, reach=2.8)); p.lay(solid(paw(stuff('#a08450', .1, 8, 'fur', dark='#2c200c', edge=.6), stuff('#e8e0d0', .9, 22, 'bone', dark='#40383c')), '#c0f0ff', zoom=1.05, at=(.2, -.2), spin=-130, tilt=(10, 14)), halo='#40b0ff', halok=.3); return p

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
def frenziedregeneration():
    p = Pic('#6a1810', '#0c0202', seed=147); p.add(smoke('#a02818', 5, k=.8)); p.lay(model('bear', 1.55, (.2, -.1), rim='#ff9060', tint='#5a2c20', tintk=.95, light=1.15), halo='#c02810', halok=.6); return p

@icon
def thrash():
    p = Pic('#7a0c10', '#180204', seed=148, size=1.4); rips(p, '#e8d0d0', 6, .55, .4, .05); rips(p, '#e01820', 5, 1, .4, .06); p.lay(solid(paw(stuff('#6a4a34', .1, 8, 'fur', dark='#180c08', edge=.6), stuff('#e4e4e8', .9, 22, 'bone', dark='#484858'), 1.9), '#ffb0a0', zoom=1.08, at=(.12, -.1), spin=-150, tilt=(4, 12)), halo='#c01018', halok=.3, shadow=.8); return p

@icon
def wildcharge():
    p = Pic('#6a30c0', '#140630', seed=149); p.add(streaks('#a060ff', 45, 5, .6))
    for n, z, x, y, t, r in (('tiger', .82, .14, .44, '#3070ff', '#a0c8ff'), ('lion', .82, -.38, -.4, '#e0b060', '#ffe0a0'), ('bear', .85, .3, -.45, '#28a070', '#80ffc0')): p.lay(model(n, z, (x, y), rim=r, tint=t, tintk=1, light=1.45), halo=t, halok=.4, shadow=.8)
    return p

@icon
def savageroar():
    p = Pic('#ffc020', '#c07004', seed=150, size=1.9); p.add(rays('#fff080', (0, 0), 14, k=.9)); p.add(rays('#fff0a0', (-.55, -.1), 26, 7, k=1.0)); mottle(p, '#8a3406', 8); p.lay(model('tiger', 1.2, (-.14, .02), rim='#ffe080', tint='#7a4a28', tintk=.85, light=1.25), halo='#ffe060', halok=.4, shadow=.6); p.add(flare('#ff9020', (-9, 9), .05, .0)); return p

@icon
def berserk():
    p = Pic('#5a1810', '#0c0303', seed=151, glow=(-.5, .3)); d = np.hypot(X + .55, Y - .35); p.paint(rgb('#f8d0b8') * (.75 + .4 * fbm(X * 2, Y * 2, 5))[..., None], smooth(.5, .47, d)); p.add(rgb('#ffa080') * (np.exp(-np.clip(d - .48, 0, 9) * 5) * .6)[..., None]); p.lay(model('bear', 1.35, (.24, -.16), rim='#ffb090', tint='#4a1c10', tintk=.95, light=1.25), halo='#a03018', halok=.3, shadow=.7); return p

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

@kinds(KN)
def _marrowcleave(w):
    p = Pic('#6a0c0c', '#100202', seed=155); p.add(streaks('#d04038', 45 + 90, 6, .7)); p.add(slash(BLOOD, (.1, -.1), 1.05, 60, 230, .26, k=.7)); _dread(p, w, 45, 1.12, ('runed_soulblade', 1.6), rim='#ff6050', tint='#b02c20', tintk=.5, shine=.9, light=1.15, halo='#ff2010', halok=.5, shadow=.8); drops(p, [(-.5, -.42, .12), (-.2, -.7, .1)]); return p

@icon
def blightstrike(): return runecrest(156, FEL, '#90d828', '#24500a', '#7a7a28', '#1c1c04', '#e8ff60')

@icon
def gravechill():
    p = Pic('#5a60a0', '#0c0e20', seed=160, streak=45); p.add(smoke('#c0c8e0', 5, k=.7)); m = stuff('#6a78e0', 1.2, 36, 'ice', dark='#181c60', edge=1.4, glow=.1); l = solid(shards([((.95, -.95, 0), (-.9, .9, .1), .44), ((.7, -.2, -.1), (.0, .85, .0), .2), ((.1, -.75, -.1), (-.85, -.05, .0), .2)], m, 5), '#e0e8ff'); p.lay(l, halo='#c0d0ff', halok=.8); c = np.abs(fbm(X * 2.4, Y * 2.4, 7, 4) - .5); p.add(rgb('#e0e8ff') * (np.exp(-c * 34) * l.a * .9)[..., None])
    for a, b, s in (((-.95, .3), (.4, -1.05), 3), ((-.2, 1.0), (1.05, -.3), 7)): p.add(bolt(a, b, '#a0b0ff', .03, s, .35, 3, .8))
    return p

@kinds(KN)
def _grimanswer(w):
    p = Pic('#1c9080', '#02201c', seed=159)
    for R in (.95, .7): r = np.hypot(X, Y); p.add(rgb('#50ffe0') * (np.exp(-((r - R + .05 * (fbm(X * 3, Y * 3, 3) - .5)) / .03) ** 2) * .7 + np.exp(-np.abs(r - R) / .08) * .25)[..., None])
    l = _dread(p, w, 45, 1.17, ('scalpel', 1.5), axe=('arced_war_axe', 1.6), rim='#a0ffd0', tint='#90b040', tintk=.75, halo='#30f0c0', halok=1.0); outline(p, l, '#a0fff0', 5, .8); q = _runes(45, {'sword': (.02, .02), 'axe': (.25, -.08)}.get(w, (.16, -.16))); p.add(rgb('#c0ff60') * (q * 1.2 + blur(q, .03))[..., None]); return p

@icon
def reap():
    p = Pic('#1c4a5c', '#020a10', seed=161); a0 = np.linspace(-.9, 5.0, 60); r0 = np.linspace(1.0, .24, 60); q = np.stack([.08 + r0 * np.cos(a0), -.08 + r0 * np.sin(a0) * .95], -1)
    for dr, c, w in ((0, '#70d8f0', .05), (.13, '#3088a8', .03), (-.12, '#50b0c8', .03)): d, t = _line(np.stack([.08 + (r0 + dr) * np.cos(a0), -.08 + (r0 + dr) * np.sin(a0) * .95], -1), (.5, 1.4)); d = d / t; p.add(rgb(c) * (np.exp(-(d / w) ** 2) * 1.1 + np.exp(-d / .1) * .25)[..., None])
    sk = solid(skull(stuff('#78c0d0', .4, 14, 'bone', dark='#04222e', edge=1.3), .6, '#c0ffff'), '#b0f8ff', zoom=.62, at=(-.02, .06), tilt=(-4, 34), spin=12); p.add(spirit(sk, FROST, 6, 1.5, 1.2, (.5, -.6), .8)); p.lay(sk, halo='#30a0c0', halok=.7, shadow=.5); return p

@icon
def throttle():
    p = Pic('#3aa0d0', '#062438', seed=162, size=1.3); p.lay(solid(brain(stuff('#d8a8d0', .8, 20, 'brush', dark='#3a4080', edge=1.2), stuff('#8080b0', .5, 16, dark='#202850')), '#c0f8ff', zoom=1.02, at=(0, .14)), halo='#60d0ff', halok=1.0)
    s = [((x, -1.2, .4), (x * .95, -.98 + h, .55), w) for x, h, w in ((-.92, .75, .15), (-.6, .4, .16), (-.25, .62, .15), (.1, .35, .16), (.45, .55, .15), (.85, .85, .16))]; p.lay(solid(shards(s, stuff('#90d8ff', 1.2, 36, 'ice', glow=.2, dark='#1c5a90')), '#f0fcff'), shadow=.5, halo='#80d8ff', halok=.4); r = np.hypot(X, Y - .1); p.add(rgb('#a0e8ff') * (np.exp(-((r - .98) / .06) ** 2) * .5)[..., None]); return p

@kinds(KN)
def _gravehunger(w):
    p = Pic('#4a0a0c', '#0a0202', seed=163); blood(p, splat(21, (.0, .2), -90, 1.2, 80, 130, 4)); _dread(p, w, 40, 1.08 if w == 'sword' else .95, ('runed_soulblade', 1.55), axe=('dark_edge', 1.6), rim='#ff8070', tint='#a8a8b0', tintk=.45, light=1.2, halo='#c01018', halok=.5); blood(p, splat(21, (-.3, .15), -90, .8, 40, 90, 4) * .95); drops(p, [(-.5, -.5, .13), (-.18, -.72, .12), (.12, -.55, .09)]); return p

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
def boneward():
    p = Pic('#6a3098', '#0e0418', seed=165); l = solid(cuirass(stuff('#4a4858', .8, 20, 'metal', dark='#08060e', edge=1.2), stuff('#6a6478', .9, 22, 'metal', dark='#181420')), '#d080ff', rimk=2.2, zoom=1.12, at=(0, -.04)); p.add(rgb('#b050f0') * (np.clip(blur(l.a, .07) * 1.6, 0, 1) * .9)[..., None]); p.lay(l, shadow=0); b = stuff('#d8d0dc', .4, 14, 'bone', dark='#3a2c48', edge=1.1)
    p.lay(solid(also(moved(bone(b, .4, .055), (0, -.14, 0), z=52), moved(bone(b, .4, .055), (0, -.14, 0), z=-52)), '#e0b0ff'), shadow=.8); p.lay(solid(skull(b, 0, '#e060ff'), '#e0b0ff', zoom=.42, at=(0, .2)), halo='#a040e0', halok=.5, shadow=.7); return p

@icon
def hoarblast():
    p = Pic('#1c80e8', '#04307a', seed=166, size=1.5); c = np.zeros((S, S)); D = np.full((S, S), 9.)
    for cx, cy, R, f, s in ((-.08, .38, .62, 1, 0), (.6, -.42, .5, 1, 2), (-.62, -.52, .46, -1, 4), (.85, .72, .36, -1, 1)):
        a = np.linspace(0, 11, 90); r = R * np.exp(-a * .2); q = np.stack([cx + f * r * np.cos(a + s), cy + r * np.sin(a + s)], -1); q = np.concatenate([[q[0] + (q[0] - q[2]) * 9], q]); d, t = _line(q, (1.5, .3)); D = np.minimum(D, d / t)
    n = fbm(X * 4, Y * 4, 5); p.add(ramp(np.clip(1.15 - D / .12 * .8 + (n - .5) * .7, 0, 1), *FROST) * 1.0); p.add(smoke('#80d0ff', 6, k=.5)); p.add(sparks('#ffffff', 24, 4, inner=.1, spread=1.1, size=.018)); return p

@icon
def runebreaker():
    p = Pic('#6a78b8', '#14182c', seed=167, size=1.3); q = dict(rim='#c0d8ff', shine=.9, light=1.1)
    for s in (1, -1): t = math.radians(45 * s); p.lay(model('icefall', 1.6, (.12 * s, -.12), 45 * s, s < 0, tint='#8090c8', tintk=.6, **q), shadow=.8)
    g = stuff('#c88830', .95, 20, 'metal', dark='#3a1c04', edge=1.2)
    def medal(q): a = np.arctan2(q[:, 1], q[:, 0]); r = np.hypot(q[:, 0], q[:, 1]); st = np.max([np.minimum(-(np.abs(q[:, 0]) + np.abs(q[:, 1]) - .82), 9), -(np.maximum(np.abs(q[:, 0]), np.abs(q[:, 1])) - .52)], 0); return [(np.maximum(-st * .7, np.abs(q[:, 2]) - .1 - .1 * np.clip(.8 - r, 0, 1)) * .8, g), (hoop(q, (0, 0, .17), .44, .05), GOLD)]
    p.lay(solid(medal, '#ffe0a0', zoom=.66), shadow=.8, halo='#ffb040', halok=.4); p.lay(solid(skull(BONE, 0), '#fff0c0', zoom=.27, at=(0, .02)), shadow=.8); return p

@icon
def plaguebolt(): return felskull(168, FEL, '#58b818', '#143c04', '#f0ff70')

@icon
def barrowlegion():
    p = Pic('#9a40e0', '#2a0850', seed=169, size=1.6); m = stuff('#c8b0d8', .35, 14, 'bone', dark='#3a1c58', edge=1.2); h = stuff('#b8a0d0', .2, 10, 'fur', dark='#3a2058')
    def dead(q): k = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], -1); s = skull(m, .25, '#201028')(q); hr = np.minimum.reduce([horn(k, [(x, .8, z), (x * 1.5 + .1, .4, z - .05), (x * 1.6 + .14, -.75, z)], .13, .03, 7) for x, z in ((.35, .1), (.48, -.1), (.42, -.35))]); return s + [(hr, h), (rod(q, (0, -.6, -.4), (0, -1.6, -.5), .4, .7), m)]
    for x, y, z, t, a in ((-.62, .5, .5, 20, 8), (.62, .56, .5, -10, -6), (.08, -.16, .98, 14, 5)): p.lay(solid(dead, '#f0c0ff', zoom=z, at=(x, y), tilt=(2, t), spin=a), halo='#7020c0', halok=.4, shadow=.8)
    return p

@icon
def creepingrot():
    p = Pic('#4aa030', '#0a2408', seed=157, size=1.2); p.add(smoke('#80e050', 4, k=1.0)); m = stuff('#8a9088', .6, 18, 'metal', dark='#182018', edge=1.2); p.lay(solid(hand(m, .9, .6, .8, cuff=stuff('#5a6858', .7, 18, 'metal', dark='#101810'), claws=stuff('#c8d0b8', .8, 20, 'metal')), '#a0ff70', zoom=.95, at=(.12, -.22), spin=34, tilt=(-8, 0)), halo='#60e030', halok=.9); drops(p, [(-.62, -.1, .13), (-.32, -.55, .12), (.6, .35, .1)], '#60c010', '#f0ffb0'); p.add(smoke('#90f050', 12, (0, -.6), .9, k=.7)); return p

@icon
def thrall():
    p = Pic('#1c3850', '#04080c', seed=158, glow=(0, .15), size=.9); d = np.hypot(X, Y - .16); m = smooth(.78, .75, d); p.paint((rgb('#c0d8e8') * (.45 + .75 * noise(X * 1.2, Y * 7, 6))[..., None]) * .95, m); p.add(rgb('#80d0f0') * (np.exp(-np.clip(d - .76, 0, 9) * 5) * (1 - m) * .5)[..., None])
    l = solid(hand(BLACK, 1.9, .45, .85, claws=BLACK), zoom=.92, at=(.0, -.22), spin=14); g = solid(ground(-.72)); u = Layer(l.col * 0, np.maximum(l.a, g.a)); p.add(rgb('#20e060') * (np.clip(blur(u.a, .06) * 1.6, 0, 1) * .75)[..., None]); outline(p, u, '#40ff80', 5, .7); p.lay(Layer(backlit(l, '#040806', '#30c868', .025, 1.3, .8).col + rgb('#0a1c10') * (g.a * (1 - l.a))[..., None], u.a), shadow=.4); return p
