# What the bosses' own armour (suits_boss_*.py) has in common: the round of a cuff, a belt's rims, a boot's sole and heel, the back of a chest. Each piece's own marks
# are drawn on top of these, by hand, after WoW's model of it. `with br('steel:..', 'gold:..'):` stands where the tailor has `with bracers():` and the rest.
from contextlib import contextmanager
import tailor as _t
from tailor import *
def D(m, k=0.6):
    """The same stuff, darker (or lighter, over 1)."""
    c, _ = _t.stuff(m); q = [min(255, int(v * 255 * k)) for v in c]; return f"{m.partition(':')[0]}:{q[0]:02x}{q[1]:02x}{q[2]:02x}"
W = dict(torso=200, belt=200, leg=66, boot=66, arm=73, fore=73, hand=73, head=294, gown=73, skirt=200)
def rim(w, y0, y1, m, t=6, hi=1.5):
    """A raised edge right round, light along its top and dark along its foot."""
    X(w, y0, y1, m, t=t, b=2.5); I(f'{-W[w]},{y0+1.3} {W[w]},{y0+1.3}', 1.4, D(m, hi)); I(f'{-W[w]},{y1-0.8} {W[w]},{y1-0.8}', 1.2, D(m, 0.5))
def studs(w, y, step, r, m, x0=0, **k): [O(x0 + i * step, y, r, m, **k) for i in range(-int(W[w] // step), int(W[w] // step) + 1) if abs(x0 + i * step) < W[w] - r]
def scroll(w, y, h, m, step=22, r=1.8, lo=None, hi=None):
    """Running scrollwork: a wave with a curl in each hollow."""
    lo, hi = lo if lo is not None else -W[w], hi if hi is not None else W[w]; n = max(1, round((hi - lo) / step)); s = (hi - lo) / n
    for k, c in ((1.6, D(m, 0.28)), (0, m)):
        I('~' + ' '.join(f'{lo+i*s/2:.1f},{y+(h if i%2 else -h)*0.8:.1f}' for i in range(2 * n + 1)), r + k, c)
        for i in range(n): x = lo + i * s; I(f'~{x+s*0.5:.1f},{y+h*0.8:.1f} {x+s*0.28:.1f},{y+h*0.1:.1f} {x+s*0.5:.1f},{y-h*0.5:.1f} {x+s*0.66:.1f},{y-h*0.05:.1f} {x+s*0.52:.1f},{y+h*0.2:.1f}', (r + k) * 0.85, c)
def zz(w, y, h, m, step=16, r=2, both=False):
    """A zigzag line right round."""
    n = round(2 * W[w] / step); s = 2 * W[w] / n; I(' '.join(f'{-W[w]+i*s/2:.1f},{y+(h if i%2 else -h)}' for i in range(2 * n + 1)), r + 1.5, D(m, 0.3)); I(' '.join(f'{-W[w]+i*s/2:.1f},{y+(h if i%2 else -h)}' for i in range(2 * n + 1)), r, m)
def ln(path, w, m, dark=1.8):
    """A line with a dark edge to it, both sides."""
    I2(path, w + dark, D(m, 0.28)); I2(path, w, m)
def l1(path, w, m, dark=1.8): I(path, w + dark, D(m, 0.28)); I(path, w, m)
def plates(paths, m, e=None, t=5, b=4, w=1.8, **k):
    """Plates on both sides, each with its lit edge."""
    for q in paths: P2(q, m, t=t, b=b, **k); (I2(q, w, e, closed=True) if e else None)
def pl(q, m, e=None, t=5, b=4, w=1.8, **k): P(q, m, t=t, b=b, **k); (I(q, w, e, closed=True) if e else None)
def gem(x, y, r, m, set='gold', ry=None, rim_=2.6): O(x, y, r + rim_, set, ry=(ry or r) + rim_); O(x, y, r, m if ':' in m or m in ('gem', 'crystal', 'glow') else 'gem:' + m, set=D(set if ':' in set else set + ':b07c28' if set == 'gold' else set, 0.4) if False else 'black:0c0a08', ry=ry or r)
def flames(w, y, h, m, step=13, r=2.4, seed=1):
    """Tongues of flame standing up from y."""
    g = np.random.default_rng(seed)
    for i in range(-int(W[w] // step), int(W[w] // step) + 1): x, k = i * step, h * g.uniform(0.6, 1.1); P(f'~{x-step*0.45:.1f},{y}! {x-step*0.3:.1f},{y-k*0.5:.1f} {x+step*0.1:.1f},{y-k:.1f}! {x+step*0.25:.1f},{y-k*0.45:.1f} {x+step*0.45:.1f},{y}!', m, t=3, b=2)
CUFF = [(46, 0.036), (72, 0.012), (84, 0), (150, 0)]; DRUM = [(40, 0.012), (58, 0.055), (72, 0.05), (78, 0.004), (150, 0)]; LOW = [(66, 0.02), (84, 0.006), (150, 0)]
GCUFF = [(60, 0.045), (100, 0.004), (106, 0.002), (170, 0)]; GDRUM = [(60, 0.02), (84, 0.06), (98, 0.05), (103, 0.004), (170, 0)]; GTUBE = [(60, 0.022), (100, 0.016), (108, 0.002), (170, 0)]
@contextmanager
def br(m, e=None, y=(64, 109), w=8, off=0.022, **k):
    """Bracers: the cuff and, if it has them, its two rims."""
    with bracers(off=off) as p:
        X('fore', y[0], y[1], m, t=3, b=3, **k); Z(f'~20,{y[0]+6} 54,{y[0]+6} 54,{y[1]-8} 20,{y[1]-8}', 1.25, 7)
        if e: rim('fore', y[0] - 1, y[0] + w - 1, e); rim('fore', y[1] - w, y[1], e)
        yield p
@contextmanager
def gl(m, e=None, cuff=None, f='black:14100e', fl=GCUFF, y=62, back=None, w=8, **k):
    """Gloves: the hand and its fingers, a cuff from y to the wrist, its rims, a plate on the back of the hand."""
    with gloves(flare=fl) as p:
        X('hand', 98, 173, m, t=2, **k); fingers(f); cuff = cuff or m; X('hand', y, 106, cuff, t=3.5, b=3); Z(f'~18,{y+8} 56,{y+8} 56,98 18,98', 1.28, 7)
        if back: P('~8,112 37,108 66,112! 62,128 37,136 12,128', back, t=5, b=4, dome=True); S('~14,122 37,118 60,122', 4, 0.4, 0.3)
        if e: rim('hand', y - 1, y + w - 1, e, 7); rim('hand', 107 - w, 107, e, 6)
        yield p
@contextmanager
def wb(m, e=None, y=(107, 135), w=5, **k):
    with belt() as p:
        X('belt', y[0], y[1], m, t=4, b=3, **k)
        if e: rim('belt', y[0], y[0] + w, e); rim('belt', y[1] - w, y[1], e)
        yield p
@contextmanager
def bt(m, e=None, cuff=None, fl=CUFF, y=(46, 57), sole=None, heels=None, **k):
    """Boots: the whole, a band at the top, a cap on the toe, the heel."""
    with boots(flare=fl) as p:
        X('boot', y[0], 156, m, t=2, **k); Z('~-16,70 12,70 10,108 -12,108', 1.22, 8)
        if cuff: X('boot', y[0], y[1], cuff, t=6, b=4)
        if e: I(f'-66,{y[0]+1.4} 66,{y[0]+1.4}', 2, D(e, 1.3)); I(f'-66,{y[1]-1} 66,{y[1]-1}', 1.8, e)
        X('boot', 150, 156, sole or D(m, 0.35), t=4, b=2); heel(heels or D(m, 0.8), e or D(m, 1.4), y[1] + 2); yield p
@contextmanager
def hp(m, e=None, se=None, band=None, **k):
    """The hips of a pair of leggings, with the waistband and the seat."""
    with hips() as p:
        X('torso', 118, 178, m, t=2, **k); seat(se or m, e or D(m, 1.4))
        if band: rim('torso', 116, 126, band)
        yield p
@contextmanager
def lg(m, e=None, to=88, **k):
    with legs() as p:
        X('leg', -4, to, m, t=2, **k)
        if e: rim('leg', to - 6, to, e)
        yield p
@contextmanager
def ch(m, e, bk=None, low=None, **k):
    """A chest: all round, and its back."""
    with chest() as p: X('torso', -4, 126, m, t=2, **k); back(bk or m, e, low); yield p
def sl(m, e=None, to=46, w=8, **k):
    with sleeves():
        X('arm', -4, to, m, t=2, **k)
        if e: rim('arm', to - w, to, e)
def co(m, trim, lean=0.12, y=-9):
    with collar(lean=lean, root=8): P(f'~-200,{y}! 0,{y+4} 200,{y}! 200,12! -200,12!', m, t=4, b=3); I(f'~-200,{y+2} 0,{y+6} 200,{y+2}', 2.2, trim)
@contextmanager
def pd(m, e, n=1, w=3, low=None, **k):
    """A shoulder plate and n more under it, each with its edge."""
    with pads(**{**dict(start=28, end=-66, long=0.33, wide=0.35), **k}) as p:
        s = 64 / (n + 1) if n else 0
        for i in range(n, 0, -1): y = 30 + i * (58 / max(n, 1)) * 0.92; c = low or D(m, 0.72); P(f'~-46,{y-26}! 0,{y-20} 46,{y-26}! 45,{y-4}! 0,{y+4} -45,{y-4}!', c, t=4 + (n - i) * 0.6, b=3); I(f'~-44,{y-5} 0,{y+2} 44,{y-5}', w * 0.8, e)
        P('~-50,0 0,-6 50,0! 52,34! 46,54! 0,64 -46,54! -52,34!', m, t=6, b=6); I('~-49,1 0,-5 49,1! 51,34! 45,53! 0,63 -45,53! -51,34!', w, e, closed=True); Z('~-24,10 24,10 26,38 -26,38', 1.3, 9); yield p
def knee(m, e, y=56, r=1.0): pl(f'~{-20*r},{y-12*r}! 0,{y-16*r} {20*r},{y-12*r}! {22*r},{y+2} 0,{y+16*r}! {-22*r},{y+2}', m, e, t=7, b=5, dome=True)
def shin(m, e, y0=68, y1=88): pl(f'~-22,{y0}! 0,{y0+4} 22,{y0}! 18,{y1} -18,{y1}!', m, e, t=5, b=4)
def tasset(m, e, y=138, y1=178): P2(f'~34,{y}! 100,{y-4}! 104,{y+26} 84,{y1}! 44,{y1}! 32,{y+20}', m, t=5, b=4); I2(f'~34,{y} 32,{y+20} 44,{y1}', 1.8, e); I2(f'~100,{y-4} 104,{y+26} 84,{y1}', 1.8, e); Z2(f'~50,{y+6} 84,{y+4} 80,{y+28} 54,{y+30}', 1.3, 6)
def cod(m, e, y=132, y1=176, w=22): pl(f'~{-w},{y}! {w},{y}! {w*0.8},{y+22} 0,{y1}! {-w*0.8},{y+22}', m, e, t=6, b=4)
def banner(path, m, e, w=0.028, x=0.0, z=0.0, turn=90, thick=0.02, both=False, **k):
    """A stiff flat sheet of a shape of its own, standing by itself ('out,up ...' in metres), its edge another stuff."""
    from shapely.geometry import Polygon
    o = [tuple(map(float, q.split(','))) for q in path.split()]; blade(path, e, x=x, z=z, turn=turn, thick=thick, both=both, **k); i = Polygon(o).buffer(-w, join_style=2, mitre_limit=2); i = max(i.geoms, key=lambda g: g.area) if i.geom_type != 'Polygon' else i
    if not i.is_empty: c = list(i.exterior.coords)[:-1]; y0, y1 = min(q[1] for q in o), min(q[1] for q in c); blade(' '.join(f'{a:.4f},{b:.4f}' for a, b in c), m, x=x, z=z + (y1 - y0) * k.get('lean', 0.0), turn=turn, thick=thick + 0.014, both=both, **k)
def skull(x, y, s, m, dark='black:140c08', horns=None, t=8, only=None):
    """A little skull in metal or bone; horns: (out, up) of its horns' tips."""
    f = lambda q, *p: '~' + ' '.join(f'{x+q*a*s:.1f},{y+b*s:.1f}{c}' for a, b, c in ((*u, '') if len(u) == 2 else u for u in p)); A = {} if only is None else {'only': only}
    if horns: [P(f(q, (3, -7, '!'), (horns[0] * 0.6, horns[1] * 0.4 - 6), (horns[0], horns[1], '!'), (horns[0] * 0.5, horns[1] * 0.4 - 1), (6, -1, '!')), D(m, 0.9), t=t - 1, b=2, **A) for q in (1, -1)]
    P(f(1, (0, -11), (8, -9), (10, -2), (8, 3, '!'), (5, 5), (5, 11, '!'), (0, 12), (-5, 11, '!'), (-5, 5), (-8, 3, '!'), (-10, -2), (-8, -9)), m, t=t, b=4, dome=True, **A)
    [P(f(q, (1.8, -1, '!'), (6.5, -3.5), (7.5, 0, '!'), (4.5, 2.5)), dark, t=t + 1, b=0.8, **A) for q in (1, -1)]; P(f(1, (0, 2, '!'), (1.6, 5.2, '!'), (-1.6, 5.2, '!')), dark, t=t + 1, b=0.6, **A); [I(f'{x+a*s:.1f},{y+8*s:.1f} {x+a*s:.1f},{y+11.5*s:.1f}', 0.9 * s, dark) for a in (-2.6, 0, 2.6)]
def key(x, y, s, m, w=2.4, flip=1):
    """A square spiral, as a Greek key's."""
    l1(' '.join(f'{x+flip*a*s:.1f},{y+b*s:.1f}' for a, b in ((-6, 6), (-6, -6), (6, -6), (6, 4), (-2, 4), (-2, -2), (2, -2), (2, 0.5))), w, m)
