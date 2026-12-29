"""Grey junk's pictures (Steve 2026-12-28: "Do a census of wow junk and match ours - both item types and their icons"): one for each of
WoW's icons its junk wears, by the icon's own name without `inv_`, showing the same thing in the same colours, painted our way. Which item
wears which: scripts/junk/ (the census: docs/junk.md). WoW's own, to set beside: wow.zamimg.com/images/wow/icons/large/<name>.jpg."""
import abilities
from abilities import *
from kit import _line, _zig

JUNKS = {}
ALL = [(-1.4, -1.4), (-1.4, 1.4), (1.4, 1.4), (1.4, -1.4)]
_noise = noise
def noise(x, y, seed=0): return _noise(np.atleast_1d(x), np.atleast_1d(y), seed)
def junk(*names):
    """The picture (or, for several, a maker of each) by WoW's icon's name."""
    def put(f): JUNKS.update({names[0]: f} if len(names) == 1 else {n: (lambda n=n: f(n)) for n in names}); return f
    return put
_J = lambda c, s=.3, g='brush', t=14, **k: stuff(c, s, t, g, **k)
def show(f, hot='#3c3f48', dark='#101116', z=.92, at=(0, 0), spin=0, tilt=(0, 14), rim='#e4dccc', halo='#8a8880', halok=.35, seed=0, shadow=.85, p=None, **k):
    """A thing by itself on a dim ground."""
    p = p or Pic(hot, dark, seed=900 + seed); p.lay(solid(f, rim, zoom=z, at=at, spin=spin, tilt=tilt, **k), shadow=shadow, halo=halo, halok=halok); return p
def two(d, m, a, b):
    """One skin in two colours: `b` where `m`."""
    return [(np.where(m, d + 9, d), a), (np.where(m, d, d + 9), b)]
def tube(q, pts, r, n=20, k=.02):
    """A cord or gut along these points, `r` thick (or a thickness for each of its length, 0 to 1)."""
    c = curve(pts, n); r = r if callable(r) else (lambda t, r=r: r); d = None
    for i in range(n - 1): e = rod(q, c[i], c[i + 1], r(i / (n - 1)), r((i + 1) / (n - 1))); d = e if d is None else join(d, e, k)
    return d
def bend(q, pts, n=30):
    """How far each spot is from a curve through the air, how far along it (0 to 1) and which way round."""
    c = curve(pts, n); d = np.full(len(q), 99., np.float32); t = np.zeros(len(q), np.float32); o = np.zeros_like(q)
    for i in range(n - 1):
        e = c[i + 1] - c[i]; w = q - c[i]; u = np.clip(w @ e / max(1e-9, e @ e), 0, 1); v = w - u[:, None] * e; m = length(v); k = m < d; d = np.where(k, m, d); t = np.where(k, (i + u) / (n - 1), t); o = np.where(k[:, None], v, o)
    e = c[-1] - c[0]; s = np.cross(e, V(0, 0, 1)); s = s / max(1e-6, length(s)); return d, t, np.arctan2(o[:, 2], o @ s)
def fang(q, pts, r0, r1=.01, power=.8, lines=.02, seed=3, ring=0, fork=3.5):
    """A smooth tusk, tooth or claw along a curve, streaked along its length (`ring`ed across it if it's a horn)."""
    d, t, a = bend(q, pts); r = r1 + (r0 - r1) * (1 - t) ** power; return (d - r + lines * noise(a * fork, t * 2.2, seed) * (1 - .6 * t) + (ring and .02 * np.sin(t * ring) ** 4)) * .75
def snake(q, pts, r, lines=0, seed=3):
    """A cord, gut or limb along a curve, `r(t)` thick."""
    d, t, a = bend(q, pts); return (d - (r(t) if callable(r) else r) + lines * noise(a * 3, t * 5, seed)) * .75
def along(q, pts, n=40):
    """How far each spot is from a curve in the picture's plane, how far along it, and which side."""
    c = curve(pts, n)[:, :2]; d = np.full(len(q), 9., np.float32); t = np.zeros(len(q), np.float32); s = np.ones(len(q), np.float32)
    for i in range(n - 1):
        a, e = c[i], c[i + 1] - c[i]; u = np.clip(((q[:, 0] - a[0]) * e[0] + (q[:, 1] - a[1]) * e[1]) / max(1e-9, e @ e), 0, 1); x, y = q[:, 0] - a[0] - e[0] * u, q[:, 1] - a[1] - e[1] * u
        m = np.hypot(x, y); w = m < d; d = np.where(w, m, d); t = np.where(w, (i + u) / (n - 1), t); s = np.where(w, np.sign(e[0] * y - e[1] * x), s)
    return d, t, s
def skin(c, h, a=None, amp=.5, shine=.25, tight=16, rim=None, soft=1.0):
    """A flat thing (hide, cloth, leaf) painted from its colours `c` and how high each spot stands, `h`, lit as `solid` lights."""
    a = np.ones((S, S), np.float32) if a is None else a; h = ndi.gaussian_filter(h, soft); gy, gx = np.gradient(h, 2 / S); N = np.stack([-gx * amp, gy * amp, np.ones_like(gx)], -1); N /= length(N)[..., None]
    L = V(-.55, .62, .62); L /= length(L); H = L + V(0, 0, 1); H /= length(H); f = N @ L; d = smooth(-.15, 1.0, f); d = .5 * d + .5 * smooth(.3, .65, d)
    v = c * (rgb('#fff0d8') * (1.15 * d)[..., None] + rgb('#5a70b0') * .16) + (shine * np.clip(N @ H, 0, 1) ** tight)[..., None] * (.35 + c)
    if rim: v = v + rgb(rim) * (np.clip(a - ndi.gaussian_filter(a, 5), 0, 1) * np.clip(-gx * amp * .5 + .5, 0, 1))[..., None]
    return Layer(v * a[..., None], a)
def full(c): return np.broadcast_to(rgb(c), (S, S, 3)).astype(np.float32)
def mix(a, b, m): m = np.clip(m, 0, 1)[..., None]; return a * (1 - m) + b * m
def outlined(d, soft=.012): return smooth(-soft, soft, d)
def soft(pts, n=48):
    """An outline's corners rounded off."""
    k = len(pts); P = np.array(pts, float); t = np.linspace(0, k, n, endpoint=False); i = t.astype(int); u = (t - i)[:, None]; a, b, c, d = (P[(i + j) % k] for j in (-1, 0, 1, 2)); return [tuple(q) for q in .5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3)]
def flat(pts): return -poly(np.stack([X.ravel(), Y.ravel(), 0 * X.ravel()], -1), pts).reshape(S, S)  # (how far inside an outline)
def bubble(p, x, y, r, col, k=1.0):
    d = np.hypot(X - x, Y - y) / r; m = smooth(1.02, .95, d); lit = np.clip(.5 + ((Y - y) - (X - x)) / r * .35, 0, 1)
    p.paint(ramp(np.clip(.18 + .5 * lit + .3 * d ** 4, 0, 1), (0, '#041004'), (.45, col), (1, '#f0ffd0')) * k, m); p.add(rgb('#ffffff') * (np.exp(-(((X - x + .35 * r) / (.2 * r)) ** 2 + ((Y - y - .42 * r) / (.13 * r)) ** 2)) * .9)[..., None]); p.add(rgb(col) * (np.exp(-((d - 1) / .12) ** 2) * .35)[..., None])

# ---- bones, tusks, teeth, skulls ----

IVORY = _J('#dccba0', .55, 'bone', dark='#6a5230', edge=.9); PALE = _J('#e0dcd0', .6, 'bone', dark='#5c5660', edge=.9); OLDBONE = _J('#d6c69c', .4, 'bone', dark='#54452c', edge=.9)
MARROW = _J('#8a3a24', .3, 'stone', dark='#30100a'); GORE = _J('#8c1410', .9, 'brush', dark='#300404')

@junk('misc_bone_01')
def bone1():
    def f(q):
        d = snake(q, [(-.62, -.56, 0), (-.1, -.1, .02), (.72, .72, 0)], lambda t: .2 - .1 * np.sin(np.clip(t * 1.1, 0, 1) * np.pi), .02); d = join(d, ball(q, (-.86, -.42, .02), (.3, .22, .24)), .2); d = join(d, ball(q, (-.46, -.86, .1), (.27, .3, .27)), .18); d = join(d, ball(q, (.7, .94, 0), (.19, .17, .19)), .14); d = join(d, ball(q, (.94, .7, 0), (.17, .19, .19)), .14)
        return [(d + .012 * fbm(q[:, 0] * 8, q[:, 1] * 8, 5), OLDBONE)]
    return show(f, z=.96)
@junk('misc_bone_02')
def ribs():
    def f(q):
        sp = [(-1.05, -.72, 0), (-.5, -.42, .05), (.1, -.3, .05), (.8, -.42, 0)]; d = tube(q, sp, .1); r = None
        for i, (x, h) in enumerate(((-.62, 1.0), (-.28, 1.12), (.06, 1.06), (.4, .92))):
            for s in (-1, 1):
                e = horn(q, [(x, -.4, .05), (x - .22, -.12 + .1 * h, s * .34), (x - .06, .38 * h, s * .5), (x + .36, .56 * h, s * .34)], .085, .03, 12); r = e if r is None else np.minimum(r, e)
        k = None
        for i in range(9): t = i / 8; c = curve(sp, 9)[i]; e = ball(q, tuple(c), (.085, .16, .15)); k = e if k is None else np.minimum(k, e)
        return [(join(d, k, .04), OLDBONE), (r, IVORY)]
    return show(f, z=.9, at=(.06, .06), spin=14, tilt=(12, 26))
@junk('misc_bone_03')
def spine():
    def f(q):
        c = curve([(.8, .94, 0), (.24, .46, .06), (.1, -.24, .06), (-.62, -.98, 0)], 7); d = None
        for i, a in enumerate(c):
            u = c[min(i + 1, 6)] - c[max(i - 1, 0)]; e = rot(q - V(*a), z=math.degrees(math.atan2(u[1], u[0]))); b = join(ball(e, (0, 0, 0), (.24, .25, .24)), np.minimum(ball(e, (-.17, 0, 0), (.09, .34, .3)), ball(e, (.17, 0, 0), (.09, .34, .3))), .08)
            for s, L in ((1, .62), (-1, .5)): b = join(b, fang(e, [(0, s * .22, .05), (.05, s * L * .85, .1), (.16, s * L, .05)], .13, .03, lines=0), .08)
            b = join(b, ball(e, (.02, .05, .3), (.2, .1, .16)), .08); d = b if d is None else np.minimum(d, b)
        return [(d + .02 * fbm(q[:, 0] * 6, q[:, 1] * 6, 5), OLDBONE)]
    return show(f, z=.92, tilt=(6, 10))
@junk('misc_bone_04')
def tusk4():
    def f(q): c = [(-.94, .42, 0), (-.8, -.3, .02), (-.2, -.78, .1), (.6, -.6, .14), (.92, .1, .08), (.5, .72, 0), (-.1, .66, -.05), (-.24, .3, 0), (.02, .1, .05)]; return [(fang(q, c, .33, .012, .75, .035), _J('#e2c08c', .8, 'bone', dark='#6a3414', edge=.9))]
    return show(f, z=.96, tilt=(0, 8))
@junk('misc_bone_05')
def tusk5():
    def f(q): return [(fang(q, [(-.6, .92, 0), (-.8, .2, .08), (-.5, -.62, .14), (.24, -.86, .1), (.84, -.34, 0), (.62, .52, -.05)], .3, .012, .7, .05), PALE), (ball(q, (-.6, 1.0, 0), (.27, .1, .26)), _J('#6a3030', .5, 'stone', dark='#200808'))]
    return show(f, z=.98, tilt=(0, 8))
@junk('misc_bone_06')
def tusk6():
    def f(q):
        d = fang(q, [(.86, .74, 0), (.2, .62, .08), (-.46, .1, .12), (-.72, -.9, .02)], .34, .012, .7, .05); b = noise(q[:, 0] * 4 + q[:, 1] * 3, (q[:, 1] - q[:, 0] * .4) * 12, 6); return two(d, (q[:, 0] > .45 - b * .9) & (b > .42), _J('#ddd2ac', .8, 'bone', dark='#58502c', edge=.9), GORE)
    return show(f, z=.98)
@junk('misc_bone_07')
def tusks7():
    def f(q):
        d = np.minimum.reduce([fang(q, [(-.98, .86, -.1), (-.1, .72, .05), (.56, .2, .12), (.8, -.8, .05)][::-1], .36, .012, .6, .05), fang(q, [(-.26, -.86, .1), (-.3, -.3, .2), (-.4, .3, .12)], .25, .01, .7, .04), fang(q, [(.2, -1, .1), (.1, -.6, .2), (.0, -.2, .12)], .2, .01), fang(q, [(-.82, -.92, .0), (-.78, -.6, .1), (-.92, -.2, .05)], .2, .01)])
        n = noise(q[:, 0] * 9, q[:, 1] * 3, 8); return two(d, (n + .35 * np.clip(-q[:, 1] - .3, -1, 1) > .52), IVORY, GORE)
    return show(f, z=.94, hot='#4a2420', dark='#140808')
@junk('misc_bone_08')
def shark8():
    def f(q):
        x, y, z = q.T; root = join(snake(q, [(-.3, .9, 0), (-.12, .5, .12), (-.3, .06, .16), (-.78, -.4, .04), (-.86, -.66, 0)], lambda t: .2 + .1 * np.sin(t * np.pi), .06), ball(q, (.3, .74, 0), (.26, .13, .14)), .12); n = fbm(x * 5, y * 5, 4)
        e = rot(q - V(.24, -.16, .1), z=48); w = .5 * np.clip((e[:, 1] + 1.2) / 1.5, 0, 1) ** .8; t = np.maximum(length(np.stack([e[:, 0] / np.maximum(w, .01), e[:, 2] / (.24 * np.maximum(w, .02) / .5)], -1)) - 1, 0) * 0 + (np.hypot(e[:, 0], e[:, 2] * 2) - w) * .5; t = np.maximum(t, e[:, 1] - .34)
        return two(root, n > .52, _J('#cfc4b4', .5, 'bone', dark='#58443c'), GORE) + [(t, _J('#efe2c0', .9, 'bone', dark='#7a5428', edge=1.1))]
    return show(f, z=.96, hot='#4a201a', dark='#140706', tilt=(0, 6))
@junk('misc_bone_09')
def jaw9():
    def f(q):
        c = [(-1.08, .46, -.05), (-.5, .36, .1), (.1, .52, .14), (.62, 1.06, -.05)]; g = snake(q, c, lambda t: .24 + .03 * np.sin(t * 19), .05); k = curve(c, 50); t = None
        for u, L, r in ((.08, .5, .15), (.27, .72, .17), (.46, 1.05, .23), (.68, .6, .15), (.9, .85, .2)):
            a = k[int(u * 49)]; e = fang(q, [(a[0], a[1] - .06, .1), (a[0] + .02, a[1] - L * .6, .24), (a[0] + .1, a[1] - L, .1)], r, .008, .7, .03); t = e if t is None else np.minimum(t, e)
        lo = np.minimum.reduce([fang(q, [(x, -1.1, 0), (x + .02, -.75, .12), (x - .06, -1.05 + L, .1)], .2, .008, .7, .03) for x, L in ((-.74, .6), (-.26, .42), (.42, .55), (.86, .9))]); t = np.minimum(t, lo); n = noise(q[:, 0] * 8, q[:, 1] * 3, 9); return two(g, fbm(q[:, 0] * 5, q[:, 1] * 5, 2) > .55, _J('#c87a5c', .8, 'stone', dark='#4a0e0a'), GORE) + two(t, n > .72, _J('#f0e2be', .9, 'bone', dark='#8a4a28', edge=1), GORE)
    return show(f, z=.98, hot='#4a1610', dark='#140403', tilt=(4, 10))
@junk('misc_bone_10')
def bone10():
    def f(q):
        d = tube(q, [(-.1, .4, 0), (-.02, -.05, .02), (-.16, -.4, .02), (-.2, -.7, 0)], lambda t: .27 - .14 * math.sin(t * math.pi)); d = join(d, ball(q, (-.3, .72, 0), (.25, .24, .26)), .14); d = join(d, ball(q, (.22, .7, .03), (.29, .26, .28)), .14); d = join(d, ball(q, (-.5, -.68, 0), (.24, .22, .24)), .16); d = join(d, ball(q, (.08, -.86, .03), (.24, .18, .22)), .14); return [(d + .014 * fbm(q[:, 0] * 7, q[:, 1] * 7, 6), IVORY)]
    return show(f, z=.96, spin=-6)
@junk('misc_bone_humanskull_01')
def manskull(): return show(skull(_J('#d2c8ae', .3, 'bone', dark='#4a4030', edge=.9), .06), z=1.14, at=(.0, .1), tilt=(4, 30), spin=-4)
@junk('misc_bone_orcskull_01')
def orcskull():
    m = _J('#c4b890', .3, 'bone', dark='#403820', edge=.9)
    def f(q):
        a = skull(m, .25)(q); d = a[0][0]
        t = np.minimum(*[horn(q, [(s * .26, -.78, .44), (s * .36, -.54, .62), (s * .34, -.22, .6)], .095, .01, 7) for s in (-1, 1)]); br = join(d, rod(q, (-.4, .22, .46), (.4, .22, .46), .13), .1); c = np.abs(q[:, 0] - .25 - .08 * np.sin(q[:, 1] * 14)) < .022
        return [(np.where(c & (q[:, 1] > .32) & (q[:, 2] > 0), br + .04, br), m), a[1], (t, IVORY)]
    return show(f, z=1.04, at=(.0, .1), tilt=(4, -32), spin=4)
@junk('misc_bone_taurenskull_01')
def bullskull():
    m = _J('#d4cbb2', .35, 'bone', dark='#443a2c', edge=.9)
    def f(q):
        x, y, z = q.T; d = join(ball(q, (0, .42, -.1), (.52, .42, .46)), rod(q, (0, .25, .1), (0, -.62, .22), .3, .2), .16); d = join(d, ball(q, (0, -.72, .22), (.26, .17, .2)), .1)
        for s in (-1, 1): d = cut(d, ball(q, (s * .33, .2, .3), (.15, .17, .3)), .04); d = cut(d, ball(q, (s * .1, -.7, .44), (.075, .14, .14)), .03); d = join(d, rod(q, (s * .3, .48, .26), (s * .5, .34, .2), .1), .08)
        h = np.minimum(*[fang(q, [(s * .42, .56, -.1), (s * .86, .66, -.05), (s * 1.02, 1.05, .1)], .19, .015, ring=26) for s in (-1, 1)]); return [(d, m), (h, _J('#6a5c4c', .5, 'bone', dark='#1c1612'))]
    return show(f, z=1.0, at=(-.02, -.08), spin=-20, tilt=(6, 34))
@junk('misc_birdbeck_01')
def beak1():
    def f(q):
        u = fang(q, [(.62, .3, 0), (.1, .58, .05), (-.5, .52, .08), (-.92, -.16, .02)], .42, .015, .62, .02); l = fang(q, [(.86, -.62, 0), (.2, -.84, .06), (-.42, -.72, .06), (-.9, -.26, 0)], .24, .012, .5, .02); l = np.maximum(l, -(np.hypot(q[:, 0] - .1, (q[:, 1] + .3) * 1.25) - .52)); n = ball(q, (.12, .56, .4), (.12, .05, .12))
        b = np.minimum.reduce([hoop(rot(q - V(.6 + i * .15, .26 - i * .07, 0), y=78, z=10), (0, 0, 0), .36 + .03 * i, .1) for i in range(3)]); return [(cut(u, n, .02), _J('#dca074', .8, 'bone', dark='#5a2814')), (l, _J('#d87038', .9, 'brush', dark='#601a08')), (b, _J('#3c9cac', .8, 'brush', dark='#0c3038'))]
    return show(f, z=.96, tilt=(0, 6), at=(-.02, 0))
@junk('misc_birdbeck_02')
def beak2():
    def f(q):
        u = fang(q, [(.94, .36, 0), (.2, .62, .06), (-.42, .5, .1), (-.98, .0, .02)], .46, .012, .6, .02); u = np.maximum(u, -(q[:, 1] - .2 + .3 * (q[:, 0] - .3) ** 2)); l = fang(q, [(1.0, -.1, 0), (.7, -.52, .06), (.2, -.8, .08), (-.6, -.86, 0)], .46, .012, .6, .02); l = np.maximum(l, (q @ V(-.45, .9, 0)) + .32)
        inn = np.maximum(ball(q, (.44, -.0, -.05), (.74, .3, .2)), -9 + 0 * q[:, 0]); return [(u, _J('#dc9c34', 1.0, 'brush', dark='#6a2c08', edge=1)), (l, _J('#e0ac64', .8, 'brush', dark='#7a3014', edge=1)), (inn, _J('#6a3a58', .6, dark='#1c0814'))]
    return show(f, z=.98, tilt=(0, 6))
# ---- feathers ----

def quill(col, dark, tip=None, kind='plume', lean=45, seed=1, bands=None, eye=None):
    """One feather, its point up and leaning to `lean`: `plume` split and ragged, `band` broad and barred."""
    p = Pic('#2e3036', '#0c0c10', seed=950 + seed); g = np.random.default_rng(seed); x, y = turn(X, Y, lean - 90); x, y = x / 1.12, y / 1.12; x = x - .06 * (1 - y * y) + .02
    t = np.clip((y + .8) / 1.72, 0, 1); s = np.sign(x); ax = np.abs(x); v = y - ax * 1.15; f = .5 * noise(v * 11, s * 5 + 3 + ax * 2, seed) + .5 * noise(v * 30, s * 5 + 3, seed + 1)
    w = .3 * np.sin(np.clip(t * .94 + .04, 0, 1) ** .75 * math.pi) ** .6 if kind == 'plume' else .33 * np.clip(1 - np.abs(2 * t - 1) ** 5, 0, 1) ** .55 * (.8 + .2 * t); gap = 0
    if kind == 'plume':
        for i in range(8): a = -.6 + 1.3 * i / 8 + g.uniform(-.07, .07); sd = 1 if i % 2 else -1; gap = np.maximum(gap, (s == sd) * smooth(.1, .3, ax) * smooth(.05, 0, np.abs(v - a + (ax - .1) * .3)) * .3)
    a = outlined(w * (1 - (.3 if kind == 'plume' else .1) * f) - ax - gap, .016) * smooth(-.82, -.76, y)
    c = mix(full(dark), full(col), .35 + .75 * f - .5 * (ax / np.maximum(w, .05)) ** 3 * (kind == 'plume'))
    if tip: c = mix(c, full(tip) * (.7 + .4 * f)[..., None], (np.clip(np.sin(v * 14) * 3, 0, 1) * smooth(.1, .3, y) if kind == 'plume' else smooth(.62, .68, y - .1 * ax + .06 * f)))
    if bands: c = mix(c, full(bands) * (.7 + .5 * f)[..., None], smooth(.1, .5, np.sin(y * 9.5 - ax * 2 + .3)) * (y < .62)); c = mix(c, full('#dcdce2'), smooth(-.4, -.62, y + .1 * f))
    p.lay(skin(c, .09 * np.clip(1 - ax / .4, 0, 1) - .05 * s * x + .03 * f, a, 1.2, .25, 12, soft=1.4), shadow=.9, halo=col, halok=.3)
    if kind == 'plume':
        th = np.arctan2(y + .7, x); r = np.hypot(x, y + .7); n = noise(np.cos(th) * 3.4 + 9, np.sin(th) * 3.4 + 4, seed + 5); q = np.abs(np.sin(th * 13 + r * 9)); p.paint(full('#e4dfd2') * (.4 + .5 * q + .25 * (Y - X))[..., None], smooth(.03, -.03, r - .06 - .2 * n * (.55 + .45 * q)))
    r = np.clip(1.5 - np.abs(x) / (.03 - .02 * t), 0, 1) * (y > -1.2) * (y < .86); p.paint(full('#ece6d8') * (.5 + .6 * (x < 0))[..., None], r); return p
