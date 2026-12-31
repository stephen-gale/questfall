"""The zone map's pictures (src/ui/zoneMap.ts), cut out with nothing behind them: the game sets each on a medal in its
quest's colour. They're seen about 18 px across, so each is one bold shape. paint.py paints them (public/map/)."""
from subjects import *

IRON = stuff('#d4deec', 1.0, 22, 'metal', dark='#5a6a86', edge=1.0); BRASS = stuff('#f2b844', .95, 18, 'metal', dark='#7a4210', edge=1.0); SACK = stuff('#b87840', .25, 10, 'brush', dark='#5a2e12', edge=.8); CORD = stuff('#f0cc70', .5, 14, 'brush')
GRIP = stuff('#8a3420', .4, 14, 'brush'); LENS = stuff('#7cc8f0', 1.4, 40, 'ice', glow=.35, dark='#2a6a9c'); IVORY = stuff('#f6ead0', .35, 14, 'bone', dark='#a88c5c'); PLUME = stuff('#f4c04c', .5, 14, 'brush', dark='#9a5c14', edge=.8)
RUNE = stuff('#40b0ff', .4, 10, 'none', glow=1.6); SLAB = stuff('#a8a49c', .2, 8, 'stone', dark='#4c4a50', edge=1.0); PAGE = stuff('#f4e6c0', .15, 8, 'brush', dark='#b09258'); COVER = stuff('#c0521e', .4, 14, 'brush', dark='#5c1e08')


def blade(p):
    b = plate(p, [(-.26, -.3), (.26, -.3), (.28, .74), (0, 1.14), (-.28, .74)], .16, .65)
    guard = rod(p, (-.5, -.36, 0), (.5, -.36, 0), .12); ends = np.minimum(ball(p, (-.52, -.34, 0), .16), ball(p, (.52, -.34, 0), .16))
    return [(b * .8, IRON), (np.minimum(guard, ends), BRASS), (rod(p, (0, -.42, 0), (0, -.88, 0), .11), GRIP), (ball(p, (0, -.98, 0), .17), BRASS)]
def sack(p):
    x, y, z = p.T; d = join(ball(p, (0, -.3, 0), (.76, .62, .55)), ball(p, (0, .22, 0), (.34, .4, .3)), .3); a = np.arctan2(z, x)
    top = np.maximum(np.hypot(x, z * 1.2) - (.2 + .5 * np.clip(y - .48, 0, 1)) * (1 + .13 * np.cos(a * 7)), np.abs(y - .68) - .24) * .7
    fold = .03 * np.cos(a * 9 + 1) * smooth(-.5, .4, y); q = p - V(0, .47, 0)
    return [(np.minimum(d + fold, top) * .8, SACK), (np.hypot(np.hypot(q[:, 0], q[:, 2]) - .25, q[:, 1]) - .085, CORD)]
def cog(p):
    x, y, z = p.T; a = np.arctan2(y, x); R = np.hypot(x, y); d = np.maximum(R - .74 - .17 * np.clip(np.cos(a * 8) * 3, -1, 1), np.abs(z) - .2 + .06 * smooth(.3, .6, R)); return [(np.maximum(d, .3 - R) * .55, BRASS), (hoop(p, (0, 0, .14), .4, .09), BRASS)]
def glass(p): return [(hoop(p, (0, .28, 0), .52, .13), BRASS), (ball(p, (0, .28, 0), (.5, .5, .12)), LENS), (rod(p, (0, -.32, 0), (0, -.46, 0), .13), BRASS), (rod(p, (0, -.5, 0), (0, -1.05, 0), .15, .18), GRIP)]
def wing(p):
    out = None
    for i, (a, l) in enumerate(((4, 1.6), (20, 1.52), (36, 1.38), (53, 1.18), (72, .92))):
        q = rot(p - V(-.72, .5 - i * .05, -.06 * i), z=-a); f = plate(q, [(0, .16), (l * .6, .2), (l * .88, .16), (l, .02), (l * .93, -.12), (l * .5, -.19), (0, -.13)], .12, .7); out = f if out is None else np.minimum(out, f)
    return [(out * .8, PLUME), (horn(p, [(-.84, .1, .1), (-.7, .56, .12), (-.2, .74, .1), (.42, .7, .04)], .2, .09), stuff('#ffe08c', .6, 14, 'brush', dark='#b87820'))]
def stone(p):
    x, y, z = p.T; d = plate(p, [(-.5, -.95), (.52, -.95), (.44, .5), (.14, 1.0), (-.26, .92), (-.46, .4)], .3, .9) + (fbm(x * 2.5, y * 2.5, 4, 3) - .5) * .06
    r = np.minimum(np.abs(np.hypot(x, y - .12) - .24) - .06, np.maximum(np.abs(x) - .06, np.abs(y + .38) - .24)); return [(d * .8, SLAB), (np.maximum(r, np.abs(z - .24) - .1), RUNE)]
def book(p):
    x, y, z = p.T; s = np.abs(x); lie = .16 * np.sin(np.clip(s / .95, 0, 1) * 2.6)
    return [(np.maximum(np.maximum(s - .98, np.abs(y) - .7), np.abs(z - lie + .1) - .07) * .7, COVER), (np.maximum(np.maximum(np.maximum(s - .88, np.abs(y) - .6), .03 - s), np.abs(z - lie - .06) - .1) * .7, PAGE), (np.maximum(np.maximum(np.abs(s - .46) - .28, np.abs(np.abs(y) - .2) - .055), np.abs(z - lie - .15) - .05) * .7, stuff('#8a5a2c', 0, 8, 'none'))]

def coins(p):
    x, y, z = p.T; out = 9.
    for cx, cy, n in ((-.42, -.72, 3), (.46, -.72, 2)):
        for i in range(n): out = np.minimum(out, np.maximum(np.hypot(x - cx - .05 * (-1) ** i, z) - .44 + .03 * np.cos(np.arctan2(z, x - cx) * 14), np.abs(y - cy - i * .27) - .1))
    q = rot(p - V(.1, .5, .2), z=.2); R = np.hypot(q[:, 0], q[:, 1]); face = np.maximum(R - .56, np.abs(q[:, 2]) - .1 + .05 * smooth(.46, .4, R))
    return [(out * .7, BRASS), (face * .8, BRASS), (hoop(p, (.1, .5, .32), .5, .06), BRASS)]
def anvil(p):
    x, y, z = p.T; top = np.maximum(np.maximum(np.abs(x - .18) - .62, np.abs(y - .34) - .2), np.abs(z) - .3); nose = horn(p, [(-.4, .36, 0), (-.8, .4, 0), (-1.08, .5, 0)], .2, .03)
    w = .3 + .34 * np.clip((-.1 - y) / .6, 0, 1) ** 2; waist = np.maximum(np.maximum(np.abs(x - .08) - w, np.abs(y + .22) - .4), np.abs(z) - .24); foot = np.maximum(np.maximum(np.abs(x - .08) - .72, np.abs(y + .68) - .13), np.abs(z) - .34)
    return [(np.minimum(np.minimum(top, nose), np.minimum(waist * .7, foot)) * .8 - .02, IRON)]
def scroll(p):
    x, y, z = p.T; sheet = np.maximum(np.maximum(np.abs(x) - .56, np.abs(y) - .74), np.abs(z - .07 * np.sin(y * 3)) - .06); rolls = np.minimum(rod(p, (-.66, .78, .06), (.66, .78, .06), .19), rod(p, (-.66, -.78, .06), (.66, -.78, .06), .19))
    knobs = 9.
    for sx in (-1, 1):
        for sy in (-1, 1): knobs = np.minimum(knobs, ball(p, (sx * .8, sy * .78, .06), .15))
    ink = np.maximum(np.maximum(np.abs(x) - .38, np.abs(np.abs(y) - .24) - .055), np.abs(z - .07 * np.sin(y * 3) - .07) - .04); mid = np.maximum(np.maximum(np.abs(x + .06) - .32, np.abs(y) - .055), np.abs(z - .07) - .05)
    return [(np.minimum(sheet, rolls) * .75, PAGE), (knobs, BRASS), (np.minimum(ink, mid) * .75, stuff('#7a3a1c', 0, 8, 'none'))]


class Cut:
    """A subject on nothing: its colours as `Pic.done` leaves them, and how much of it there is."""
    def __init__(self, parts, **k): self.l = solid(parts, '#fff2d0', keyk=1.25, under='#7a8cc0', **k)
    def done(self):
        c = self.l.col * 1.3; c = c * (1 + c * .12) / (1 + c * .55); c = np.clip(c * 1.3, 0, 1) ** (1 / 2.2); g = (c @ V(.3, .59, .11))[..., None]; c = g + (c - g) * 1.2
        return (np.clip(np.dstack([c, self.l.a]), 0, 1) * 255 + .5).astype(np.uint8)


def _m(parts, **k): return lambda: Cut(parts, **k)
ICONS = {f'map/{k}': f for k, f in dict(
    slay=_m(blade, zoom=.96, at=(.03, -.03), spin=45), loot=_m(sack, zoom=.92, at=(0, -.02), tilt=(-8, 0)), use=_m(cog, zoom=.98, spin=11, tilt=(-14, 18)), find=_m(glass, zoom=.94, at=(-.06, .04), spin=-42),
    boss=_m(skull(IVORY, eyes='#ff3a14'), zoom=1.05, at=(0, .0), tilt=(4, 0)), flight=_m(wing, zoom=.98, at=(0, -.12)), stone=_m(stone, zoom=.88, tilt=(0, 14)), learn=_m(book, zoom=.92, tilt=(-28, 0)),
    market=_m(coins, zoom=.82, at=(0, -.04), tilt=(-14, 0)), smithy=_m(anvil, zoom=.86, at=(.06, 0), tilt=(-10, 14)), library=_m(scroll, zoom=.82, spin=-14)).items()}