def plume(cols, tip, eye, seed):
    """A peacock's sort of plume: long curling barbs off a shaft, and an eye at the lower left."""
    p = Pic('#2a2c34', '#0a0a0e', seed=960 + seed); g = np.random.default_rng(seed); p.add(flare(cols[1], (0, 0), 1.0, .25)); u, n = V(.7, .71)[:2], V(-.71, .7)[:2]; B = []
    for i in range(19):
        for s in (1, -1):
            t = -.7 + 1.62 * i / 18; L = (.72 - .42 * abs(t + .2)) * g.uniform(.85, 1.1); a = u * t; fr = g.uniform(.5, 1.0) if t < .4 else -g.uniform(.1, .6); B.append((t, np.array([a, a + n * s * L * .4 + u * .03, a + n * s * L * .8 - u * L * .2 * fr, a + n * s * L * .95 - u * L * .7 * fr]), cols[(i // 2 + (s > 0)) % len(cols)] if t < .5 else tip))
    for t, c, k in sorted(B, key=lambda b: -b[0]):
        c = curve(np.c_[c, np.zeros(4)], 14)[:, :2]; W = .075 if t < .4 else .04
        for m in range(4):
            o = np.linspace(0, 1, 14)[:, None] ** 1.2 * (m - 1.5) * W * .55 * np.array([[u[0], u[1]]]); d, w = _line((c + o)[:14 - (m * 3) % 4], (1.0, .15)); e = d / (W * .42 * w + .003); a = smooth(1.15, .7, e); p.dim(blur(a, .012), .3); p.paint(full(k) * (.6 + .5 * m / 3 + .3 * noise((X - Y) * 9, X + Y, i))[..., None], a)
    d, _ = _line(np.array([(-1.0, -1.0), (0, .02), (.98, 1.0)])); p.paint(full('#dcd8e0'), np.clip(1.5 - d / .02, 0, 1)); d = np.hypot(X + .52, Y + .52) / .27; p.dim(smooth(1.35, .9, d), .8); p.paint(full(eye) * (.8 + .4 * (Y - X))[..., None], smooth(.22, .08, np.abs(d - .78))); p.paint(full('#08080e'), smooth(.66, .55, d)); p.paint(full(eye), smooth(.36, .26, d) * .8); return p
@junk('feather_01')
def feather1(): return quill('#8a8a88', '#2c2c30', '#e8e8e8', seed=1)
@junk('feather_02')
def feather2(): return quill('#55564e', '#1a1c1a', lean=135, seed=2)
@junk('feather_03')
def feather3(): return quill('#8c8c90', '#3a3a40', '#f0f0f0', 'band', seed=3, bands='#26262c')
@junk('feather_04')
def feather4(): return plume(('#4a4a52', '#b8b8c0', '#80808a'), '#dcdce2', '#a8a8b0', 4)
@junk('feather_05')
def feather5(): return quill('#a86032', '#34160a', '#e4d4b8', seed=5)
@junk('feather_07')
def feather7(): return quill('#9c2880', '#340828', '#e0c8d0', seed=6)
@junk('feather_08')
def feather8(): return quill('#3a3ad0', '#0c0c48', lean=135, seed=7)
@junk('feather_10')
def feather10(): return quill('#a06a4c', '#4a2a1c', '#f0ece4', 'band', seed=8, bands='#3a1e14')
@junk('feather_13')
def feather13(): return plume(('#4038a8', '#a468e8', '#7a50d0', '#a8b4f0'), '#e0d4f0', '#5868ff', 9)
@junk('feather_15')
def feather15(): return quill('#c81826', '#280408', lean=135, seed=10)
@junk('feather_16')
def feather16(): return quill('#e03022', '#7a0c0c', '#f4f0ec', 'band', seed=11, bands='#3c0a0c')
@junk('spell_magic_featherfall')
def feathersoft():
    p = Pic('#4a2a8a', '#180a3c', seed=960); g = np.random.default_rng(4); c = curve([(-.92, .02, 0), (-.5, -.3, 0), (.0, -.34, 0), (.42, -.08, 0), (.62, .4, 0), (.6, .92, 0)], 60)[:, :2]; p.add(flare('#ff8a50', (-.1, -.1), .9, .5))
    for i in sorted(range(120), key=lambda i: -(i % 60)):
        k = i % 60; s = 1 if i < 60 else -1; t = k / 59; e = c[min(k + 1, 59)] - c[max(k - 1, 0)]; e = e / np.hypot(*e); n = V(-e[1], e[0])[:2] * s; L = (.42 * math.sin(min(1, t * 1.05 + .1) * math.pi) ** .6 if t < .85 else .24) * g.uniform(.85, 1.15) * (1.1 if s < 0 else .85); a = c[k]; q = np.array([a, a + n * L * .6 + e * L * .15, a + n * L + e * L * (.5 if t < .7 else g.uniform(-.2, .9))])
        d, w = _line(q, (1, .3)); m = smooth(1.2, .5, d / (.032 * w)); h = mix(full('#ff7a48'), full('#ffe890'), smooth(.35, .7, t) * np.ones_like(X)); h = mix(h, full('#fffaf0'), smooth(.72, .9, t) * np.ones_like(X)); p.dim(blur(m, .015), .25); p.paint(h * (g.uniform(.7, 1.1) + .25 * (Y - a[1]) / .4)[..., None], m)
    d, _ = _line(c); p.paint(full('#fff4dc'), np.clip(1.5 - d / .016, 0, 1) * .8); return p
# ---- stone ----

def rubble(m, r=.86, seed=5, n=16, k=(1, 1, 1), rough=.09, at=(0, 0, 0), crack=.03):
    """A broken stone: flat faces, rounded where they meet, pitted, split and uneven."""
    g = np.random.default_rng(seed); A = g.normal(size=(n, 3)); A[:, 2] = np.abs(A[:, 2]) * .9 + .1; A /= np.linalg.norm(A, axis=1)[:, None]; h = r * g.uniform(.72, .97, n)
    def parts(q):
        e = (q - V(*at)) / V(*k); d = length(e) - r
        for a, b in zip(A.astype(np.float32), h): d = -join(-d, -(e @ a - b), .07)
        x, y, z = e.T; f = fbm(x * 2.2 + z, y * 2.2 - z, seed, 5); c = np.abs(fbm(x * 1.5 + 3, y * 1.5 + z, seed + 9, 3) - .5); return [((d - rough * (f - .5) * 1.6 + crack * smooth(.03, .0, c)) * min(k) * .7, m)]
    return parts
def stone(col, dark, seed, n=14, r=.92, k=(1.05, .9), spin=0, grain=1.0, under='#5a70b0', rough=.1, **o):
    return show(rubble(_J(col, .15, 'stone', dark=dark, edge=.7, amount=grain * .7), r, seed, n, (*k, 1), rough), z=1.04, spin=spin, tilt=(6, 10), under=under, seed=seed, rimk=.5, **o)
@junk('stone_06')
def stone6(): return stone('#a29894', '#3a3432', 6, 12, k=(.86, 1.0), spin=24)
@junk('stone_07')
def stone7():
    m = _J('#8c8c84', .25, 'stone', dark='#2c2c2a', edge=1.2)
    def f(q): e = rot(q, x=24, y=-32, z=-28); n = fbm(e[:, 0] * 2 + e[:, 2], e[:, 1] * 2 + e[:, 2], 7, 5); d = box(e, (0, 0, 0), (.42, 1.0, .4), .08); d = cut(d, box(e, (.42, -.5, .35), (.3, .4, .3), .03), .05); d = cut(d, box(e, (-.4, .7, .4), (.16, .3, .2), .03), .05); return [((d - .1 * (n - .5)) * .8, m)]
    return show(f, z=1.0, tilt=(0, 0), rimk=.5)
@junk('stone_08')
def stone8(): return stone('#7e93a4', '#26323e', 28, 18, k=(1.04, .92), grain=.7)
@junk('stone_10')
def stone10(): return stone('#a8a8a8', '#38383c', 17, 13, k=(1.05, .84), spin=10)
@junk('stone_13')
def stone13(): return stone('#9a9a96', '#303034', 41, 9, k=(1.16, .84), spin=-14)
@junk('stone_14')
def stone14(): return stone('#98a4b4', '#2c3a54', 23, 10, k=(.98, .92), grain=.6)
@junk('ore_copper_01')
def copper(): return show(lambda q, m=_J('#d8862c', .9, 'stone', dark='#6a1c04', edge=.7): [(np.minimum(rubble(m, .95, 12, 10, (1.02, .8, 1), .07, (.08, .1, 0), .02)(q)[0][0], ball(q, (-.66, -.8, .1), (.24, .2, .2)) + .03 * fbm(q[:, 0] * 8, q[:, 1] * 8, 3)), m)], hot='#503018', dark='#140a06', halo='#c07020', halok=.4)
@junk('misc_stonetablet_02')
def slab():
    m = _J('#808088', .35, 'stone', dark='#1c1c20', edge=.8)
    def f(q):
        e = rot(q, x=8, y=32, z=6); d = box(e, (0, 0, 0), (.56, .96, .22), .04); g = np.abs(box(e * V(1, 1, 0), (0, 0, 0), (.4, .72, 9), .02)); d = d + 0 * g; c = np.abs(e[:, 1] + .32 + .12 * np.sin(e[:, 0] * 7) + .3 * e[:, 0]) - .012; d = np.maximum(d, -np.maximum(c, .1 - e[:, 2])); return [(np.maximum(np.maximum(d, -ball(e, (.55, .9, .1), .2)), -ball(e, (-.56, .5, .1), (.14, .3, .4))) - .05 * fbm(e[:, 0] * 6, e[:, 1] * 6, 5), m)]
    return show(f, z=.98, tilt=(0, 0))
def _tablet(face, rimc, dark, inlay, under):
    def f(q):
        e = rot(q, x=-44, z=-34); d = box(e, (0, 0, 0), (.56, 1.0, .26), .03) - .02 * fbm(e[:, 0] * 5, e[:, 1] * 5, 4); fr = np.maximum(d - .02, -np.maximum(box(e * V(1, 1, 0), (0, 0, 0), (.44, .86, 9), .02), -9 + 0 * q[:, 0])); x, y, z = e.T; g = np.full(len(q), 9., np.float32)
        for s, y0 in ((1, .52), (-1, .0), (1, -.52)): g = np.minimum(g, np.abs(np.hypot(x - .05 * s, y - y0) - .16) - .035 + .3 * np.clip(s * (x - .1), 0, 1)); g = np.minimum(g, np.maximum(np.abs(y - y0 - s * (x * .8)) - .03, np.abs(x) - .22))
        gl = np.maximum(g * .8, np.abs(z - .26) - .04); return [(d, face), (np.maximum(fr, .1 - z), rimc), (gl, inlay)]
    return show(f, z=.98, tilt=(0, 0), under=under)
@junk('misc_stonetablet_03')
def tablet3(): return _tablet(_J('#c4bcae', .3, 'stone', dark='#40382e', edge=1), _J('#c89a4c', .8, 'metal', dark='#4a3008'), '#4a3008', _J('#8a5c1c', .7, 'metal', dark='#2c1a04'), '#806040')
@junk('misc_stonetablet_10')
def tablet10(): return _tablet(_J('#8cc4a8', .5, 'stone', dark='#1c4038', edge=1), _J('#5c9a84', .7, 'stone', dark='#103028'), '#103028', _J('#2c6a62', .6, 'stone', dark='#082420'), '#3a80a0')
def _runestone(m, glow, hot, dark, halo, strokes, seed):
    b = rubble(m, .96, seed, 14, (.92, 1.02, 1), .09)
    p = show(lambda q: b(q), hot, dark, z=.96, halo=halo, halok=.5, tilt=(6, 10)); g = np.zeros((S, S))
    for a, c in strokes: d, _ = _line(np.array([a, c], float)); g = np.maximum(g, np.clip(1.35 - d / .06, 0, 1))
    n = fbm(X * 6, Y * 6, seed); p.dim(blur(g, .03), .8); p.paint(full(glow) * (.8 + .7 * n)[..., None], g); p.add(rgb(glow) * (blur(g, .09) * .8)[..., None]); return p
@junk('misc_rune_02')
def rune2(): return _runestone(_J('#d0d4cc', .3, 'stone', dark='#4a4a3c', edge=1.1), '#b8f020', '#34362a', '#0c0d08', '#90b030', (((-.16, .52), (-.46, -.4)), ((-.46, -.4), (-.66, .06)), ((-.16, .52), (.5, .5)), ((-.2, .28), (.02, -.08)), ((.02, -.02), (.4, .12)), ((.4, .12), (.3, .3))), 14)
@junk('misc_rune_10')
def rune10(): return _runestone(_J('#5838c0', .7, 'stone', dark='#180c58', edge=1.2), '#58d0ff', '#241c58', '#080618', '#5060ff', (((-.1, .62), (.5, .5)), ((.5, .5), (.1, .08)), ((.1, .08), (-.1, .62)), ((-.42, -.1), (-.6, -.36)), ((-.6, -.36), (-.3, -.56)), ((-.3, -.56), (-.02, -.3)), ((.2, -.2), (.1, -.62)), ((.1, -.62), (.5, -.44))), 22)
@junk('misc_dust_02')
def sand(): return heap('#b8a48e', '#4a3c30', None)
def heap(col, dark, beam, ground='#2c2c30', lit=None):
    p = Pic(ground, '#0a0a0c', seed=930); g = np.random.default_rng(3); r = np.abs(X); top = .62 - 1.32 * r ** .92 + .2 * r ** 3 - .05 * np.exp(-(X / .08) ** 2) + .05 * (noise(X * 7, 3., 2) - .5); d = np.minimum((top - Y) * .7, Y + .74 - .16 * X * X); n = g.random((S // 2, S // 2)); n = ndi.gaussian_filter(np.repeat(np.repeat(n, 2, 0), 2, 1), .8); f = fbm(X * 3 + Y * 2, Y * 3, 4)
    k = smooth(.35, -.3, X + .1 * Y + .3 * (f - .5)); c = mix(full(dark), full(col), .2 + .75 * k + .5 * (n - .5)); c = mix(c, full(lit or col) * 1.15, k ** 2 * smooth(.5, .0, np.abs(X + .25)) * .8); c = c * (.75 + .5 * f)[..., None] * (1 - .5 * smooth(-.5, -.8, Y))[..., None]
    if beam: b = np.exp(-(X / (.07 + .16 * np.clip(Y, 0, 1))) ** 2) * smooth(.1, .5, Y); p.add(rgb(beam) * (b * (.3 + .8 * noise(X * 14, Y * 6, 4)) * .8)[..., None]); p.add(flare(beam, (0, .5), .45, .4))
    p.lay(skin(c * 1.15, .1 * n + .2 * f, outlined(d, .02), .5, .05), shadow=.9, halo=beam or col, halok=.4 if beam else .25)
    for i in range(26): x, y, r = g.uniform(-.95, .95), g.uniform(-.92, -.7), g.uniform(.012, .035); p.paint(full(col) * .7, smooth(1.1, .8, np.hypot(X - x, (Y - y) * 1.3) / r))
    return p
@junk('misc_dust_03')
def dust3(): return heap('#5cd080', '#1c5a24', '#b0f0e8', '#1c3430', '#c8fff8')
@junk('misc_dust_04')
def dust4(): return heap('#a898e0', '#34304c', '#d0b8ff', '#28203c', '#f0ecff')

# ---- hides, fur, scales, cloth ----

def tiles(x, y, nx, ny, w, seed=0, slip=.5, long=2.0):
    """Rows of scales or tufts, each hanging over the row below: for every spot which one it's on (0 to 1, at random), how far across it
    (-1 to 1) and how far down (0 to 1), and how near its edge. `w(t)` is how wide one is, `t` of the way down."""
    X_, Y_ = x * nx, y * ny; best = [np.full(X.shape, v, np.float32) for v in (0, 0, 0, -1.)]; g = np.random.default_rng(seed).random((64, 64)).astype(np.float32); done = np.zeros(X.shape, bool); f = np.floor(Y_)
    for k in range(int(math.ceil(long)), 0, -1):
        r = f + k; t = (r - Y_) / long; ox = X_ + slip * (r % 2)
        for dx in (0, -1, 1):
            c = np.floor(ox) + dx; q = g[(r.astype(int)) % 64, (c.astype(int)) % 64]; u = (ox - c - .5) / .5; W = w(np.clip(t, 0, 1)) * (.92 + .16 * q); e = np.minimum(W - np.abs(u), (1 - t) * 2); m = (e > 0) & ~done & (t >= 0) & (t <= 1)
            for a, b in zip(best, (q, u / np.maximum(W, .05), t, e)): a[m] = np.broadcast_to(b, X.shape)[m]
            done |= m
    return best
def torn(sides, seed=1, amp=.1, f=4):
    """How far inside a ragged-edged outline each spot is."""
    w = (noise(X * f, Y * f, seed) - .5) * amp * 2 + (noise(X * f * 3, Y * f * 3, seed + 1) - .5) * amp; return flat(sides) + w
def strands(p, cols, way, n=900, L=.42, W=.03, d=None, seed=1, over=None, curl=.0, order=None, dark=.22, lift=0.0):
    """Hair, painted lock by lock from the tips up: `way(x, y)` is which way it lies (degrees), `d` how far inside the hide each spot is
    (locks root inside it and hang over its edge), `over(x, y)` a colour of its own for the hair rooted there (or None)."""
    g = np.random.default_rng(seed); px = lambda v: (v + 1) / 2 * S; R = []
    while len(R) < n:
        x, y = g.uniform(-1.15, 1.15, 2); i, j = int(np.clip(px(-y), 0, S - 1)), int(np.clip(px(x), 0, S - 1))
        if d is None or d[i, j] > .02: R.append((x, y, 1. if d is None else d[i, j]))
    o = order or (lambda x, y: math.cos(math.radians(way(x, y))) * x + math.sin(math.radians(way(x, y))) * y); R.sort(key=lambda r: -o(r[0], r[1]) + .1 * noise(r[0] * 5., r[1] * 5., seed).item())
    fold = fbm(X * 1.3 + .6 * Y, Y * 1.6, seed + 20, 3)
    base = ramp(np.full((S, S), .12), (0, cols[0]), (1, cols[1])); a0 = outlined(d, .02) if d is not None else np.ones((S, S)); p.lay(Layer(base * a0[..., None], a0), shadow=.95, halo=cols[1], halok=.02)
    for k, (x, y, e) in enumerate(R):
        lift_ = lift + .5 * (fold[int(np.clip(px(-y), 0, S - 1)), int(np.clip(px(x), 0, S - 1))] - .5) + .1 * (y - x)
        a = math.radians(way(x, y) + g.uniform(-13, 13)); l = L * g.uniform(.7, 1.15) * (.6 + .4 * min(1, e / .15)); w = W * g.uniform(.7, 1.3); b = curl * g.choice((-1, 1)) * l + g.uniform(-.05, .05) * l; u, v = V(math.cos(a), math.sin(a))[:2], V(-math.sin(a), math.cos(a))[:2]; c = curve([(x, y, 0), (*(V(x, y)[:2] + u * l * .5 + v * b), 0), (*(V(x, y)[:2] + u * l - v * b * .6), 0)], 8)[:, :2]
        lo, hi = c.min(0) - .05, c.max(0) + .05; j0, j1 = max(0, int(px(lo[0]))), min(S, int(px(hi[0])) + 1); i0, i1 = max(0, int(px(-hi[1]))), min(S, int(px(-lo[1])) + 1)
        if j1 - j0 < 2 or i1 - i0 < 2: continue
        A, B = X[i0:i1, j0:j1], Y[i0:i1, j0:j1]; D = np.full(A.shape, 9., np.float32); T = np.zeros(A.shape, np.float32); G = np.zeros(A.shape, np.float32)
        for q in range(7):
            h = c[q + 1] - c[q]; m = np.clip(((A - c[q][0]) * h[0] + (B - c[q][1]) * h[1]) / max(1e-9, h @ h), 0, 1); dx, dy = A - c[q][0] - h[0] * m, B - c[q][1] - h[1] * m; r = np.hypot(dx, dy); z = r < D; D = np.where(z, r, D); T = np.where(z, (q + m) / 7, T); G = np.where(z, (dy - dx) / w, G)
        z = w * (1 - T) ** .55 * np.minimum(1, .5 + T * 5) + .001; m = smooth(1.25, .6, D / z); sh = smooth(2.6, .9, D / z) * dark; tone = np.clip(.2 + .5 * T + .22 * np.clip(G, -1, 1) + g.uniform(-.16, .2) + lift_, 0, 1); C = (over and over(x, y)) or cols; col = ramp(tone, (0, C[0]), (.5, C[1]), (1, C[2])); I = p.c[i0:i1, j0:j1]; I *= (1 - sh[..., None]); p.c[i0:i1, j0:j1] = I * (1 - m[..., None]) + col * m[..., None]
    return p
def hide(outline, cols, ang=0, n=5, long=2.4, seed=1, amp=.1, f=4, back=('#34302c', '#0c0b0b'), holes=(), over=None, inside='#5a2018', p=None, wave=.5, L=.42, W=.03, count=900, curl=.0, way=None):
    p = p or Pic(*back, seed=970 + seed); d = torn(outline, seed, amp, f)
    for (x, y, r, k) in holes: d = np.minimum(d, np.hypot((X - x), (Y - y) * k) - r + .1 * (noise(X * 7, Y * 7, seed + 7) - .5))
    if holes: p.paint(full(inside) * (.03 + .16 * fbm(X * 5, Y * 5, 3))[..., None], outlined(torn(outline, seed, amp, f), .02) * .9)
    return strands(p, cols, way or (lambda x, y: ang - 90 + wave * 50 * (noise(x * 1.4, y * 1.4, seed).item() - .5)), count, L, W, d, seed, over, curl)
@junk('misc_pelt_03')
def pelt3():
    a, b = ('#4c5030', '#a8ac88', '#f0f0dc'), ('#1c2008', '#4a5226', '#7c864c'); return hide([(-1.3, 1.02), (.1, 1.1), (1.3, 1.02), (1.3, .1), (.72, .0), (.66, -.8), (-.2, -.92), (-1.3, -.7)], ('#23280f', '#6e7a44', '#b4bc88'), seed=3, L=.34, over=lambda x, y: b if abs(y - .1 + .1 * x) < .3 else a if y < -.4 and x < 0 or y > .62 and x < .3 else None, way=lambda x, y: -74 + 20 * x)
@junk('misc_pelt_06')
def pelt6():
    k = ('#0c0e14', '#2c323c', '#6c7684'); st = lambda x, y: math.sin((x * .97 + .3 * y + .1 * math.sin(y * 3)) * 10.5 + 1.6 * noise(x * 2, y * 2.4, 4).item()) > .3
    return hide([(-1.3, 1.3), (.5, 1.3), (1.02, .9), (.66, .3), (.98, .1), (.6, -.4), (.72, -1.3), (-1.3, -1.3), (-.9, 0)], ('#8c98a4', '#e4eaee', '#ffffff'), seed=6, over=lambda x, y: k if st(x, y) else None, back=('#8a1c18', '#240606'), L=.24, W=.022, count=1700, way=lambda x, y: -108 + 14 * y)
@junk('misc_pelt_15')
def pelt15():
    q = lambda x, y: (x + .7) * .85 + (y - 1.2) * .52 + .0; side = lambda x, y: (x * .855 + y * .518) - (.02 + .06 * math.sin(y * 3)); t = ('#c88428', '#ffd880', '#fff8e0')
    return strands(Pic('#6a3410', '#1c0a04', seed=985), ('#4a1804', '#c06818', '#ffc458'), lambda x, y: -58 + (32 if side(x, y) > 0 else -32), 1100, .4, .03, outlined(0 * X) * 0 + .95 - np.abs(X * .855 + Y * .518) + .12 * (noise(X * 6, Y * 6, 3) - .5), 15, lambda x, y: t if abs(side(x, y)) > .74 else None, order=lambda x, y: -y * .8 + x * .4 + .8 * abs(side(x, y)))
@junk('misc_pelt_arctic_01')
def arctic1():
    a = ('#7088a8', '#d8e4f0', '#ffffff'); return hide([(-.7, .66), (-.2, .86), (.5, .8), (1.3, 1.1), (1.3, -.9), (.6, -.85), (-.1, -.7), (-.7, -.6), (-.8, -.1)], ('#142844', '#4a688c', '#a8c4e0'), seed=11, amp=.16, f=3, over=lambda x, y: a if y > .32 + .35 * x or math.sin((y * 1.0 - x * .5) * 9) > .55 else None, back=('#26323e', '#070a0e'), L=.62, W=.045, count=420, curl=.2, way=lambda x, y: -146 + 24 * math.sin(x * 4 + y * 3))
@junk('misc_pelt_arctic_02')
def arctic2(): return hide(ALL, ('#5c4a52', '#d0c6c8', '#fffaf4'), seed=12, L=.8, W=.045, count=650, curl=.04, way=lambda x, y: -52 - 26 * y + 10 * x, over=lambda x, y, k=('#4a4a60', '#a8a8bc', '#dcdce8'): k if math.sin((x * .8 + y * .62) * 9 + 2 * noise(x * 2., y * 2., 3).item()) > .72 else None)
@junk('misc_pelt_bear_01')
def bear1():
    p = hide([(-1.3, 1.3), (.95, 1.3), (.86, .62), (.5, .52), (.28, .1), (.34, -.3), (.78, -.52), (.98, -.8), (.5, -.98), (-.2, -.8), (-.7, -1.02), (-1.3, -1.3)], ('#4a2408', '#b87c28', '#ffd878'), seed=13, amp=.07, L=.3, count=1100, way=lambda x, y: -62 + 40 * x - 30 * y)
    p.lay(solid(lambda q: [(np.minimum.reduce([fang(q, [(x, y, .1), (x + .12, y - .04, .2), (x + .2, y - .2, .1)], .07, .008) for x, y in ((.86, -.52), (.84, -.7), (.7, -.86))]), _J('#dcd8cc', .8, 'bone', dark='#2c2a28'))])); return p
@junk('misc_pelt_bear_ruin_02')
def beastskull():
    p = hide([(-1.3, .5), (-.8, .86), (-.1, .7), (.3, .9), (1.3, .8), (1.3, -.1), (.4, -.3), (.1, -.55), (-.6, -.5), (-1.3, -.62)], ('#2c241e', '#8a7a64', '#dccdb0'), seed=14, amp=.16, L=.4, count=700, way=lambda x, y: 190 - 40 * y)
    def f(q):
        d = join(ball(q, (.44, .02, .2), (.36, .32, .34)), rod(q, (.5, -.1, .4), (.72, -.52, .5), .22, .15), .12); d = join(d, rod(q, (.62, -.72, .36), (.84, -.8, .4), .1, .08), .04); e = cut(d, ball(q, (.52, .0, .56), (.13, .1, .16)), .03); e = cut(e, ball(q, (.24, -.02, .5), (.1, .1, .16)), .03); t = np.minimum.reduce([fang(q, [(x, -.58, .52), (x, -.68, .56), (x + .01, -.8, .5)], .045, .008) for x in (.56, .66, .76, .86)]); k = np.minimum.reduce([fang(q, [(.2 + .18 * i, .2 + .05 * i, .3), (.12 + .2 * i, .52, .4), (.4 + .2 * i, .84, .2)], .06, .01) for i in range(4)]); ear = fang(q, [(.1, .2, .2), (-.08, .42, .3), (-.2, .56, .2)], .13, .01)
        return two(e, fbm(q[:, 0] * 5, q[:, 1] * 5, 3) > .55, _J('#c86a54', .7, 'stone', dark='#3c0c0a'), _J('#d8c8b0', .5, 'bone', dark='#58342c')) + [(np.minimum(t, k), _J('#e8e0d0', .8, 'bone', dark='#4a4440')), (ear, _J('#7a5848', .3, dark='#241410'))]
    p.lay(solid(f, '#e4dccc', tilt=(0, 6)), shadow=1); return p
def _ruin(cols, inside, seed, holes, out, ang=20, back=('#2c2422', '#0a0808')):
    """A hide gone to holes, the hair drawn round and into them."""
    def way(x, y):
        a = V(math.cos(math.radians(ang)), math.sin(math.radians(ang)))[:2]
        for hx, hy, r, k in holes: q = V(hx - x, hy - y)[:2]; m = np.hypot(*q); a = a + q / max(m, .05) * 2.2 * math.exp(-((m - r) / .2) ** 2)
        return math.degrees(math.atan2(a[1], a[0])) + 50 * (noise(x * 3, y * 3, seed).item() - .5)
    return hide(out, cols, 0, seed=seed, amp=.16, f=3.4, back=back, holes=holes, inside=inside, L=.3, W=.026, count=1100, way=way, over=lambda x, y, k=(cols[1], cols[2], '#fff4e8'): k if noise(x * 4, y * 4, seed + 3).item() > .72 else None)
@junk('misc_pelt_bear_ruin_05')
def ruin5(): return _ruin(('#3c1c10', '#98603e', '#e0b088'), '#2c100a', 21, ((-.3, .06, .34, 1.1), (-.44, -.62, .3, 1.4), (.52, .1, .2, 1)), [(-.86, .92), (-.5, .7), (0, .92), (.4, .74), (1, .86), (1.3, .2), (1.02, -.6), (.6, -1.02), (-.2, -.94), (-.9, -1.0), (-.98, 0)], -40)
@junk('misc_pelt_wolf_ruin_01')
def wruin1(): return _ruin(('#7a2434', '#cc7484', '#ffc0c4'), '#300c14', 22, ((-.52, .3, .32, 1.1), (-.5, -.5, .32, 1.2), (.2, -.46, .22, 1)), [(-.9, .8), (-.1, .92), (.6, .8), (.86, .2), (.96, -.5), (.6, -.4), (.36, -.92), (-.3, -.98), (-.98, -.8)], -70)
@junk('misc_pelt_wolf_ruin_03')
def wruin3(): return _ruin(('#4a1c18', '#a07060', '#d8bca0'), '#1c0806', 23, ((.5, .02, .42, 1.1), (-.1, -.5, .08, 1)), [(-.9, .8), (-.1, .98), (.7, .92), (1.3, .6), (1.3, -.98), (.1, -.92), (-.98, -.96), (-.86, 0)], -60)
@junk('misc_pelt_wolf_ruin_04')
def wruin4(): return _ruin(('#4a1c28', '#a86c74', '#e8bcbc'), '#1c060a', 24, ((.52, .02, .4, 1.1), (-.42, .2, .24, .8), (-.1, -.55, .08, 1)), [(-.9, .8), (-.1, .98), (.7, .92), (1.3, .6), (1.3, -.98), (.1, -.92), (-.98, -.96), (-.86, 0)], -60)
@junk('misc_monstertail_01', 'misc_monstertail_02')
def tuft(n):
    cr = n[-1] == '1'; cols = ('#4a2e14', '#c0a47c', '#fff8e8') if cr else ('#24242c', '#94949c', '#fcfcff'); p = Pic('#34302c' if cr else '#30323a', '#0c0a0a', seed=990); c = curve([(1.05, 1.0, 0), (.3, .62, 0), (-.3, .0, 0), (-.62, -.98, 0)], 60)[:, :2]
    near = lambda x, y: int(np.argmin((c[:, 0] - x) ** 2 + (c[:, 1] - y) ** 2)); d, t, sd = along(np.stack([X.ravel(), Y.ravel()], -1), [(1.05, 1.0, 0), (.3, .62, 0), (-.3, .0, 0), (-.62, -.98, 0)], 40); d, t = d.reshape(S, S), t.reshape(S, S); W = .46 * np.sin(np.clip(t * .92 + .1, 0, 1) * math.pi) ** .8 + .02
    def way(x, y): i = min(near(x, y), 56); u = c[i + 3] - c[i]; q = V(x, y)[:2] - c[i]; s = np.sign(u[0] * q[1] - u[1] * q[0]); return math.degrees(math.atan2(u[1], u[0])) + s * min(1, np.hypot(*q) / .3) * 26
    return strands(p, cols, way, 650, .5, .032, W - d, 5, lambda x, y, k=(cols[0], cols[1], cols[1]): k if (lambda i: (y - c[i][1]) < (x - c[i][0]) * .8 - .12)(near(x, y)) else None, order=lambda x, y: near(x, y) / 60.)
@junk('misc_monstertail_03')
def tail3():
    def f(q): d, t, a = bend(q, [(.18, .94, 0), (-.5, .7, 0), (-.86, 0, .02), (-.5, -.74, .05), (.3, -.86, .06), (.84, -.2, .04), (.62, .46, 0), (.16, .36, 0), (.1, .02, 0), (.36, -.08, 0)], 44); r = .02 + .13 * (1 - t) ** .7; return [((d - r + .018 * np.abs(np.sin(t * 95)) ** .5 * (1 - t * .6)) * .7, _J('#d89a94', .7, 'brush', dark='#6a2a2c', edge=.8)), (ball(q, (.2, .95, 0), (.05, .12, .12)), _J('#f0dcc0', .5, 'bone'))]
    return show(f, z=1.0, hot='#3a2a2a', dark='#100808', tilt=(0, 6))
@junk('misc_monstertail_04')
def tail4():
    def f(q): d, t, a = bend(q, [(.72, .34, 0), (.5, .72, 0), (-.1, .84, .02), (-.76, .56, .05), (-.76, -.06, .06), (-.1, -.2, .04), (.4, -.34, 0), (.48, -.68, 0), (.1, -.92, 0)], 44); r = .05 + .17 * (1 - t) ** .6; return [((d - r + .05 * np.abs(np.sin(t * 46)) ** 3) * .6, _J('#c8303c', .9, 'brush', dark='#4a060c', edge=.8)), (ball(q, (.76, .22, .02), (.24, .24, .24)), _J('#8a1420', 1.0, dark='#2c0206'))]
    return show(f, z=1.0, hot='#3a1a1a', dark='#100404', tilt=(0, 6))
@junk('misc_monstertail_07')
def tail7():
    P = [(.98, 1.0, 0), (.3, .8, 0), (-.18, .36, 0), (.0, .0, 0), (.24, -.42, 0), (-.1, -.82, 0), (-1.05, -.94, 0)]; p = Pic('#3aa094', '#0c3c3c', seed=992); p.dim(smooth(-.2, -.9, Y) * .7); c = curve(P, 60)[:, :2]; d, t, _ = along(np.stack([X.ravel(), Y.ravel()], -1), P); d, t = d.reshape(S, S), t.reshape(S, S); W = .03 + .36 * np.sin(np.clip(t * .96 + .02, 0, 1) * math.pi) ** .8
    near = lambda x, y: int(np.argmin((c[:, 0] - x) ** 2 + (c[:, 1] - y) ** 2))
    def way(x, y): i = min(near(x, y), 56); u = c[i + 3] - c[i]; q = V(x, y)[:2] - c[i]; s = np.sign(u[0] * q[1] - u[1] * q[0]); return math.degrees(math.atan2(u[1], u[0])) + s * min(1, np.hypot(*q) / .25) * 22
    k = ('#04181c', '#103840', '#2c7078'); return strands(p, ('#1c6c70', '#58ccc8', '#e4fffc'), way, 750, .36, .028, W - d, 7, lambda x, y: k if near(x, y) < 26 and near(x, y) > 5 and np.hypot(x - c[near(x, y)][0], y - c[near(x, y)][1]) < .12 else None, order=lambda x, y: near(x, y) / 60.)
@junk('misc_leatherscrap_08')
def leather():
    p = Pic('#3a3026', '#0c0a08', seed=993); d = flat([(-1.4, 1.4), (1.02, 1.4), (.92, .7), (.78, .1), (.46, -.62), (-.1, -.78), (-.5, -.98), (-1.4, -.72)]) + .05 * (noise(X * 4, Y * 4, 2) - .5); f = fbm(X * 1.7, Y * 1.7, 5, 3); g = fbm(X * 9, Y * 9, 6); c = ramp(np.clip(.2 + .7 * f + .25 * (g - .5), 0, 1), (0, '#6a4418'), (.5, '#b8843c'), (1, '#e4bc78')); e = smooth(.1, .06, d); c = mix(c, full('#f0d8a4') * (.7 + .4 * g)[..., None], e * .85); c = mix(c, full('#4a2c0c'), np.exp(-((d - .12) / .025) ** 2) * .7); p.lay(skin(c, .5 * f + .04 * g + .08 * smooth(.14, .0, d), outlined(d, .012), .55, .25, 12), shadow=1, halo='#c09050', halok=.3); return p

def _scales(col, dark, lit, seed=1, kind='round', out=None, ang=0, n=2.6, back=('#2c2e34', '#08080a'), edge=None):
    p = Pic(*back, seed=1000 + seed); x, y = turn(X, Y, ang); x = x + .06 * np.sin(y * 3 + 1); y = y + .05 * np.sin(x * 4); w = lambda t: 1.18 * np.sqrt(np.clip(1 - np.clip(t * 1.4 - .4, 0, 1) ** 2.2, 0, 1))
    q, u, t, e = tiles(x, y, n, n * .8, w, seed, long=1.7); f = fbm(x * 9, y * 3, seed); v = np.clip(.16 + .5 * t - .22 * u + .3 * (q - .5) + .3 * (f - .5) + .3 * Y - .05 * X, 0, 1); c = ramp(v, (0, dark), (.45, col), (1, lit)); c = mix(c, full(dark) * .45, smooth(.14, .0, e)); c = mix(c, full(lit), np.exp(-((e - .2) / .06) ** 2) * smooth(.4, .9, t) * smooth(.3, -.5, u) * .7); c = c * (.35 + .65 * smooth(.02, .42, t))[..., None]
    a = np.ones((S, S)) if out is None else outlined(torn(out, seed, .08, 5), .012); h = .16 * np.sqrt(np.clip(e, 0, .5)) + .02 * f; l = skin(c, h, a, 1.1, .45, 14)
    if out is not None: b = torn(out, seed, .08, 5); l.col += (rgb(edge or lit) * (np.exp(-((b - .05) / .05) ** 2) * a * (.35 + .5 * noise(X * 14, Y * 14, 3)))[..., None])
    p.lay(l, shadow=.9, halo=col, halok=.3); return p
_TORNSKIN = [(-1.4, -1.4), (-1.4, .1), (-.6, .62), (0, .98), (1.4, 1.4), (1.4, .1), (.9, -.1), (.72, -.5), (.5, -.62), (.42, -1.4)]
def _hidescales(cols, lines, edge, seed):
    """A torn piece of hide, all small lozenge scales, lighter to the top right."""
    p = Pic('#2c2e34', '#08080a', seed=1010 + seed); o = torn(_TORNSKIN, seed, .08, 5); x, y = X + .12 * Y * Y, Y - .14 * (X - .3) ** 2; A, B = (x * .95 + y * .42) * 2.0, (y * .95 - x * .3) * 2.0 + .3; A = A + .5 * (np.floor(B) % 2) * 0 + B * .45; fa, fb = A - np.floor(A) - .5, B - np.floor(B) - .5; d = np.minimum(.5 - np.abs(fa), .5 - np.abs(fb)); g = np.random.default_rng(seed).random((32, 32)); r = g[np.floor(B).astype(int) % 32, np.floor(A).astype(int) % 32]; f = fbm(X * 8, Y * 8, seed)
    v = np.clip(.3 + .34 * (Y + .5 * X) * .8 + .3 * (r - .5) + .3 * (f - .5) + .35 * (fb - fa) * .8, 0, 1); c = ramp(v, (0, cols[0]), (.5, cols[1]), (1, cols[2])); c = mix(c, full(cols[2]), np.exp(-((d - .15) / .04) ** 2) * smooth(.0, .4, fb - fa) * .5); c = mix(c, full(lines), smooth(.11, .03, d)); h = .16 * np.sqrt(np.clip(d, 0, .3)) + .02 * f; k = smooth(.13, .1, o) * smooth(.3, -.3, Y - X * .1); c = mix(c, full(edge) * (.5 + .7 * noise(X * 14, Y * 14, 3))[..., None], k * .9); p.lay(skin(c, h + .05 * k, outlined(o, .012), 1.1, .35, 14), shadow=1, halo=cols[1], halok=.3); return p
@junk('misc_monsterscales_04')
def sc4(): return _hidescales(('#1c2a28', '#58785c', '#b4d88c'), '#141c14', '#a8ccb4', 4)
@junk('misc_monsterscales_05')
def sc5(): return _hidescales(('#3a1c28', '#84547c', '#c88cf0'), '#281028', '#e0b0dc', 5)
@junk('misc_monsterscales_06')
def sc6(): return _hidescales(('#1c2458', '#2c7c94', '#48e8ec'), '#241450', '#9cb8f0', 6)
@junk('misc_monsterscales_08')
def sc8(): return _scales('#7a7a98', '#28283c', '#dcdcf0', 8, ang=-32, n=1.55)
@junk('misc_monsterscales_10')
def sc10(): return _scales('#48a8c8', '#0c4478', '#d0f8fc', 10, ang=-32, n=1.55)
@junk('misc_monsterscales_12')
def sc12(): return _scales('#8cb034', '#2c4c08', '#eef8b0', 12, ang=-32, n=1.55)
def _lattice(col, dark, lit, band, bdark, blit, rope=False, moon=None, seed=1):
    p = Pic(dark, '#080808', seed=1020 + seed); x, y = turn(X, Y, 18); w = .1 * np.sin(y * 2.2 + 1); a = x * .86 + y * .5 + w; b = x * .28 - y * .96 + .08 * np.sin(x * 3); A, B = a * .98 + .3, b * 1.16 + .16; fa, fb = A - np.floor(A) - .5, B - np.floor(B) - .5; da, db = .5 - np.abs(fa), .5 - np.abs(fb); d = np.minimum(da, db); f = fbm(X * 6, Y * 6, seed); g = noise((a - b) * 13, a + b, 3)
    v = np.clip(.3 + .6 * (fb - fa) * .8 + .3 * (f - .5) + .16 * (g - .5) + .25 * Y, 0, 1); c = ramp(v, (0, dark), (.5, col), (1, lit)); c = mix(c, full(lit), smooth(.02, .06, fa - fb * .3) * smooth(.3, .1, fa - fb * .3) * .22); c = c * (.4 + .6 * smooth(.08, .26, d))[..., None]; W = .085; m = smooth(W + .012, W - .012, d + (0 if not rope else .016 * np.sin((np.where(da < db, b, a)) * 40)))
    s = np.where(da < db, b, a) * (22 if rope else 1); n = np.abs(np.sin(s)) if rope else .5 + .5 * f; bc = ramp(np.clip(.15 + .7 * np.sqrt(np.clip(1 - (d / W) ** 2, 0, 1)) * n + .25 * (Y - X), 0, 1), (0, bdark), (.55, band), (1, blit)); h = .16 * np.sqrt(np.clip(1 - (d / W) ** 2, 0, 1)) * (.7 + .3 * n) + .12 * (fb - fa) * (d > W) + .02 * f
    if moon:
        x2, y2 = fa + .06, fb; k = smooth(.012, -.012, np.maximum(np.hypot(x2, y2) - .24, .2 - np.hypot(x2 - .1, y2 - .04))) * (d > W); c = mix(c, full(moon) * (.7 + .5 * f)[..., None], k); h = h + .04 * k
    p.lay(skin(mix(c, bc, m), h, None, 1.2, .5 if not rope else .2, 16)); return p
@junk('misc_monsterscales_01')
def sc1(): return _lattice('#7a5aa0', '#241038', '#c8a8e0', '#c8902c', '#4a2804', '#ffe890', moon='#e8b84c', seed=1)
@junk('misc_monsterscales_02')
def sc2(): return _lattice('#8a7488', '#2c222e', '#d8c4d4', '#9a9aa8', '#26262e', '#f8f8ff', seed=2)
@junk('misc_monsterscales_03')
def sc3(): return _lattice('#8a6a60', '#2c1c18', '#d0b0a0', '#a89c78', '#3a3424', '#f0ecc8', rope=True, seed=3)
_ONE = [(-.52, .72), (-.1, .92), (.5, .98), (1.0, .9), (.94, .4), (.62, -.12), (.1, -.56), (-.78, -.98), (-.92, -.7), (-.78, 0)]
@junk('misc_monsterscales_07', 'misc_monsterscales_09', 'misc_monsterscales_11', 'misc_monsterscales_13', 'misc_monsterscales_17')
def onescale(n):
    dark, col, lit, rd, rc, rl = {'07': ('#141416', '#44444a', '#c0c0c8', '#4a2814', '#b07c50', '#f0d0a0'), '09': ('#101c70', '#2c48d8', '#a8c0ff', '#3c3c44', '#a0a0a8', '#f4f4fa'), '11': ('#0c4c10', '#2cc02c', '#b8ffa0', '#3c3c40', '#a0a0a4', '#f4f4f4'), '13': ('#2c0858', '#8420c8', '#dc90ff', '#4a2c0c', '#c08c44', '#ffe0a0'), '17': ('#8a9098', '#e4e8ec', '#ffffff', '#4a3414', '#c49c5c', '#fff0c0')}[n[-2:]]
    p = Pic('#30323a', '#0a0a0c', seed=1030); d = flat(_ONE) + .02 * (noise(X * 6, Y * 6, 3) - .5); u = (X * .72 + Y * .69); v = (X * -.69 + Y * .72); r = np.hypot(X + .8, Y + .84); th = np.arctan2(Y + .84, X + .8); k = noise(th * 9, r * 1.2, 5); k2 = noise(th * 30, r * 2, 6); c = ramp(np.clip(.3 + .42 * (k - .5) + .2 * (k2 - .5) + .1 * (v + .1) + .34 * np.exp(-((th - .85) / .12) ** 2) * smooth(1.6, .5, r) - .3 * smooth(.9, 1.2, th), 0, 1), (0, dark), (.5, col), (1, lit)); W = .125; m = smooth(W + .01, W - .01, d); seg = np.abs(np.sin(np.where(v > .1, (X + Y) * 9, np.arctan2(Y - .1, X + .1) * 15 + 1))) ** .4
    bc = ramp(np.clip(.1 + .75 * np.sqrt(np.clip(1 - ((d - W / 2) / (W / 2)) ** 2, 0, 1)) * seg + .2 * (noise(X * 9, Y * 9, 4) - .5) + .12 * (Y - X), 0, 1), (0, rd), (.55, rc), (1, rl)); c = c * (.45 + .55 * smooth(W, W + .12, d))[..., None]; h = np.where(d < W, .12 * np.sqrt(np.clip(1 - ((d - W / 2) / (W / 2)) ** 2, 0, 1)) * seg, .14 * k + .03 * k2 - .25 * v * v); p.lay(skin(mix(c, bc, m), h, outlined(d, .012), 1.0, .5, 16), shadow=1, halo=col, halok=.35); return p

# ---- claws and fangs ----

def _beastfoot(skinm, claw, spikes=False, hot='#30323c', dark='#0a0a0e'):
    """A foot from the left, great claws reaching down."""
    def f(q):
        d = ball(q, (.66, .36, -.2), (.7, .5, .4)); cl = sp = None
        for i, (x, y, k) in enumerate(((-.66, -.04, .8), (-.22, .02, 1), (.4, .04, 1.25))):
            z = .1 + .16 * i; t = snake(q, [(x + .6, y + .56, z - .2), (x + .26, y + .5, z), (x - .02, y + .2, z + .06)], lambda t: .24 * k + .03 * np.sin(t * 16) ** 2, .03); d = join(d, t, .06); r = ball(q, (x - .02, y + .12, z + .08), (.24 * k, .2 * k, .22)); d = np.minimum(d, r)
            c = fang(q, [(x - .02, y + .16, z + .12), (x - .1, y - .34, z + .28), (x - .36 * k, y - .92, z + .1)], .2 * k, .01, .75, .03); cl = c if cl is None else np.minimum(cl, c); s = fang(q, [(x + .26, y + .5, z + .1), (x + .22, y + .84, z + .1), (x + .06, y + 1.12, z)], .14, .01); sp = s if sp is None else np.minimum(sp, s)
        o = [(d + .05 * fbm(q[:, 0] * 5, q[:, 1] * 5, 4), skinm), (cl, claw)]; return o + [(sp, claw)] if spikes else o
    return show(f, hot=hot, dark=dark, z=.96, at=(.02, .02), tilt=(0, 6))
@junk('misc_monsterclaw_01')
def claw1(): return _beastfoot(_J('#c0c4d0', .7, 'brush', dark='#30343e', edge=.8), _J('#6c7a94', 1.0, 'metal', dark='#161c2c'))
@junk('misc_monsterclaw_02')
def claw2(): return _beastfoot(_J('#a09cc0', .7, 'brush', dark='#28243c', edge=.8), _J('#8c9ab0', 1.0, 'metal', dark='#1c2438'), True)
def _jawclaws(cols, inner, claw, seed):
    p = Pic(*inner, seed=1040 + seed); r = np.hypot((X + .06) * .9, (Y + .02) * 1.05); th = np.arctan2(Y, X + .06); d = r - .74 - .16 * (noise(np.cos(th) * 3 + 9, np.sin(th) * 3 + 7, seed) - .5); strands(p, cols, lambda x, y: math.degrees(math.atan2(-y, -x)) + 40 * math.sin(math.atan2(y, x) * 5), 800, .3, .035, d, seed, order=lambda x, y: -math.hypot(x, y))
    def f(q): return [(np.minimum.reduce([fang(q, [(-.52, .72, .1), (-.42, .2, .24), (-.06, -.42, .16)], .17, .01, .7, .02), fang(q, [(-.86, .22, .1), (-.76, -.24, .24), (-.38, -.76, .16)], .16, .01, .7, .02), fang(q, [(.62, .74, .1), (.7, .26, .24), (.56, -.36, .16)], .15, .01, .7, .02)]), claw)]
    p.lay(solid(f, '#ffffff'), shadow=1); return p
@junk('misc_monsterclaw_03')
def claw3(): return _jawclaws(('#5a2404', '#e08c1c', '#ffe088'), ('#3a0c04', '#120302'), _J('#ffc070', 1.0, 'bone', dark='#8a3408'), 3)
@junk('misc_monsterclaw_04')
def claw4(): return _jawclaws(('#2c2420', '#8a7a6c', '#e0d4c4'), ('#2c2630', '#0c0a10'), _J('#c4ccd8', 1.0, 'metal', dark='#30384a'), 4)
def _curl(cols, back, seed):
    a, b, c = cols
    def f(q):
        o = []; m = [_J(a, 1.0, 'brush', dark=c, edge=1), _J(b, 1.1, 'brush', dark=c, edge=1)]
        k = [fang(q, [(.9 - .1 * i, .98 - .1 * i, -.1), (.86 - .2 * i, .26 - .02 * i, .05), (.2 - .1 * i, .3 - .24 * i, .14 + .04 * i), (-.52 + .1 * i, .16 - .24 * i, .16 + .04 * i), (-.82 + .22 * i, -.3 - .1 * i, .12), (-.72 + .3 * i, -.88 + .16 * i, .05)], .24 - .03 * i, .012, .5, .03) for i in range(3)]
        h = fang(q, [(.86, .4, .1), (.62, -.3, .2), (.24, -.66, .2), (-.06, -.4, .2), (.12, -.14, .2)], .24, .02, .6, .03); s = np.minimum.reduce([fang(q, [(.78, y, .1), (.98, y + .04, .1), (1.1, y + .2, .1)], .09, .01) for y in (.7, .3, -.1)] + [fang(q, [(.6, .8, .1), (.3, .9, .1), (.06, .88, .05)], .08, .01)]); return [(k[0], m[1]), (np.minimum(k[1], s), m[0]), (np.minimum(k[2], h), m[1])]
    return show(f, *back, z=.98, halo=b, halok=.5, seed=seed)
@junk('misc_monsterclaw_06')
def claw6(): return _curl(('#a8c81c', '#30b850', '#04381c'), ('#2c2c3c', '#08080c'), 6)
@junk('misc_monsterclaw_07')
def claw7(): return _curl(('#3890d0', '#6848c8', '#140c48'), ('#2c2c3c', '#08080c'), 7)
def _leg(col, dark, lit, halo):
    m = _J(col, .7, 'stone', dark=dark, edge=1)
    def f(q):
        d = join(ball(q, (.32, .1, 0), (.52, .5, .44)), snake(q, [(-.86, .66, -.05), (-.4, .72, 0), (.1, .5, 0)], lambda t: .24 + .05 * np.sin(t * 18)), .08); h = [fang(q, [(.3 + .44 * math.cos(a), .16 + .4 * math.sin(a), .1), (.3 + .6 * math.cos(a), .16 + .56 * math.sin(a), .1)], .035, .005) for a in np.linspace(-.9, 1.8, 9)] + [fang(q, [(-.5 + .3 * math.cos(a), .7 + .2 * math.sin(a), .1), (-.5 + .56 * math.cos(a), .7 + .4 * math.sin(a), .1)], .03, .005) for a in np.linspace(.6, 4.4, 9)]; v = np.min([length((q - V(x, y, z)) * V(1, 1, .6)) - r for x, y, z, r in ((.2, .3, .38, .07), (.5, .1, .36, .08), (.1, .0, .38, .05), (.42, .38, .3, .05))], 0); d = cut(d, v, .02) + .03 * fbm(q[:, 0] * 6, q[:, 1] * 6, 3)
        c = fang(q, [(.66, -.1, .05), (.52, -.62, .15), (-.1, -.86, .15), (-.94, -.36, .05)], .34, .01, .7, .05); return [(np.minimum(d, np.min(h, 0)), m), (c, _J('#c8a090', .8, 'bone', dark='#4a2420'))]
    return show(f, z=.98, halo=halo, halok=.5)
@junk('misc_monsterclaw_08')
def claw8(): return _leg('#d8741c', '#5a1c04', '#ffc070', '#80b040')
@junk('misc_monsterclaw_10')
def claw10(): return _leg('#ccb81c', '#4a3c04', '#fff080', '#80d030')
@junk('misc_monsterfang_01')
def fang1():
    p = Pic('#e0581c', '#5a1404', seed=1050); th = np.arctan2(Y, X); p.dim(smooth(.1, .3, np.sin(th * 11 + .4)) * smooth(.3, .5, np.hypot(X, Y)), .85); p.add(flare('#ffa040', (0, 0), .8, .7))
    def f(q): n = noise(q[:, 0] * 6, q[:, 1] * 1.5, 4); t = fang(q, [(-.02, 1.05, 0), (-.0, .4, .1), (-.08, -.5, .1), (-.02, -.98, .05)], .34, .02, .45, .05); d2 = fang(q, [(.32, .62, .1), (.42, .1, .16), (.3, -.7, .05)][::-1], .1, .05, .4); d2 = join(d2, np.minimum(ball(q, (.31, -.66, .06), (.12, .2, .12)), ball(q, (-.44, -.1, .1), (.09, .16, .09))), .04); return two(t, q[:, 1] < .55 - n * .8, _J('#f0e0bc', .8, 'bone', dark='#7a4c28'), _J('#b81414', 1.2, dark='#3c0204')) + [(d2, _J('#b81414', 1.2, dark='#3c0204'))]
    p.lay(solid(f, '#ffe0b0', zoom=.96), shadow=1); return p
@junk('misc_monsterfang_02')
def fang2():
    p = Pic('#6a1a0c', '#160302', seed=1051); p.dim(np.exp(-((X - .1) ** 2 + (Y + .3) ** 2) / .12), .7)
    def f(q): return [(np.minimum.reduce([fang(q, [(x - .16, y + .1, z), (x, y - L * .45, z + .12), (x + .28, y - L, z + .02)], r, .008, .75, .03) for x, y, L, r, z in ((-.94, .7, 1.1, .17, 0), (-.6, 1.02, 1.3, .18, .1), (-.18, 1.1, 1.2, .18, .1), (.22, 1.1, 1.25, .17, .1), (.62, 1.1, 1.1, .16, .05), (-.66, -.4, .75, .13, 0), (.24, -.3, .8, .13, 0), (.7, -.05, .8, .13, 0), (-.2, -.7, .5, .1, 0))]), _J('#f0904c', 1.1, 'bone', dark='#6a1404', edge=1))]
    p.lay(solid(f, '#ffd8a0'), shadow=1); return p
@junk('misc_monsterhorn_03')
def horn3(): return show(lambda q: [(fang(q, [(-.96, -.42, 0), (-.5, -.78, .05), (.2, -.8, .1), (.82, -.3, .1), (.78, .46, .05), (.2, .82, 0), (-.24, .5, 0), (-.06, .16, 0), (.16, .22, 0)], .34, .012, .8, .02, ring=120), _J('#5870c8', .9, 'brush', dark='#102450', edge=.9)), (ball(q, (-.96, -.38, 0), (.1, .3, .3)), _J('#1c3c44', .5, dark='#060c10'))], hot='#1c3438', dark='#060a0c', z=.98, halo='#40a0a0', halok=.4)
@junk('misc_ahnqirajtrinket_02')
def aqleg():
    m, k = _J('#a01c78', .9, 'brush', dark='#2c0424', edge=1), _J('#58308c', .8, 'brush', dark='#180830', edge=1)
    def f(q):
        x, y, z = q.T; a = np.maximum(plate(q, [(-.86, .84), (-.5, .92), (.86, -.02), (.68, -.38), (-.52, .32)], .22, .7), -9 + 0 * x); b = plate(q, [(-.86, .84), (-.5, .7), (-.1, .1), (.22, -.3), (.1, -.98), (-.36, -.98), (-.5, -.2)], .26, .7); r = .02 * np.abs(np.sin(x * 9 - y * 14)); return [(b + r, k), (a + .5 * r, m)]
    p = show(f, hot='#5a4a08', dark='#141002', halo='#f0d020', halok=1.0, z=.98, tilt=(0, 10)); return p
@junk('misc_foot_centaur')
def hoof(): 
    p = Pic('#30302e', '#0a0a0a', seed=1060)
    def f(q): x, y, z = q.T; e = rot(q, z=-24); d = join(rod(e, (0, .3, 0), (-.05, -.45, .06), .5, .62), ball(e, (.0, -.56, .1), (.72, .26, .6)), .06); d = np.maximum(d, -(e[:, 1] + .74)); c = np.abs(e[:, 0] - .05 - .1 * np.sin(e[:, 1] * 4)) - .03; d = np.maximum(d, -np.maximum(c, e[:, 1] + .1)); return [(d - .05 * fbm(e[:, 0] * 9, e[:, 1] * 1.5, 2) + .02 * fbm(x * 8, y * 8, 2), _J('#5a524e', .5, 'wood', dark='#1c1816', edge=.9))]
    p.lay(solid(f, '#e4dccc', zoom=.98, at=(-.04, -.04)), shadow=1); d = torn([(-.92, .5), (-.7, 1.4), (1.4, 1.4), (1.2, .1), (.8, .2), (.5, -.02), (.1, .16), (-.3, .1), (-.6, .3)], 5, .2, 5); return strands(p, ('#3c342e', '#8e8276', '#e4d8c8'), lambda x, y: -100 - 50 * (x - .5) * -.8, 520, .42, .032, d, 9)
@junk('misc_foot_kodo')
def kodofoot():
    def f(q):
        x, y, z = q.T; d = snake(q, [(.1, 1.2, -.1), (.16, .5, 0), (.0, -.1, .1)], lambda t: .5 + .1 * t); w = .05 * np.abs(np.sin(y * 11 + x * 2)) * smooth(.0, .4, y); d = join(d, ball(q, (.0, -.34, .1), (.8, .5, .6)), .14) + w; n = None
        for a, b, r in ((-.6, -.5, .24), (-.06, -.6, .28), (.48, -.52, .25)): e = np.maximum(ball(q, (a, b, .46), (r, .44, .3)), -(y + .92)); n = e if n is None else np.minimum(n, e)
        return [(d + .05 * fbm(x * 4, y * 4, 3), _J('#7a7860', .3, 'stone', dark='#24241a', edge=.8)), (n + .02 * np.abs(np.sin(x * 26)), _J('#c0bc9c', .6, 'bone', dark='#44422c', edge=.9))]
    return show(f, z=.96, at=(-.02, 0), tilt=(6, 14))
@junk('ability_warstomp')
def stomp():
    p = Pic('#3a3020', '#0c0906', seed=1062); g = np.exp(-(((np.hypot(X * .78, (Y + .74) * 2.0)) - .72) / .12) ** 2); p.add(rgb('#f0d060') * (g * (.6 + .8 * noise(np.arctan2(Y + .74, X) * 9, 0 * X, 3)))[..., None])
    def f(q): x, y, z = q.T; d = np.maximum(rod(q, (0, .3, 0), (0, -.72, .05), .6, .78), -(y + .72)); return [(d - .06 * fbm(np.arctan2(x, z + .5) * 9, y * 1.2, 2), _J('#5c5c62', .6, 'wood', dark='#1c1a1c', edge=.9))]
    p.lay(solid(f, '#ffe8a0', tilt=(8, 0)), shadow=1); d = torn([(-.98, .1), (-.8, .7), (-.3, 1.4), (1.1, 1.4), (.96, .2), (.6, -.1), (.2, .04), (-.2, -.12), (-.6, .06)], 6, .2, 5); strands(p, ('#3c200c', '#94683c', '#e8c890'), lambda x, y: -90 + 34 * x, 520, .4, .03, d, 8); d = torn([(-.3, .92), (1.4, .5), (1.4, 1.4), (-.3, 1.4)], 9, .1, 4); p.lay(skin(full('#8a2c24') * (.5 + .7 * fbm(X * 3 + Y, Y * 7, 4))[..., None], .3 * fbm(X * 2, Y * 5, 4), outlined(d, .015)), shadow=.8); return p

# ---- gems, crystals, glass ----

def glassy(col, dark, lit=None, glow=.12): return _J(col, 1.3, 'ice', 40, dark=dark, glow=glow, edge=1.3)
def crystal(q, a, b, r, seed=0, sides=6, tip=.35, foot=.12):
    """A six-sided crystal from a to b, pointed at b and blunter at a."""
    a, b = V(*a), V(*b); u = b - a; L = length(u); u = u / L; s = np.cross(u, V(.2, .1, 1)); s /= length(s); t = np.cross(u, s); w = q - a; h = w @ u; d = np.full(len(q), -9., np.float32)
    for i in range(sides): k = 2 * math.pi * i / sides + seed; n = s * math.cos(k) + t * math.sin(k); m = w @ n; d = np.maximum(d, m - r * (1 - .1 * (i % 2))); d = np.maximum(d, (m - r) * .8 + (h - L * (1 - tip)) * r / (L * tip) * .8); d = np.maximum(d, (m - r) * .7 - (h - L * foot) * r * .55 / (L * foot) * .7)
    return d
def cutgem(m, r=.8, seed=1, k=(1, 1, .7), at=(0, 0, 0), rough=False, turnz=0):
    """A stone cut (or, `rough`, broken) in flat bright faces."""
    g = np.random.default_rng(seed)
    if rough: c = np.arange(7) * 2 * math.pi / 7 + g.uniform(-.3, .3, 7); t = g.uniform(-.1, .35, 7); A = np.r_[np.stack([np.cos(c), np.sin(c), t], 1), np.stack([np.cos(c[::2] + .5) * .7, np.sin(c[::2] + .5) * .7, 0 * c[::2] + .72], 1)]; A /= np.linalg.norm(A, axis=1)[:, None]; h = np.r_[g.uniform(.5, .95, 7), g.uniform(.5, .74, 4)]
    else:
        A, h = [(0, 0, 1)], [.62]
        for i in range(6): c = math.radians(60 * i + 30); A.append((math.cos(c), math.sin(c), 0)); h.append(.86); A.append((math.cos(c) * .74, math.sin(c) * .74, .67)); h.append(.86); c += math.radians(30); A.append((math.cos(c) * .5, math.sin(c) * .5, .86)); h.append(.8)
        A, h = np.array(A), np.array(h)
    A = A.astype(np.float32)
    def f(q): e = rot((q - V(*at)) / r, z=turnz) / V(*k); return [(np.maximum(np.max(e @ A.T - h, 1), length(e) - 1.45) * r * min(k) * .85, m)]
    return f
@junk('datacrystal02', 'datacrystal03')
def spar(n):
    vi = n[-1] == '2'; p = Pic('#5a1ca0' if vi else '#a05410', '#0c0424' if vi else '#241004', seed=1101); p.add(rays('#c060ff' if vi else '#ffc040', (.05, -.1), 26, 5, .1, .7)); p.add(flare('#b050ff' if vi else '#ff9c20', (.05, -.1), 1.0, .7)); p.lay(solid(lambda q: [(crystal(q, (.62, -.92, 0), (-.68, .98, 0), .42, .3, tip=.62, foot=.2), glassy('#5848e0' if vi else '#b05cd8', '#1c0c60' if vi else '#4c1060', glow=.2))], '#e0c0ff'), shadow=.5, halo='#a040ff' if vi else '#ffb030', halok=1.0); return p
def _cluster(col, dark, hot, spec, burst):
    p = Pic(hot, dark, seed=1103)
    if burst: p.add(flare(burst, (0, -.5), .9, .9))
    p.lay(solid(lambda q: [(np.minimum.reduce([crystal(q, a, b, r, i, tip=t) for i, (a, b, r, t) in enumerate(spec)]), glassy(col, '#5a2470' if burst else '#a03c50', glow=.22))], '#ffffff'), shadow=.5, halo=burst or '#ff90a0', halok=.8); return p
@junk('datacrystal07')
def cluster7(): return _cluster('#a088ff', '#140830', '#4a2c88', (((-.1, -.9, 0), (.62, .92, .1), .3, .4), ((-.1, -.7, .1), (-.78, .56, .2), .2, .5), ((.0, -.7, .3), (-.24, .28, .5), .2, .5), ((.1, -.8, .2), (.96, .06, .2), .2, .5), ((-.1, -.8, .3), (-.98, -.12, .3), .18, .5), ((.2, -.9, .4), (.5, -.1, .5), .16, .5)), '#ff70f0')
@junk('datacrystal11')
def cluster11(): return _cluster('#f4a8a4', '#1c080c', '#5a2830', (((.5, -.7, 0), (-.72, .9, .1), .3, .4), ((.7, -.8, .1), (.5, .8, .2), .24, .4), ((.6, -.8, .3), (-.94, -.42, .3), .24, .45), ((.9, -.9, .3), (-.3, -.98, .4), .16, .4), ((.8, -.8, .3), (1.1, .3, .2), .16, .4)), None)
def _gems(m, stones, hot, dark, halo, seed, k=.4, **o): return show(lambda q: [(np.minimum.reduce([cutgem(m, r, sd, kk, (x, y, z), rough, a)(q)[0][0] for x, y, z, r, sd, kk, rough, a in stones]), m)], hot, dark, z=.98, rim='#ffffff', halo=halo, halok=k, seed=seed, **o)
@junk('misc_gem_diamond_02')
def diamond2(): return _gems(glassy('#d8dce4', '#5c6470'), ((0, 0, 0, .98, 2, (.96, 1, .8), False, 14),), '#3c4048', '#0c0c10', '#ffffff', 1)
@junk('misc_gem_diamond_03')
def diamond3(): return _gems(glassy('#d4d8e0', '#4c5460'), ((-.34, .56, 0, .62, 5, (1.05, .66, .6), True, 20), (.5, -.44, 0, .66, 9, (.9, .8, .6), True, -14)), '#30343c', '#08080a', '#ffffff', 2)
@junk('misc_gem_emerald_02')
def emerald2():
    m = glassy('#20c830', '#04480c', glow=.2)
    def f(q): x, y, z = rot(q, z=-6).T; o = np.maximum(np.abs(x) - .9, np.abs(y) - .78); o = np.maximum(o, np.abs(x * .62 + y * .78) - .9); o = np.maximum(o, np.abs(-x * .62 + y * .78) - .78); return [(np.maximum(np.maximum(o, o * .7 + z * .7 - .12), np.abs(z) - .34) * .9 , m)]
    p = show(f, '#1c4a20', '#041006', z=1.04, halo='#40ff40', halok=.6, rim='#d0ffc0'); g = np.maximum(np.abs(X * .9 + Y * .1), np.abs(Y)); 
    for a, b in (((-.5, .3), (.56, -.34)), ((.44, .44), (-.42, -.44)), ((-.5, .3), (-.42, -.44)), ((-.12, .5), (.1, -.5)), ((.44, .44), (.56, -.34))): d, w = _line(np.array([a, b])); p.add(rgb('#a0ff90') * (np.exp(-(d / .016) ** 2) * .5)[..., None])
    return p
@junk('misc_gem_emeraldrough_01')
def emeralds(): return _gems(glassy('#28b030', '#043c08'), ((.0, .6, 0, .42, 3, (1, .8, .8), True, 0), (-.52, -.42, 0, .54, 6, (.9, 1, .8), True, 0), (.56, -.3, .1, .5, 8, (.9, .9, .8), True, 0)), '#18381c', '#040c04', '#40ff40', 4)
@junk('misc_gem_flamespessarite_01')
def garnets(): return _gems(glassy('#e07c28', '#5a2004'), ((.4, .3, 0, .64, 3, (1, .9, .8), True, 0), (-.72, .5, 0, .34, 6, (.8, 1, .8), True, 0), (-.22, -.7, .1, .38, 8, (1.1, .7, .8), True, 0)), '#1c3034', '#040a0c', '#ffa040', 5)
@junk('misc_gem_flamespessarite_03')
def garnet(): return _gems(glassy('#d08828', '#5a2c04', glow=.2), ((0, .04, 0, .9, 12, (.96, .84, .8), True, -20),), '#4a2808', '#120802', '#ff9c20', 6, .8)
@junk('misc_gem_ruby_03')
def rubies(): return _gems(glassy('#e01c30', '#50040c', glow=.16), ((-.42, -.14, 0, .74, 4, (.84, 1, .8), True, 0), (.36, .7, 0, .34, 6, (1, .9, .8), True, 0), (.86, -.52, .1, .52, 9, (.7, 1.1, .8), True, 0)), '#3a1418', '#0c0406', '#ff5060', 7)
@junk('misc_gem_sapphire_03')
def sapphires(): return _gems(glassy('#6058e8', '#140c58', glow=.18), ((.46, -.1, 0, .76, 4, (.84, 1, .8), True, 10), (-.56, .58, 0, .38, 6, (1, .9, .8), True, 0), (-.62, -.56, .1, .44, 8, (1.2, .8, .8), True, 0)), '#241c4c', '#06040c', '#a080ff', 8, .5)
@junk('misc_gem_pearl_06')
def pearl():
    p = Pic('#209080', '#042824', seed=1110); n = fbm(X * 3, Y * 3, 4); p.add(rgb('#30ffb8') * (np.exp(-((np.hypot(X, Y) - .5) / .5) ** 2) * (.5 + .8 * n))[..., None]); p.lay(solid(lambda q: [(length(q) - .72, _J('#b8f0f0', 1.2, 'brush', 20, dark='#4cb8b0', glow=.5))], '#ffffff'), shadow=.2, halo='#60ffd0', halok=1); p.add(flare('#ffffff', (-.12, .14), .55, .5)); return p
def _orb(col, dark, ring, hot, bk, spark, seed):
    p = Pic(hot, bk, seed=seed); g = fbm(X * 4, Y * 4, seed)
    p.lay(solid(lambda q: [(length(q) - .74, _J(col, 1.4, 'brush', 30, dark=dark, glow=.15)), (hoop(q, (0, 0, 0), .84, .1) + .05 * fbm(q[:, 0] * 5, q[:, 1] * 5, 3), ring)], '#ffffff', zoom=1.02), shadow=.6, halo=spark, halok=.6); return p
@junk('misc_orb_03')
def orb3(): p = _orb('#7c1ca8', '#1c0430', _J('#e8a838', .9, 'metal', dark='#6a2c04'), '#5a2c10', '#140604', '#ff9c40', 1112); p.add(star('#ffb060', (0, .04), .95, .9, 20)); p.add(star('#ffb060', (0, .04), .7, .6, 62)); p.add(flare('#ffd8a0', (0, .04), .16, .8)); return p

# ---- goo ----

def goo(col, dark, lit, hot, bk, seed):
    """Slime running down from the top right in long lobes, drops flying off it."""
    p = Pic(hot, bk, seed=seed); d = 9 + 0 * X
    for x, y, r in ((-.72, -.72, .52), (-.2, -.5, .4), (.16, -.16, .28), (.4, .16, .24), (.66, .44, .2), (.92, .74, .18), (1.1, .96, .18), (-.4, -1.0, .3), (.5, -.2, .1), (.1, .24, .12)): d = join(d, np.hypot(X - x, Y - y) - r, .2)
    for x, y, r in ((-.18, -.2, .1), (.2, -.4, .08), (.56, .16, .09), ): d = np.maximum(d, r - np.hypot((X - x) * .8, Y - y))
    d = d + .06 * (noise(X * 5, Y * 5, seed) - .5); f = fbm(X * 2.4 + Y * 2.4, (X - Y) * 1.4, seed); e = -d; v = np.clip(.16 + .34 * f + .5 * np.exp(-((e - .035) / .03) ** 2) + .24 * smooth(.3, -.4, X - Y + .3) * smooth(.03, .12, e), 0, 1); h = .32 * np.sqrt(np.clip(e, 0, .22)) + .05 * f; p.lay(skin(ramp(v, (0, dark), (.5, col), (1, lit)), h, outlined(e, .015), 1.3, .9, 30), shadow=.8, halo=col, halok=.5)
    for x, y, r in ((-.62, -.52, .2), (.3, .02, .1), (-.2, -.8, .1)): bubble(p, x, y, r, col, .9)
    for x, y, r in ((-.5, .52, .17), (-.12, .8, .1), (-.86, .2, .09), (.66, -.34, .13), (.9, -.7, .08), (-.24, .3, .07), (.3, .92, .06)): bubble(p, x, y, r, col)
    return p
@junk('misc_slime_01')
def slime1(): return goo('#4cc010', '#0a3404', '#dcff70', '#1c5410', '#041204', 1121)
@junk('misc_slime_02')
def slime2(): return goo('#34323c', '#08080c', '#c0bccc', '#38307c', '#0a081c', 1122)
@junk('ability_creature_poison_06')
def ooze():
    p = Pic('#1c5c0c', '#041404', seed=1123); g = np.random.default_rng(3)
    for i in range(6): x = g.uniform(-.8, .8); c = curve([(x, -.3, 0), (x + g.uniform(-.2, .2), .2, 0), (x + g.uniform(-.3, .3), .9, 0)], 14)[:, :2]; d, w = _line(c, (1, .3)); p.add(rgb('#60d020') * (np.exp(-(d / .05) ** 2) * .25)[..., None])
    p.lay(skin(ramp(fbm(X * 3, Y * 8, 3), (0, '#0c3c04'), (.6, '#48b014'), (1, '#a8f040')), .1 * fbm(X * 3, Y * 8, 3), outlined(-Y - .5 + .05 * np.sin(X * 6)), 1, .5), shadow=.4); p.lay(solid(lambda q: [(ball(q, (.02, -.5, 0), (.82, .56, .6)), _J('#58d014', 1.5, 'brush', 30, dark='#0c4004', glow=.18))], '#e8ff90'), shadow=.7, halo='#80ff30', halok=.7)
    for x, y, r in ((-.62, .44, .24), (.26, .32, .12), (.72, .92, .2), (-.12, .74, .07)): bubble(p, x, y, r, '#48c010')
    return p
@junk('ammo_firetar')
def tarball(): p = Pic('#e0641c', '#5a1404', seed=1124); p.add(fire(at=(-.1, -.7), h=2.2, w=1.0, seed=4)); p.add(rgb('#ff7a20') * (fbm(X * 3, Y * 1.6 - .5, 5) * smooth(1.2, .4, np.hypot(X, Y)) * .9)[..., None]); d = np.minimum(np.hypot(X + .22, Y + .1) - .47, np.hypot((X - .3) * 1.15, Y - .16) - .5) - .06 * (noise(X * 5, Y * 5, 3) - .3); p.add(rgb('#ffe070') * (np.exp(-((d - .05) / .06) ** 2) * 1.2)[..., None]); p.add(rgb('#ff5010') * (np.exp(-((d - .2) / .12) ** 2) * .6)[..., None]); p.lay(solid(lambda q: [(join(ball(q, (-.22, -.1, 0), (.48, .48, .46)), ball(q, (.3, .16, 0), (.42, .5, .46)), .2) + .03 * fbm(q[:, 0] * 4, q[:, 1] * 4, 2), _J('#4c1c10', 1.3, 'brush', 22, dark='#140402'))], '#ffa040'), shadow=.2); return p
@junk('spell_shadow_lifedrain')
def reddrop():
    p = Pic('#5a0c08', '#120202', seed=1125)
    for x, L, r in ((-.78, .3, .1), (-.5, -.5, .06), (.62, .1, .13), (.92, -.9, .08)): p.lay(solid(lambda q: [(join(rod(q, (x, 1.3, 0), (x, -L * 0 + L * -1 + .0, 0), .035, .05), ball(q, (x, -L, 0), (r, r * 1.3, r)), .1), _J('#8a1410', 1.2, dark='#240202'))], '#ff8060'), shadow=.3)
    p.lay(solid(lambda q: [(join(ball(q, (0, -.24, 0), (.46, .48, .46)), fang(q, [(0, -.1, 0), (0, .4, 0), (0, 1.15, 0)], .4, .06, .8, 0), .1), _J('#c0140c', 1.6, 'brush', 30, dark='#300202', glow=.1))], '#ffb090'), shadow=.7, halo='#ff3020', halok=.5); p.add(star('#ff9070', (-.16, -.02), .7, .8, 22)); p.add(star('#ff9070', (-.16, -.02), .4, .5, 66)); p.add(flare('#ffc0a0', (-.16, -.02), .12, .7)); return p

# ---- plants, wood, shells, fungus ----

def leafed(p, spec, cols, seed=1, vein='#d8f0a0', saw=0, wid=.32, sh=.9):
    """Leaves from their foot to their tip: (x0, y0, x1, y1, width)."""
    for i, (x0, y0, x1, y1, w) in enumerate(spec):
        L = math.hypot(x1 - x0, y1 - y0); u = np.array([(x1 - x0) / L, (y1 - y0) / L]); a = ((X - x0) * u[0] + (Y - y0) * u[1]) / L; b = (-(X - x0) * u[1] + (Y - y0) * u[0]) / L + .1 * np.sin(np.clip(a, 0, 1) * 3.1) * (1 if i % 2 else -1); W = w / L * np.sin(np.clip(a, 0, 1) ** .7 * math.pi) ** .8; W = W * (1 - saw * np.abs(np.sin((a - np.abs(b) * .6) * 22)))
        v = noise((a - np.abs(b) * .8) * 14, np.sign(b) * 3, seed + i); c = ramp(np.clip(.26 + .2 * v + .3 * (b > 0) + .26 * a, 0, 1), (0, cols[0]), (.5, cols[1]), (1, cols[2])); m = np.exp(-(b / .02) ** 2) * (a > 0) * (a < .95); r = smooth(.9, 1, np.abs(np.sin((a - np.abs(b) * .8) * 14))) * .28; c = mix(c, full(vein), np.maximum(m, r) * .7); p.lay(skin(c, .2 * (W - np.abs(b)) + .06 * v, outlined((W - np.abs(b)) * L, .012) * (a > 0) * (a < 1), 1.2, .35, 16), shadow=sh)
    return p
def bough(p, pts, r0, r1, col='#7a5a38', dark='#241408', seed=2, lit='#e8d0a0', knots=.04):
    p.lay(solid(lambda q: [(snake(q, pts, lambda t: r0 + (r1 - r0) * t + knots * np.sin(t * 17) * .5, .05, seed), _J(col, .25, 'wood', dark=dark, edge=.8))], lit), shadow=.9); return p
@junk('misc_branch_01')
def branch():
    p = Pic('#2c3430', '#080a08', seed=1130); G = ('#0c2c10', '#2c7830', '#a0dc6c'); leafed(p, ((-.46, .1, -.8, .72, .2), (-.5, .1, -1.0, .3, .17), (.3, .4, .1, .98, .16), (-.36, -.2, -.2, -.9, .2), (-.4, -.1, -.86, -.66, .18)), G, 2); bough(p, [(1.1, .98, 0), (.62, .72, 0), (.36, .2, .05), (-.2, .16, .05), (-.7, -.0, 0), (-1.1, -.1, 0)], .15, .1); bough(p, [(.36, .2, 0), (.1, .5, 0), (.0, .7, 0)], .08, .04); leafed(p, ((.44, .1, .98, .3, .22), (.44, -.1, .9, -.62, .24)), G, 5)
    p.lay(solid(lambda q: [(np.minimum.reduce([length(q - V(x, y, .2)) - r for x, y, r in ((.32, .1, .13), (.18, -.08, .12), (.42, -.12, .13))]), _J('#d02c1c', 1.2, dark='#4a0804'))], '#ffc0a0'), shadow=.8); return p
@junk('misc_herb_02')
def lily():
    p = Pic('#33301c', '#0b0a05', seed=1131); bough(p, [(.1, -.8, 0), (-.05, -.3, 0), (-.36, .3, 0)], .05, .06, '#78883c', '#242c08'); bough(p, [(.5, -.9, 0), (.62, -.2, 0), (.6, .3, 0)], .05, .06, '#78883c', '#242c08'); Y3 = ('#a04408', '#f0982c', '#ffe490')
    leafed(p, ((-.36, .46, -1.0, .74, .22), (-.36, .46, -.72, 1.05, .22), (-.36, .46, -.06, 1.08, .22), (-.36, .46, .26, .62, .2), (-.36, .46, -.3, .02, .2)), Y3, 3, '#fff4c0'); leafed(p, ((.6, .34, .34, .88, .18), (.6, .34, .66, 1.0, .18), (.6, .34, .98, .8, .18)), Y3, 8, '#fff4c0'); leafed(p, ((.3, -.7, -.3, -.5, .16), (.3, -.7, 1.1, -.5, .2), (.1, -.86, 1.0, -.9, .2), (.0, -.8, -.9, -.2, .16), (-.5, -.4, -.96, -.8, .12)), ('#2c3808', '#74903c', '#d0dc84'), 5); p.add(flare('#ffe060', (-.36, .5), .3, .5)); return p
@junk('misc_herb_04')
def aloe():
    p = Pic('#26361f', '#060a05', seed=1132)
    for i, P in enumerate(([(-.9, -.2, 0), (-.86, .4, 0), (-.8, 1.0, 0)], [(-.9, -1.0, 0), (-.2, -.2, 0), (.9, .95, 0)], [(-.7, -1.1, 0), (.2, -.66, 0), (1.2, -.4, 0)])):
        def f(q, P=P, i=i): d, t, a = bend(q, P); r = (.16, .3, .3)[i] * (1 - t) ** .75 + .01; th = np.abs(np.sin(t * (26, 40, 34)[i])) ** 12 * .07 * (np.abs(np.sin(a)) < .5) * (1 - t); return [((d - r - th + .012 * noise(a * 6, t * 3, 3)) * .5, _J('#4c9c34', .9, 'brush', dark='#0c3408', edge=1.1))]
        p.lay(solid(f, '#e0ffb0'), shadow=1)
    return p
@junk('misc_herb_06')
def tangle():
    p = Pic('#2c2a18', '#080804', seed=1133); g = np.random.default_rng(6)
    for i in range(20):
        x, y = g.uniform(-.9, .9), g.uniform(-1.05, -.3); c = [(x, y)]; a = g.uniform(50, 130)
        for k in range(6): a += g.uniform(-60, 60); c.append((c[-1][0] + .24 * math.cos(math.radians(a)), c[-1][1] + .24 * math.sin(math.radians(a))))
        C = curve([(*q, 0) for q in c], 16)[:, :2]; d, w = _line(C, (1, .3)); z = .05 * w; m = smooth(1.2, .7, d / z); p.dim(smooth(2.6, 1, d / z), .6); p.paint(ramp(np.clip(.3 + .5 * i / 26 + .5 * (1 - d / z) * .5 + .2 * np.sin(X * 60 + Y * 40), 0, 1), (0, '#4a2004'), (.5, '#b06818'), (1, '#f0b850')), m)
        if i % 4 or i < 4: e = C[-1]; leafed(p, [(e[0], e[1], e[0] + g.uniform(-.2, .2), e[1] + .2, .09), (e[0], e[1], e[0] + g.uniform(-.24, .24), e[1] + .1, .08)], ('#1c2c08', '#5c7820', '#b8cc60'), i, sh=.5)
    return p
@junk('misc_herb_11')
def oakleaf():
    p = Pic('#2c3018', '#080a04', seed=1134); x, y = turn(X, Y, -45); x, y = -y * 1 + 0, x; u = (X + .92) * -.0; a = ((X - .95) * -.74 + (Y + 1.0) * .67) / 2.35; b = (X - .95) * .67 + (Y + 1.0) * .74 - .16 * np.sin(np.clip(a, 0, 1) * 3); a = np.clip(a, 0, 1); W = .52 * np.clip(np.sin(a ** .8 * math.pi), 0, 1) ** .6 * (.34 + .66 * np.abs(np.sin(a * 11 - np.abs(b) * 2.6)) ** .6); s = np.abs(np.sin(a * 11 - np.abs(b) * 2.6 + 1.57)); n = fbm(X * 4, Y * 4, 5); hole = np.minimum.reduce([np.hypot(X - q, Y - w) - r for q, w, r in ((.02, .3, .07), (.3, .0, .06), (-.02, -.12, .06), (.4, .3, .05))]) + .03 * (n - .5)
    d = np.minimum(W - np.abs(b), hole); c = ramp(np.clip(.2 + .5 * n + .25 * (b < 0) + .15 * a, 0, 1), (0, '#3c4c08'), (.5, '#9cac18'), (1, '#f0ec70')); c = mix(c, full('#f4f0a0'), np.exp(-(b / .022) ** 2) * .9); c = mix(c, full('#e0e080'), smooth(.93, 1, 1 - s) * .5); c = mix(c, full('#5a4408'), smooth(.06, .0, d) * .8); p.lay(skin(c, .25 * np.clip(W - np.abs(b), 0, .4) + .06 * s + .05 * n, outlined(d, .012) * (a > 0) * (a < 1), 1.2, .35, 14), shadow=1, halo='#a0b020', halok=.3); return p
@junk('misc_herb_13')
def violet():
    p = Pic('#241630', '#050308', seed=1138); F = ('#200858', '#5c28bc', '#b084f0'); leafed(p, ((-.02, .04, -1.06, .5, .34), (-.02, .04, 1.02, .82, .4), (-.02, .04, 1.08, -.36, .36), (-.02, .04, -.8, -.92, .36), (-.02, .04, .34, -1.1, .36)), F, 4, '#f0dcff', wid=.03, sh=1); p.dim(np.exp(-((X + .02) ** 2 + (Y - .04) ** 2) / .03), .6)
    d, w = _line(np.array([(0, .04), (-.1, .4), (-.26, .78)])); p.dim(smooth(.1, .02, d), .5); p.paint(ramp(np.clip(1.2 - d / .05, 0, 1), (0, '#6c4a10'), (.6, '#e0b040'), (1, '#fff0a8')), np.clip(1.6 - d / .03, 0, 1))
    for k, (x, y) in enumerate(((-.3, .92), (-.16, .88), (-.4, .78), (-.24, .74), (-.1, .72), (-.34, 1.02))): p.lay(solid(lambda q, x=x, y=y: [(ball(q, (x, y, .2), (.075, .075, .075)), _J('#e8b838', 1, dark='#6a3c08'))], '#fff4c0'), shadow=.6)
    p.add(flare('#c890ff', (-.0, .04), .3, .5)); return p
@junk('misc_herb_15')
def vine():
    p = Pic('#33291c', '#0b0805', seed=1135)
    def f(q):
        P = [(1.0 * (1 - .068 * i) * math.cos(1.0 * i - 1.2), 1.0 * (1 - .068 * i) * math.sin(1.0 * i - 1.2), .02 * i) for i in range(14)]; d, t, a = bend(q, P, 60); r = .03 + .12 * (1 - t) ** .8; m = d - r + .02 * noise(a * 3, t * 40, 3); th = None; c = curve(P, 60)
        for k in range(3, 56, 5): e = c[k]; o = e / max(1e-6, math.hypot(e[0], e[1])); s = 1 if k % 2 else -1; L = .2 * (1 - k / 80); g = fang(q, [tuple(e), tuple(e + o * s * L * .7 + V(0, 0, .1)), tuple(e + o * s * L + V(-o[1], o[0], 0) * .14)], .07, .006); th = g if th is None else np.minimum(th, g)
        return [(m * .7, _J('#8a6440', .5, 'wood', dark='#2c1808', edge=.9)), (th, _J('#e8c878', .9, 'bone', dark='#6a4410'))]
    p.lay(solid(f, '#ffe8c0', zoom=.98), shadow=1); return p
@junk('misc_herb_19')
def firelily():
    p = Pic('#5a1808', '#160402', seed=1136); p.add(flare('#ff5010', (-.0, .05), 1, .4)); bough(p, [(.2, -.1, 0), (.7, -.6, 0), (1.05, -.4, 0)], .05, .03, '#5c7c30', '#1c2808'); F = ('#6a0c04', '#e04814', '#ffd860'); leafed(p, ((.0, .0, .96, .56, .2), (.0, .0, .5, 1.0, .18), (.0, .0, -.96, .12, .2), (.0, .0, -.7, -.7, .2), (.0, .0, .1, -1.0, .2), (.0, .0, .8, -.36, .2), (.0, .0, -.4, .66, .16)), F, 3, '#fff0a0')
    for k in range(5): e = (-.62 + .1 * k * (-1) ** k, .72 + .08 * (k % 3)); d, w = _line(np.array([(0, 0), (-.3, .3 + .05 * k), e])); p.paint(full('#ffd870'), np.clip(1.4 - d / .014, 0, 1)); p.add(flare('#ffe890', e, .12, 1.0))
    p.add(flare('#fff080', (.0, .02), .24, .8)); return p
@junk('misc_flower_04')
def aster():
    p = Pic('#2c1c34', '#08060a', seed=1137); bough(p, [(.6, -1.1, 0), (.36, -.6, 0), (.2, -.2, 0)], .08, .14, '#6a8c34', '#1c2c08'); leafed(p, ((.2, -.6, -.3, -1.0, .16), (.4, -.8, 1.1, -.9, .16), (.9, -1.0, 1.0, .8, .06)), ('#1c3008', '#5c8c28', '#b8dc70'), 4); F = ('#50085c', '#b830c0', '#ffa8e8'); g = np.random.default_rng(3); sp = [(.0, .1, math.cos(t) * .98 - .02, .1 + math.sin(t) * .62 + .12, .11) for t in np.linspace(.0, 6.28, 19)[:-1]]; sp.sort(key=lambda q: -q[3]); leafed(p, sp, F, 3, '#ffd0f8', wid=.1, sh=.8); leafed(p, [(.0, .12, math.cos(t) * .5, .14 + math.sin(t) * .32, .08) for t in np.linspace(.3, 6.5, 13)], ('#280868', '#7030d0', '#d090ff'), 9, '#c090ff', sh=.7); p.dim(np.exp(-((X / .16) ** 2 + ((Y - .14) / .1) ** 2)), .7); return p
def _shroom(p, x, y, r, h, cap, capd, stem, stemd, squash=.7, tall=.6, lean=0, lit='#ffffff'):
    def f(q): e = rot(q - V(x, y, 0), z=lean); d = np.maximum(ball(e, (0, 0, 0), (r, r * squash * (1 if tall < 1 else tall), r)), -(e[:, 1] + .02 * np.sin(np.arctan2(e[:, 2], e[:, 0]) * 9) + .04)); d = np.minimum(d, np.maximum(ball(e, (0, -.02, 0), (r * 1.02, r * .16, r * 1.02)), 0 * e[:, 0] - 9)); s = join(rod(e, (0, 0, 0), (.03, -h, .02), r * .28, r * .32), ball(e, (.03, -h, .02), (r * .4, r * .16, r * .36)), .06); return [(d + .02 * fbm(e[:, 0] * 6 / r, e[:, 1] * 3 / r, 3), _J(cap, .6, 'brush', dark=capd, edge=.9)), (s, _J(stem, .3, 'wood', dark=stemd))]
    p.lay(solid(f, lit), shadow=.9)
@junk('mushroom_12')
def shroom12(): p = Pic('#33302e', '#0a0909', seed=1140); _shroom(p, 0, -.06, .9, .7, '#d4d4d8', '#5c5a60', '#d0ccc4', '#5c544c', .9); return p
@junk('mushroom_09')
def shroom9():
    p = Pic('#1c4c1c', '#061006', seed=1141); p.add(flare('#40c040', (0, 0), 1.0, .5))
    for x, y, r, h, l in ((.2, .34, .34, .8, -4), (-.4, .1, .36, .8, 8), (.5, -.06, .38, .7, -8)): _shroom(p, x, y, r, h, '#6a4c84', '#20102c', '#c0b098', '#4a3c2c', 1, 1.9, l, '#d0f0b0')
    return p
@junk('misc_shell_01')
def clam():
    def f(q): e = rot(q, z=-34); x, y, z = e.T; w = .3 + .46 * smooth(.9, -.4, y); d = (length(np.stack([x / w, (y + .02) / .98, z / .55], -1)) - 1) * .5; r = np.hypot(x * .8, y - .96); return [((d + .035 * np.abs(np.sin(r * 13)) ** 2 * smooth(.2, .6, r) + .015 * noise(np.arctan2(x, .98 - y) * 20, r * 4, 3)) * .6, _J('#948c98', .7, 'brush', dark='#2c2830', edge=1))]
    return show(f, z=.98, at=(.02, -.02))
@junk('misc_shell_04')
def snail():
    p = Pic('#38281c', '#0c0805', seed=1143)
    def f(q):
        P, R = [], []
        for i in range(17): t = i / 16 * 4.6 * math.pi / 1.55; k = math.exp(-.2 * t); P.append((-.42 + .3 * (1 - k) * 0 + 1.05 * k * math.cos(-t + .2) * .98 + .0, -.1 + 1.0 * k * math.sin(t * 1 + 3.5) , .3 * (1 - k)))
        d, t, a = bend(q, P, 70); r = .46 * np.exp(-.2 * t * 9.32) + .01; return [((d - r + .015 * np.abs(np.sin(t * 60))) * .6, _J('#d08c50', .9, 'brush', dark='#6a2808', edge=1))]
    u, v = X + .34, Y + .12; r = np.hypot(u, v); th = np.arctan2(v, u); k = np.log(np.maximum(r, .02) / 1.24) / .23 + (th + .9) ; ph = (k / (2 * math.pi)) % 1; e = np.minimum(ph, 1 - ph); o = np.maximum(np.hypot(X + .3, (Y + .1) * 1.02) - .7, -9); o = np.minimum(o, np.hypot((X - .3) / 1.0, (Y - .0) / 1.12) - .74); o = np.minimum(o, np.maximum(np.hypot(X - .5, (Y + .46) * 1.2) - .5, 0 * X - 9)); g = noise(th * 9 + k, r * 2, 4); g2 = noise(th * 24, r * 3, 5); c = ramp(np.clip(.15 + .9 * np.sin(ph * math.pi) ** .7 * .6 + .3 * (g - .3) + .16 * g2, 0, 1), (0, '#5a2008'), (.45, '#c8703c'), (.75, '#ecc08c'), (1, '#fff4e0')); p.lay(skin(c, .3 * np.sin(ph * math.pi) ** .8 * np.clip(r + .15, 0, .8) + .02 * g2 - .12 * r * r, outlined(-o, .012), 1.4, .5, 16), shadow=1, halo='#e09050', halok=.35); return p
@junk('misc_root_01')
def root1():
    def f(q): return [(np.minimum.reduce([fang(q, [(-.1, -.9, 0), (.44, -.8, .05), (.72, -.2, .05), (.62, .5, .05), (.1, .92, 0), (-.5, .82, 0), (-.84, .3, 0), (-.72, -.0, 0)], .36, .02, .75, .1), fang(q, [(.5, -.5, .1), (.96, -.62, .1), (1.1, -.98, .05)], .16, .02, .8, .05), fang(q, [(.42, -.4, .15), (.2, -.1, .2), (.3, .2, .15)], .12, .01), fang(q, [(-.1, -.86, 0), (-.4, -.8, .05), (-.56, -.96, 0)], .16, .02), fang(q, [(.66, .4, .1), (.9, .7, .1), (.86, .96, 0)], .09, .01)]), _J('#94844c', .4, 'wood', dark='#2c2408', edge=1))]
    return show(f, z=.96)
@junk('misc_root_02')
def root2():
    p = Pic('#2050a8', '#060c2c', seed=1145); r, th = np.hypot(X + .24, Y - .2), np.arctan2(Y - .2, X + .24); p.add(rgb('#4090ff') * (smooth(.6, 1, np.sin(th + np.log(r + .05) * 3.2)) * smooth(.75, .2, r) * .5)[..., None]); m = _J('#c08850', .5, 'wood', dark='#3c1c08', edge=1)
    def f(q): R = [fang(q, [(.6 + dx, 1.1, 0), (.62 + dx, .5, .1), (.46 + dx, -.1, .15), (-.1 + dx * .4, -.42 - dx * .5, .15), (-.7, -.26 - dx, .1), (-1.1, .1 - dx, 0)], .17, .1, 1, .03) for dx in (0, .28, .54)] + [fang(q, [(-1.0, -.1, 0), (-.96, .5, .05), (-.4, .92, .05), (.3, .84, .05), (.6, .4, .05)], .1, .08, 1, .02), snake(q, [(.42, -.5, .3), (.7, -.32, .34), (.82, -.6, .34), (.56, -.76, .34), (.46, -.6, .34)], .08), snake(q, [(-.5, -.66, .3), (-.28, -.5, .34), (-.14, -.76, .34), (-.4, -.86, .34)], .07)]; return [(np.minimum.reduce(R), m)]
    p.lay(solid(f, '#ffe8c0'), shadow=1); return p
@junk('spell_nature_rejuvenation')
def leafglow():
    p = Pic('#7a1c98', '#1c0428', seed=1146); H = [(0, .98), (.16, .56), (.36, .72), (.36, .4), (.86, .46), (.62, .2), (.98, -.02), (.5, -.12), (.62, -.5), (.22, -.36), (.08, -.6), (.06, -1.0)]; O = H + [(-x, y) for x, y in H[:0:-1]]; d = flat(O) + .03 * (noise(X * 7, Y * 7, 3) - .5); p.add(rgb('#f060ff') * (np.exp(-((d + .04) / .045) ** 2) * 1.1)[..., None]); p.add(rgb('#e060ff') * (smooth(.62, .8, noise(X * 9, Y * 9, 6)) * smooth(.0, -.2, d) * .35)[..., None])
    n = fbm(X * 5, Y * 5, 4); v = 0 * X
    for x, y in ((0, .92), (.8, .42), (.9, -.02), (.56, -.44), (-.8, .42), (-.9, -.02), (-.56, -.44)): e, w = _line(np.array([(0, -.4), (x, y)]), (1, .4)); v = np.maximum(v, np.exp(-(e / (.022 * w)) ** 2))
    c = mix(ramp(n, (0, '#1c2c0c'), (1, '#4c6428')), ramp(n, (0, '#4c8c30'), (1, '#c0ec90')), smooth(-.02, .02, X)); c = mix(c, full('#dcf8b8'), v * smooth(-.02, .02, X) * .8 + v * .3); p.lay(skin(c, .3 * np.clip(d, 0, .2) + .07 * n - .05 * v + .1 * np.abs(X), outlined(d, .01), 1.2, .3, 14), shadow=.5); return p
@junk('spell_nature_naturesblessing')
def stump():
    p = Pic('#2c2858', '#08071a', seed=1147); 
    def f(q): e = rot(rot(q, z=14), x=44); x, y, z = e.T; r = np.hypot(x, z); th = np.arctan2(z, x); R = .6 + .1 * np.clip(-y, 0, 1) + .05 * np.sin(th * 7) * .7 + .03 * noise(th * 6, y * 2, 3); d = np.maximum(r - R, np.abs(y) - .62) * .8; c = np.maximum(r - R + .07, -(y - .55)) ; return [(np.maximum(d, -np.maximum(r - R + .07, .6 - np.abs(y) - 0)), _J('#7a6248', .3, 'wood', dark='#20140a', edge=1)), (np.maximum(r - R + .05, np.abs(y) - .585 - .012 * np.sin(r * 44) - .02 * (np.abs(np.sin(th * 3.5)) < .06)) * .8, _J('#d8bc88', .3, 'stone', dark='#6a4c28', edge=1))]
    p.lay(solid(f, '#fff0c8', zoom=.98, at=(-.02, .02)), shadow=1, halo='#6060c0', halok=.4); leafed(p, ((.3, .9, .9, .98, .14), (.4, .84, 1.0, .6, .14), (.2, .94, .4, 1.1, .1), (.5, .8, .9, .3, .13)), ('#0c2c1c', '#3c8c54', '#a0e098'), 3); return p
@junk('spell_nature_natureswrath')
def barktalon():
    p = Pic('#16302c', '#040a0a', seed=1148); m = _J('#8c6450', .4, 'wood', dark='#2c1610', edge=1)
    def f(q):
        d = None
        for P, r in (([(-.1, -1.1, 0), (-.14, -.3, .1), (-.3, .3, .1), (-.7, 1.0, 0)], .38), ([(.16, -1.1, 0), (.22, -.3, .1), (.3, .3, .1), (.2, 1.0, 0)], .36), ([(.3, -.5, .1), (.7, .0, .1), (.72, .5, .05), (.96, 1.0, 0)], .24), ([(-.3, -.5, .15), (-.76, -.3, .15), (-.92, .1, .1), (-.7, .4, .05)], .2), ([(-.1, -.8, .1), (-.6, -.8, .1), (-1.0, -.96, 0)], .22), ([(.2, -.8, .1), (.7, -.76, .1), (1.05, -1.0, 0)], .22)): e = fang(q, P, r, .015, .65, .08); d = e if d is None else join(d, e, .08)
        return [(d + .02 * (np.abs(np.sin(q[:, 1] * 9 + 3 * noise(q[:, 0] * 4, q[:, 1] * 2, 3))) < .12), m)]
    p.lay(solid(f, '#90fff0', zoom=.98), shadow=.6, halo='#30f0d0', halok=1.1, wide=.06); return p
@junk('tradeskillitem_03')
def logs():
    p = Pic('#332a1c', '#0b0905', seed=1149); bark, wood = _J('#8a5c30', .25, 'wood', dark='#2c1808', edge=.9), _J('#e0b870', .3, 'brush', dark='#7a4c1c', edge=.9)
    def f(q):
        e = rot(q, y=-24, x=12); d = w = None
        for i, (x, y, z) in enumerate(((-.5, -.62, .1), (.18, -.66, .1), (.86, -.62, .1), (-.18, -.02, 0), (.52, -.04, 0), (.18, .56, -.1))): c = e - V(x, y, 0); r = np.hypot(c[:, 0], c[:, 1]); th = np.arctan2(c[:, 1], c[:, 0]); a = np.maximum(r - .345 - .012 * np.sin(th * 9 + i), np.abs(e[:, 2] - z + .5) - .8); a = np.maximum(a, -np.maximum(r - .3, .27 - (e[:, 2] - z))); b = np.maximum(r - .3, np.abs(e[:, 2] - z + .5) - .78 + .004 * np.sin(r * 60) + .03 * (np.abs(np.sin(th * 2.5 + i)) < .07)); d = a if d is None else np.minimum(d, a); w = b if w is None else np.minimum(w, b)
        return [(d * .8, bark), (w * .8, wood)]
    p.lay(solid(f, '#fff0c8', zoom=.96), shadow=1); return p

# ---- things people made ----

IRON = _J('#8c929c', .9, 'metal', dark='#22252c', edge=1); BRASS = _J('#d8a040', 1.0, 'metal', dark='#4a2804', edge=1); COPPER = _J('#c06838', .9, 'metal', dark='#3c1408', edge=1); RUST = _J('#a8603c', .5, 'stone', dark='#381408', edge=1); HIDE = _J('#a8703c', .35, 'stone', dark='#3c1c08', edge=.9); PLANK = _J('#a8683c', .3, 'wood', dark='#381808', edge=.9); PAPER = _J('#e0c090', .2, 'brush', dark='#7a4c24', edge=.8)
def ringed(e, R, h, inner=0):
    """A round thing standing up along y, hollow if `inner`."""
    r = np.hypot(e[:, 0], e[:, 2]); d = np.maximum(r - R, np.abs(e[:, 1]) - h); return np.maximum(d, inner - r) if inner is not 0 else d
def stitches(q, pts, r=.03, n=8, w=.12, z=.2):
    c = curve(pts, n * 3); o = []
    for i in range(1, n * 3 - 1, 3): u = c[i + 1] - c[i - 1]; u = u / max(1e-6, length(u)); s = V(-u[1], u[0], 0) * w; o.append(rod(q, tuple(c[i] + s), tuple(c[i] - s + u * w * .5), r))
    return np.minimum.reduce(o)
def _pipe(body, rim, hole, seed):
    def f(q): e = rot(rot(q, z=-62), x=-38); return [(ringed(e, .52 + .02 * np.sin(e[:, 1] * 3), .78, .43) + .02 * fbm(e[:, 0] * 4, e[:, 1] * 4, 3), body), (np.minimum(ringed(e - V(0, -.8, 0), .62, .1, .45), ringed(e - V(0, .8, 0), .62, .1, .45)), rim), (np.maximum(ringed(e, .5, .3), 0 * e[:, 0] - 9), hole), (np.minimum.reduce([length(e - V(.62 * math.cos(a), y, .62 * math.sin(a))) - .05 for a in np.linspace(0, 6.28, 9)[:-1] for y in (-.8, .8)]), rim)]
    return show(f, z=.98, seed=seed)
@junk('bracer_07')
def bracer7(): return _pipe(_J('#5c6474', .9, 'metal', dark='#14161e', edge=1), _J('#c0c4c8', 1.0, 'metal', dark='#3a3c40'), _J('#1c1c22', .2, dark='#040406'), 1201)
@junk('bracer_10')
def bracer10(): return _pipe(COPPER, BRASS, _J('#2c1810', .2, dark='#080402'), 1202)
@junk('cask_03')
def cask():
    def f(q):
        e = rot(rot(q, z=12), x=34); r = np.hypot(e[:, 0], e[:, 2]); th = np.arctan2(e[:, 2], e[:, 0]); R = .78 + .1 * (1 - e[:, 1] ** 2); g = np.abs(((th * 8 / math.pi) % 1) - .5) * 2; d = np.maximum(r - R + .02 * smooth(.88, 1, g), np.abs(e[:, 1]) - .86); d = np.maximum(d, -np.maximum(r - R + .1, .74 - e[:, 1])); lid = np.maximum(r - R + .08, np.abs(e[:, 1] - .68) - .06 + .02 * (np.abs(((e[:, 0] * 3.2) % 1) - .5) > .44)); b = np.maximum(np.abs(r - R - .01) - .025, np.minimum(np.abs(e[:, 1] - .42) - .1, np.abs(e[:, 1] + .5) - .1)); return [(d * .8, PLANK), (lid * .8, _J('#c08850', .3, 'wood', dark='#4a240c', edge=.9)), (b * .8, IRON)]
    return show(f, z=.94, at=(.02, -.1))
@junk('drink_01')
def flask():
    m = _J('#c8ccd0', 1.3, 'metal', 34, dark='#1c1e22', edge=1.1)
    def f(q): e = rot(rot(q, z=-10), x=30, y=10); x, y, z = e.T; d = np.hypot(x / .84, (z + .25 * x * x) / .34) - 1; b = np.maximum(d * .3, np.abs(y + .42) - .78); b = np.maximum(b, -np.maximum(d * .3 + .035, .32 - y)); c = e - V(-.1, .62, .0); return [(b, m), (np.minimum(ringed(c - V(0, -.1, 0), .2, .2), np.minimum(ringed(c - V(0, .22, 0), .29, .13) + .03 * (np.abs(c[:, 1] - .22) < .03), ringed(c - V(0, .36, 0), .2, .04))), m)]
    return show(f, z=.9, at=(.02, -.04), tilt=(0, 0))
@junk('egg_02')
def egg2():
    def f(q): e = rot(q, z=28); d = (length(e / V(.68, .92 , .68) * V(1, 1, 1) * np.stack([1 + .16 * e[:, 1], 1 + 0 * e[:, 1], 1 + .16 * e[:, 1]], -1)) - 1) * .62; s = np.min([length(e - V(x, y, z)) - r for x, y, z, r in ((-.3, .52, .5, .13), (.12, .36, .6, .14), (-.36, .02, .56, .15), (.3, -.06, .6, .13), (-.04, -.3, .6, .14), (.26, -.56, .46, .14), (-.36, -.52, .4, .12), (.12, .74, .3, .1), (.54, .3, .3, .11))], 0); return two(d, s + .05 * (fbm(e[:, 0] * 6, e[:, 1] * 6, 2) - .5) < 0, _J('#b8c890', .5, 'stone', dark='#3c4c2c', amount=.5), _J('#e8d020', .6, 'brush', dark='#6a5408'))
    return show(f, '#33382c', '#0a0c08', z=1.0)
@junk('egg_04')
def egg4():
    def f(q):
        e = rot(q, z=-6); x, y, z = e.T; o = (length(e / V(.76, .96, .76)) - 1) * .68; top = .42 + .14 * np.sin(x * 9) * np.sign(np.sin(x * 21)) + .2 * noise(np.arctan2(z, x) * 3, 0 * x, 3) - .5 * np.clip(x, 0, 1); d = np.maximum(np.maximum(o, -(o + .06)), y - top); c = np.minimum(np.abs(x - .02 - .1 * np.sin(y * 13)) + np.clip(-.35 - y, 0, 9), np.abs(y - .1 - .3 * x + .06 * np.sin(x * 20)) + np.clip(-x, 0, 9) + np.clip(x - .45, 0, 9)) - .018; d = np.maximum(d, -np.maximum(c, -z)); s = np.min([length(e - V(a, b, .6)) - r for a, b, r in ((-.4, .1, .2), (.42, .22, .16), (.3, -.5, .22), (-.24, -.56, .16), (-.1, .3, .1))], 0); sh = np.maximum(np.maximum(np.abs(length(e - V(.98, -.86, 0)) - .22) - .04, -(e[:, 0] - .86 - .1 * np.sin(e[:, 1] * 20))), 0 * x - 9); return two(d, s + .06 * (fbm(x * 6, y * 6, 2) - .5) < 0, _J('#e8b878', .5, 'stone', dark='#6a3818', amount=.5), _J('#d07428', .5, dark='#5a2408')) + [(sh, _J('#d8a868', .4, dark='#4a2810'))]
    return show(f, '#38302a', '#0c0a08', z=.98, at=(-.04, -.02))
@junk('misc_book_03', 'misc_book_09')
def book(n):
    vi = n[-1] == '3'; cov, trim = (_J('#7a24a0', .7, 'brush', dark='#24043c'), _J('#2c50b8', .9, 'metal', dark='#0c1448', edge=1.1)) if vi else (_J('#96602c', .5, 'stone', dark='#341804'), _J('#b4b8bc', 1.0, 'metal', dark='#30343a', edge=1.1))
    def f(q):
        e = rot(rot(q, z=-22 if vi else -14), x=-50 if vi else 24, y=0 if vi else -40); x, y, z = e.T
        if vi: x, z = x, z
        W, H, D = (.64, .84, .24) if vi else (.6, .8, .26); pg = box(e, (.04, 0, 0), (W, H - .06, D - .05), .02) + .008 * np.sin(z * 90); c = np.minimum(np.minimum(box(e, (0, 0, D), (W + .06, H, .05), .03), box(e, (0, 0, -D), (W + .06, H, .05), .03)), np.maximum(np.hypot(x + W, z * .9) - D - .03, np.maximum(np.abs(y) - H, x + W))); o = [(pg, _J('#d8d4e4' if vi else '#c8c4c0', .3, 'brush', dark='#5c5470')), (c, cov)]
        if vi: b = box(e * V(1, 1, 0), (0, 0, 0), (W - .06, H - .1, 9), .03); o.append((np.maximum(box(e, (0, 0, D + .02), (W + .08, H + .02, .05), .02), -b), trim)); o.append((np.maximum(np.abs(b + .1) - .014, np.abs(z - D - .05) - .03), _J('#b060d8', .9, 'metal', dark='#3c0c5c')))
        else:
            for s in (.36, -.36): o.append((np.minimum(box(e, (.24, s, D + .05), (.46, .1, .035), .03), np.maximum(np.hypot(x + W, z * .9) - D - .07, np.maximum(np.abs(y - s) - .1, x + W))), trim)); o.append((np.minimum(ball(e, (-.26, s, D + .06), (.15, .15, .06)), length(e - V(.5, s, D + .09)) - .06), trim))
            o.append((np.maximum(box(e, (0, 0, D + .02), (W + .08, H + .02, .055), .02), (W + H - .34 - x - np.abs(y)) * .7), trim))
        return o
    return show(f, z=.98, tilt=(0, 0), seed=1210)
@junk('misc_candle_01')
def candle():
    p = Pic('#33312c', '#0b0a09', seed=1212)
    def f(q):
        e = rot(q, x=20); x, y, z = e.T; r = np.hypot(x, z); th = np.arctan2(z, x); d = np.maximum(r - .5 - .03 * np.sin(th * 5), np.abs(y + .1) - .62 - .05 * np.sin(th * 3 + 1)); d = np.maximum(d, -np.maximum(r - .38, .42 - y)); d = join(d, ball(e, (0, -.8, 0), (.86, .14, .8)), .16)
        for a, y0, L, w in ((1.2, .5, .9, .1), (1.75, .5, .55, .12), (2.4, .5, 1.1, .1), (.6, .48, .7, .11), (.0, .5, 1.0, .1), (3.0, .5, .6, .13), (2.0, .3, .9, .08)): c, s = math.cos(a) * .52, math.sin(a) * .52; d = join(d, np.minimum(rod(e, (c, y0, s), (c * 1.06, y0 - L, s * 1.06), w * .8, w), length(e - V(c * 1.08, y0 - L, s * 1.08)) - w * 1.25), .07)
        return [(d * .8, _J('#dcd8b4', .7, 'brush', 20, dark='#6a6844', edge=.7, glow=.05)), (snake(e, [(0, .4, 0), (.02, .7, 0), (.16, 1.0, 0)], .035), _J('#3c3430', .2, dark='#0a0808'))]
    p.lay(solid(f, '#fffff0', zoom=.96, at=(0, .02)), shadow=1); return p
@junk('fabric_linen_01')
def linen():
    p = Pic('#2e2a26', '#0a0908', seed=1213); x, y = turn(X, Y, -40); g = np.random.default_rng(2)
    def thread(u, v, i, end):
        c = i * .19 + .02 * math.sin(i * 7); w = v - c - .02 * np.sin(u * 4 + i) - .1 * smooth(end + .4, end, u) * math.sin(i * 2.3); up = np.cos(u / .19 * math.pi) * (-1) ** i; d = np.abs(w) / .066; s_ = noise(u * 24 + w * 40, 0 * u + i, 3); on = smooth(end, end + .04, u); return smooth(1.1, .8, d) * on, up, ramp(np.clip(.16 + .5 * np.sqrt(np.clip(1 - d * d, 0, 1)) + .16 * up + .25 * (s_ - .5) - .8 * w, 0, 1), (0, '#4c3820'), (.5, '#c0a478'), (1, '#f8ecc8')), smooth(1.9, 1, d) * on
    A = [thread(x, y, i, -.72 + g.uniform(-.14, .1)) for i in range(-8, 9)]; B = [thread(y, x, i, -.86 + g.uniform(-.12, .12)) for i in range(-4, 10)]
    for m, up, c, sh in A + B: p.dim(sh, .45); p.paint(c, m)
    for m, up, c, sh in A: k = smooth(-.1, .15, up) * np.maximum.reduce([b[0] for b in B]); p.dim(sh * k, .3); p.paint(c, m * k)
    return p
@junk('fabric_silk_01')
def silk():
    p = Pic('#2c1c30', '#0a060c', seed=1214); d = flat([(-1.4, .1), (-1.4, 1.4), (1.4, 1.4), (1.4, -1.4), (.36, -1.4), (.14, -.5), (-.02, .2), (-.2, .52), (-.46, .62), (-.7, .52), (-.86, .2), (-.96, -.05)]); u = X * .95 + .28 * Y + .25 * np.exp(-((Y - .3) / .4) ** 2); f = np.sin(u * 7 + 1.0 * np.sin(Y * 1.5)) * .5 + .5; t = noise(u * 26, Y * 2, 3); k = smooth(.95, .5, Y - .3 * X) ; v = np.clip(.18 + .42 * f + .25 * (t - .5) + .34 * np.exp(-((Y - .72 + .2 * X) / .16) ** 2) + .1 * X, 0, 1); c = ramp(v, (0, '#4a1c50'), (.45, '#a05ca0'), (1, '#f8c4ec')); i = smooth(.0, .05, -(Y - .5 + 1.6 * (X + .52) ** 2)) * (X < -.2) * (X > -1.1); c = mix(c, full('#2c3490'), i * 0); p.lay(skin(c, .22 * f + .02 * t + .1 * k, outlined(d + .02 * (t - .5), .012), 1.0, .5, 14), shadow=1, halo='#c070c0', halok=.25); p.paint(ramp(t, (0, '#1c1c58'), (1, '#4c50b0')), outlined(np.minimum(flat([(-1.4, .1), (-.96, -.05), (-.86, .2), (-.7, .5), (-1.0, .44), (-1.4, .3)]), 1), .02) * .9); return p
@junk('fabric_wool_01')
def wool():
    p = Pic('#30302e', '#0a0a0a', seed=1215); d = torn([(-1.4, .8), (-.7, .72), (.0, 1.4), (1.4, 1.4), (1.4, -1.4), (.2, -1.4), (-.12, -.7), (-.7, -.2), (-1.4, .1)], 4, .08, 6); x, y = turn(X, Y, -38); q, u, t, e = tiles(x + .02 * np.sin(y * 7), y, 3.4, 3.6, lambda t: 1.35 * np.sin(np.clip(t * .8 + .2, 0, 1) * math.pi) ** .4, 5, .5, 1.6); s = np.sin((u * 2 + t * 5) * 5 + q * 6) * .5 + .5; e = np.maximum(e, 0); v = np.clip(.3 + .46 * np.sqrt(np.clip(1 - u * u, 0, 1)) * np.sin(np.clip(t, 0, 1) * math.pi) ** .5 + .16 * s + .16 * (q - .5) + .1 * (Y - X), 0, 1); c = ramp(v, (0, '#4a4638'), (.5, '#b0aa98'), (1, '#f4f0e0')); p.lay(skin(c, .035 * np.sqrt(np.clip(1 - u * u, 0, 1)) * np.sin(np.clip(t, 0, 1) * math.pi) + .015 * s, outlined(d, .02), 1.0, .1), shadow=1, halo='#c0bca8', halok=.25); return p
def _strip(cols, stain, seed):
    p = Pic('#30303a', '#0a0a0e', seed=seed); x, y = turn(X, Y, 40); n = noise(y * 9, 0 * x, seed); n2 = noise(y * 24, 0 * x, seed + 1); end = -.82 + .5 * n + .22 * n2; d = np.minimum(np.minimum(.46 - np.abs(y + .1 * np.sin(x * 2)) + .07 * (noise(x * 8, np.sign(y), 3) - .5) - .06 * smooth(.6, .75, noise(x * 14, np.sign(y), 5)), x - end), 1.6 - x); d = np.minimum(d, np.hypot(X - .36, Y + .5) - .08 + .06 * (noise(X * 9, Y * 9, 2) - .5)); w = np.sin(x * 34 + 2 * noise(x * 3, y * 3, 7)) * .8; f = noise(x * 1.5, y * 20, 6); v = np.clip(.3 + .4 * f + .08 * w + .3 * np.sin(x * 4 + y * 3) * .5 + .15 * Y, 0, 1); c = ramp(v, (0, cols[0]), (.5, cols[1]), (1, cols[2])); b = smooth(.5, .66, noise(X * 3.5, Y * 3.5, seed + 5)) * smooth(.95, .3, np.hypot(X - .2, Y + .2)); c = mix(c, full(stain) * (.6 + .6 * f)[..., None], b * .85); p.lay(skin(c, .12 * f + .008 * w + .05 * np.sin(x * 4 + y * 3), outlined(d, .012), 1.0, .15), shadow=1, halo=cols[1], halok=.3)
    g = np.random.default_rng(seed)
    for i in range(16): b = g.uniform(-.46, .46); a = -.5 + g.uniform(-.2, .1); P = [turn(a, b, -40), turn(a - .24, b + g.uniform(-.06, .06), -40), turn(a - g.uniform(.3, .56), b + g.uniform(-.14, .14), -40)]; e, k = _line(curve([(*q, 0) for q in P], 10)[:, :2], (1, .3)); p.paint(full(cols[2]) * g.uniform(.5, .95), np.clip(1.5 - e / (.014 * k), 0, 1))
    return p
@junk('misc_bandage_05')
def band5(): return _strip(('#3c3c60', '#9094c4', '#e0e4fc'), '#a02028', 1216)
@junk('misc_bandage_08')
def band8(): return _strip(('#5a3c14', '#c0a068', '#f8e8b8'), '#c05c14', 1217)
@junk('misc_bandage_06')
def band6():
    m = _J('#b08468', .25, 'stone', dark='#40241a', edge=.8)
    def f(q): e = rot(q - V(-.16, .06, 0), y=48, z=14); r = np.hypot(e[:, 0], e[:, 1]); b = np.maximum(np.abs(r - .72 - .03 * np.sin(e[:, 2] * 14)) - .035, np.abs(e[:, 2]) - .34); k = ball(q, (.52, -.24, .2), (.16, .15, .15)); t1 = plate(q, [(.5, -.3), (.62, -.24), (1.0, -.78), (1.1, -1.1), (.8, -.94), (.72, -.86)], .06, .5, .2); t2 = plate(q, [(.5, -.2), (.6, -.14), (.98, -.3), (1.1, -.56), (.86, -.42)], .06, .5, .12); return [(np.minimum(b, k) + .015 * np.sin(q[:, 0] * 8 + q[:, 1] * 22), m), (np.minimum(t1, t2), m)]
    return show(f, z=1.0, tilt=(0, 0))
@junk('misc_armorkit_17')
def patch17():
    p = Pic('#33291f', '#0b0806', seed=1219); 
    def f(q): x, y, z = q.T; w = .05 * np.sin(x * 4 + y * 3); a = plate(q - V(0, 0, 0) - np.stack([0 * x, 0 * x, w], -1), [(-.3, .92), (.0, .86), (.5, .6), (.86, .34), (.98, -.3), (.86, -.96), (.3, -.8), (-.0, -.7), (-.5, -.42), (-.96, -.18), (-.62, .3)], .1, .5); g = np.abs((y - .28 + .62 * (x + .2)) * .85) - .016; a = np.maximum(a, -np.maximum(g, -z)); return [(a + .02 * fbm(x * 5, y * 5, 4), HIDE), (stitches(q, [(-.5, .46, .14), (.1, .1, .16), (.84, -.36, .14)], .036, 7, .12, .16), _J('#3c2010', .3, dark='#120804')), (snake(q, [(-.5, .4, .1), (-.86, -.1, .1), (-.72, -.5, .1), (-.9, -.86, .1)], .035), _J('#8a5428', .3, dark='#2c1204'))]
    p.lay(solid(f, '#ffe4b8', zoom=.98), shadow=1); return p
@junk('misc_armorkit_06')
def patch6():
    p = Pic('#2e2a30', '#0a080a', seed=1220); x, y = turn(X, Y, 32); r = np.hypot(x / .98, y / .72); th = np.arctan2(y, x); d = (1 - r) * .7 - .07 * np.abs(np.sin(th * 11 + 2 * noise(th * 3, 0 * x, 2))) + .03 * (noise(X * 9, Y * 9, 3) - .5); n = fbm(X * 4, Y * 4, 5); c = ramp(np.clip(.15 + .8 * n + .1 * Y, 0, 1), (0, '#2c1420'), (.5, '#7c4c58'), (1, '#c89ca0')); c = mix(c, full('#c8a8a8'), smooth(.07, .0, d) * .6); p.lay(skin(c, .2 * n + .1 * smooth(0, .08, d), outlined(d, .01), 1, .2), shadow=1, halo='#906080', halok=.3)
    def f(q): e = rot(q, z=32); x, y, z = e.T; o = np.abs(np.hypot(x / .66, y / .46) - 1) * .5 - .07; o = np.maximum(o, -np.maximum(np.abs(x - .3) - .1, -y)); bar = np.minimum(plate(e, [(.2, .42), (.4, .36), (.12, .0), (-.02, .06)], .1), plate(e, [(-.02, .06), (.12, .0), (-.1, .36), (-.24, .36)], .1)); return [(np.maximum(np.minimum(o, bar), np.abs(z) - .09) * .9, _J('#3450d0', 1.0, 'metal', dark='#0c1450', edge=1.2)), (np.minimum.reduce([length(e - V(a, b, .06)) - .06 for a, b in ((-.84, .0), (.84, .02), (.02, .62), (0, -.6), (.02, -.12))]), _J('#c0b4c0', 1.0, 'metal', dark='#3c3040'))]
    p.lay(solid(f, '#c0d0ff'), shadow=.9); return p
@junk('misc_bag_03')
def pouch():
    def f(q):
        e = rot(rot(q, z=-14), x=18, y=-20); x, y, z = e.T; b = box(e, (0, -.2, 0), (.6, .66, .3), .16) - .03 * np.sin(x * 5) * np.sin(y * 4); fl = np.maximum(box(e, (0, .3, .06), (.66, .44, .34), .16), -(y - (-.12 + .5 * x * x))); g = np.maximum(np.abs(fl) * 0 + np.abs(y - (-.12 + .5 * x * x) - .03) - .035, np.abs(box(e, (0, .3, .06), (.66, .44, .34), .16)) - .03); st = np.minimum.reduce([rod(e, (-.5 + .15 * i, -.42, .33), (-.44 + .15 * i, -.62, .33), .035) for i in range(8)] + [rod(e, (-.56, -.62, .32), (.6, -.62, .32), .02)]); bt = np.minimum(ball(e, (0, .2, .42), (.19, .12, .1)), ball(e, (0, .2, .4), (.3, .06, .06))); return [(b, _J('#7ca078', .4, 'stone', dark='#1c3424', edge=.9)), (fl, _J('#a4b890', .4, 'stone', dark='#34482c', edge=1)), (g, _J('#d8d8b0', .5, 'brush', dark='#5c5c34')), (st, _J('#c02c1c', .6, dark='#3c0804')), (bt, BRASS)]
    return show(f, z=.98, tilt=(0, 0))
@junk('misc_gear_01')
def cog1(): return _cog(_J('#a09ca8', .8, 'stone', dark='#2c2830', edge=1), None)
def _cog(m, bolt, teeth=9):
    p = Pic('#34302e', '#0b0a0a', seed=1222)
    def f(q):
        e = rot(rot(q, z=10), x=48); x, y, z = e.T; r = np.hypot(x, z); th = np.arctan2(z, x); t = smooth(-.25, .25, np.sin(th * teeth)); R = .74 + .22 * t; d = np.maximum(r - R, np.abs(y) - .2) * .7; d = np.maximum(d, -np.maximum(np.abs(r - .58) - .09, .13 - y)); o = [(d + .02 * fbm(x * 5, z * 5, 3), m)]
        if not bolt: o = [(np.maximum(o[0][0], .27 - r), m), (np.maximum(np.maximum(r - .4, .28 - r), np.abs(y) - .27), _J('#c4c0cc', 1.0, 'metal', dark='#3c3840'))]
        else: o += [(np.minimum(ringed(e - V(0, .5, 0), .26, .5), ringed(e - V(0, 1.0, 0), .2, .2)) + .012 * np.sin(y * 50) * (y < .5), bolt), (np.maximum(np.maximum(r - .42, .25 - r), np.abs(y) - .26), _J('#d89c5c', .8, 'metal', dark='#4a200c'))]
        return o
    p.lay(solid(f, '#fff0e0', zoom=.98, at=(0, -.02 if not bolt else -.26)), shadow=1); return p
@junk('misc_gear_02')
def cog2(): return _cog(_J('#b8805c', .6, 'stone', dark='#3c1c10', edge=1), IRON)
@junk('misc_gear_03')
def coil():
    def f(q): P = [(.66 * math.cos(t) * 1.05 - .02 + .16 * t / 6, .95 - .125 * t + .24 * math.sin(t), .6 * math.sin(t) * -1) for t in np.arange(0, 17, .7)]; return [(bend(q, P, 90)[0] * .8 - .09, _J('#b89c84', 1.1, 'metal', dark='#3c2010', edge=1.1))]
    return show(f, z=1.0, spin=-8, at=(-.02, -.02), tilt=(0, 0))
@junk('misc_gear_07')
def screw():
    a, b = _J('#c0b0a0', 1.1, 'metal', dark='#38241a', edge=1.1), _J('#98806c', .9, 'metal', dark='#2c1a10', edge=1.1)
    def f(q):
        e = rot(rot(q - V(.3, -.42, 0), z=6), x=34); x, y, z = e.T; r = np.hypot(x, z); hx = np.maximum(np.abs(x), np.abs(x) * .5 + np.abs(z) * .866); nut = np.maximum(np.maximum(hx - .68, np.abs(y) - .34), .34 - r); s = rot(q - V(-.42, .5, .5), x=28, y=30, z=24); u, v, w = s.T; rr = np.hypot(u, v); hd = np.maximum(length(s / V(.66, .66, .34)) * .34 - .34, -w - .04); hd = np.maximum(hd, -np.maximum(np.minimum(np.abs(u) - .07, np.abs(v) - .07), .2 - w)); sh = np.maximum(rr - .27 - .03 * np.sin(w * 44 + np.arctan2(v, u)), np.abs(w + .5) - .55); return [(nut * .85, b), (np.minimum(hd, sh) * .8, a)]
    return show(f, z=.98, tilt=(0, 0))
@junk('gizmo_05')
def axle():
    p = Pic('#a04414', '#2c0c04', seed=1226)
    def f(q):
        o = None
        for x, y, z, R in ((-.42, -.46, .2, .56), (.42, .44, -.1, .5)): e = rot(q - V(x, y, z), z=-44) ; e = rot(e, y=-34, x=20); u, v, w = e.T; d = np.maximum(np.hypot(v, w) - R, np.abs(u) - .1); hub = np.maximum(np.hypot(v, w) - .16, np.abs(u) - .18); g = np.maximum(np.maximum(np.hypot(v, w) - R + .07, np.minimum(np.abs(v), np.abs(w)) - .035), np.abs(u) - .13); d = np.minimum(np.minimum(np.maximum(d, -np.maximum(np.maximum(np.hypot(v, w) - R + .08, .16 - np.hypot(v, w)), .05 - np.abs(u))), hub), g); o = d if o is None else np.minimum(o, d)
        return [(o, _J('#e0c898', .9, 'metal', dark='#5a3410', edge=1.1)), (np.minimum.reduce([rod(q, (-.7, -.76, .1), (.8, .8, 0), .08), rod(q, (.74, .76, 0), (.8, 1.0, 0), .07), rod(q, (.78, .96, 0), (1.1, .74, 0), .07)]), _J('#9c7440', .8, 'metal', dark='#38200a'))]
    p.lay(solid(f, '#fff0c8', zoom=.98), shadow=1); return p
@junk('misc_key_07')
def key():
    def f(q): e = rot(q, z=-46); x, y, z = e.T; b = np.minimum.reduce([rod(e, (0, -.5, 0), (0, .98, 0), .075), box(e, (.2, .84, 0), (.2, .07, .05), .02), box(e, (.17, .6, 0), (.17, .07, .05), .02), box(e, (.34, .72, 0), (.05, .18, .05), .02), box(e, (-.14, .84, 0), (.1, .07, .05), .02), ringed(e - V(0, .4, 0), .12, .05), ringed(e - V(0, -.32, 0), .13, .06)]); h = np.maximum(plate(e, [(-.12, -.4), (.12, -.4), (.27, -.62), (.24, -1.16), (-.24, -1.16), (-.27, -.62)], .12, .7), 0 * x - 9); g = plate(e, [(-.06, -.56), (.06, -.56), (.15, -.68), (.13, -1.04), (-.13, -1.04), (-.15, -.68)], .1, .8, .08); return [(np.minimum(b, h), BRASS), (g, glassy('#18a040', '#043010', glow=.2))]
    return show(f, z=1.0, at=(.04, .08), tilt=(0, 14))
@junk('misc_lantern_01')
def lantern():
    p = Pic('#4a3018', '#0e0804', seed=1228); p.add(flare('#ff9030', (-.1, 0), 1.1, .5))
    def f(q):
        e = rot(rot(q, z=4), x=16, y=34); x, y, z = e.T; o = box(e, (0, -.02, 0), (.46, .66, .46), .02); g = box(e, (0, -.02, 0), (.4, .62, .4), .02); fr = np.minimum.reduce([box(e, (a * .43, -.02, b * .43), (.055, .66, .055), .02) for a in (-1, 1) for b in (-1, 1)] + [box(e, (0, s * .64 - .02, 0), (.5, .06, .5), .03) for s in (-1, 1)] + [np.maximum(np.abs(np.abs(x) - .43) - .03, np.maximum(np.abs(np.abs(y + .02) - .2) - .02, np.abs(z) - .44)), np.maximum(np.abs(np.abs(z) - .43) - .03, np.maximum(np.abs(np.abs(y + .02) - .2) - .02, np.abs(x) - .44))]); rf = np.maximum((np.maximum(np.abs(x), np.abs(z)) + (y - 1.02) * 1.0) * .7, .62 - y); ft = box(e, (0, -.82, 0), (.56, .1, .56), .04); door = box(rot(e - V(.46, 0, .46), y=-40), (.42, -.02, 0), (.4, .6, .035), .02); dh = np.maximum(door, -np.maximum(np.abs(rot(e - V(.46, 0, .46), y=-40)[:, 0] - .42) - .32, np.abs(y + .02) - .52)); rg = hoop(e, (0, 1.06, 0), .12, .03); return [(g, _J('#ffb058', .5, 'brush', dark='#b04010', glow=1.0)), (np.minimum.reduce([fr, rf, ft, dh, rg]), _J('#9c8c84', .8, 'metal', dark='#241810', edge=1.1))]
    p.lay(solid(f, '#ffe0b0', zoom=.94, at=(-.12, -.04)), shadow=.9, halo='#ff9030', halok=.5); p.add(flare('#ffd890', (-.12, .0), .4, .7)); return p

# ---- insides, food, heads ----

FLESH = _J('#c04848', .8, 'brush', dark='#4a0c10', edge=.8)
@junk('misc_eye_01')
def eyeball():
    p = Pic('#5a4014', '#120a04', seed=1301); p.add(rgb('#f0a030') * (np.exp(-((np.hypot(X, Y - .06) - .78) / .12) ** 2) * (.3 + .9 * fbm(X * 6, Y * 6, 3)))[..., None])
    def f(q): x, y, z = q.T; r = length(q - V(0, .06, 0)); u = q @ (V(-.36, .3, 1) / 1.105); i = np.hypot(r, 0) * 0 + np.arccos(np.clip(((q - V(0, .06, 0)) @ (V(-.38, .32, .87) / length(V(-.38, .32, .87)))) / np.maximum(r, .01), -1, 1)); v = np.abs(noise(x * 5 + 2 * noise(x * 3, y * 3, 2), y * 5, 5) - .5) < .03; d = r - .74; o = np.where(i < .4, 1, 0); return [(np.where((i >= .4) & ~(v & (i > .7)), d, d + 9), _J('#c8c8cc', 1.0, 'brush', 30, dark='#5c5866')), (np.where((i >= .4) & v & (i > .7), d, d + 9), _J('#b03028', .8, dark='#4c1010')), (np.where((i < .4) & (i > .18), d, d + 9), _J('#b0501c', .2, 'brush', 30, dark='#4a1404')), (np.where(i <= .18, d, d + 9), _J('#0c0404', .0, 'none'))]
    p.lay(solid(f, '#ffe8c0'), shadow=.8, halo='#ffb040', halok=.4); g = np.random.default_rng(2)
    for x in (-.5, -.34, -.12, .1, .3, .46): L = g.uniform(.12, .42); y0 = .06 - math.sqrt(max(0, .74 ** 2 - x * x)); p.lay(solid(lambda q: [(join(rod(q, (x, y0 + .1, .1), (x, y0 - L, .1), .05, .035), length(q - V(x, y0 - L, .1)) - .06, .05), _J('#a01810', 1.3, dark='#380404'))], '#ffb0a0'), shadow=.4)
    return p
def _ear(sk, fold, pts, inner, seed, deep):
    p = Pic('#3a2420', '#0c0606', seed=seed); g = np.random.default_rng(seed); pts, inner = soft(pts), soft(inner)
    for i in range(11):
        y = g.uniform(-.7, .4); a = math.radians(g.uniform(140, 215)); L = g.uniform(.3, .6); e, k = _line(curve([(-.34, y, 0), (-.34 + math.cos(a) * L * .5, y + math.sin(a) * L * .5 + .06, 0), (-.34 + math.cos(a) * L, y + math.sin(a) * L - .08, 0)], 10)[:, :2], (1, .3)); p.paint(full('#a81414') * .8, np.clip(1.5 - e / (.022 * k), 0, 1))
    def f(q):
        x, y, z = q.T; o = poly(q, pts); b = np.sqrt(np.clip(-o, 0, .5)) * .42; d = np.maximum(o, np.abs(z) - .02 - np.minimum(b, .26)) * .6; o2 = poly(q, inner); d = cut(d, np.maximum(o2 + .04, -(z - .02 + 1.2 * np.clip(-o2, 0, .2))), .06); r = snake(q, fold, lambda t: .075 - .03 * t); r = join(r, ball(q, tuple(fold[0]), (.12, .14, .12)), .06); return [(d + .015 * fbm(x * 6, y * 6, 3), sk), (r * .9, sk), (np.maximum(o2, np.abs(z + .06) - .06), _J(deep, .5, dark='#1c0404')), (np.maximum(np.maximum(o, x + .3 + .1 * np.sin(y * 9)), np.abs(z) - .26) , GORE)]
    p.lay(solid(f, '#ffe0c8', zoom=.98, tilt=(0, -8)), shadow=1)
    for y, r in ((.2, .08), (-.08, .1), (-.36, .09), (-.62, .11), (-.84, .07)): p.lay(solid(lambda q: [(ball(q, (-.42 + .1 * math.sin(y * 9), y, .2), (r, r * 1.3, r)), _J('#b81414', 1.4, 'brush', 26, dark='#3c0404'))], '#ffb0a0'), shadow=.3)
    return p
@junk('misc_ear_human_01')
def ear1(): return _ear(_J('#c89078', .4, 'brush', dark='#5a2c20'), [(-.06, -.34, .06), (.18, .0, .1), (.24, .4, .1), (.5, .62, .06)], [(-.36, -.92), (-.42, -.3), (-.34, .3), (-.1, .78), (.36, .98), (.76, .82), (.84, .3), (.66, -.2), (.4, -.6), (.1, -.96)], [(-.22, -.4), (-.2, .24), (.06, .66), (.4, .8), (.64, .62), (.62, .2), (.4, -.16), (.16, -.5)], 1302, '#7a2c20')
@junk('misc_ear_nightelf_01')
def ear2(): return _ear(_J('#7a5cb0', .5, 'brush', dark='#241048'), [(-.12, -.3, .06), (.06, .0, .1), (.3, .3, .1), (.7, .62, .06)], [(-.4, -.92), (-.5, -.3), (-.44, .34), (-.2, .56), (.3, .7), (1.08, 1.04), (.86, .5), (.5, .04), (.36, -.4), (.06, -.94)], [(-.28, -.4), (-.32, .1), (-.16, .34), (.3, .5), (.76, .74), (.5, .34), (.28, -.0), (.14, -.44)], 1303, '#4a1c58')
@junk('misc_organ_01', 'misc_organ_02')
def heartorgan(n):
    r = n[-1] == '1'; p = Pic('#332222' if r else '#2c2e24', '#0b0707', seed=1304)
    def f(q):
        x, y, z = q.T; e = rot(q - V(.12, -.2, 0), z=24); d = join(ball(e, (0, .1, 0), (.62, .54, .5)), ball(e, (-.0, -.36, .0), (.38, .46, .36)), .22); v = np.minimum.reduce([snake(q, P, w) for P, w in (([(.0, .34, .4), (.1, -.1, .52), (.0, -.6, .42)], .035), ([(.06, .0, .52), (.36, -.2, .46), (.4, -.5, .34)], .03), ([(-.1, .1, .5), (-.4, -.1, .36), (-.36, -.4, .3)], .03), ([(.3, .3, .44), (.6, .0, .34), (.6, -.3, .24)], .03))]); a = np.minimum(snake(q, [(-.1, .2, .1), (-.4, .6, .1), (-.1, .92, .1), (.3, .72, .1), (.3, .3, .1)], .2), np.minimum(snake(q, [(-.36, .7, .1), (-.5, 1.1, 0)], .13), snake(q, [(-.0, .8, .1), (.06, 1.15, 0)], .12))); b = np.minimum.reduce([snake(q, [(-.5, .3, .2), (-.1, .5, .34), (.4, .56, .2), (1.0, .7, 0)], .1), snake(q, [(.6, .6, .1), (.86, .4, .1), (1.0, .42, 0)], .06), snake(q, [(-.56, .5, .1), (-.72, .1, .05), (-.66, -.5, 0), (-.76, -1.0, 0)], .11 if not r else .07)])
        return [(d + .03 * fbm(x * 5, y * 5, 3), _J('#c01c30' if r else '#b8a83c', 1.1, 'brush', 24, dark='#40040c' if r else '#3c3008')), (a, _J('#c8583c' if r else '#907078', .9, 'brush', dark='#501408' if r else '#301c24')), (np.minimum(v, b), _J('#6470b0' if r else '#64907c', .9, 'brush', dark='#1c1c50' if r else '#1c3c30'))]
    p.lay(solid(f, '#ffd8c8', zoom=.94, at=(-.04, -.02)), shadow=1, halo='#c03030' if r else '#90a040', halok=.25); return p
@junk('misc_organ_05')
def guts():
    p = Pic('#3a1c1c', '#0e0404', seed=1305)
    def f(q):
        t1 = [(-1.05, .8, 0), (-.5, .92, .05), (.3, .86, .05), (.96, .9, 0), (1.0, .55, 0), (.4, .44, .05), (-.3, .5, .1), (-.7, .3, .1), (-.56, -.0, .15), (-.1, .1, .2), (.3, -.04, .2), (.1, -.3, .26), (-.4, -.24, .24), (-.62, -.5, .2), (-.2, -.7, .24), (.3, -.52, .3), (.62, -.7, .2), (.3, -1.0, .15), (-.4, -1.05, .1)]; d, t, a = bend(q, t1, 90); return [((d - .17 + .035 * np.abs(np.sin(t * 74)) ** 3 + .02 * noise(a * 3, t * 30, 3)) * .65, _J('#c85c5c', 1.2, 'brush', 26, dark='#50100f', edge=.8)), (ball(q, (1.0, -.3, 0), (.3, .5, .3)), _J('#a03c44', 1.0, dark='#3c080c'))]
    p.lay(solid(f, '#ffd0c8', zoom=.98), shadow=1); return p
@junk('misc_organ_06')
def glands():
    m = _J('#d42018', 1.3, 'brush', 26, dark='#4c0406', edge=.8)
    def f(q): d = np.minimum.reduce([join(ball(rot(q - V(x, y, z), z=a), (0, .08 * k, 0), (.4 * k, .4 * k, .36 * k)), fang(rot(q - V(x, y, z), z=a), [(0, 0, 0), (0, -.4 * k, .02), (.03, -.78 * k, 0)], .34 * k, .05, .7, 0), .12) for x, y, z, k, a in ((-.32, -.02, .2, 1.08, 6), (.46, .44, 0, .92, 28), (-.18, .84, -.1, .6, -10))]); return [(d + .015 * fbm(q[:, 0] * 4, q[:, 1] * 4, 3), m)]
    p = Pic('#1c2a2c', '#040808', seed=1306); l = solid(f, '#80e8e0', zoom=.98); p.lay(l, shadow=1, halo='#40a0a0', halok=.4); return p
@junk('misc_food_14')
def steak():
    p = Pic('#3a1614', '#0e0404', seed=1307); th = np.arctan2(Y, X); d = .92 - np.hypot(X * .98, Y * 1.02) + .07 * np.sin(th * 3 + 1) + .04 * (noise(X * 4, Y * 4, 2) - .5); d = np.minimum(d, np.hypot((X - .08) * 5, Y + 1.02) - .34); n = fbm(X * 3, Y * 3, 4); m = np.abs(noise(X * 3 + 2 * n, Y * 3, 7) - .5); b = np.hypot((X + .26) * 1.0, (Y - .44) * 1.4); c = ramp(np.clip(.25 + .6 * n + .15 * Y, 0, 1), (0, '#8c1418'), (.5, '#d0484c'), (1, '#f49a94')); c = mix(c, full('#ffd8d0'), smooth(.035, .01, m) * .7); c = mix(c, full('#f4c8c0'), smooth(.12, .05, d)); c = mix(c, full('#fbe8dc'), smooth(.3, .26, b)); c = mix(c, full('#c85c54') * (.6 + .6 * n)[..., None], smooth(.19, .15, b)); s = np.exp(-((X - .1 - .1 * np.sin(Y * 3)) / .025) ** 2) * smooth(-.1, -.4, Y); c = mix(c, full('#ffe0d8'), s * .8); p.lay(skin(c, .1 * n + .24 * np.sqrt(np.clip(d, 0, .18)) - .06 * smooth(.22, .16, b) + .05 * s, outlined(d, .012), 1.1, .6, 20), shadow=1, halo='#c04040', halok=.3); return p
@junk('misc_food_16')
def roast():
    p = Pic('#33201a', '#0c0604', seed=1308); W, M = _J('#c87430', .9, 'brush', dark='#4a1804', edge=1), _J('#e0a098', .8, 'brush', dark='#6a2420')
    def f(q):
        x, y, z = q.T; o = i = None
        for k in range(6): c = -.4 + .3 * k; u = y - c - .42 * (x + .1) ** 2 - .16 * x; a = np.maximum(np.hypot(u, (z + .1 * k) * .55) - .2 - .012 * np.sin(x * 7 + k * 2), np.abs(x - .04) - 1.1 + .05 * k) * .7; o = a if o is None else np.minimum(o, a)
        b = np.maximum(ball(q, (.1, -.84, .16), (1.0, .4, .4)), 0 * x - 9); return [(o + .02 * fbm(x * 6, y * 9, 3), W), (b, M), (ball(q, (.86, .8, .1), (.2, .3, .2)), _J('#e8c8a0', .6, dark='#6a3c20'))]
    p.lay(solid(f, '#ffe0b0', zoom=.96), shadow=1); return p
@junk('misc_food_17')
def gourds():
    m = _J('#c88c34', .9, 'brush', 20, dark='#4a2404', edge=.8)
    def f(q): d = snake(q, [(-.84, .3, 0), (-.66, .0, .05), (-.3, -.46, .1), (.24, -.58, .12), (.72, -.32, .08)], lambda t: .14 + .28 * np.sin(np.clip(t * .8 + .1, 0, 1) * np.pi) ** 1.2, .02); e = snake(q, [(-.2, .46, -.1), (.2, .3, -.05), (.56, .1, -.05)], lambda t: .15 + .07 * np.sin(t * 3.1), .02); g = snake(q, [(.1, .66, -.1), (.5, .72, -.1), (.92, .52, -.1)], lambda t: .12 + .06 * np.sin(t * 3.1), .02); return [(np.minimum.reduce([d, e, g]) + .012 * fbm(q[:, 0] * 5, q[:, 1] * 5, 3), m), (np.minimum(rod(q, (-.86, .34, 0), (-.96, .5, 0), .07, .05), rod(q, (-.22, .47, -.1), (-.36, .54, -.1), .06, .04)), _J('#6a4818', .3, 'wood', dark='#201004'))]
    return show(f, '#33291a', '#0b0804', z=1.0, at=(.02, -.02))
@junk('misc_food_59')
def jackolantern():
    p = Pic('#3c2410', '#0c0602', seed=1310); m = _J('#e88434', .8, 'brush', 18, dark='#5a1c04', edge=.9); L = _J('#3c1404', .3, dark='#100400')
    def f(q):
        x, y, z = q.T; th = np.arctan2(x, z); d = (length(q / V(.92, .76, .8)) - 1) * .74 + .07 * np.abs(np.cos(th * 4.5)) ** .5 * 0 + .06 * (1 - np.abs(np.sin(th * 4.5)) ** .6); e = np.minimum(plate(q, [(-.62, .3), (-.2, .1), (-.24, -.02), (-.52, .02)], 9, 9), plate(q, [(.62, .3), (.2, .1), (.24, -.02), (.52, .02)], 9, 9)); M = poly(q, [(-.72, -.14), (-.52, -.28), (-.44, -.16), (-.3, -.36), (-.18, -.22), (-.04, -.4), (.1, -.22), (.24, -.38), (.34, -.2), (.5, -.3), (.72, -.14), (.56, -.44), (.44, -.36), (.32, -.56), (.2, -.44), (.04, -.62), (-.1, -.46), (-.26, -.58), (-.34, -.42), (-.5, -.46)]); h = np.minimum(np.minimum(poly(q, [(-.62, .32), (-.18, .1), (-.24, -.04), (-.52, .0)]), poly(q, [(.62, .32), (.18, .1), (.24, -.04), (.52, .0)])), M); h = np.maximum(h, -z); st = snake(q, [(.0, .6, .1), (.04, .84, .1), (.2, 1.06, .1)], lambda t: .13 - .05 * t, .03); return [(np.maximum(d, -h), m), (np.maximum(d + .16, -9 + 0 * x), L), (st, _J('#8c7c34', .4, 'wood', dark='#2c2408'))]
    p.lay(solid(f, '#ffd090', zoom=.98, at=(0, -.06)), shadow=1, halo='#e07020', halok=.35); return p
@junk('misc_food_meat_raw_10')
def scalymeat():
    def f(q):
        e = rot(rot(q, z=2), x=20, y=-52); x, y, z = e.T; b = box(e, (0, 0, 0), (.44, .5, .84), .06); u, v = z * 3.6, y * 3.4; fu, fv = u - np.floor(u) - .5, v - np.floor(v) - .5; hd = np.hypot(fu, fv); g = np.maximum(np.abs(x) - .44, 0); s1 = np.maximum(box(e, (.44, 0, 0), (.08, .52, .86), .04), 0 * x - 9) - .06 * np.sqrt(np.clip(.25 - hd * hd, 0, 1)); n = np.abs(noise(x * 5 + z * 3, y * 5 + z, 4) - .5); return [(b + .02 * smooth(.05, .0, n), _J('#c08488', .7, 'brush', dark='#582028', edge=.9)), (s1, _J('#64787c', .8, 'brush', dark='#182428', edge=.9))]
    return show(f, z=.98, tilt=(0, 0), seed=1311)
@junk('misc_fish_09')
def clownfish():
    p = Pic('#33211a', '#0a0504', seed=1312); d = flat([(-1.3, .86), (-.4, .98), (.3, .74), (.7, .3), (1.2, .1), (1.3, -1.0), (.8, -.62), (.3, -.62), (-.3, -.9), (-1.3, -.9)]); fin = np.maximum(flat([(.0, .8), (.3, 1.3), (1.2, 1.2), (1.0, .6), (.6, .2)]), flat([(-1.0, -.6), (-.5, -1.3), (.1, -1.2), (-.1, -.7)])); st = np.abs(np.sin((X * .9 - Y * .5) * 22)); p.lay(skin(ramp(np.clip(.2 + .6 * st, 0, 1), (0, '#6a1c04'), (.6, '#d0601c'), (1, '#ffb060')), .04 * st, outlined(fin, .015), 1.2, .3), shadow=.9); n = fbm(X * 4, Y * 4, 3); q, u, t, e = tiles(*turn(X, Y, 60), 6, 6, lambda t: 1.1 * np.sqrt(np.clip(1 - t ** 3, 0, 1)), 3); c = ramp(np.clip(.2 + .5 * n + .22 * Y + .2 * t, 0, 1), (0, '#7a2404'), (.5, '#e06c1c'), (1, '#ffc070'))
    for A, B, w in (((-.72, 1.2), (-.5, -1.2), .2), ((.5, .8), (.1, -.9), .22)): L = _line(curve([(*A, 0), ((A[0] + B[0]) / 2 + .14, .06, 0), (*B, 0)], 14)[:, :2])[0]; c = mix(c, full('#241410'), smooth(w + .07, w + .04, L)); c = mix(c, ramp(np.clip(.4 + .5 * n + .2 * Y, 0, 1), (0, '#7c9cac'), (1, '#f4fcff')), smooth(w, w - .03, L))
    p.lay(skin(c, .26 * np.sqrt(np.clip(d, 0, .4)) + .03 * np.sqrt(np.clip(e, 0, .4)), outlined(d, .012), 1.1, .6, 20), shadow=1); pf = flat([(-.4, .06), (.1, .16), (.42, -.1), (.36, -.42), (.0, -.5), (-.3, -.24)]); st = np.abs(np.sin(np.arctan2(Y - .0, X + .5) * 18)); p.lay(skin(ramp(np.clip(.2 + .6 * st, 0, 1), (0, '#7a2404'), (.6, '#e06818'), (1, '#ffc070')), .05 * st, outlined(pf, .012), 1.2, .4), shadow=.9)
    d = np.hypot(X + .98, Y - .42); p.paint(full('#e8a040'), smooth(.17, .15, d)); p.paint(full('#0c0808'), smooth(.11, .09, d)); p.paint(full('#ffffff'), smooth(.04, .025, np.hypot(X + 1.01, Y - .47))); return p
def _hog(skinc, dark, mane, tusk, seed, wild=False):
    m = _J(skinc, .5, 'brush', dark=dark, edge=.8)
    def f(q):
        x, y, z = q.T; d = join(ball(q, (.36, .16, -.1), (.66, .62, .5)), rod(q, (.1, .1, .1), (-.42, -.24, .34), .46, .34), .2); d = join(d, ball(q, (.2, -.5, .1), (.56, .34, .4)), .24); d = join(d, rod(q, (-.1, -.62, .2), (-.42, -.7, .3), .2, .14), .1); br = np.minimum(rod(q, (-.3, .3, .46), (.0, .4, .44), .1), rod(q, (.2, .42, .4), (.4, .34, .36), .09)); d = join(d, br, .08); w = (x + .2) * .8 + (y + .1) * .6; d = d + .03 * smooth(.6, 1, np.abs(np.sin(w * 15))) * smooth(.25, .0, np.abs(w)) + .04 * fbm(x * 4, y * 4, 3)
        s = rot(q - V(-.6, -.32, .42), y=-20, x=-8); sn = np.maximum(np.hypot(s[:, 0] / 1.12, s[:, 1] / .94) - .36, np.abs(s[:, 2]) - .16) - .03; sn = cut(sn, np.minimum(*[length((s - V(a, -.02, .2)) / V(.1, .14, .14)) * .1 - .1 for a in (-.17, .17)]), .04)
        ey = np.minimum(ball(q, (-.12, .2, .56), (.1, .07, .07)), ball(q, (.36, .22, .42), (.07, .06, .06))); ears = None; inn = None
        for a, b, c, t in ((.66, .72, -.1, -34), (.0, .82, -.16, 18)): e = rot(q - V(a, b, c), z=t, y=20); o = np.maximum(ball(e, (0, 0, 0), (.24, .44, .12)), 0 * x - 9); k = ball(e, (-.02, -.03, .1), (.14, .32, .07)); ears = o if ears is None else np.minimum(ears, o); inn = k if inn is None else np.minimum(inn, k)
        T = np.minimum(fang(q, [(-.08, -.64, .46), (-.2, -.4, .66), (-.02, .0 if wild else -.12, .66)], .13, .01), fang(q, [(-.9, -.6, .3), (-1.02, -.3, .4), (-.94, .06, .36)], .1, .01)); return [(np.minimum(d, ears), m), (np.minimum(sn, inn), _J('#d08484', .8, 'brush', dark='#5a2424')), (ey, _J('#201008' if not wild else '#f0c030', 1.0, 'brush', 30, dark='#100804', glow=0 if not wild else .4)), (T, IVORY)]
    p = Pic('#3a2824', '#0e0807', seed=seed); strands(p, mane, lambda x, y: 60 - 50 * x, 260, .5, .04, .34 - np.abs(np.hypot(X - .4, Y - .06) - .78) - .6 * (Y < .1) - .5 * (X < -.2), seed); p.lay(solid(f, '#ffe4d0', zoom=.94, at=(.02, -.02), tilt=(0, 0)), shadow=1); return p
@junk('ability_hunter_pet_boar')
def boarhead(): return _hog('#a08c84', '#38241f', ('#2c1c30', '#6a586c', '#c0a8b4'), None, 1313)
@junk('misc_head_quillboar_01')
def quillboar():
    p = _hog('#b87c68', '#481c14', ('#4a1808', '#b0582c', '#f0a864'), None, 1314, True)
    p.lay(solid(lambda q: [(np.minimum.reduce([fang(q, [(x, y, .2), (x + .1, y + .2, .3), (x + .04, y + .5, .25)], .09, .01) for x, y in ((.3, .56), (.82, .3))]), IVORY)], '#ffe8c8'), shadow=.9); return p
@junk('ability_hunter_eagleeye')
def eagle():
    p = Pic('#40b0e0', '#0c3c6c', seed=1315, size=1.6); p.add(flare('#a0e8ff', (-.4, .3), 1.2, .35))
    W = ('#7c94ac', '#dce8f0', '#ffffff')
    p.lay(solid(lambda q: [(fang(q, [(-.1, .0, 0), (-.56, .1, .05), (-.92, -.18, .08), (-.86, -.92, .02)], .46, .012, .5, .02), _J('#d8bc90', .9, 'bone', dark='#54402c', edge=1)), (fang(q, [(-.0, -.4, 0), (-.36, -.54, .05), (-.62, -.76, .02)], .22, .02, .7), _J('#b09468', .7, 'bone', dark='#38240f')), (ball(q, (-.66, .02, .44), (.1, .035, .06)), _J('#2c1c10', .3))], '#ffffff'), shadow=.9)
    d = flat([(-.62, .3), (-.6, .52), (-.4, .8), (.0, 1.02), (.5, 1.2), (1.4, 1.3), (1.4, -1.3), (.5, -1.2), (.2, -.9), (.3, -.66), (.0, -.64), (.06, -.4), (-.2, -.2), (-.3, .1)]); strands(p, W, lambda x, y: -8 - 34 * (.6 - y) * (x > -.3), 900, .3, .032, d, 5, order=lambda x, y: x - .2 * y)
    p.dim(np.exp(-(((X + .26) / .26) ** 2 + ((Y - .26) / .13) ** 2)), .75); p.lay(solid(lambda q: [(ball(q, (-.28, .27, .1), (.13, .085, .1)), _J('#f0c830', 1.2, 'brush', 30, dark='#6a4400', glow=.3)), (ball(q, (-.31, .27, .19), (.05, .055, .05)), _J('#0c0806', .4, 'none'))], '#ffffff'), shadow=.5)
    p.lay(solid(lambda q: [(plate(q, [(-.72, .2), (-.6, .4), (-.2, .56), (.26, .62), (.0, .42), (-.3, .3)], .1, .5, .3), _J('#dce8f4', .3, 'fur', dark='#4c607c'))], '#ffffff'), shadow=.7); return p
@junk('spell_nature_guardianward')
def snakehead():
    p = Pic('#7a2408', '#1c0602', seed=1316); o = _J('#d4581c', .8, 'brush', dark='#54100a', edge=.9)
    def f(q):
        x, y, z = q.T; u = join(ball(q, (.14, .6, .0), (.72, .32, .5)), ball(q, (-.44, .46, .1), (.4, .24, .4)), .16); u = join(u, rod(q, (-.4, .66, .34), (.3, .8, .4), .09), .06); lo = join(ball(q, (.0, -.72, .0), (.5, .2, .42)), rod(q, (.3, -.5, 0), (.74, .4, 0), .24, .34), .12); nk = np.maximum(snake(q, [(.62, .6, -.3), (.9, -.1, -.3), (.6, -1.1, -.3)], .56), 0 * x - 9) + .03 * np.abs(np.sin(y * 13)); thr = np.maximum(ball(q, (.2, -.1, -.1), (.52, .6, .4)), 0 * x - 9); T = np.minimum.reduce([fang(q, [(-.6, .4, .3), (-.66, .1, .4), (-.52, -.22, .3)], .09, .008), fang(q, [(-.1, .36, .4), (-.14, .06, .5), (-.02, -.24, .4)], .08, .008), fang(q, [(-.36, -.62, .3), (-.4, -.4, .36), (-.3, -.22, .3)], .06, .008), fang(q, [(.08, -.6, .36), (.06, -.4, .4), (.14, -.2, .34)], .06, .008)]); tg = snake(q, [(.3, -.3, .2), (-.1, -.42, .4), (-.5, -.3, .4), (-.8, -.42, .4)], lambda t: .1 - .06 * t); ey = ball(q, (.14, .72, .46), (.1, .08, .08)); return [(np.minimum.reduce([u, lo, nk]) + .02 * smooth(.12, .0, np.minimum(np.abs(np.sin((x + y) * 11)), np.abs(np.sin((x - y) * 11)))), o), (thr, _J('#701408', .8, dark='#200202')), (T, IVORY), (tg, _J('#e8402c', 1.2, dark='#5a0808')), (ey, _J('#ffd830', 1.5, 'none', 30, glow=.5))]
    p.lay(solid(f, '#ffc890', zoom=.98), shadow=1, halo='#ff7020', halok=.35); return p
@junk('spell_nature_mentalquickness')
def brains(): p = Pic('#40b070', '#0c4424', seed=1317, size=1.7); p.paint(full('#a0f0b0'), .35 * smooth(.6, .8, noise((X + Y) * 1.2, (X - Y) * 9, 4))); p.lay(solid(brain(_J('#c89878', .9, 'brush', dark='#4a2418'), _J('#b08058', .5, dark='#38180c')), '#fff0d0', zoom=1.0, at=(0, .06)), shadow=1, halo='#c0ffc0', halok=.2); return p
@junk('ability_hunter_pet_scorpid')
def stings():
    m, k = _J('#b89018', .9, 'brush', dark='#382404', edge=1), _J('#d8b838', 1.0, 'brush', dark='#4a3404', edge=1)
    def f(q):
        o = c = None
        for (x, y, z, a, s) in ((-.4, .8, 0, 0, 1.0), (.86, -.1, .1, 34, 1.15), (.5, .84, -.1, 14, .7)):
            e = rot(q - V(x, y, z), z=a) / s; b = join(ball(e, (.02, .16, 0), (.36, .34, .3)), ball(e, (.3, .5, -.1), (.36, .24, .28)), .06) * s; t = fang(e, [(-.0, .1, .1), (-.24, -.5, .16), (-.0, -1.2, .05)], .3, .008, .7, .05) * s; o = b if o is None else np.minimum(o, b); c = t if c is None else np.minimum(c, t)
        return [(o + .03 * fbm(q[:, 0] * 5, q[:, 1] * 5, 3), m), (c, k)]
    return show(f, '#33300c', '#0a0902', z=.96, seed=1318, halo='#a09010', halok=.3)
@junk('misc_monsterspidercarapace_01')
def spider():
    p = Pic('#7c20b0', '#180428', seed=1319); m = _J('#4c9c50', .9, 'brush', dark='#0c2c18', edge=1)
    def f(q):
        x, y, z = q.T; d = ball(q, (0, .42, 0), (.52, .5, .5)); sp = np.min([length(q - V(a, b, .42)) - r for a, b, r in ((-.2, .6, .14), (.22, .5, .16), (0, .26, .12), (-.24, .26, .08), (.06, .78, .09))], 0); h = join(ball(q, (0, -.24, .1), (.28, .24, .26)), ball(q, (0, -.52, .16), (.2, .18, .18)), .06); L = np.minimum.reduce([snake(q, [(s * .16, y0, .1), (s * .6, y1, .24), (s * x2, y2, .1), (s * x3, y3, 0)], lambda t: .07 - .035 * t) for s in (-1, 1) for y0, y1, x2, y2, x3, y3 in ((-.1, .2, .84, .5, .98, .98), (-.2, .0, .9, .1, 1.05, -.1), (-.3, -.2, .8, -.4, .96, -.86), (-.4, -.44, .5, -.7, .52, -1.0))]); F = np.minimum(*[fang(q, [(s * .1, -.6, .26), (s * .2, -.78, .3), (s * .06, -.98, .24)], .07, .008) for s in (-1, 1)]); return two(d, sp < 0, m, _J('#143c24', .9, dark='#04140c')) + [(np.minimum(h, L), m), (F, _J('#b0e080', 1, dark='#2c4c14')), (np.min([length(q - V(a, b, .32)) - .045 for a, b in ((-.1, -.48), (.1, -.48), (-.04, -.6), (.04, -.6))], 0), _J('#ff40e0', 0, 'none', glow=1.8))]
    p.lay(solid(f, '#c0ffa0', zoom=.98), shadow=.9, halo='#c040ff', halok=.4); return p
@junk('zulgurubtrinket')
def trollskull():
    m = _J('#6c7880', .5, 'stone', dark='#14181c', edge=1.1)
    def f(q):
        x, y, z = q.T; d = join(ball(q, (.04, .1, 0), (.62, .6, .5)), fang(q, [(.3, .3, 0), (.24, .7, 0), (.3, 1.1, 0)], .36, .02, .8, .02), .12); d = join(d, box(q, (-.12, -.5, .1), (.4, .34, .3), .1), .12); d = join(d, rod(q, (-.6, .34, .36), (.3, .46, .46), .1), .08); d = cut(d, ball(q, (-.08, .14, .52), (.27, .23, .24)), .03); d = cut(d, ball(q, (-.62, .06, .3), (.13, .15, .2)), .03); d = cut(d, ball(q, (-.42, -.24, .46), (.09, .12, .14)), .03); T = np.minimum.reduce([box(q, (a, -.72, .4), (.075, .2, .08), .04) for a in (-.44, -.26, -.08, .1)]); return [(d + .02 * fbm(x * 5, y * 5, 3), m), (T, _J('#7c8488', .5, 'stone', dark='#1c2024', edge=1)), (ball(q, (-.08, .14, .34), .17), _J('#30ff70', .6, 'none', glow=.9))]
    p = Pic('#1c2c28', '#060a0a', seed=1320); p.lay(solid(f, '#c0e8e0', zoom=.94, at=(.04, -.04), tilt=(0, 8)), shadow=1); p.add(flare('#40ff80', (-.04, .1), .16, .4)); return p
@junk('misc_idol_01')
def idol1():
    def f(q):
        x, y, z = q.T; d = join(ball(q, (0, -.36, 0), (.66, .52, .5)), ball(q, (0, .2, 0), (.54, .42, .42)), .2); d = join(d, ball(q, (0, .72, .0), (.34, .3, .32)), .08); d = join(d, np.minimum(*[snake(q, [(s * .56, .34, 0), (s * .7, -.0, .2), (s * .2, -.16, .48)], .14) for s in (-1, 1)]), .05); d = join(d, np.minimum(*[ball(q, (s * .34, -.8, .2), (.32, .2, .32)) for s in (-1, 1)]), .1); fc = np.minimum.reduce([ball(q, (s * .12, .76, .32), (.07, .035, .08)) for s in (-1, 1)] + [ball(q, (0, .56, .32), (.12, .03, .08))]); g = np.minimum(np.abs(np.abs(y + .42) - .05) - .012 + 9 * (z < 0), np.abs(length(q - V(0, -.42, .5)) - .15) - .015); return [(np.maximum(cut(d, fc, .02), -g) + .04 * fbm(x * 4, y * 4, 3), _J('#a08c68', .25, 'stone', dark='#382c18', edge=.9))]
    return show(f, z=.94, tilt=(4, 14), seed=1321)
@junk('misc_idol_02')
def doll():
    p = Pic('#5c3070', '#140818', seed=1322); c = _J('#7c8430', .3, 'stone', dark='#242808', edge=.9); w = _J('#a09cb0', .3, 'stone', dark='#38344a', edge=.9); st = _J('#c88430', .5, 'wood', dark='#4a2408')
    def f(q):
        x, y, z = q.T; b = np.maximum(plate(q, [(-.18, .3), (.18, .3), (.26, .0), (.44, -.52), (.2, -.46), (.04, -.56), (-.14, -.46), (-.44, -.54), (-.26, .0)], .24, .8), 0 * x - 9); b = np.minimum(b, np.minimum(*[rod(q, (s * .16, .2, 0), (s * .66, .3, .04), .13, .15) for s in (-1, 1)])); b = np.minimum(b, np.minimum(*[rod(q, (s * .2, -.4, 0), (s * .34, -.76, .04), .12, .13) for s in (-1, 1)])); h = ball(q, (0, .56, .04), (.3, .28, .26)); ey = np.minimum(*[np.minimum(rod(q, (s * .12 - .07, .5, .3), (s * .12 + .07, .64, .3), .025), rod(q, (s * .12 - .07, .64, .3), (s * .12 + .07, .5, .3), .025)) for s in (-1, 1)]); S_ = np.minimum.reduce([rod(q, (s * .64, .3, .04), (s * .94, .3 + a, .04), .03, .015) for s in (-1, 1) for a in (-.18, -.09, 0, .09, .18)] + [rod(q, (s * .34, -.74, .04), (s * .4 + a, -1.0, .04), .03, .015) for s in (-1, 1) for a in (-.18, -.08, .02, .12)]); return [(b, c), (h, w), (ey, _J('#38b8ff', .6, 'none', glow=.9)), (S_, st), (stitches(q, [(-.1, .18, .26), (0, -.1, .28), (.1, -.4, .24)], .02, 5, .08), _J('#2c1c10', .2))]
    p.lay(solid(f, '#ffe0c0', zoom=1.0), shadow=1, halo='#a050c0', halok=.3); return p

# ---- worn, held and written things ----

@junk('ability_warrior_sunder')
def sundered():
    p = Pic('#5c3034', '#14080a', seed=1400); m = _J('#d8d4dc', 1.0, 'metal', dark='#4c4048', edge=1.1); g = np.random.default_rng(4); d = 9 + 0 * X; th = np.arctan2(Y, X); r = np.hypot(X, Y)
    def f(q): x, y, z = q.T; o = length(q / V(1.2, 1.2, .8)) * .8 - .8; b1 = np.maximum(np.abs(y - .5 - .12 * x) - .17, o); a = np.maximum(np.abs(np.hypot(x + 1.1, (y + 1.3)) - 1.06) - .16, o); gd = np.maximum(np.minimum(np.abs(np.hypot(x + 1.1, y + 1.3) - 1.26) - .04, np.abs(np.hypot(x + 1.1, y + 1.3) - .8) - .06), o - .03); return [(np.maximum(o, .0 * x - 9), _J('#7c5054', .6, 'metal', dark='#28100f')), (np.minimum(b1, a) - .03, m), (gd, GOLD)]
    p.lay(solid(f, '#ffffff', zoom=1.1), shadow=.8); R = .34 + 0 * X
    for a, L, w in ((92, .95, .2), (48, .8, .16), (12, 1.0, .14), (-28, .72, .2), (-62, .98, .15), (-100, .8, .17), (-140, 1.0, .16), (178, .82, .18), (140, .98, .14)): R = np.maximum(R, .34 + (L - .34) * np.clip(1 - np.abs((th - math.radians(a) + math.pi) % (2 * math.pi) - math.pi) / (w * 2.1), 0, 1) ** 2.2)
    R = R + .07 * (noise(np.cos(th) * 7 + 9, np.sin(th) * 7 + 9, 3) - .4); e = R - r; n = fbm(X * 4, Y * 4, 6); p.dim(smooth(-.12, .0, e), .6); p.paint(full('#f4e8e8'), outlined(e + .02, .012) * .8); p.paint(ramp(np.clip(.2 + .7 * n - .5 * np.clip(r - .2, 0, 1), 0, 1), (0, '#2c0c10'), (.6, '#8c4048'), (1, '#c87878')), outlined(e, .012))
    return p
@junk('ammo_arrow_01')
def inlaid():
    p = Pic('#40208c', '#0c0428', seed=1401)
    for i in range(3): e, w = _line(np.array([(-1.1, -.5 + .5 * i), (.3 - .5 * i, 1.1)])); p.add(rgb('#8060ff') * (np.exp(-(e / .03) ** 2) * .3)[..., None])
    def f(q): e = rot(q, z=-45); x, y, z = e.T; h = np.minimum(plate(e, [(0, 1.3), (.26, .7), (.3, .1), (.36, -.24), (.14, -.42), (.1, -.7), (-.1, -.7), (-.14, -.42), (-.36, -.24), (-.3, .1), (-.26, .7)], .13, .7), 9 + 0 * x); g = np.maximum(plate(e, [(0, .9), (.12, .5), (.13, .1), (.05, -.2), (-.05, -.2), (-.13, .1), (-.12, .5)], .2, 5), 0 * x - 9); return [(h, STEEL), (g + .02 * np.abs(np.sin(y * 16 + x * 10)), GOLD), (np.minimum(rod(e, (0, -.66, 0), (0, -1.5, 0), .09), ringed(e - V(0, -.76, 0), .14, .07)), _J('#5880a0', .8, 'metal', dark='#14283c'))]
    l = solid(f, '#ffffff', zoom=1.0, tilt=(0, 0)); p.lay(l, shadow=.7, halo='#c0ff40', halok=.35); outline(p, l, '#d0ff50', 5, .9); return p
def _boot(body, extra, seed, hot='#34302e', dark='#0b0a0a', cuff=.62):
    """A boot from the side, its toe to the left; `extra(q, x, y, z)` adds what's on it."""
    def f(q):
        x, y, z = q.T; leg = rod(q, (.3, -.4, 0), (.34, cuff, 0), .33, .4); leg = np.maximum(leg, y - cuff); d = join(leg, rod(q, (.24, -.56, 0), (-.46, -.64, 0), .3, .25), .26); d = join(d, ball(q, (-.56, -.66, 0), (.34, .24, .28)), .1); d = np.maximum(d, -(y + .86)); d = np.maximum(d, -np.maximum(np.hypot(x - .34, z) - .32, cuff - .3 - y)); sole = np.maximum(d - .04, np.abs(y + .84) - .07); return [(d + .015 * fbm(x * 5, y * 5, 3), body)] + extra(q, x, y, z, d) + [(sole, _J('#3c2418', .3, 'wood', dark='#140a06'))]
    return show(f, hot, dark, z=.98, at=(0, -.02), tilt=(10, 12), seed=seed)
@junk('boots_01')
def boots1():
    B = _J('#b0b4bc', 1.0, 'metal', dark='#2c2e36', edge=1.1)
    def ex(q, x, y, z, d): k = np.minimum.reduce([np.maximum(d - .05, np.abs(((x * a + y * b) - c)) - .11) for a, b, c in ((.2, 1, .34), (.3, 1, .04), (.7, .8, -.36), (1, .5, -.72))]); st = np.minimum(np.maximum(d - .07, np.abs(y - .54) - .06), np.maximum(d - .06, np.abs(y + .26 - .3 * x) - .035)); r = np.min([np.maximum(d - .09, length((q - V(a, b, 0)) * V(1, 1, 0)) - .045) for a, b in ((.1, .36), (.5, .36), (.1, .06), (.44, .06), (-.3, -.5), (-.62, -.56))], 0); return [(k * .8, B), (np.minimum(st, r) * .8, BRASS)]
    return _boot(HIDE, ex, 1402)
@junk('boots_02')
def boots2():
    def ex(q, x, y, z, d): pl = np.maximum(d - .07, poly(q, [(-.12, .66), (.26, .84), (.38, .3), (.2, -.2), (-.2, -.52), (-.3, -.2), (-.02, .1)])); cf = np.maximum(d - .06, np.abs(y - .54) - .12); sp = np.minimum.reduce([fang(q, [(-.1, -.4, .28), (.4, -.3, .5), (1.1, .1, .3)], .13, .01), fang(q, [(-.6, -.5, .2), (-.9, -.7, .24), (-1.1, -.96, .1)], .12, .01), fang(q, [(-.0, .5, .3), (-.24, .74, .34), (-.4, 1.0, .2)], .12, .01)]); return [(pl * .8, _J('#a0a0a0', 1.0, 'metal', dark='#28282c', edge=1.1)), (cf * .8, _J('#d8d4c8', .8, 'metal', dark='#4c4840')), (sp, BRASS), (ball(q, (.0, .36, .42), (.13, .2, .1)), glassy('#30c070', '#043818', glow=.3))]
    return _boot(_J('#a02420', .5, 'brush', dark='#340606', edge=.9), ex, 1403)
@junk('boots_04')
def boots4():
    def ex(q, x, y, z, d): fur_ = np.maximum(d - .09 - .05 * fbm(x * 6, y * 3 + z * 6, 4), -(y - .4 + .06 * np.sin(np.arctan2(z, x - .3) * 5))); c = [(.3, .34, .42), (.28, .0, .42), (.12, -.3, .4), (-.1, -.5, .34)]; return [(fur_ * .8, _J('#d8b090', .4, 'fur', dark='#5a3826')), (stitches(q, c, .035, 6, .13), _J('#4a2814', .4, dark='#160a04')), (np.maximum(np.abs(d) - .02, np.abs(x - .22 - .26 * (y + .1)) - .02 + 9 * (z < 0)), _J('#6a3818', .3, dark='#241006'))]
    return _boot(_J('#c08860', .3, 'stone', dark='#4a2414', edge=.9), ex, 1404)
@junk('gauntlets_02')
def iceclaws():
    p = Pic('#90e0f8', '#50a8d0', seed=1405, size=2.4, black='#3088b8'); n = fbm(X * 2, Y * 2, 3); p.paint(ramp(n, (0, '#48b0d8'), (.5, '#b0ecfc'), (1, '#ffffff')), np.ones((S, S)) * .85); c = np.abs(fbm(X * 1.6 + 3, Y * 1.6, 8, 3) - .5); p.paint(full('#3090c8'), smooth(.02, .0, c) * .5)
    p.lay(solid(lambda q: [(np.minimum.reduce([fang(q, [(x, y, 0), (x + .02, y - .4, .16), (x + dx, y - 1.0, .1)], .15, .008, .8, .04) for x, y, dx in ((-.76, .2, .16), (-.36, .74, .2), (-.12, .5, .14), (.54, .74, .04))]), _J('#1c78d0', 1.5, 'ice', 34, dark='#04204c', glow=.08, edge=1.3))], '#d0f8ff'), shadow=.7, halo='#40b0ff', halok=.5); return p
@junk('jewelry_necklace_11')
def moonchain():
    p = Pic('#302c9c', '#06042c', seed=1406); p.add(flare('#6050ff', (.0, -.3), 1.0, .12, core='#4030c0')); d = np.maximum(np.hypot(X + .02, Y + .38) - .52, .46 - np.hypot(X - .2, Y + .26)); m = smooth(.012, -.012, d); n = fbm(X * 5, Y * 5, 3); p.add(rgb('#a0a0ff') * (np.exp(-np.clip(d, 0, 9) / .07) * .3)[..., None]); p.lay(skin(ramp(np.clip(.4 + .5 * n + .3 * (Y - X), 0, 1), (0, '#8088d0'), (.5, '#dce0ff'), (1, '#ffffff')), .3 * np.clip(-d, 0, .1) + .03 * n, m, 1.2, .6), shadow=.2)
    for x, y, r in ((-.92, .84, .2), (-.7, .56, .3), (-.44, .3, .24), (-.18, .12, .2), (.3, .14, .2), (.52, .24, .26), (.72, .42, .3), (.92, .68, .2)): p.add(star('#a0b0ff', (x, y), r * 1.3, 1.1)); p.paint(full('#ffffff'), smooth(r * .2, r * .1, np.hypot(X - x, Y - y)))
    return p
@junk('jewelry_talisman_05')
def goldmask():
    p = Pic('#2c3cd8', '#080c40', seed=1407); p.add(flare('#5070ff', (0, 0), 1.2, .5))
    def f(q):
        x, y, z = q.T; r = np.hypot(x, y); th = np.arctan2(y, x); d = np.maximum(r - .74, np.abs(z) - .14 + .2 * np.clip(r - .5, 0, 1)); sp = np.maximum(r - .8 - .16 * np.abs(np.sin(th * 7)) ** 2, np.abs(z + .1) - .05); O = [(-.1, .56), (.1, .56), (.14, .34), (.5, .44), (.56, .1), (.2, .16), (.14, -.1), (.34, -.14), (.4, -.34), (.12, -.3), (.1, -.56), (-.1, -.56), (-.12, -.3), (-.4, -.34), (-.34, -.14), (-.14, -.1), (-.2, .16), (-.56, .1), (-.5, .44), (-.14, .34)]; m = np.maximum(poly(q, O), np.abs(z - .16) - .07) - .02; h = np.minimum(*[ball(q, (s * .3, .28, .26), (.1, .06, .1)) for s in (-1, 1)]); rim = np.maximum(np.abs(r - .72) - .05, np.abs(z) - .16); return [(d + .015 * fbm(x * 6, y * 6, 3), _J('#68409c', .8, 'brush', dark='#1c0c3c')), (np.minimum(cut(m, h, .02), rim), GOLD), (sp, _J('#f0c040', .9, 'metal', dark='#5a3404'))]
    p.lay(solid(f, '#ffffff', zoom=1.0, spin=8, tilt=(0, 12)), shadow=.8, halo='#ffe070', halok=.4); return p
@junk('mace_01')
def studclub():
    def f(q):
        e = rot(q, z=44); x, y, z = e.T; r = np.hypot(x, z); th = np.arctan2(x, z); h = np.maximum(r - .5 + .05 * np.abs(y - .5), np.abs(y - .4) - .66) - .02; bands = np.minimum.reduce([ringed(e - V(0, a, 0), R, .06) for a, R in ((1.0, .42), (.72, .55), (.1, .55), (-.24, .46))]); st = None
        for y0 in (.86, .41, -.08):
            for k in range(8): a = math.pi / 4 * k + (.39 if y0 == .41 else 0); c = V(math.sin(a) * .5, y0, math.cos(a) * .5); u = V(math.sin(a), 0, math.cos(a)); t = V(math.cos(a), 0, -math.sin(a)); w = e - c; g = (np.maximum(np.abs(w @ t), np.abs(w[:, 1])) + (w @ u) * .75 - .15) * .7; g = np.maximum(g, -(w @ u) - .08); st = g if st is None else np.minimum(st, g)
        return [(h, _J('#5c5c60', .6, 'metal', dark='#141416')), (np.minimum(st, bands), _J('#a8acb4', 1.0, 'metal', dark='#2c2e34', edge=1.1)), (np.minimum(ringed(e - V(0, -.5, 0), .26, .22) + .02 * np.sin(y * 60), ringed(e - V(0, -1.0, 0), .2, .4)), BRASS)]
    return show(f, z=1.0, tilt=(0, 0), seed=1408)
@junk('misc_note_01')
def note():
    p = Pic('#33291f', '#0c0806', seed=1409); d = torn([(-.86, 1.05), (.1, .96), (1.2, .9), (1.3, -1.0), (.2, -1.2), (-1.02, -1.0), (-.94, -.1)], 3, .05, 6); n = fbm(X * 2.4, Y * 2.4, 4); g = fbm(X * 14, Y * 14, 5, 3); c = ramp(np.clip(.2 + .6 * n + .25 * (g - .5) + .12 * Y, 0, 1), (0, '#8c5c3c'), (.5, '#d0a07c'), (1, '#f4d8b8')); c = mix(c, full('#6a3c20'), smooth(.1, .0, d) * .6); x, y = turn(X, Y, -10); ink = 0 * X; b = np.abs(np.maximum(np.abs(x + .42), np.abs(y - .42) / 1.05) - .34) - .035; ink = np.maximum(ink, smooth(.012, -.012, b))
    P = curve([(-.26, .62, 0), (-.4, .68, 0), (-.54, .58, 0), (-.42, .44, 0), (-.28, .32, 0), (-.4, .18, 0), (-.58, .24, 0)], 24)[:, :2]; e, w = _line(P); ink = np.maximum(ink, .85 * np.exp(-((np.hypot(x - 9, y)) / 1) ** 2)); e2 = 9 + 0 * X
    for i in range(23): u = P[i + 1] - P[i]; m = np.clip(((x - P[i][0]) * u[0] + (y - P[i][1]) * u[1]) / (u @ u), 0, 1); e2 = np.minimum(e2, np.hypot(x - P[i][0] - u[0] * m, y - P[i][1] - u[1] * m))
    ink = np.maximum(ink, smooth(.06, .04, e2))
    for y0, a, z in ((.2, .02, 1.0), (-.22, -.8, .9), (-.5, -.74, 1.0), (-.78, -.78, .3)): l = np.abs(y - y0 - .045 * np.sin(x * 34 + 5 * noise(x * 4, 0 * x + y0, 6)) * noise(x * 9, 0 * x + y0, 7) * 1.6); ink = np.maximum(ink, smooth(.034, .016, l) * (x > a) * (x < z) * smooth(.18, .3, noise(x * 5, 0 * x + y0 * 9, 8)))
    c = mix(c, full('#6a2414'), ink * .9); p.lay(skin(c, .08 * n + .012 * g + .06 * smooth(0, .1, d), outlined(d, .01), 1.0, .1), shadow=1, halo='#c09060', halok=.25); return p
@junk('misc_pipe_01')
def pipe1():
    p = Pic('#26301f', '#080a06', seed=1410)
    def f(q):
        x, y, z = q.T; b = q - V(-.44, 0, 0); bowl = np.minimum.reduce([ball(b, (0, .22, 0), (.42, .26, .4)), ball(b, (0, -.16, 0), (.46, .28, .42)), ball(b, (0, -.56, 0), (.4, .26, .38))]); w = np.minimum.reduce([hoop(rot(b - V(0, a, 0), x=78), (0, 0, 0), .42, .06) for a in (.04, -.36)] + [snake(b, [(-.2, -.7, .3), (-.0, -.86, .36), (.2, -.72, .32), (.06, -.6, .4)], .06)]); base = np.minimum(ball(b, (0, -.86, 0), (.36, .14, .34)), ringed(b - V(0, .48, 0), .3, .07)); st = snake(q, [(-.1, -.84, 0), (.34, -.9, 0), (.62, -.5, 0), (.44, .0, 0), (.62, .5, 0), (.92, .96, 0)], lambda t: .14 - .05 * t + .02 * np.sin(t * 24), .06); sp = np.min([length(b - V(a, c, .4)) - .055 for a, c in ((-.16, .2), (.12, .26), (-.04, -.16), (.22, -.14), (-.2, -.2))], 0); return [(np.maximum(bowl, 0 * x - 9), _J('#c8c458', .8, 'brush', dark='#48440c')), (np.minimum(np.minimum(w, st), base), _J('#90623c', .5, 'wood', dark='#2c1608', edge=1)), (sp, _J('#4a3c10', .4))]
    p.lay(solid(f, '#ffffd0', zoom=.94, at=(0, -.02)), shadow=1); n = smoke('#40ff80', 5, scale=2.6); p.add((np.exp(-(((X + .42) / .26) ** 2 + ((Y - .8) / .3) ** 2)) * 1.4)[..., None] * (n + rgb('#0c4018'))); return p
@junk('misc_pocketwatch_02')
def watch2():
    p = Pic('#1c2c2c', '#050a0a', seed=1411); M = _J('#7c9890', .9, 'metal', dark='#1c2e2c', edge=1.1)
    def f(q): x, y, z = q.T; r = np.hypot(x, y + .1); c = np.maximum(r - .86, np.abs(z) - .16) ; rim = np.minimum(hoop(q, (0, -.1, .14), .74, .13), hoop(q, (0, -.1, .2), .54, .05)); fc = np.maximum(r - .52, np.abs(z - .1) - .08); ch = np.minimum.reduce([hoop(rot(q - V(a, b, 0), y=(i % 2) * 60), (0, 0, 0), .12, .045) for i, (a, b) in enumerate(((-.62, .72), (-.4, .9), (-.12, .96), (.18, .94), (.46, .98), (.74, .9)))]); return [(np.minimum(np.minimum(c, rim), ch), M), (fc, _J('#c4ccd4', .9, 'brush', dark='#4c5864'))]
    p.lay(solid(f, '#d0fff0', zoom=.98, tilt=(0, 8)), shadow=1); d = np.hypot(X + .22, Y + .1); th = np.arctan2(Y + .1, X + .22); p.paint(ramp(np.clip(.6 + (Y - X) * .8, 0, 1), (0, '#b06008'), (1, '#ffd850')), smooth(.02, -.01, d - .1 - .06 * np.abs(np.sin(th * 5)) ** .7)); m = np.maximum(np.hypot(X - .24, Y + .08) - .17, .14 - np.hypot(X - .17, Y + .04)); p.paint(full('#f0f8ff'), smooth(.012, -.012, m))
    for a, L in ((100, .34), (-70, .24)): u = math.radians(a); e, w = _line(np.array([(.02, -.1), (.02 + math.cos(u) * L, -.1 + math.sin(u) * L)]), (1, .4)); p.paint(full('#34504c'), np.clip(1.5 - e / (.03 * w), 0, 1))
    return p
@junk('misc_pocketwatch_03')
def sundial():
    def f(q):
        e = rot(rot(q, z=4), x=48); x, y, z = e.T; r = np.hypot(x, z); o = np.maximum(np.maximum(np.abs(x), np.abs(z)), (np.abs(x) + np.abs(z)) * .72) ; d = np.maximum(o - .8 - .05 * fbm(x * 3, z * 3, 4), np.abs(y + .26) - .26) - .03; d = np.maximum(d, -np.maximum(np.minimum(np.abs(r - .6) - .025, np.maximum(np.minimum.reduce([np.abs(x * math.cos(a) + z * math.sin(a)) for a in np.linspace(0, math.pi, 7)[:-1]]) - .02, np.abs(r - .42) - .13)), -.04 - y)); g = np.maximum(np.abs(x + z * .3) - .07 - .06 * (1 - y), np.maximum(-(y + .1), (y - .0) + (z + .1) * -1.6 * 0 + np.abs(z + .1) * 2.0 - .84)); return [(d + .02 * fbm(x * 5, z * 5, 5), _J('#c8ac80', .25, 'stone', dark='#48341c', edge=1)), (g * .4, _J('#d8c49c', .3, 'stone', dark='#54401f', edge=1))]
    return show(f, z=.98, at=(0, -.12), tilt=(0, 0), seed=1412)
@junk('misc_punchcards_prismatic')
def punchcard():
    p = Pic('#2c2a34', '#08080c', seed=1413); x, y = turn(X, Y + .02, 34); y = y / .62; d = np.minimum(.86 - np.abs(x), .8 - np.abs(y)); d = np.minimum(d, 1.46 - np.abs(x) - np.abs(y)) * .8; h = 0 * X; g = np.random.default_rng(5)
    for i in range(6):
        for j in range(5):
            if g.random() < .72: h = np.maximum(h, smooth(.012, -.012, np.maximum(np.abs(x + .66 - .26 * i) - .075, np.abs(y - .56 + .27 * j) - .06)))
    t = (y + .8) / 1.6; c = ramp(np.clip(t, 0, 1), (0, '#e04830'), (.2, '#f08c30'), (.42, '#a8c828'), (.6, '#48b048'), (.8, '#8058c0'), (1, '#d060d8')); c = c * (.75 + .5 * fbm(X * 5, Y * 5, 3))[..., None]; e = smooth(.05, .01, d); c = mix(c, full('#ffffff'), e * .45); s = outlined(np.minimum(.86 - np.abs(x), 1.5), .01); a = outlined(d, .012); p.lay(Layer(np.roll(full('#5a3448') * np.roll(a, 10, 0)[..., None], 0, 0), np.roll(a, 10, 0)), shadow=1); p.lay(skin(c, .1 * smooth(0, .06, d) - .06 * blur(h, .01), a, 1.2, .5), shadow=.4, halo='#a0a040', halok=.2); p.paint(full('#0c0a12'), h); return p
def _spade(blade, seed, orn=False):
    def f(q):
        e = rot(q, z=-46); x, y, z = e.T; O = [(-.5, .06), (-.6, -.7), (-.46, -1.06), (-.2, -.98), (.02, -1.06), (.24, -.96), (.48, -1.08), (.6, -.7), (.5, .06), (.2, .3), (-.2, .3)] if not orn else [(-.62, .42), (-.4, .06), (-.44, -.6), (-.36, -1.1), (-.16, -.7), (.0, -1.08), (.16, -.7), (.36, -1.1), (.44, -.6), (.4, .06), (.62, .42), (.14, .34), (-.14, .34)]; b = np.maximum(plate(e - np.stack([0 * x, 0 * x, .1 * x * x], -1), O, .06, .6), 0 * x - 9); b = b + .02 * fbm(x * 5, y * 5, 3); so = fang(e, [(0, .7, .06), (0, .2, .1), (0, -.36, .08)], .15, .02, .6); o = [(b, blade), (np.minimum(so, ringed(e - V(0, .56, .04), .17, .06)), IRON if not orn else BRASS), (rod(e, (0, .5, .04), (0, 1.7, .04), .1) + .01 * np.sin(y * 9), WOOD)]
        if orn: o.append((np.minimum(np.maximum(np.abs(poly(e, O)) - .035, np.abs(z) - .08), np.minimum(ball(e, (0, .12, .12), (.16, .18, .12)), np.minimum(*[fang(e, [(s * .1, .16, .1), (s * .3, .3, .1), (s * .34, .5, .08)], .06, .01) for s in (-1, 1)]))), _J('#c8a860', .9, 'metal', dark='#4a3410', edge=1.1)))
        return o
    return show(f, '#33291f' if not orn else '#2c2c54', '#0a0808', z=.98, tilt=(0, 10), seed=seed)
@junk('misc_shovel_01')
def shovel1(): return _spade(_J('#a4a4ac', .9, 'metal', dark='#34343c', edge=1.1), 1414)
@junk('misc_shovel_02')
def shovel2(): return _spade(_J('#5c5450', .7, 'metal', dark='#1c1614', edge=1), 1415, True)
@junk('misc_spyglass_03')
def spyglass():
    def f(q): e = rot(rot(q, z=-26), x=-42, y=8); x, y, z = e.T; r = np.hypot(x, z); b = ringed(e - V(0, .5, 0), .58, .84); rim = np.minimum(ringed(e - V(0, -.62, 0), .72, .12, .56), ringed(e - V(0, -.36, 0), .64, .05)); L = np.maximum(r - .57, np.abs(y + .5 + .12 * np.clip(1 - (r / .57) ** 2, 0, 1)) - .08); bd = ringed(e - V(0, .5, 0), .62, .1); return [(b, _J('#b07838', .5, 'wood', dark='#3c1c08')), (np.minimum(rim, bd), BRASS), (L, _J('#3c90a4', 1.6, 'brush', 40, dark='#0a2c38', glow=.14))]
    return show(f, z=1.0, at=(.06, .1), tilt=(0, 0), seed=1416)
@junk('potion_15')
def paleflask():
    p = Pic('#1c6864', '#04201f', seed=1417); p.add(smoke('#2c8c80', 3, scale=1.4) * .6)
    def f(q): e = rot(q, z=-42); x, y, z = e.T; r = np.hypot(x, z); b = join(np.maximum(r - .56 * np.clip((.16 - y) / .9, .12, 1.0) ** .8 - .04, np.abs(y + .36) - .52), rod(e, (0, -.2, 0), (0, .86, 0), .16, .15), .1); b = join(b, np.maximum(r - .58, np.abs(y + .82) - .06), .08); return [(b * .7, _J('#90bce4', 1.6, 'brush', 34, dark='#1c3c74', glow=.1, edge=1.2)), (np.minimum(ringed(e - V(0, .84, 0), .2, .05), ball(e, (0, .98, 0), (.14, .14, .14))), _J('#e0c8b8', .8, 'brush', dark='#6a4c44'))]
    p.lay(solid(f, '#ffffff', zoom=1.0, at=(-.04, .04), tilt=(6, 0)), shadow=.7, halo='#80ffff', halok=.4); return p
@junk('scroll_04')
def sealed():
    p = Pic('#c0641c', '#3c1404', seed=1418); p.add(rgb('#ff9c30') * (smooth(.45, .75, fbm(X * 3, Y * 2, 5)) * .4)[..., None])
    def f(q): e = rot(rot(q, z=-52), x=-24); x, y, z = e.T; r = np.hypot(x, z); th = np.arctan2(z, x); b = np.maximum(r - .4 - .02 * np.sin(y * 5), np.abs(y) - 1.0 - .05 * np.sin(th * 4)); sw = np.abs(((r - .05 * th / math.pi) / .1) % 1 - .5) * .1 - .02; b = np.maximum(b, -np.maximum(np.maximum(sw, r - .36), -(np.abs(y) - .86))); s = np.maximum(length((q - V(.3, .36, .5)) * V(1, 1, 0)) - .2 - .02 * np.sin(np.arctan2(q[:, 1] - .36, q[:, 0] - .3) * 9), np.abs(q[:, 2] - .48) - .07); rb = np.minimum(plate(q, [(.2, .3), (.4, .3), (.52, -.5), (.38, -.4), (.24, -.56)], .05, .5, .36), plate(q, [(.34, .3), (.48, .26), (.8, -.3), (.66, -.3), (.58, -.44)], .05, .5, .3)); return [(b + .012 * fbm(x * 6, y * 6, 3), PAPER), (np.minimum(s, rb), _J('#c02818', .9, 'brush', dark='#4a0604', edge=1)), (np.minimum(length(q - V(.3, .36, .55)) - .08, hoop(q, (.3, .36, .56), .13, .02)), _J('#e05038', .9, dark='#5a0c08'))]
    p.lay(solid(f, '#fff0c0', zoom=.96, tilt=(0, 0)), shadow=1, halo='#ffb040', halok=.4); return p
@junk('scroll_10')
def pale():
    p = Pic('#7c1ca0', '#1c0428', seed=1419); p.add(rgb('#e050ff') * (smooth(.62, .8, noise(X * 7, Y * 7, 5)) * .35)[..., None]); c = _J('#dcd8e8', .3, 'brush', dark='#8c80a8', edge=.9)
    def f(q): x, y, z = q.T; s = np.maximum(np.maximum(np.abs(x + .28 - .05 * np.sin(y * 3)) - .52, np.abs(z + .02 - .03 * np.sin(y * 4)) - .03), np.maximum(y - .74, -(y + .86 + .06 * np.sin(x * 17) + .05 * np.sin(x * 41)))); e = rot(q - V(.1, .72, .0), z=90, x=0, y=0); e = rot(e, x=26) ; r = np.hypot(e[:, 0], e[:, 2]); t = np.maximum(np.abs(r - .26) - .035, np.abs(e[:, 1]) - .84); t2 = np.maximum(np.abs(r - .14) - .025, np.abs(e[:, 1]) - .82); return [(np.minimum(np.minimum(s, t), t2) + .012 * fbm(x * 5, y * 5, 3), c)]
    p.lay(solid(f, '#ffffff', zoom=.98, tilt=(0, 14)), shadow=.8, halo='#f080ff', halok=.5); return p
@junk('shield_21')
def carapace21():
    m = _J('#90b03c', .9, 'brush', dark='#2c4408', edge=1)
    def f(q): x, y, z = q.T; b = length(q / V(.98, .96, .7)) * .7 - .7; b = b + .025 * noise(np.arctan2(y + 1.6, x) * 14, y * 1.5, 3); s1 = np.abs(length((q - V(.1, -.6, 0)) * V(.8, 1, 0)) - .98) - .07; s2 = np.abs(x - .1 + .3 * (y - .2) ** 2) + 9 * (y > .2) - .05; bands = np.maximum(np.minimum(s1, s2 * 1.0), b - .07); rim = np.maximum(np.abs(np.hypot(x / .98, y / .96) - 1) - .07, np.abs(z) - .16); low = np.maximum(np.abs(length((q - V(.1, -1.2, 0)) * V(.8, 1, 0)) - .98) - .06, b - .07); return [(b, m), (np.minimum(np.maximum(np.minimum(s1, s2 + 9 * (y < -.62)), b - .07), rim) * .8, _J('#c0cc58', .9, 'brush', dark='#3c4408', edge=1.1))]
    return show(f, '#26301c', '#070a04', z=1.22, at=(.12, -.14), spin=-24, tilt=(-6, 10), seed=1420)
@junk('shield_24')
def carapace24():
    p = Pic('#1c2c26', '#050908', seed=1421); m = _J('#7c9c5c', .7, 'wood', dark='#142c1c', edge=1.1)
    def f(q):
        o = None; g = np.random.default_rng(4)
        for i, (x, y, a, L, w) in enumerate(((-.7, .7, 4, .5, .2), (-.38, .8, -2, .56, .2), (-.04, .8, -6, .5, .19), (-.74, .1, 10, .5, .2), (-.4, .14, 2, .52, .2), (-.04, .2, -8, .48, .19), (.22, .5, -14, .4, .15), (-.6, -.4, 24, .4, .19), (-.24, -.36, 14, .46, .19), (.1, -.4, 20, .42, .18), (.4, -.6, 44, .42, .17), (.72, -.8, 60, .36, .15), (.2, -.8, 40, .36, .16))): e = rot(q - V(x, y, .05 * (2 - i // 3)), z=a, x=8); d = plate(e, [(-w * 1.4, L), (w * 1.3, L * .96), (w * 1.45, -.3 * L), (w * .9, -L), (w * .2, -L * .8), (-w * .5, -L * .98), (-w * 1.35, -.5 * L)], .07, .5) + .025 * np.abs(noise(e[:, 0] * 14, e[:, 1] * 1.5, i) - .5); o = d if o is None else np.minimum(o, d)
        return [(o + .02 * fbm(q[:, 0] * 9, q[:, 1] * 3, 3), m)]
    p.lay(solid(f, '#e0ffc0', zoom=.98), shadow=1, halo='#408060', halok=.35); return p
@junk('shirt_12')
def vest():
    p = Pic('#30302e', '#0a0a09', seed=1422); d = flat(soft([(-.8, .84), (-.44, .92), (-.3, .4), (.06, .3), (.3, .44), (.44, .94), (.72, .86), (.76, .3), (.96, -.2), (.98, -1.3), (-.8, -1.3), (-.76, -.3), (-.9, .3)], 80)) + .02 * (noise(X * 6, Y * 6, 3) - .5); n = fbm(X * 1.6 + .4 * np.sin(Y * 3), Y * 1.2, 5, 3); st = smooth(-.12, -.66, Y + .3 * noise(X * 3, Y * 3, 4) - .1); c = ramp(np.clip(.35 + .6 * n + .15 * (Y - X), 0, 1), (0, '#7c7c80'), (.5, '#d0d0ce'), (1, '#fafaf4')); c = c * mix(full('#ffffff'), full('#dcb878'), st * .9); h = .26 * n + .1 * smooth(0, .08, d); e = np.exp(-((d - .07) / .012) ** 2); c = c * (1 - .4 * e)[..., None]; p.paint(ramp(n, (0, '#2c1c14'), (1, '#8c7058')), outlined(flat([(-.8, .8), (-.4, .86), (-.24, .36), (-.4, -.2), (-.7, -.3), (-.84, .2)]), .01) * .9); arm = flat(soft([(-.84, .8), (-.56, .74), (-.44, .3), (-.52, -.16), (-.74, -.2), (-.9, .2)], 30)); d2 = np.minimum(d, -arm); p.lay(skin(c, h, outlined(d2, .012), 1.0, .1), shadow=1, halo='#c0c0b0', halok=.25)
    for i in range(3): p.paint(full('#4a4440'), smooth(.035, .02, np.hypot(X - .74, (Y + .3 + .14 * i) * 1.0)))
    return p
@junk('shoulder_04')
def pauldron():
    m = _J('#6c5890', .9, 'brush', dark='#1c1434', edge=1); t = _J('#a89c74', .7, 'bone', dark='#38301a', edge=1)
    def f(q): x, y, z = q.T; d = ball(q, (.0, -.5, -.1), (1.05, .72, .6)); d = np.maximum(d, -(y + .66 - .18 * x)); c = np.abs(noise(x * 2.4 + 3, y * 2.4, 5) - .5); d = d + .04 * smooth(.06, .0, c); up = np.maximum(ball(q, (.1, -.3, -.15), (.96, .72, .6)), -(y - .02 - .24 * x + .06 * np.sin(x * 14))) ; sp = np.minimum.reduce([fang(q, [(-.42, .0, .1), (-.4, .5, .14), (-.62, .96, .05)], .3, .012, .8, .06), fang(q, [(.1, .12, .1), (.2, .56, .14), (.12, .96, .05)], .28, .012, .8, .06), fang(q, [(.6, .16, .1), (.8, .5, .1), (.96, .8, .05)], .24, .012, .8, .06)]); r = np.maximum(ball(q, (.0, -.5, -.1), (1.09, .76, .64)), np.abs(y + .66 - .18 * x) - .05); return [(d, m), (np.minimum(np.minimum(up, sp), r), t)]
    return show(f, '#2e2a36', '#0a080c', z=.96, at=(0, -.06), tilt=(4, 10), seed=1423)
@junk('spear_05')
def spearhead():
    def f(q): e = rot(q, z=-46); x, y, z = e.T; b = plate(e, [(0, 1.36), (.16, .8), (.2, .3), (.36, -.04), (.2, -.3), (.1, -.5), (-.1, -.5), (-.2, -.3), (-.36, -.04), (-.2, .3), (-.16, .8)], .11, .7); g = plate(e, [(0, .74), (.07, .3), (.18, -.02), (.07, -.4), (-.07, -.4), (-.18, -.02), (-.07, .3)], .2, 5); return [(b, STEEL), (np.minimum(g + .015 * np.sin(y * 24), np.minimum(ringed(e - V(0, -.52, 0), .15, .1), ringed(e - V(0, -.74, 0), .13, .04))), BRASS), (rod(e, (0, -.6, 0), (0, -1.6, 0), .1) + .012 * np.sin(y * 34 + x * 20), _J('#8c3c20', .5, 'wood', dark='#2c0c04'))]
    return show(f, z=1.0, tilt=(0, 14), seed=1424)
@junk('throwingknife_02')
def knives():
    def f(q):
        b = h = g = None
        for x, y, z, a, k in ((-.1, .06, .16, 47, 1.1), (.56, .4, -.14, 38, .9)): e = rot(q - V(x, y, z), z=a) / k; B = plate(e, [(-.17, .3), (.17, .3), (.19, -.7), (.0, -1.3), (-.19, -.7)], .08, .55) * k; H = rod(e, (0, .4, 0), (0, 1.0, 0), .1, .12) * k + .01 * np.sin(e[:, 1] * 40); G = np.minimum(fang(e, [(0, .34, 0), (.24, .36, 0), (.42, .5, 0)], .09, .04), fang(e, [(0, .34, 0), (-.24, .36, 0), (-.42, .5, 0)], .09, .04)) * k; b, h, g = (n if o is None else np.minimum(o, n) for o, n in ((b, B), (h, H), (g, G)))
        return [(np.minimum(b, g), STEEL), (h, _J('#b87434', .4, 'wood', dark='#3c1c08'))]
    return show(f, z=.94, seed=1425)
@junk('torch_unlit')
def burntout():
    def f(q): e = rot(rot(q, z=40), x=36); x, y, z = e.T; r = np.hypot(x, z); th = np.arctan2(z, x); d = np.maximum(r - .34 - .14 * smooth(-.1, .7, y) - .012 * np.sin(y * 16 + th) - .03 * fbm(th * 3, y * 5, 4), np.abs(y + .2) - .96) * .8; rim = np.maximum(np.abs(r - .47 - .02 * np.sin(th * 9)) - .08, np.abs(y - .74 - .05 * np.sin(th * 11)) - .07); d = np.maximum(d, -np.maximum(r - .38, .3 - y)); lash = np.minimum.reduce([ringed(e - V(0, a, 0), .42 + b, .05) for a, b in ((.36, .02), (.1, -.02), (-.16, -.05))]); return [(d, _J('#8c7058', .3, 'wood', dark='#281a10', edge=1)), (rim, _J('#c0743c', .4, 'stone', dark='#4a1c08', edge=1.1)), (lash, _J('#b8a48c', .3, 'stone', dark='#3c3024')), (np.maximum(r - .36, np.abs(y - .3) - .05) + .06 * fbm(x * 6, z * 6, 3), _J('#2c1c14', .3, 'stone', dark='#080402'))]
    return show(f, '#33291c', '#0a0806', z=.98, at=(.08, -.06), tilt=(0, 0), seed=1426)
@junk('weapon_bow_05')
def snappedbow():
    p = Pic('#2c2a20', '#0a0906', seed=1427)
    def f(q): d, t, a = bend(q, [(-1.06, -.2, 0), (-.74, -.06, .05), (-.1, .16, .08), (.46, .46, .05), (.84, .84, 0)]); r = .15 - .1 * t; w = snake(q, [(-1.06, -.2, 0), (-.74, -.06, .05)], .18) + .02 * np.sin(q[:, 0] * 60); tip = snake(q, [(.76, .74, 0), (.9, .8, .04), (.86, .98, 0)], .05); sh = np.minimum.reduce([fang(q, [(-1.0, -.22, .1), (-1.1, -.34 - .1 * k, .1)], .07, .01) for k in range(3)]); return [((d - r) * .8, _J('#c08038', .7, 'wood', dark='#4a1c04', edge=1)), (np.minimum(w, tip), _J('#d8b060', .7, 'brush', dark='#5a3c10')), (snake(q, [(.84, .82, .02), (.4, .1, .02), (-.1, -.62, .02), (-.44, -1.05, 0)], .034) + .003 * np.sin(q[:, 1] * 60), _J('#b0b45c', .5, dark='#3c3c14'))]
    p.lay(solid(f, '#ffe8b0', zoom=1.0), shadow=1); return p
@junk('spell_fire_flameshock')
def darkflame():
    p = Pic('#e08418', '#6a2404', seed=1428, size=1.6); p.add(fire(at=(.0, -1.2), h=2.6, w=1.3, seed=5)); O = [(-.62, -.5), (-.74, -.1), (-.6, .2), (-.66, .52), (-.44, .34), (-.3, .56), (-.36, .86), (-.02, .56), (.06, .74), (.2, .56), (.36, 1.0), (.44, .56), (.6, .66), (.56, .3), (.74, .1), (.7, -.4), (.4, -.8), (.0, -.92), (-.4, -.8)]; d = flat(soft(O, 90)) + .04 * (noise(X * 6, Y * 4, 3) - .5); p.add(rgb('#ffe060') * (np.exp(-((d + .05) / .05) ** 2) * .9)[..., None]); n = fbm(X * 5, Y * 2.4 - .3, 7); c = ramp(np.clip(n * .9 + .5 * smooth(.14, .0, d) - .1, 0, 1), (0, '#080302'), (.6, '#281008'), (1, '#8c3c10')); p.lay(skin(c, .3 * n + .2 * np.clip(d, 0, .3), outlined(d, .014), 1.0, .3), shadow=.2); return p
@junk('spell_nature_lightningshield')
def stormshield():
    p = Pic('#4040e0', '#0c0840', seed=1429, size=1.5); O = [(-.64, .66), (-.3, .74), (0, .92), (.3, .74), (.64, .66), (.62, .1), (.44, -.4), (0, -.92), (-.44, -.4), (-.62, .1)]; d = flat(O); n = noise(X * 9, Y * 9, 4); p.add(rgb('#4080ff') * (np.exp(-np.abs(d + .06) / .1) * (.5 + 1.1 * n))[..., None]); p.add(rgb('#a040ff') * (np.exp(-np.abs(d + .3) / .16) * n * .5)[..., None]); f = fbm(X * 3, Y * 3, 5); p.lay(skin(ramp(np.clip(f * .7 + .3 * (Y - X) * .5, 0, 1), (0, '#04040c'), (.6, '#141430'), (1, '#3c3c80')), .3 * np.clip(d, 0, .1) + .01 * f - .2 * X * X, outlined(d, .012), 1.0, .5), shadow=.0); p.add(rgb('#c0e8ff') * (np.exp(-((d - .01) / .022) ** 2) * 1.0)[..., None])
    for i in range(10): a, b = O[i], O[(i + 1) % 10]; p.add(bolt(a, b, '#60b0ff', .016, 30 + i, .5, 2, .9))
    return p
@junk('spell_nature_web')
def web():
    p = Pic('#4a1460', '#10041a', seed=1430); c = np.array([.82, .84]); A = np.linspace(168, 296, 7); R = [.42, .82, 1.22, 1.66, 2.1]; g = np.random.default_rng(3); L = []
    for a in A: u = np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]); L.append(([c - u * .5, c + u * 1.2, c + u * 3], .026))
    for r in R:
        for a, b in zip(A[:-1], A[1:]): U = [np.array([math.cos(math.radians(t)), math.sin(math.radians(t))]) for t in (a, (a + b) / 2, b)]; k = r * g.uniform(.96, 1.04); L.append((list(curve([(*(c + U[0] * k), 0), (*(c + U[1] * k * .86), 0), (*(c + U[2] * k), 0)], 9)[:, :2]), .02))
    for P, w in L: d, _ = _line(np.array(P)); p.dim(smooth(3, 1, d / w), .5); p.add(rgb('#c040ff') * (np.exp(-(d / (w * 2.2)) ** 2) * .35)[..., None])
    for P, w in L: d, _ = _line(np.array(P)); p.paint(ramp(np.clip(.4 + .6 * noise(X * 7, Y * 7, 4), 0, 1), (0, '#7c2ca8'), (.5, '#d068f0'), (1, '#ffd8ff')), smooth(1.3, .5, d / w))
    for x, y in ((-.36, .3), (.3, -.5), (-.5, -.6)): bubble(p, x, y, .05, '#d080ff')
    return p
@junk('spell_shadow_detectlesserinvisibility')
def spores():
    p = Pic('#30d0d8', '#0c5c74', seed=1431, size=1.8); r = np.hypot(X, Y); n = noise(X * 7, Y * 7, 3); p.add(rgb('#a0ffff') * (np.exp(-((r - .44) / .2) ** 2) * (.3 + .9 * n) * .8)[..., None]); p.paint(ramp(n, (0, '#a0f0f0'), (1, '#ffffff')), smooth(.95, .45, r + .4 * (n - .5)) * .9); g = np.random.default_rng(6); d = 9 + 0 * X
    for i in range(34): y = g.uniform(-.82, .82); x = g.normal(0, .13) * (1.5 - abs(y)); q = g.uniform(.04, .14) * (1.2 - abs(y)); d = join(d, np.hypot(X - x, (Y - y) / 1.3) - q, .05)
    for i in range(14): a = g.uniform(0, 6.28); q = g.uniform(.3, .6); d = np.minimum(d, np.hypot(X - math.cos(a) * q * .9, Y - math.sin(a) * q) - g.uniform(.02, .05))
    d = np.maximum(d, .1 - np.hypot(X, Y * .8)) + .05 * (noise(X * 12, Y * 12, 5) - .5); p.lay(skin(ramp(fbm(X * 5, Y * 5, 4), (0, '#081838'), (.6, '#14406c'), (1, '#3c88b0')), .3 * np.sqrt(np.clip(-d, 0, .1)), outlined(-d, .012), 1.2, .6), shadow=.3); p.add(flare('#d0ffff', (0, .0), .12, .8)); return p
