"""Paints the ability icons (public/abilities/<move>.webp): see kit.py for the brushes, subjects.py for the things painted and
casts/ for the game's own models. Every one faces up and to the left (Steve 2026-12-15) and reads inside a circle, as the buttons are round. paint.py paints them."""
import math
import numpy as np
from kit import *
from subjects import *
from kit import _line, _zig

ICONS = {}
def icon(f): ICONS[f.__name__.rstrip('_')] = f; return f


# ---- the Warrior ----

@icon
def sunder():
    p = Pic('#e0661c', '#3a0e06', seed=3); p.add(rays('#ffa040', n=14, k=.8)); l = model('vigil_heater', .98, ang=10, tint='#4a566a', tintk=.9, rim='#ff9040', shine=.4, light=.6); p.lay(l, halo='#ff6010')
    d, _ = _line(np.array([(-.95, .5), (-.45, .22), (-.3, .42), (.02, -.08), (.28, .12), (.5, -.4), (.95, -.42)])); m = smooth(.11, .02, d); p.paint(ramp(np.clip(1.2 - d / .085, 0, 1), (0, '#801404'), (.4, '#f06010'), (.75, '#ffc050'), (1, '#fff0c0')), m * l.a + smooth(.05, .0, d)); p.add(flare('#ff6010', (0, 0), .3, .45)); p.add(sparks('#ffb050', 34, 4, size=.03, inner=.2)); return p

@icon
def heroicleap():
    p = Pic('#c8341c', '#360806', seed=8, glow=(.2, -.3)); p.add(comet(BLOOD, (-.25, .3), 128, .55, 1.8, 6, .9)); p.lay(solid(boot(stuff('#8a4a26', .3, 14), trim=STEEL), '#ff9050', zoom=.72, at=(-.12, .2), spin=-34, tilt=(0, 12)), halo='#ff5020'); p.add(rays('#ffa060', (.5, -.95), 14, k=1.1)); p.add(flare('#ff8030', (.5, -.95), .35, .9)); p.add(sparks('#ffc080', 24, 4, (.5, -.9), .9)); return p

@icon
def intimidatingshout():
    p = Pic('#b06428', '#2c1006', seed=9, glow=(-.2, 0)); r = np.hypot(X - .25, Y + .05); a = np.abs(np.degrees(np.arctan2(Y + .05, -(X - .25))))
    for q, k in ((.75, 1), (.98, .8), (1.22, .6)): p.add(rgb('#ffc070') * (np.exp(-((r - q - .05 * (fbm(X * 4, Y * 4, 3) - .5)) / .035) ** 2) * smooth(70, 30, a) * k)[..., None])
    def head(q):
        d = join(ball(q, (.1, .2, 0), (.5, .56, .5)), ball(q, (-.12, -.2, .1), (.4, .45, .4)), .2); d = join(d, ball(q, (-.38, .12, .35), (.12, .16, .14)), .1); d = join(d, rod(q, (-.42, .33, .3), (.08, .37, .45), .09), .1)
        mouth = ball(q, (-.3, -.32, .36), (.24, .3, .3)); d = cut(d, mouth, .05); d = cut(d, ball(q, (-.13, .2, .5), (.12, .06, .15)), .04); d = join(d, rod(q, (.15, -.5, -.1), (.4, -1.3, -.2), .3, .4), .15)
        t = None
        for i in range(5):
            for y in (-.12, -.55): e = box(q, (-.44 + i * .085, y, .5 + .05 * i - .03 * i * i), (.036, .06, .04), .02); t = e if t is None else np.minimum(t, e)
        hair = np.maximum(ball(q, (.2, .32, -.08), (.56, .56, .56)), -(q[:, 0] + .1 - .5 * (q[:, 1] - .3))); return [(d, SKIN), (t, FANG), (hair, stuff('#3a1c0c', .3, 10, 'fur')), (np.maximum(mouth + .04, -(q[:, 2] - .1)) , stuff('#4a0808', .2, 8, 'none'))]
    p.lay(solid(head, '#ffb060', zoom=.95, at=(.22, -.05), tilt=(0, 14)), halo='#ff8030', halok=.5); return p


# ---- the Hunter ----

def _venom(p, l, seed, col='#6ae020', k=1.0):
    """Something coated: a wet colour lying over the subject in patches, brighter where it's thick."""
    n = smooth(.42, .62, fbm(X * 3, Y * 3, seed, 4)) * l.a; p.tint(n * smooth(.05, .9, l.col @ V(.3, .59, .11) + .35), col, .75 * k); p.add(rgb(col) * (n * .18)[..., None])

@icon
def arcane():
    p = Pic('#5a30c8', '#120636', seed=13); p.add(comet(ARCANE, (-.3, .3), 135, .55, 1.9, 5, .8)); p.lay(solid(arrow(stuff('#b8a0f0', 1.0, 24, 'metal', glow=.25), stuff('#4a3a70', .3, 12, 'wood'), big=1.35, barbs=1.3), '#d0a0ff', zoom=1.02, at=(.1, -.1), spin=45, tilt=(0, 16)), halo='#a050ff', halok=1.1); p.add(star('#e8c0ff', (-.5, .5), .5, .9)); p.add(sparks('#d8a0ff', 26, 3)); return p

@icon
def concussive():
    p = Pic('#1c70a8', '#041626', seed=14); p.add(swirl(FROST, arms=2, twist=2.4, R=1.35, k=1.05, thick=.7, eye=.14)); return p

@icon
def multishot():
    p = Pic('#38a050', '#08240e', seed=15, glow=(.5, -.5))
    for a, z in ((74, .88), (16, .88), (45, 1.0)):
        t = math.radians(a); p.add(comet(NATURE, (.55 - math.sin(t) * 1.15, -.55 + math.cos(t) * 1.15), a + 90, .16, 1.4, a, .55)); p.lay(solid(arrow(big=1.2), '#a0ffb0', zoom=z * .82, at=(.55 - math.sin(t) * .66, -.55 + math.cos(t) * .66), spin=a, tilt=(0, 14)), halo='#40e070', halok=.5)
    return p

@icon
def sting():  # (a scorpion's tail: Steve liked it, 2026-12-15)
    p = Pic('#4a9a1c', '#0c2406', seed=16); p.add(smoke('#70d020', 5, k=.8)); m = stuff('#a8641c', .9, 20, 'brush', dark='#3a1604'); c = curve([(.2, -1.15, 0), (.78, -.55, 0), (.72, .3, 0), (.1, .66, 0), (-.34, .34, .1)], 8)
    def tail(q):
        d = None
        for i in range(7): r = .27 - .018 * i; e = join(ball(q, (c[i] + c[i + 1]) / 2, r), ball(q, c[i] * .75 + c[i + 1] * .25, r * .92), .03); d = e if d is None else np.minimum(d, e)
        return [(d, m), (join(ball(q, (-.38, .2, .12), (.23, .27, .22)), horn(q, [(-.42, .06, .14), (-.62, -.1, .16), (-.72, -.36, .16)], .15, .008, 8), .08), stuff('#4a2410', 1.0, 24, 'brush'))]
    p.lay(solid(tail, '#c0ff60', zoom=.98, at=(-.02, 0)), halo='#60d020', halok=.7); drops(p, [(-.73, -.62, .13), (-.6, -.02 - .9, .07)], '#58d818', '#f0ffc0'); return p

@icon
def mark():
    p = Pic('#b01c14', '#1e0406', seed=17); p.add(rgb('#ff5030') * (np.exp(-np.hypot(X, Y) * 2) * .3)[..., None]); l = model('wolf', 1.05, (.06, -.1), rim='#ff4020'); p.lay(shade(l, '#08040a', '#ff4a20', .04, 1.3)); r = np.hypot(X, Y)
    c = np.exp(-((r - .74) / .035) ** 2) + np.exp(-((r - .74) / .11) ** 2) * .3; q = (np.minimum(np.abs(X), np.abs(Y)) < .032) & (r > .4) & (r < .98); c = c + ndi.gaussian_filter(q.astype(np.float32), 1.2) * 1.2 + np.exp(-(r / .05) ** 2); p.add(rgb('#ff3a20') * (c * 1.5)[..., None] + rgb('#ffd0a0') * (c * .5)[..., None]); return p

@icon
def pet():
    p = Pic('#d08a34', '#38180a', seed=18, glow=(-.2, .1)); p.add(rays('#ffd890', (.3, .3), 12, k=.5)); p.lay(model('wolf', 1.22, (.02, -.08), rim='#ffc880', light=1.35), halo='#ffb050', halok=.5); return p

@icon
def trap():
    p = Pic('#2a88d0', '#06203e', seed=19); p.add(smoke('#80d0ff', 6, (0, -.5), 1.1, k=.7)); s = []
    for i in range(11): a = i / 11 * math.tau; r = .62; s.append(((math.cos(a) * r, -.55 + math.sin(a) * .3, math.sin(-a) * .5), (math.cos(a) * 1.0, .1 + .3 * ((i * 7) % 5) / 5 + math.sin(a) * .25, math.sin(-a) * .8), .13))
    p.lay(solid(shards(s), '#d0f4ff'), halo='#50b0ff'); p.lay(solid(chain([(-.85, .1), (-.3, -.3), (.35, -.2), (.9, .3)], ICE, .3, .075), '#e0f8ff', zoom=1), halo='#90e0ff', halok=.8); p.add(sparks('#e0f8ff', 24, 3, size=.022)); return p

@icon
def pierce():
    p = Pic('#2a78c0', '#081c38', seed=20); p.lay(solid(cuirass(DARKSTEEL, STEEL), '#90c8ff', zoom=.98, at=(.14, -.06), tilt=(0, 12)), shadow=.4); p.add(rays('#ffe0a0', (.02, .02), 12, k=1.2, reach=.8)); p.lay(solid(arrow(big=1.1, fletch=False), '#c0e0ff', zoom=.95, at=(-.26, .26), spin=45, tilt=(0, 12))); p.add(flare('#ffd890', (.1, -.1), .2, .9)); p.add(sparks('#ffe0a0', 22, 4, (.05, -.05), .7)); return p

@icon
def rapidfire():
    p = Pic('#d0301c', '#300604', seed=21, streak=45)
    for x, y, z in ((.42, .46, .62), (-.32, -.42, .62), (.02, .02, .8)):
        p.add(comet(BLOOD, (x - .34 * z / .8, y + .34 * z / .8), 135, .2 * z, 1.7, int(x * 9 + 20), .9)); p.lay(solid(arrow(big=1.25, wing=stuff('#e0a020', .1, 8, 'fur')), '#ffb080', zoom=z, at=(x + .08, y - .08), spin=45, tilt=(0, 14)))
    return p

@icon
def killshot():
    p = Pic('#a80c10', '#1c0204', seed=22); b = splat(9, (.1, -.1), 135, 1.15, 80, 200); blood(p, b); p.add(comet(BLOOD, (-.35, .35), 135, .5, 1.7, 9, .7)); p.lay(solid(arrow(stuff('#d0d4dc', 1.1, 26, 'metal'), big=1.7, barbs=1.7, fletch=False), '#ff5040', zoom=1.18, at=(.16, -.2), spin=45, tilt=(0, 20)), halo='#ff2010', halok=.7); return p

@icon
def aimedshot():
    p = Pic('#c89428', '#2a1806', seed=23); p.add(rays('#ffe8a0', (-.42, .42), 14, k=.9)); p.lay(solid(arrow(stuff('#d8dce4', 1.1, 26, 'metal'), big=1.1, barbs=.4), '#ffe0a0', zoom=1.15, at=(.12, -.14), spin=45, tilt=(0, 26)), halo='#ffd060', halok=.7); r = np.hypot(X + .42, Y - .42)
    p.add(rgb('#ffe070') * (np.exp(-((r - .5) / .03) ** 2) * .9)[..., None]); p.add(star('#fff0b0', (-.62, .62), .62, 1.2, 45)); return p

@icon
def explosiveshot():
    p = Pic('#f07818', '#3c0c02', seed=24, glow=(-.2, .2)); p.add(rays('#ffb040', (-.3, .3), 17, k=1.4)); p.add(fire(at=(-.3, -.25), h=1.4, w=.9, k=.8)); p.lay(solid(arrow(DARKSTEEL, big=1.25), '#ff9030', zoom=1.0, at=(.16, -.16), spin=45, tilt=(0, 14))); p.add(flare('#ff9020', (-.38, .4), .34, 1.3)); p.add(sparks('#ffc050', 40, 4, (-.35, .35), 1.2)); return p

@icon
def killcommand():
    p = Pic('#d8281c', '#300406', seed=25); p.add(swirl(BLOOD, (.1, 0), 2, 1.4, R=1.5, k=.6, eye=.01)); p.lay(model('wolf', 1.3, (.04, -.14), rim='#ff5030', tint='#8a2018', tintk=.35, light=1.25), halo='#ff3018'); return p

@icon
def volley():
    p = Pic('#a89038', '#241c08', seed=26, glow=(.3, -.4)); g = np.random.default_rng(3)
    for x, y, z in sorted([(-.62, .3, .4), (-.15, .62, .42), (.35, .75, .4), (.02, .12, .55), (.5, .3, .5), (-.45, -.2, .52), (.25, -.35, .68), (.72, -.2, .5), (-.12, -.68, .5)], key=lambda q: q[2]): p.add(comet(HOLY, (x - .4 * z, y + .4 * z), 135, .1 * z * 1.6, .9, int(z * 99), .4)); p.lay(solid(arrow(big=1.1), '#ffe8a0', zoom=z, at=(x, y), spin=40 + g.random() * 10, tilt=(0, 14)), shadow=.7)
    return p

@icon
def disengage():
    p = Pic('#2a90c8', '#06223a', seed=27); p.add(slash(FROST, (.3, -.5), 1.25, 80, 185, .55, k=.9)); p.add(slash(FROST, (.3, -.5), .9, 85, 180, .3, seed=4, k=.7)); p.lay(solid(boot(stuff('#4a6a38', .25, 12), trim=stuff('#c8a060', .5, 14)), '#a0e8ff', zoom=.72, at=(-.1, .1), spin=-50, tilt=(0, 10)), halo='#60c8ff', halok=.7); return p

@icon
def bestialwrath():
    p = Pic('#c81c10', '#200204', seed=28); p.add(fire(h=1.7, w=1.3, k=.5)); p.lay(solid(maw(), '#ff6040', zoom=1.02, at=(0, 0), tilt=(6, -14)), shadow=.5); r = np.hypot(X / .55, Y / .28); p.dim(smooth(1.1, .3, r), .45); p.add(sparks('#ff8040', 16, 4)); return p

@icon
def chimerashot():
    p = Pic('#7a30c8', '#160632', seed=29); p.add(comet(SHADOW, (-.3, .3), 135, .6, 1.8, 5, .8)); p.add(comet(FEL, (-.05, .1), 135, .3, 1.5, 8, .8, 2)); l = solid(arrow(stuff('#90a0a0', 1, 24, 'metal'), big=1.5, barbs=1.8), '#b0ff60', zoom=1.05, at=(.14, -.16), spin=45, tilt=(0, 18)); p.lay(l, halo='#80f040'); _venom(p, l, 6, '#80f030', .8); p.add(sparks('#b0ff60', 20, 5)); return p

@icon
def scatter():
    p = Pic('#c88c28', '#2c1606', seed=30, glow=(.4, -.4)); p.add(rays('#ffd870', (.62, -.62), 18, k=1.7, reach=2.2)); p.add(flare('#ffb040', (.62, -.62), .42, 1.3)); g = np.random.default_rng(5)
    for i in range(11): a = math.radians(135 + (g.random() - .5) * 95); r = .55 + 1.05 * g.random(); x, y = .62 + math.cos(a) * r, -.62 + math.sin(a) * r; p.add(comet(FIRE, (x, y), math.degrees(a), .07, .5, i, .7)); p.lay(solid(rock(DARKSTEEL, .8, i), '#ffc060', zoom=.1 + .06 * r, at=(x, y), spin=i * 40))
    return p


# ---- the Mage ----

@icon
def fireblast():
    p = Pic('#f06a14', '#3a0802', seed=31, glow=(-.2, .25)); p.add(rays('#ffa030', (-.18, .3), 17, k=1.2)); p.lay(solid(hand(stuff('#d87a3a', .3, 12), 1.25, .15, cuff=stuff('#7a1810', .3, 10)), '#ffb040', zoom=.86, at=(.18, -.28), spin=20)); p.add(fire(at=(-.1, -.35), h=1.5, w=.62, seed=5, k=1.05)); p.add(flare('#ff9020', (-.12, .15), .34, 1.1)); p.add(sparks('#ffc050', 26, 5)); return p

@icon
def frostbolt():
    p = Pic('#2a70c8', '#061638', seed=32); p.add(comet(FROST, (-.3, .3), 135, .52, 1.9, 6, .95, 1.4)); p.lay(solid(shards([((.42, -.42, 0), (-.82, .82, .1), .27), ((.3, -.2, .1), (-.15, .75, .25), .13), ((.2, -.35, .1), (-.72, .1, .25), .14)]), '#e8fbff'), halo='#60c0ff', halok=1.1); p.add(sparks('#d8f4ff', 26, 3, size=.022)); return p

@icon
def missiles():
    p = Pic('#5a2cc0', '#0e0630', seed=33, glow=(.4, -.4))
    for a, r in ((172, 1.12), (98, 1.12), (135, 1.3)): t = math.radians(a); x, y = .6 + math.cos(t) * r, -.6 + math.sin(t) * r; p.add(comet(ARCANE, (x, y), a, .24, 1.25, a, 1.1, 1.3)); p.add(flare('#c080ff', (x, y), .16, .9)); p.add(star('#f0d8ff', (x, y), .3, .7))
    p.add(sparks('#d8b0ff', 28, 6)); return p

@icon
def ignite():
    p = Pic('#d84010', '#300602', seed=34, glow=(0, -.3)); p.add(fire(at=(0, -1.0), h=2.0, w=.85, seed=8, k=1.15, lick=1.3)); p.add(fire(at=(.02, -1.0), h=1.2, w=.5, seed=3, k=.6)); p.add(sparks('#ffa040', 34, 3, (0, .2), 1.0, .024)); return p

@icon
def weakness():
    p = Pic('#e05010', '#300804', seed=35); p.add(fire(h=1.7, w=1.2, k=.3, seed=4)); m = stuff('#ff8a20', .6, 18, 'metal', glow=.35); l = solid(also(moved(chain([(-1.1, -.95), (-.6, -.5), (-.24, -.2)], m, .42, .1)), moved(chain([(.24, .24), (.6, .55), (1.1, .95)], m, .42, .1))), '#ffe080', zoom=.95); p.lay(l, halo='#c03008', halok=.6); p.add(rays('#ffe090', (0, 0), 12, k=1.3, reach=.7)); p.add(flare('#ffb040', (0, 0), .2, 1.2)); p.add(sparks('#ffd070', 26, 6, inner=.1, spread=.8)); return p

@icon
def wandspec():
    p = Pic('#6a4ad0', '#120a36', seed=36, glow=(-.4, .4)); p.add(comet(ARCANE, (-.42, .46), 60, .3, 1.3, 7, .55, 2)); p.lay(model('mana_wand', 1.35, (.18, -.22), 45, rim='#c0b0ff', shine=.6), halo='#8060ff', halok=.6); p.add(flare('#80c8ff', (-.52, .5), .26, 1.2)); p.add(star('#d8f0ff', (-.52, .5), .7, 1.1)); p.add(sparks('#c8c0ff', 26, 4, (-.4, .4), .9)); return p

@icon
def nova():
    p = Pic('#3a90d8', '#06203e', seed=37, glow=(0, -.3)); r = np.hypot(X, (Y + .42) / .36); p.add(ramp(np.clip(1.2 - np.abs(r - .86) * 3.4 + (fbm(X * 4, Y * 9, 3) - .5) * .9, 0, 1), *FROST) * .8); s = []
    for i in range(13): a = i / 13 * math.tau + .1; s.append(((math.cos(a) * .3, -.45 + math.sin(a) * .1, -math.sin(a) * .3), (math.cos(a) * .98, .0 + math.sin(a) * .3 + .5 * ((i * 5) % 4) / 4, -math.sin(a) * .9), .13))
    p.lay(solid(shards(s), '#e0f8ff'), halo='#60c0ff'); p.add(flare('#b0e8ff', (0, -.32), .34, 1.1)); p.add(sparks('#e8fbff', 26, 7, (0, -.2), 1.1, .022)); return p

@icon
def icelance():
    p = Pic('#1c5cb0', '#041232', seed=38); p.add(comet(FROST, (-.5, .5), 135, .3, 2.1, 9, .9, .8)); p.lay(solid(shards([((.95, -.95, 0), (-.95, .95, .1), .16)]), '#f0fcff'), halo='#80d0ff', halok=1.3); p.add(star('#ffffff', (-.72, .72), .5, 1.1)); p.add(sparks('#d8f4ff', 24, 4, size=.022)); return p

@icon
def pyroblast():
    p = Pic('#e04a10', '#320602', seed=39); p.add(comet(FIRE, (-.22, .22), 135, .8, 2.3, 4, 1.05, 1.2)); p.add(flare('#ffb040', (-.28, .28), .42, .9)); p.add(sparks('#ffc060', 30, 7, (.1, -.1), 1.1)); return p

@icon
def coneofcold():
    p = Pic('#3a8cd0', '#06203e', seed=40, glow=(.5, -.5)); p.add(rays('#a0e0ff', (.85, -.85), 20, k=1.1, reach=2.6)); s = []
    for i, a in enumerate((92, 108, 123, 135, 148, 163, 178)): t = math.radians(a); L = 1.65 - .18 * abs(i - 3); s.append(((.85 + math.cos(t) * .3, -.85 + math.sin(t) * .3, .1 * (i % 2)), (.85 + math.cos(t) * L, -.85 + math.sin(t) * L, .15 + .15 * (i % 2)), .15))
    p.lay(solid(shards(s), '#e8fbff'), halo='#70c8ff'); p.add(smoke('#b0e4ff', 7, (.5, -.5), .9, k=.8)); p.add(sparks('#e8fbff', 26, 4, (.6, -.6), 1.7, .022, ang=135, wide=100)); return p

@icon
def manashield():
    p = Pic('#4a48d8', '#0a0a38', seed=41); r = np.hypot(X, Y); c = stuff('#5a80f0', 1.2, 40, 'ice', glow=.3, dark='#1a2080'); p.add(flare('#6080ff', (0, 0), .5, .8))
    def gem(q):  # (three cut crystals)
        cut_ = lambda x, k: (np.max([np.abs(q[:, 0] - x) * math.cos(a) + (q[:, 2] if a else 0) * math.sin(a) for a in (0, 1.05, -1.05)] + [np.abs((q[:, 0] - x) * math.cos(a) + q[:, 2] * math.sin(a)) for a in (0, 1.05, -1.05)], 0) / k + np.maximum(np.abs(q[:, 1]) / k - .75, 0) * .75 - .42) * k * .7
        return [(np.minimum.reduce([cut_(0, .98), cut_(-.68, .46), cut_(.68, .46)]), c)]
    p.lay(solid(gem, '#d0e0ff', zoom=.6, spin=-14, tilt=(6, 18)), halo='#80a0ff', halok=1.0)
    s = np.clip(1 - np.abs(r - .8) / .3, 0, 1) ** 1.6 * (r < .84) + np.exp(-((r - .82) / .028) ** 2); hex_ = _hex(X * 4.2, Y * 4.2); p.add(ramp(np.clip(s * (.75 + .5 * fbm(X * 3, Y * 3, 5)) + hex_ * .3 * (r < .8) * (.3 + r), 0, 1), *STORM) * 1.1); p.add(np.exp(-(((X + .38) / .2) ** 2 + ((Y - .48) / .1) ** 2))[..., None] * rgb('#e0ecff') * .9); return p

def _hex(x, y):
    """The lines of a honeycomb."""
    b = 1e9; o = []
    for dx, dy in ((0, 0), (.5, .8660254)): u, v = (x - dx + .5) % 1 - .5, (y - dy + .8660254) % 1.7320508 - .8660254; o.append(np.maximum(np.abs(u), np.abs(u) * .5 + np.abs(v) * .8660254))
    return smooth(.42, .5, np.minimum(*o))

@icon
def blizzard():
    p = Pic('#2a68c0', '#061638', seed=43); p.add(smoke('#80c0ff', 8, (.2, .2), 1.4, k=.6)); s = []
    for x, y, L, w in ((-.55, .5, .62, .13), (.2, .72, .55, .11), (-.15, -.02, .85, .18), (.55, .22, .62, .13), (-.62, -.42, .5, .1), (.25, -.55, .7, .14), (.75, -.45, .45, .09)): p.add(comet(FROST, (x - .1, y - .0), 235, w * .9, L * 1.5, int(L * 50), .6)); s.append(((x + L * .28, y + L * .42, 0), (x - L * .28, y - L * .42, .05), w))
    p.lay(solid(shards(s), '#f0fcff'), halo='#70c0ff', halok=.8); p.add(sparks('#ffffff', 40, 4, inner=.05, spread=1.2, size=.018)); return p

@icon
def blink():
    p = Pic('#7a30d0', '#120430', seed=44)
    def man(q):  # (a robed caster, staff in hand)
        d = join(ball(q, (0, .56, 0), (.15, .19, .16)), rod(q, (0, .22, 0), (.04, -.95, 0), .15, .36), .1); d = np.maximum(d, -(q[:, 1] + .92)); d = join(d, rod(q, (-.12, .26, 0), (-.5, .42, 0), .09, .12), .05); d = join(d, rod(q, (.12, .26, 0), (.46, .02, 0), .09, .13), .05); d = join(d, rod(q, (0, .66, 0), (.16, .84, 0), .13, .02), .04)
        return [(np.minimum(d, np.minimum(rod(q, (-.52, .95, 0), (-.5, -.9, 0), .03), ball(q, (-.52, .98, 0), .09))), BLACK)]
    for i, k in ((3, .35), (2, .5), (1, .7)): p.add(spirit(solid(man, zoom=.95, at=(-.12 + i * .22, .02 - i * .1), spin=14), ARCANE, 5 + i, 3, 1.2, (.4, -.2), k))
    p.lay(shade(solid(man, zoom=1.0, at=(-.16, .04), spin=14), '#f0e0ff', '#ffffff'), halo='#c060ff', halok=1.8, shadow=0); p.add(star('#f0d0ff', (-.3, .5), .6, .9)); p.add(sparks('#e0b0ff', 30, 6)); return p

@icon
def flamestrike():
    p = Pic('#e85a10', '#340802', seed=45, glow=(0, -.4)); x = X + .12 * np.sin(Y * 5) * .4; w = .36 + .42 * smooth(-.35, -.95, Y) + .06 * Y; n = fbm(x * 5, Y * 1.6, 5, 5); e = np.clip(1.15 - np.abs(x) / w * .9 + (n - .5) * 1.3, 0, 1); p.add(ramp(e, *FIRE) * 1.25); p.add(fire(at=(0, -1.05), h=.95, w=1.15, seed=6, k=1.0)); r = np.hypot(X, (Y + .72) / .28); p.add(rgb('#ffc050') * (np.exp(-((r - .85) / .09) ** 2) * 1.0)[..., None]); p.add(sparks('#ffc050', 34, 4)); return p

@icon
def presence():
    p = Pic('#b048d8', '#22063a', seed=46); p.add(swirl(ARCANE, arms=3, twist=1.7, R=1.45, k=.55, eye=.01)); _eye(p, '#c060ff', (0, 0), 1.0, stuff('#b88ac8', .25, 12)); p.add(rays('#f0b0ff', (0, 0), 14, k=.7)); p.add(flare('#e090ff', (0, 0), .2, 1.0)); return p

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

@icon
def meteor():
    p = Pic('#d84810', '#2c0602', seed=47); p.add(comet(FIRE, (-.2, .22), 135, .78, 2.2, 8, .95, 1.3)); l = solid(rock(stuff('#5a3a2c', .1, 8, 'stone'), .74, 5, .4), '#ffb040', zoom=.72, at=(-.22, .22), key=(-.6, .5, .5)); p.lay(l, shadow=.8); _cracks(p, l, FIRE, 5, 2.2, .7, .03); p.add(sparks('#ffc060', 30, 4)); return p

def _cracks(p, l, cols, seed=4, scale=2.6, k=1.0, wide=.05):
    c = np.abs(fbm(X * scale, Y * scale, seed, 3) - .5); e = np.clip(1.1 - c / wide, 0, 1) * smooth(.5, 1, l.a); p.add(ramp(e, *cols) * 1.2 * k + rgb(cols[3][1]) * (np.exp(-c / wide * .6) * l.a * .35 * k)[..., None])

@icon
def counterspell():
    p = Pic('#3a50d8', '#080c38', seed=48); r = np.hypot(X, Y); a = np.arctan2(Y, X); rn = np.exp(-((r - .78) / .03) ** 2) + np.exp(-((r - .56) / .02) ** 2) * .8 + (np.abs(r - .67) < .065) * (np.abs(((a * 12 / math.tau) % 1) - .5) < .22) * (noise(a * 6, r * 14, 6) > .45) * .9
    brk = smooth(.02, .1, np.abs(turn(X, Y, 45)[1] + .12 * (fbm(X * 5, Y * 5, 4) - .5) * 2)); p.add(ramp(np.clip(ndi.gaussian_filter(rn, .8), 0, 1), *ARCANE) * brk[..., None] * 1.1); p.add(smoke('#7060ff', 9, k=.6)); p.add(bolt((.95, .95), (-.95, -.95), '#8ab0ff', .05, 5, .35, 5)); p.add(flare('#b0a0ff', (0, 0), .3, 1.1)); p.add(sparks('#d0c8ff', 26, 3, inner=.1)); return p


# ---- the Rogue ----

@icon
def garrote():
    p = Pic('#4a62a8', '#080e24', seed=52); w = np.array(curve([(-.72, .55, 0), (-.35, -.25, 0), (.3, -.35, 0), (.72, .5, 0)], 40))[:, :2]; d, _ = _line(w); n = noise(turn(X, Y, 40)[0] * 26, 0 * X, 3); p.dim(smooth(.12, .02, d), .7); p.paint(ramp(np.clip(1 - d / .035, 0, 1) * (.5 + .7 * n), (0, '#50545c'), (.5, '#b8c0cc'), (1, '#ffffff')), smooth(.036, .022, d))
    g = lambda q: [(rod(q, (0, -.32, 0), (0, .32, 0), .105), WOOD), (np.minimum(ball(q, (0, .34, 0), .13), ball(q, (0, -.34, 0), .13)), STEEL)]; p.lay(solid(also(moved(g, (-.72, .55, .1), z=30), moved(g, (.72, .5, .1), z=-28)), '#a0c0ff')); drops(p, [(-.12, -.52, .16), (.24, -.6, .11)]); return p

@icon
def vanish():
    p = Pic('#565a80', '#0a0b16', seed=57, glow=(-.1, .2)); p.add(smoke('#a8acd8', 6, (-.15, .35), 1.0, k=1.3))
    def bomb(q): return [(ball(q, (0, -.25, 0), .58), stuff('#3a3a4c', .9, 22, 'metal')), (rod(q, (0, .28, 0), (0, .46, 0), .2, .18), GOLD), (horn(q, [(0, .45, 0), (.05, .7, 0), (.24, .86, 0)], .06, .04, 8), WOOD)]
    p.lay(solid(bomb, '#c0c8ff', zoom=.88, at=(.18, -.12), spin=24), halo='#8088c8', halok=.7); p.add(smoke('#c8cce8', 11, (-.5, -.35), .75, k=.8)); p.add(flare('#ffd070', (-.04, .68), .16, 1.3)); p.add(star('#fff0c0', (-.04, .68), .3, .9)); return p

@icon
def instantpoison():
    p = Pic('#3c7a18', '#081604', seed=71, glow=(.1, -.1)); p.add(smoke('#90e040', 9, (.2, .35), .9, k=.8))
    def flask(q): return [(np.minimum(ball(q, (0, -.3, 0), .56), rod(q, (0, .1, 0), (0, .5, 0), .2, .17)), stuff('#5cc81c', 1.3, 40, 'none')), (rod(q, (0, .5, 0), (0, .58, 0), .25, .25), GOLD), (rod(q, (0, .56, 0), (0, .8, 0), .16, .19), WOOD)]
    p.lay(solid(flask, '#e8ffb0', zoom=.9, at=(-.02, 0), spin=24), halo='#80f030', halok=.9)
    for x, y, r in ((-.28, -.22, .1), (.02, -.4, .13), (.2, -.12, .07)): p.add(flare('#f0ffb0', (x, y), r * 1.6, 1.0))
    p.add(star('#ffffff', (-.3, .02), .16, 1.0)); return p

@icon
def fanofknives():
    p = Pic('#8a4ab8', '#180830', seed=55, glow=(0, -.3)); p.add(slash(SHADOW, (0, -.6), 1.45, 10, 170, .5, k=.8))
    for a in (72, -72, 38, -38, 0): t = math.radians(a); p.lay(model('deadly_kris', .86, (-math.sin(t) * .62, -.62 + math.cos(t) * .82), a, rim='#e0b0ff', shine=.8), shadow=.75, halo='#a050ff', halok=.25)
    return p

@icon
def ambush():
    p = Pic('#5a3a90', '#08040e', seed=58, glow=(.1, .3))
    def hood(q): d = join(ball(q, (0, .3, -.1), (.62, .68, .55)), rod(q, (0, .7, -.3), (.1, 1.0, -.5), .3, .1), .2); d = cut(d, ball(q, (0, .16, .55), (.4, .46, .6)), .06); d = join(d, ball(q, (0, -.85, -.25), (1.0, .6, .5)), .25); return [(d, stuff('#3a2a52', .15, 10, 'brush')), (ball(q, (0, .15, .0), (.4, .45, .3)), stuff('#050308', 0, 8, 'none'))]
    p.lay(solid(hood, '#a070ff', zoom=.98, at=(.08, 0), tilt=(0, -16)), halo='#6030c0', halok=.6)
    for x in (-.2, .14): p.add(flare('#ff4030', (x, .2), .07, 1.0, '#ffe0b0'))
    p.lay(model('unrequited', 1.15, (-.12, -.42), 62, rim='#e0c0ff', shine=1.0), halo='#a060ff', halok=.5); p.add(star('#ffffff', (-.78, -.08), .4, .9)); return p

@icon
def gouge():
    p = Pic('#b07038', '#2c1208', seed=60); _eye(p, '#4a90d8', (-.12, .08), .95); p.lay(model('deadly_kris', 1.15, (.56, -.52), 45, rim='#ffe0c0', shine=.9)); p.add(star('#ffffff', (.02, .04), .42, 1.1)); return p

@icon
def shadowstep():
    p = Pic('#6a2cb8', '#0c0420', seed=61, streak=0); b = boot(stuff('#3a2850', .3, 12), trim=stuff('#9070c0', .6, 14))
    for i, k in ((3, .4), (2, .6), (1, .85)): p.add(spirit(solid(b, zoom=.7, at=(-.16 + i * .24, .02 - i * .04), spin=-12), SHADOW, 4 + i, 2.6, 1.3, (.35, 0), k))
    p.lay(solid(b, '#c080ff', zoom=.76, at=(-.2, .08), spin=-12), halo='#9040ff', halok=.9); p.add(smoke('#a050ff', 6, (.2, -.6), .9, k=.9)); return p

@icon
def kick():
    p = Pic('#b89040', '#2a1a08', seed=64, glow=(-.4, .3)); p.add(rays('#fff0b0', (-.5, .34), 15, k=1.5)); p.add(comet(HOLY, (-.35, .22), 150, .4, 1.7, 5, .4)); p.lay(solid(boot(stuff('#6a3c20', .35, 14)), '#ffe0a0', zoom=.84, at=(.12, -.04), spin=-58, tilt=(0, 14)), halo='#ffc060', halok=.4); p.add(flare('#ffe8a0', (-.58, .36), .24, 1.3)); return p


# ---- the Priest ----

@icon
def mindblast():
    p = Pic('#7a30d0', '#120432', seed=70); p.add(rays('#d090ff', (-.05, .1), 16, k=1.4)); p.add(smoke('#a050ff', 6, (0, 0), 1.2, k=.6)); l = solid(_brain, '#e0a0ff', zoom=.88, at=(0, .04), tilt=(0, -20)); p.lay(l, halo='#b050ff', halok=1.1); p.add(bolt((-.95, .8), (-.05, .1), '#c070ff', .035, 4, .5, 3)); p.add(bolt((.95, .5), (.05, .0), '#c070ff', .03, 9, .5, 3)); p.add(flare('#e0a0ff', (-.05, .08), .2, 1.1)); return p

def _brain(q):
    x, y, z = q.T; d = join(ball(q, (-.3, .08, 0), (.44, .56, .6)), ball(q, (.3, .08, 0), (.44, .56, .6)), .05); d = join(d, rod(q, (0, -.35, -.1), (.05, -.85, -.15), .17, .1), .1)
    u, v = np.arctan2(np.abs(x) + .1, z + .3) * 1.6 + np.sign(x) * 3, y * 2.2; f = np.abs(fbm(u * 1.5, v * 1.5, 5, 2) - .5); return [((d + .06 * np.exp(-f * 26)) * .6, stuff('#d088b8', .8, 16, 'brush'))]

@icon
def mindflay():
    p = Pic('#4a28b0', '#0a0426', seed=71); p.add(swirl(SHADOW, (-.1, .1), 3, 2.0, R=1.5, k=.55, eye=.01)); p.add(spirit(solid(skull(), zoom=.72, at=(-.12, .14), tilt=(0, 22), spin=8), SHADOW, 5, 2.4, .8, (.3, -.2)))
    for i, (a, b) in enumerate((((-.18, .26), (1.0, -.5)), ((.02, .22), (.9, -1.0)), ((-.1, -.1), (.3, -1.0)))): p.add(bolt(a, b, '#a060ff', .03, 20 + i, .45, 2))
    return p

@icon
def holynova():
    p = Pic('#d89020', '#40200a', seed=72); p.add(rays('#ffc840', (0, 0), 18, k=1.7)); r = np.hypot(X, Y); n = fbm(X * 3, Y * 3, 5); p.add(ramp(np.clip(1.15 - np.abs(r - .68) * 5 + (n - .5) * 1.1, 0, 1), *HOLY) * .95); p.add(flare('#ffc840', (0, 0), .42, 1.3)); p.add(star('#fff0c0', (0, 0), .95, 1.1)); return p

@icon
def swpain():
    p = Pic('#7a20a8', '#140420', seed=73); p.add(fire(SHADOW, h=2.1, w=1.1, seed=5, k=.95)); p.lay(solid(skull(stuff('#8a5ab0', .4, 16, 'bone', dark='#200838'), .12, '#ff60ff'), '#ff80ff', zoom=.82, at=(0, .06), tilt=(6, 18), spin=8), halo='#a030ff', halok=.9); p.add(fire(SHADOW, at=(0, -1.05), h=.85, w=1.2, seed=9, k=.8)); return p

@icon
def weaving():
    p = Pic('#4a1c90', '#0a0220', seed=74); q = np.linspace(0, 1, 60)
    for i in range(3): t = np.stack([-1.1 + 2.2 * q, .62 * np.sin(q * 7 + i * 2.1)], -1); d, _ = _line(t @ np.array([[.8, -.6], [.6, .8]])); over = np.sin((X * .8 - Y * .6) * 9 + i * 2.1); w = .11 + .03 * over; e = np.clip(1.2 - d / w * .9 + (fbm(X * 5, Y * 5, i) - .5) * .7, 0, 1); p.dim(smooth(.24, .08, d), .7); p.add(ramp(e, *SHADOW) * (.85 + .3 * over)[..., None])
    p.add(sparks('#d0a0ff', 18, 3)); return p

@icon
def pwshield():
    p = Pic('#d8a848', '#3a200a', seed=75); p.add(rays('#ffd060', (0, .1), 16, k=1.3)); p.lay(model('highguard_heater', .98, (0, .02), 6, rim='#fff0b0', tint='#f0c860', tintk=.45, shine=.7, light=1.1), halo='#ffd050', halok=1.2); r = np.hypot(X, Y); p.add(ramp(np.clip(1 - np.abs(r - .88) / .05, 0, 1), *HOLY) * .7); p.add(star('#fff4d0', (-.42, .5), .45, 1.0)); return p

@icon
def psychicscream():
    p = Pic('#7a38c8', '#12062c', seed=76); r = np.hypot(X, Y + .05)
    for q, k in ((.7, .9), (.9, .7), (1.12, .5)): p.add(rgb('#c080ff') * (np.exp(-((r - q - .08 * (fbm(X * 4, Y * 4, 3) - .5)) / .03) ** 2) * k)[..., None])
    def ghost(q): d = join(ball(q, (0, .22, 0), (.46, .54, .42)), ball(q, (0, -.3, .05), (.33, .5, .35)), .2); d = cut(d, ball(q, (-.18, .22, .42), (.12, .17, .3)), .05); d = cut(d, ball(q, (.18, .22, .42), (.12, .17, .3)), .05); d = cut(d, ball(q, (0, -.32, .4), (.17, .32, .34)), .05); return [(d, stuff('#d8c8f0', .3, 12))]
    l = solid(ghost, '#e0b0ff', zoom=1.05, tilt=(0, 10), spin=6); p.add(spirit(l, SHADOW, 6, 1.6, 1.6, (.1, -.45), .9)); p.lay(Layer(l.col * .8, l.a * .85), halo='#a050ff', halok=.5); p.add(rgb('#ff70ff') * (np.exp(-(((np.abs(X - .0) - .2) / .05) ** 2 + ((Y - .22) / .06) ** 2)) * .9)[..., None]); return p

@icon
def smite():
    p = Pic('#e0a030', '#4a2408', seed=77, glow=(-.1, -.3)); x, y = turn(X, Y, -24); w = .2 + .16 * (y + 1); n = noise(x * 14, y * 1.0, 5); e = np.clip(1.25 - np.abs(x) / w * .85 + (n - .5) * .7, 0, 1) * smooth(-.72, -.5, y); p.add(ramp(e, *HOLY) * 1.0); p.add(rays('#ffc040', (-.24, -.52), 16, k=1.6)); p.add(flare('#ffc040', (-.24, -.52), .36, 1.3)); p.add(sparks('#ffe090', 26, 4, (-.24, -.5), 1.0)); return p

@icon
def holyfire():
    p = Pic('#d87018', '#3a1204', seed=78); p.add(comet(HOLY, (-.28, .28), 135, .6, 2.1, 5, 1.0, 1.3)); p.add(comet(FIRE, (-.12, .12), 135, .75, 2.1, 8, .5, 1.6)); p.add(star('#fff0c0', (-.3, .32), .8, 1.2)); p.add(sparks('#ffd070', 26, 4)); return p

@icon
def devouringplague():
    p = Pic('#6a8a20', '#141c06', seed=79); p.add(smoke('#a0d030', 5, k=1.0)); l = solid(skull(stuff('#8a68a8', .4, 14, 'bone', dark='#1c0a30'), .3, '#c0ff40'), '#c0ff50', zoom=.85, at=(.02, .1), tilt=(4, 24), spin=10); p.lay(l, halo='#8040c0', halok=.9); p.add(smoke('#90d020', 9, (0, -.75), .8, k=1.3, lo=.3)); drops(p, [(-.5, -.5, .1), (.45, -.62, .12)], '#80c020', '#f0ffb0'); return p

@icon
def flashheal():
    p = Pic('#e0a838', '#4a2a0a', seed=80); p.add(rays('#ffd060', (0, .1), 18, k=1.5)); p.add(spirit(solid(hand(spread=1.2), zoom=.9, at=(.04, -.16), spin=12), HOLY, 4, 2.3, .3)); p.add(flare('#ffd870', (0, -.18), .42, 1.0)); p.add(star('#ffffff', (0, -.16), .8, .9)); return p

@icon
def swdeath():
    p = Pic('#c02038', '#1c0210', seed=81); p.add(fire(BLOOD, h=2.2, w=1.1, seed=6, k=.7)); p.lay(solid(skull(stuff('#d0a0a8', .4, 16, 'bone', dark='#380616'), .34, '#ff3050'), '#ff5070', zoom=.86, at=(0, .12), tilt=(4, 16), spin=8), halo='#ff1040', halok=.9); return p

@icon
def mindsear():
    p = Pic('#6a24b8', '#10042a', seed=82); p.add(flare('#a050ff', (0, 0), .7, .7)); m = stuff('#7a3a9a', .9, 16, 'brush', dark='#1c0630'); g = np.random.default_rng(4); f = []
    for i in range(7): a = i / 7 * math.tau + .2; b = a + .7; f.append([(math.cos(a) * .2, math.sin(a) * .2, .2), (math.cos(a) * .55, math.sin(a) * .55, .35), (math.cos(b) * .85, math.sin(b) * .85, .1), (math.cos(b + .5) * .78, math.sin(b + .5) * .78, -.1)])
    def tent(q):
        d = ball(q, (0, 0, .1), .33)
        for c in f: d = join(d, horn(q, c, .15, .03, 9, .03), .08)
        return [(d, m)]
    p.lay(solid(tent, '#ff90ff', zoom=1.05), halo='#a040ff'); _slit(p, '#ffd040', (0, 0), .2); return p

def _slit(p, c, at, r):
    d = np.hypot(X - at[0], Y - at[1]) / r; p.paint(rgb(c) * (.3 + 1.0 * np.clip(1 - d, 0, 1))[..., None], smooth(1, .85, d)); p.dim(smooth(1, .5, np.hypot((X - at[0]) / (.28 * r), (Y - at[1]) / (.85 * r))), 1.0); p.dim(np.exp(-((d - 1.02) / .14) ** 2), .7); p.add(rgb('#ffffff') * np.exp(-(((X - at[0] + .35 * r) / (.2 * r)) ** 2 + ((Y - at[1] - .4 * r) / (.18 * r)) ** 2))[..., None]); p.add(rgb(c) * (np.exp(-np.clip(d - 1, 0, 9) * 2.5) * (d > 1) * .5)[..., None])

@icon
def penance():
    p = Pic('#c88a28', '#2e1608', seed=83)
    for a, r, k in ((104, 1.12, .2), (135, 1.35, .28), (166, 1.12, .2)): t = math.radians(a); x, y = .6 + math.cos(t) * r, -.6 + math.sin(t) * r; p.add(comet(HOLY, (x, y), a, k, 1.7, a, 1.0, .7)); p.add(star('#fff4d0', (x, y), .42 if a == 135 else .3, .9))
    p.add(flare('#ffc040', (.62, -.62), .3, 1.0)); return p

@icon
def powerinfusion():
    p = Pic('#e0a020', '#40200a', seed=84); p.add(rays('#ffd050', (0, .1), 16, k=1.6)); p.add(fire(HOLY, h=2.1, w=1.0, seed=4, k=.5))
    def bust(q): d = join(ball(q, (0, .28, 0), (.36, .47, .42)), ball(q, (0, .02, .1), (.27, .3, .33)), .12); d = join(d, rod(q, (0, .22, .42), (0, .06, .5), .05, .08), .06); d = cut(d, ball(q, (-.15, .22, .5), (.1, .055, .16)), .04); d = cut(d, ball(q, (.15, .22, .5), (.1, .055, .16)), .04); d = join(d, rod(q, (0, -.1, -.05), (0, -.5, -.08), .2), .08); d = join(d, np.minimum(rod(q, (0, -.5, -.1), (-.62, -.78, -.1), .16, .3), rod(q, (0, -.5, -.1), (.62, -.78, -.1), .16, .3)), .1); d = join(d, ball(q, (0, -.95, -.05), (.62, .4, .3)), .1); return [(d, stuff('#c87a3a', .5, 16, 'brush')), (np.minimum(ball(q, (-.15, .22, .32), (.1, .06, .09)), ball(q, (.15, .22, .32), (.1, .06, .09))), stuff('#ffe080', 0, 8, 'none', glow=3))]
    l = solid(bust, '#ffe070', zoom=1.0, at=(0, .06), tilt=(-4, 26), rimk=2.6); p.dim(blur(l.a, .03), .8); p.add(spirit(l, HOLY, 5, 2.6, .5, (.0, .35), 1.05)); p.add(star('#ffffff', (-.04, .5), .4, .8)); p.add(sparks('#ffe080', 20, 4)); return p

@icon
def halo():
    p = Pic('#d08a20', '#38180a', seed=85); x, y = turn(X, Y, 18); q = np.hypot(x, y / .5); n = fbm(X * 3, Y * 3, 7); p.add(rays('#ffc848', (0, 0), 18, k=1.0)); p.add(ramp(np.clip(1.25 - np.abs(q - .8) * 4.2 + (n - .5) * .5, 0, 1), *HOLY) * 1.2); p.add(rgb('#ffc040') * (np.exp(-np.abs(q - .8) * 3.2) * .8)[..., None]); p.add(star('#ffffff', (-.62, .1), .6, 1.0)); p.add(sparks('#ffe8a0', 26, 5)); return p

@icon
def silence():
    p = Pic('#7a48b0', '#140828', seed=86); s = stuff('#c8a0c0', .3, 12)
    def face(q):
        d = ball(q, (.02, .1, -.35), (.95, 1.25, .85)); d = join(d, rod(q, (0, .62, .4), (0, .32, .62), .1, .16), .12); lip = horn(q, [(-.42, -.2, .38), (-.16, -.12, .53), (0, -.15, .55), (.16, -.12, .53), (.42, -.2, .38)], .085, .085, 11, .03); low = horn(q, [(-.42, -.22, .38), (-.14, -.33, .52), (.14, -.33, .52), (.42, -.22, .38)], .1, .1, 9, .03)
        f = join(rod(q, (.06, -.02, .75), (.02, -.45, .8), .105, .12), rod(q, (.02, -.45, .8), (.14, -1.0, .7), .125, .15), .04); return [(d, s), (np.minimum(lip, low), stuff('#8a3458', .7, 18)), (f, s), (join(rod(q, (.14, -1.0, .62), (.5, -1.15, .5), .22, .3), f + .05, .05), s)]
    p.lay(solid(face, '#c080ff', at=(0, .1), zoom=1.05, tilt=(0, 10)), shadow=0); p.dim(smooth(.5, 1.2, np.hypot(X, Y)), .75); p.add(smoke('#9050ff', 5, k=.35)); return p


# ---- the Warlock ----

@icon
def shadowbolt():
    p = Pic('#5a20a8', '#0e0326', seed=87); p.add(comet(SHADOW, (-.28, .28), 135, .56, 2.1, 6, 1.0, 1.5)); p.add(comet(FEL, (-.22, .22), 135, .3, 1.6, 11, .55, 2)); p.add(flare('#c070ff', (-.32, .32), .26, .9)); p.add(sparks('#b060ff', 22, 6)); return p

@icon
def deathcoil():
    p = Pic('#2a8a1c', '#062006', seed=88); p.add(swirl(FEL, (0, 0), 2, 1.8, R=1.4, k=.45, eye=.01)); l = solid(skull(jaw=.32), zoom=.92, at=(-.06, .12), tilt=(2, 26), spin=14); p.add(spirit(l, FEL, 5, 2.3, 1.0, (.4, -.35), 1.05)); return p

@icon
def rainoffire():
    p = Pic('#d04410', '#2a0602', seed=89, glow=(0, -.5))
    for x, y, s in ((-.55, .55, .2), (.1, .7, .17), (-.1, .02, .26), (.62, .3, .2), (-.62, -.32, .18), (.4, -.42, .24)): p.add(comet(FIRE, (x - .1, y - .1), 238, s, 1.25, int(s * 90 + x * 9), 1.0))
    p.add(fire(at=(0, -1.1), h=.7, w=1.3, seed=3, k=.9)); return p

@icon
def corruption():
    p = Pic('#8a1c1c', '#1c0606', seed=90); m = stuff('#7a8a38', .5, 14, 'brush', dark='#2a1c08'); p.add(smoke('#80a020', 4, k=.8)); l = solid(hand(m, .9, .55, .75, claws=stuff('#3a2c18', .6, 18)), '#c0ff50', zoom=.98, at=(.02, -.12), spin=14); p.lay(l, halo='#60a010', halok=.8); g = np.random.default_rng(3)
    boil = also(*[(lambda q, x=x, y=y, r=r: [(ball(q, (x, y, .16), r), stuff('#d0c040', .9, 22, 'none', glow=.5))]) for x, y, r in ((-.12, -.3, .1), (.16, -.42, .08), (.05, -.12, .07), (-.24, -.52, .07), (.24, -.2, .05), (.0, -.78, .08))]); p.lay(solid(boil, '#f0ff80', zoom=.98, at=(.02, -.12), spin=14), shadow=.4); drops(p, [(-.6, -.35, .1), (.55, -.5, .09)], '#90a818', '#f0ffb0'); return p

@icon
def shadowvuln():
    p = Pic('#7a28b8', '#120428', seed=91); r = np.hypot(X, Y); a = np.arctan2(Y, X); p.add(rgb('#c060ff') * (np.exp(-((r - .82) / .028) ** 2) * 1.2 + (np.abs(r - .7) < .055) * (noise(a * 7, r * 16, 6) > .5) * .55)[..., None]); p.add(fire(SHADOW, at=(0, -.62), h=1.5, w=.62, seed=5, k=1.0)); _slit(p, '#f0a0ff', (0, -.06), .27); return p

@icon
def demon():
    p = Pic('#c83c10', '#2a0602', seed=92); p.add(fire(FEL, h=1.9, w=1.3, seed=4, k=.75)); p.lay(model('imp', 1.22, (.04, .02), rim='#a0ff40', tint='#c0401c', tintk=.6, light=1.5, sat=1.2), halo='#60d020', halok=.7)
    return p

@icon
def howl():
    p = Pic('#8a1838', '#18030c', seed=93); r = np.hypot(X, Y)
    for q, k in ((.8, .8), (1.02, .6)): p.add(rgb('#ff5080') * (np.exp(-((r - q - .1 * (fbm(X * 4, Y * 4, 3) - .5)) / .035) ** 2) * k)[..., None])
    p.lay(solid(skull(stuff('#c8b0a0', .4, 14, 'bone', dark='#300818'), .5, '#ff4060'), '#ff6090', zoom=.86, at=(0, .22), tilt=(-6, 14), spin=6), halo='#d01848', halok=.9); return p

@icon
def shadowburn():
    p = Pic('#7a1ca0', '#140320', seed=94); p.lay(solid(hand(stuff('#6a4a80', .4, 14, dark='#180628'), 1.15, .25, .35, claws=stuff('#201028', .6, 18)), '#ff80ff', zoom=.92, at=(.12, -.3), spin=16), halo='#7020a0', halok=.6); p.add(fire(SHADOW, at=(-.08, -.42), h=1.6, w=.66, seed=7, k=1.1)); p.add(flare('#f090ff', (-.1, .0), .26, .8)); p.add(sparks('#e080ff', 22, 5)); return p

@icon
def drainsoul():
    p = Pic('#28789a', '#041a28', seed=95)
    for x, y, z, s in ((.52, .56, .34, 3), (.5, -.5, .4, 8), (-.3, .12, .68, 5)): p.add(spirit(solid(skull(jaw=.28), zoom=z, at=(x, y), tilt=(0, 34), spin=10), FROST, s, 2.2, 1.0, (.35, -.1), .95))
    p.add(smoke('#60d0f0', 6, k=.5)); return p

@icon
def immolate():
    p = Pic('#e05010', '#300602', seed=96); p.add(fire(h=2.2, w=1.2, seed=5, k=1.05, lick=1.2))
    def man(q): d = join(ball(q, (0, .5, 0), .19), rod(q, (0, .22, 0), (0, -.2, 0), .26, .19), .05); d = join(d, rod(q, (-.24, .28, 0), (-.56, .52, 0), .1, .075), .05); d = join(d, rod(q, (-.56, .52, 0), (-.42, .9, 0), .075, .06), .03); d = join(d, rod(q, (.24, .28, 0), (.58, .38, 0), .1, .075), .05); d = join(d, rod(q, (.58, .38, 0), (.62, .8, 0), .075, .06), .03); d = join(d, rod(q, (-.1, -.2, 0), (-.28, -.95, 0), .15, .1), .05); return [(join(d, rod(q, (.1, -.2, 0), (.24, -.95, 0), .15, .1), .05), BLACK)]
    p.lay(shade(solid(man, zoom=1.0, at=(0, -.06), spin=6), '#140402', '#ffb030', .05, 1.6), shadow=0); f = fire(at=(0, -1.0), h=1.5, w=1.0, seed=12, k=.75); p.add(f * (fbm(X * 4, Y * 3, 4) > .5)[..., None] * .8 + f * .25); p.add(sparks('#ffc050', 26, 4)); return p

@icon
def drainlife():
    p = Pic('#288a28', '#051c08', seed=97, glow=(.2, -.2)); l = solid(heart(), '#a0ff80', zoom=.66, at=(.36, -.34), spin=-14, tilt=(0, 14)); p.lay(l, halo='#e02020', halok=.8); q = curve([(.36, -.24, 0), (.05, .3, 0), (-.35, .1, 0), (-1.0, .75, 0)], 40)[:, :2]; d, t = _line(q, (.7, 1.6)); n = fbm(X * 4, Y * 4, 5); e = np.clip(1.25 - d / (.15 * t) * .9 + (n - .5) * 1.1, 0, 1); p.add(ramp(e, *FEL) * 1.05); q2 = q + np.array([0, .24]) * np.linspace(0, 1, 40)[:, None]; d, t = _line(q2, (.5, 1.0)); p.add(ramp(np.clip(1.1 - d / (.07 * t) + (n - .5), 0, 1), *FEL) * .7); p.add(sparks('#b0ff70', 22, 5)); return p

@icon
def curseofagony():
    p = Pic('#a01c30', '#1c0410', seed=98); r = np.hypot(X, Y); a = np.arctan2(Y, X); pts = [(math.cos(math.radians(90 + i * 144 + 8)) * .74, math.sin(math.radians(90 + i * 144 + 8)) * .74) for i in range(6)]; d, _ = _line(np.array(pts)); c = np.exp(-(np.minimum(d, np.abs(r - .8)) / .028) ** 2); g = np.exp(-np.minimum(d, np.abs(r - .8)) / .1); n = fbm(X * 6, Y * 6, 4)
    p.add(ramp(np.clip(c * 1.1 * (.6 + .8 * n), 0, 1), *BLOOD) * 1.1 + rgb('#ff2040') * (g * .55 * (.5 + n))[..., None]); p.lay(solid(skull(stuff('#a890b0', .4, 14, 'bone', dark='#20081c'), .2, '#ff50c0'), '#ff60a0', zoom=.52, at=(0, .06), tilt=(4, 14), spin=8), halo='#c01050', halok=.8); return p

@icon
def seedofcorruption():
    p = Pic('#3a9a20', '#08240a', seed=99); p.add(smoke('#80e040', 4, k=.8)); m = stuff('#6a3a80', .7, 16, 'brush', dark='#1c0a2c'); h = stuff('#4a6a20', .3, 12)
    def pod(q): x, y, z = q.T; a = np.arctan2(x, z); d = ball(q, (0, -.05, 0), (.52, .68, .52)) + .035 * np.cos(a * 9); d = cut(d, ball(q, (-.06, .12, .52), (.17, .44, .3)), .06); return [(d, m), (ball(q, (-.03, .05, .1), (.33, .5, .3)), stuff('#a0ff30', 0, 8, 'brush', glow=2.4)), (np.minimum.reduce([horn(q, [(sx * .1, -.6, .1), (sx * .55, -.5, .3), (sx * .85, .05, .2), (sx * .7, .4, .1)], .12, .01, 8) for sx in (-1, 1)] + [horn(q, [(0, .55, 0), (.06, .8, 0), (.28, .95, .05)], .13, .03, 6)]), h)]
    p.lay(solid(pod, '#b0ff50', zoom=.98, at=(0, -.02), spin=16), halo='#60e020', halok=.9); p.add(flare('#a0ff40', (-.06, .1), .24, .7)); p.add(sparks('#c0ff60', 28, 5)); return p

@icon
def chaosbolt():
    p = Pic('#2a9a18', '#062206', seed=100); p.add(comet(FEL, (-.2, .2), 135, .66, 2.2, 7, 1.05, 1.6)); l = solid(skull(jaw=.55), zoom=.68, at=(-.3, .3), tilt=(-8, 40), spin=34); p.dim(blur(l.a, .03) * .9, .85); p.add(spirit(l, FEL, 8, 2.6, .7, (.4, -.4), 1.2)); p.add(comet(SHADOW, (.0, 0), 135, .4, 1.6, 13, .4, 2)); p.add(sparks('#b0ff50', 24, 4)); return p

@icon
def soulfire():
    p = Pic('#d83c10', '#2c0402', seed=101); p.add(comet(FIRE, (-.2, .2), 135, .74, 2.2, 12, .95, 1.4)); l = solid(skull(jaw=.4), zoom=.62, at=(-.24, .24), tilt=(-4, 34), spin=30); p.dim(blur(l.a, .03) * .9, .9); p.add(spirit(l, FIRE, 6, 2.6, .7, (.4, -.4), 1.15)); p.add(sparks('#ffb050', 24, 4)); return p

@icon
def inferno():
    p = Pic('#4aa81c', '#0a2404', seed=102, glow=(0, -.2)); p.add(fire(FEL, h=2.1, w=1.0, seed=6, k=.95)); m = stuff('#5a5a48', .15, 8, 'stone')
    f = also(moved(rock(m, .42, 4), (0, .1, 0)), moved(rock(m, .24, 6), (-.03, .62, .1)), moved(rock(m, .25, 7), (-.56, .22, .1)), moved(rock(m, .25, 8), (.56, .22, .1)), moved(rock(m, .27, 9), (-.7, -.24, .25)), moved(rock(m, .27, 10), (.7, -.24, .25)), moved(rock(m, .27, 11), (-.26, -.62, .1)), moved(rock(m, .27, 12), (.26, -.62, .1)))
    l = solid(f, '#b0ff40', zoom=.98, at=(0, -.02)); p.lay(l, halo='#60e010', halok=.9); _cracks(p, l, FEL, 5, 3, .8, .03); p.add(flare('#d0ff60', (-.11, .62), .055, 1.2)); p.add(flare('#d0ff60', (.05, .62), .055, 1.2)); return p

@icon
def spelllock():
    p = Pic('#3a8a20', '#08200a', seed=103); p.add(swirl(FEL, arms=3, twist=1.5, R=1.4, k=.45, eye=.01)); l = solid(also(lock(stuff('#7a8478', .9, 22, 'metal')), moved(chain([(-1.2, -.5), (0, -.32), (1.2, .1)], DARKSTEEL, .3, .07), (0, -.0, .32))), '#b0ff60', zoom=.92, at=(0, .06), spin=10, tilt=(0, 16)); p.lay(l, halo='#60e020', halok=.9); p.add(flare('#b0ff40', (.02, -.16), .12, 1.2)); return p


# ---- the Shaman ----

@icon
def lightningbolt():
    p = Pic('#2048b8', '#040c30', seed=104); p.add(smoke('#6080ff', 7, k=.5)); p.add(bolt((-.75, 1.05), (.5, -.95), '#5a98ff', .062, 11, .5, 4)); p.add(flare('#80b0ff', (.42, -.8), .3, 1.0)); return p

@icon
def frostshock():
    p = Pic('#2a8ad0', '#041c3c', seed=105); p.add(rays('#90d8ff', (0, 0), 12, k=1.2)); s = []
    for i in range(12): a = i / 12 * math.tau + .26; L = .98 if i % 2 == 0 else .62; s.append(((math.cos(a) * .1, math.sin(a) * .1, .05), (math.cos(a) * L, math.sin(a) * L, .2), .13 if i % 2 == 0 else .1))
    p.lay(solid(shards(s), '#f0fcff'), halo='#60c8ff', halok=1.1); p.add(flare('#a0e8ff', (0, 0), .34, 1.4)); p.add(star('#ffffff', (0, 0), .8, .8)); return p

@icon
def chainlightning():
    p = Pic('#1c50b0', '#040e2c', seed=106); q = [(.7, -.72), (.36, .22), (-.28, -.18), (-.62, .66)]
    for i in range(3): p.add(bolt(q[i], q[i + 1], '#58a0ff', .05, 30 + i, .45, 2))
    for i, a in enumerate(q): p.add(flare('#70b0ff', a, .2, 1.3)); p.add(star('#e0f0ff', a, .36, .8))
    return p

@icon
def flameshock():
    p = Pic('#e05c10', '#320802', seed=107); p.add(rays('#ff9030', (0, 0), 14, k=1.0))
    for i in range(9): p.add(fire(at=(0, 0), h=1.12 if i % 2 else 1.4, w=.3, seed=11 + i, ang=i * 40 + 18, k=.85, lick=.8))
    p.add(flare('#ffb040', (0, 0), .34, 1.3)); p.add(star('#ffffff', (0, 0), .7, .9)); p.add(sparks('#ffd070', 30, 3)); return p

@icon
def stormstrike():
    p = Pic('#2050c0', '#040c30', seed=108); p.lay(model('infused_warmaul', 1.75, (.42, -.62), 40, rim='#a0d0ff', tint='#8090b0', tintk=.5, shine=.7), halo='#4080ff', halok=.8); p.add(bolt((-1.0, .95), (.25, .1), '#60a0ff', .045, 8, .5, 4)); p.add(bolt((-.95, -.35), (-.1, .3), '#60a0ff', .035, 14, .5, 3)); p.add(bolt((.35, 1.0), (-.05, .4), '#60a0ff', .03, 17, .5, 2)); p.add(flare('#80b8ff', (-.18, .32), .28, 1.0)); return p

def _totem(p, col, rim, zoom=.94, at=(0, -.08), k=.5): p.lay(model('totem', zoom, at, rim=rim, tint=col, tintk=k, light=1.25, sat=1.1), halo=rim, halok=.7)

@icon
def searing():
    p = Pic('#e07018', '#320c02', seed=109, glow=(0, .2)); p.add(fire(at=(0, -.2), h=1.35, w=.85, seed=4, k=1.1)); _totem(p, '#c86428', '#ffa040', at=(0, -.24)); p.add(fire(at=(0, .32), h=.62, w=.5, seed=9, k=1.1)); p.add(sparks('#ffc050', 22, 4)); return p

@icon
def earthbind():
    p = Pic('#8a6a38', '#1c1206', seed=110); _totem(p, '#a07a48', '#e0c080', at=(0, .06)); p.lay(solid(also(moved(rock(STONE, .3, 3), (-.72, -.72, .3)), moved(rock(STONE, .36, 5), (.1, -.9, .4)), moved(rock(STONE, .3, 8), (.78, -.7, .3))), '#ffe0a0')); p.lay(solid(chain([(-1.1, .1), (-.5, -.35), (0, -.42), (.5, -.35), (1.1, .1)], DARKSTEEL, .27, .068), '#ffe0b0'), shadow=.8); return p

@icon
def earthshock():
    p = Pic('#b88a28', '#281806', seed=111, glow=(0, -.4)); p.add(rays('#ffc850', (0, -.75), 16, k=1.3, reach=2)); s = [((-.2, -1.1, 0), (-.72, .3, .2), .2), ((.0, -1.1, .1), (-.12, .88, .2), .28), ((.25, -1.1, 0), (.62, .42, .2), .22), ((-.5, -1.1, .3), (-.98, -.25, .4), .16), ((.55, -1.1, .3), (1.0, -.2, .4), .17), ((.1, -1.1, .4), (.24, -.05, .6), .17)]
    p.lay(solid(shards(s, stuff('#8a6c48', .2, 10, 'stone', edge=1.1), 5), '#ffd070'), halo='#ffa020', halok=.6); g = np.random.default_rng(2); p.lay(solid(also(*[moved(rock(STONE, .09, i), (g.uniform(-.9, .9), g.uniform(.1, .9), .4)) for i in range(8)]), '#ffd070')); return p

@icon
def elemastery():
    p = Pic('#3a58c0', '#080e30', seed=112); a = np.degrees(np.arctan2(Y, X)) + 60 * np.hypot(X, Y); r = np.hypot(X, Y)
    for c, m in ((FIRE, 0), (STORM, 90), (NATURE, 180), (HOLY, 270)): d = np.abs((a - m + 180) % 360 - 180); n = fbm(X * 3 + m, Y * 3, 5); e = np.clip(1.2 - np.abs(r - .68) * 2.6 - (d / 46) ** 2 * .8 + (n - .5) * 1.2, 0, 1); p.add(ramp(e * .82, *c) * .9)
    p.add(bolt((-.5, .5), (.05, .02), '#70b0ff', .035, 6, .5, 2)); p.add(flare('#d0e0ff', (0, 0), .26, 1.4)); p.add(star('#ffffff', (0, 0), .55, .9)); return p

@icon
def magmatotem():
    p = Pic('#c83808', '#240402', seed=113, glow=(0, -.5)); _totem(p, '#6a4038', '#ff7020', at=(0, .1)); y = Y + .62 + .06 * np.sin(X * 7); n = np.abs(fbm(X * 2.6, Y * 5, 4) - .5); m = smooth(.03, -.05, y); p.paint(ramp(np.clip(1.05 - n * 5, 0, 1), (0, '#2a0804'), (.4, '#a81c04'), (.75, '#ff8010'), (1, '#ffe070')), m); p.add(rgb('#ff6010') * (np.exp(-np.abs(y) * 5) * .9)[..., None]); p.add(fire(at=(-.72, -.62), h=.8, w=.3, seed=5)); p.add(fire(at=(.74, -.62), h=.9, w=.3, seed=8)); p.add(sparks('#ffa040', 24, 5)); return p

@icon
def healingstream():
    p = Pic('#1c8ac0', '#042434', seed=114); p.add(swirl(FROST, (0, .1), 2, 1.4, R=1.4, k=.4, eye=.01)); _totem(p, '#3a90a0', '#80f0ff', at=(0, .02)); q = curve([(-1.1, -.35, 0), (-.4, -.62, 0), (.3, -.4, 0), (1.1, -.66, 0)], 40)[:, :2]
    for o, w in ((0, .17), (-.24, .15)): d, _ = _line(q + np.array([0, o])); n = noise(X * 5, Y * 22, 4); p.dim(smooth(.24, .1, d), .5); p.add(ramp(np.clip(1.15 - d / w * .85 + (n - .5) * .7, 0, 1), *FROST) * .85)
    drops(p, [(-.62, .1, .1), (.66, .3, .09), (.72, -.1, .07)], '#40b8e8', '#ffffff'); return p

@icon
def lavaburst():
    p = Pic('#d04408', '#280402', seed=115); p.add(comet(FIRE, (-.16, .16), 135, .8, 2.1, 5, .8, 1.6)); g = np.random.default_rng(6); f = [moved(rock(stuff('#4a2c22', .2, 10, 'stone'), .52, 3), (-.2, .2, 0))] + [moved(rock(stuff('#4a2c22', .2, 10, 'stone'), .1 + .07 * g.random(), i + 4), (-.2 + math.cos(a) * r, .2 + math.sin(a) * r, .2)) for i, (a, r) in enumerate(((-.8, .85), (-.4, 1.1), (-1.3, .95), (.1, .75), (-.75, 1.3), (2.0, .72), (3.3, .7)))]
    l = solid(also(*f), '#ffa030'); p.lay(l, halo='#ff6010', halok=.8); _cracks(p, l, FIRE, 9, 2.8, 1.1, .06); p.add(sparks('#ffb040', 26, 4)); return p

@icon
def windfury():
    p = Pic('#3a90b0', '#081e2c', seed=116); p.add(swirl(FROST, (0, 0), 3, 1.5, R=1.5, k=.45, eye=.01)); p.lay(model('arced_war_axe', 1.45, (.2, -.28), 40, rim='#c0f0ff', shine=.7), halo='#60c0e0', halok=.5)
    for c, R, a, b in (((.1, -.1), 1.0, 70, 200), ((.1, -.1), .78, 230, 350), ((.0, .0), .55, 100, 230)): p.add(slash(FROST, c, R, a, b, .14, k=.75, sq=.8, tilt=20))
    return p

@icon
def thunderstorm():
    p = Pic('#2a50c0', '#050e30', seed=117); p.add(smoke('#7090e0', 5, (0, .6), 1.1, k=.9, lo=.3))
    for i in range(7): a = i / 7 * math.tau + .5; p.add(bolt((0, 0), (math.cos(a) * 1.05, math.sin(a) * 1.05), '#60a0ff', .036, 40 + i, .5, 2))
    p.add(flare('#90c0ff', (0, 0), .36, 1.5)); return p

@icon
def healingwave():
    p = Pic('#28a050', '#062410', seed=118); p.lay(solid(hand(stuff('#7a9a58', .35, 12, dark='#1c3014'), 1.1, .2), '#a0ffc0', zoom=.86, at=(.16, -.3), spin=18), halo='#30d070', halok=.7)
    for o, k in ((0, 1), (.22, .7), (.42, .5)): p.add(slash(NATURE, (.1, -.55), 1.25 - o, 60, 175, .26, seed=int(o * 50), k=.8 * k))
    p.add(flare('#90ffb0', (.02, -.12), .3, 1.1)); p.add(sparks('#c0ffd0', 26, 4)); return p

@icon
def earthquake():
    p = Pic('#a87038', '#28160a', seed=119); n = fbm(X * 2.2, Y * 2.2 + .3 * X, 5); gr = .5 + .9 * fbm(X * 6, Y * 6, 9); h = np.gradient(blur(fbm(X * 3, Y * 3, 14), .02), axis=0) * 60; p.c = ramp(np.clip(gr * .62 + h * .2, 0, 1), (0, '#38200e'), (.5, '#8a5c30'), (1, '#dca868')); d = np.full((S, S), 9.); g = np.random.default_rng(8)
    for a, b, k in (((-1.1, .75), (.05, .05), .8), ((.05, .05), (1.1, -.6), .7), ((.05, .05), (-.55, -1.1), 1.0), ((.05, .05), (.6, 1.1), 1.2), ((-.45, .4), (-1.1, -.2), 1.7), ((.5, -.25), (.45, -1.1), 1.7)): e, _ = _line(_zig(a, b, .45, g, 4)); d = np.minimum(d, e * k)
    w = .1; p.dim(smooth(w + .07, w - .02, d), .55); p.paint(ramp(np.clip(1 - d / w, 0, 1), (0, '#280a04'), (.35, '#b02c06'), (.7, '#ff9020'), (1, '#fff0a0')), smooth(w, w - .025, d)); p.add(rgb('#ff6a10') * (np.exp(-d * 6) * .5)[..., None]); p.dim(smooth(.55, 1.25, np.hypot(X, Y)), .6); return p

@icon
def windshear():
    p = Pic('#3a80c0', '#08182c', seed=120); y = Y + .05; w = .16 + .5 * smooth(-1, 1, y) + .08 * np.sin(y * 6); cx = .16 * np.sin(y * 3.2); u = (X - cx) / w; b = y * 7.5 + 1.5 * u + .8 * np.sqrt(np.clip(1 - u * u, 0, 1)); n = noise(u * 2, b * 1.2, 5); e = np.where(np.abs(u) < 1, .28 + .62 * (.5 + .5 * np.sin(b * 2.1)) ** 1.6 + .4 * (n - .5) + .25 * u * -1, 0) * smooth(1, .82, np.abs(u)); p.add(ramp(np.clip(e, 0, 1), *FROST) * 1.0); p.add(bolt((.85, .9), (-.65, -.6), '#80c0ff', .04, 9, .35, 3)); g = np.random.default_rng(4); p.lay(solid(also(*[moved(rock(STONE, .06, i), (g.uniform(-.8, .8), g.uniform(-.8, .3), .4)) for i in range(7)]), '#c0e8ff')); return p


# ---- the Paladin ----

@icon
def judgement():
    p = Pic('#e0a028', '#44200a', seed=121, glow=(-.2, .3)); p.add(rays('#ffc840', (-.2, .32), 18, k=1.6, reach=1.9)); p.lay(model('vigil_mace', 1.6, (.32, -.46), 38, rim='#fff0b0', shine=.6), halo='#ffc030', halok=.9); p.add(flare('#ffc848', (-.42, .42), .24, 1.0)); return p

@icon
def hammerjustice():
    p = Pic('#4a5ab8', '#0a1030', seed=122); p.add(comet(HOLY, (-.25, .28), 140, .62, 1.9, 6, .75)); p.lay(model('dawnmaul', 1.62, (.24, -.36), 40, rim='#ffe080', shine=.6), halo='#ffc030', halok=.6); p.add(star('#fff0b0', (-.62, .6), .5, 1.2)); p.add(star('#fff0b0', (-.1, .86), .26, 1.0)); return p

@icon
def consecration():
    p = Pic('#d08018', '#2e1204', seed=124, glow=(0, -.4)); q = np.hypot(X, (Y + .52) / .34); n = noise(X * 13, Y * .9, 5); up = np.clip(1.15 - (Y + .52) / 1.35 * 1.05 + (n - .5) * 1.0, 0, 1) * smooth(.95, .78, np.abs(X)) * (Y > -.52 - .32 * np.sqrt(np.clip(1 - X * X, 0, 1))); p.add(ramp(np.clip(up, 0, 1), *HOLY) * .8); p.add(ramp(np.clip(1.25 - np.abs(q - .9) * 4, 0, 1), *HOLY) * 1.1); p.add(rgb('#ffb030') * (smooth(1, .2, q) * .6)[..., None]); p.add(ramp(np.clip(1 - np.abs(q - .5) * 9, 0, 1), *HOLY) * .8); p.add(sparks('#ffe8a0', 24, 4, (0, -.1))); return p

@icon
def crusader():
    p = Pic('#d8901c', '#381a06', seed=125); p.add(rays('#ffc840', (-.1, .2), 14, k=1.4)); p.lay(solid(hand(stuff('#d8a848', 1.0, 22, 'metal'), 1.0, .1, cuff=stuff('#b8c0cc', .9, 24, 'metal')), '#fff0a0', zoom=.94, at=(.08, -.2), spin=16), halo='#ffb020', halok=.9); p.add(star('#fff8d0', (-.02, -.12), .62, 1.1)); p.add(flare('#ffc840', (-.02, -.12), .2, .9)); return p

@icon
def holywrath():
    p = Pic('#e09018', '#401804', seed=127); p.add(rays('#ffc030', (0, .05), 20, k=1.7)); p.add(fire(HOLY, h=2.1, w=1.1, seed=5, k=.55)); l = solid(skull(jaw=.3), zoom=.84, at=(0, .1), tilt=(4, 18), spin=8); p.dim(blur(l.a, .03), .75); p.add(spirit(l, HOLY, 7, 2.3, .9, (.1, .4), 1.0)); return p

@icon
def hammerwrath():
    p = Pic('#b83010', '#240604', seed=128, glow=(-.2, .2)); p.add(comet(FIRE, (-.3, .34), 135, .7, 2.0, 5, .75)); p.lay(model('vigil_mace', 1.75, (.36, -.48), 42, rim='#ffd070', tint='#ffd070', tintk=.35, shine=.8, light=1.2), halo='#ffa020', halok=1.0); p.add(sparks('#ffd070', 26, 4)); return p

@icon
def flashoflight():
    p = Pic('#d8a030', '#40240a', seed=129, glow=(-.1, .2)); p.lay(solid(hand(SKIN, 1.05, .35, cuff=GOLD), '#ffe090', zoom=.86, at=(.2, -.42), spin=22), halo='#ffc040', halok=.5); p.add(rays('#ffd050', (-.14, .22), 18, k=1.7)); p.add(flare('#ffc848', (-.14, .22), .4, 1.4)); p.add(star('#ffffff', (-.14, .22), .8, 1.2)); return p

@icon
def avengersshield():
    p = Pic('#d08c18', '#341604', seed=131); p.add(comet(HOLY, (-.1, .1), 135, .85, 2.0, 7, .75, 1.3)); p.lay(model('highguard_heater', .86, (-.08, .08), 28, rim='#fff0a0', tint='#f0c050', tintk=.25, shine=.7), halo='#ffc030', halok=.9); p.add(slash(HOLY, (-.06, .06), .95, 80, 215, .12, k=.8)); p.add(star('#fff4c0', (-.5, .5), .5, 1.1)); return p

@icon
def exorcism():
    p = Pic('#d87810', '#381004', seed=132); p.add(comet(HOLY, (-.15, .15), 135, .8, 2.1, 4, .7, 1.6))
    def ghost(q): d = join(ball(q, (0, .2, 0), (.46, .5, .42)), ball(q, (0, -.25, .05), (.36, .45, .35)), .2); d = cut(d, ball(q, (-.18, .22, .42), (.14, .11, .3)), .05); d = cut(d, ball(q, (.18, .22, .42), (.14, .11, .3)), .05); d = cut(d, ball(q, (0, -.3, .4), (.22, .25, .34)), .05); return [(d, BONE)]
    l = solid(ghost, zoom=.9, at=(-.2, .2), spin=30, tilt=(0, 24)); p.dim(blur(l.a, .03), .8); p.add(spirit(l, HOLY, 6, 2.2, 1.2, (.7, -.65), 1.0)); p.add(sparks('#ffe080', 20, 4)); return p

@icon
def divineshield():
    p = Pic('#d8a858', '#3a200c', seed=134); r = np.hypot(X, Y); p.add(rays('#ffd870', (0, 0), 18, k=.9)); p.lay(model('vigil_heater', .8, (0, -.02), -8, rim='#fff8d8', rimk=2.0, tint='#ffe8a0', tintk=.4, light=1.15, shine=.8), halo='#fff0b0', halok=.9); s = np.clip(1 - np.abs(r - .8) / .32, 0, 1) ** 1.5 * (r < .85) + np.exp(-((r - .84) / .03) ** 2); p.add(ramp(np.clip(s * (.8 + .4 * fbm(X * 3, Y * 3, 5)), 0, 1), *HOLY) * 1.1); p.add(rgb('#ffffff') * np.exp(-(((X + .38) / .2) ** 2 + ((Y - .5) / .1) ** 2))[..., None]); p.add(star('#ffffff', (.55, -.52), .3, .9)); return p

@icon
def avengingwrath():
    p = Pic('#d87c10', '#381204', seed=135); p.add(rays('#ffc030', (0, -.1), 18, k=1.5)); p.lay(solid(feathers(stuff('#f8dc98', .5, 14, 'brush', dark='#a05a14', edge=.9), (-1, 1), 8, long=1.3), '#fff4c0', zoom=.86, at=(0, -.02)), halo='#ffb020', halok=1.0); p.lay(model('vigil_mace', 1.02, (0, -.14), 0, rim='#fff0b0', shine=.6), shadow=.8); return p

@icon
def rebuke():
    p = Pic('#e09c20', '#44200a', seed=136); p.add(rays('#ffcc40', (0, 0), 16, k=1.3)); m = stuff('#6a30b0', .9, 24, 'ice', glow=.25, dark='#1c0838')
    def half(k): return lambda q: [(np.maximum(ball(q, (0, 0, 0), .78), k * (q[:, 0] + .09 * np.sin(q[:, 1] * 11) + .04 * np.sin(q[:, 1] * 23 + 1)) + .02), m)]
    for k in (1, -1): p.lay(solid(half(k), '#e0a0ff', zoom=.92, at=(-.17 * k, -.17 * k), spin=45, tilt=(0, 0)), halo='#a040ff', halok=.5)  # (a spell broken in two by the Light)
    x, y = turn(X, Y, 45); b = np.exp(-(x / (.055 + .05 * noise(y * 3, x * 0, 3))) ** 2) + .5 * np.exp(-np.abs(x) / .12); p.add(rgb('#ffd860') * b[..., None] * 1.6); p.add(rgb('#ffffff') * np.exp(-(x / .035) ** 2)[..., None]); p.add(star('#ffffff', (-.62, .62), .5, 1.1)); p.add(sparks('#fff0a0', 26, 3, inner=.1)); return p


# ---- the Druid ----

def _marks(p, xs, hot, deep='#2a0204', w=.1, lean=.5, s0=1, glow=.9, top=.82, bot=-.82): rents(p, [((x + lean * .5, top - .06 * abs(i - 1)), (x - lean * .5, bot + .1 * abs(i - 1)), w, s0 + i) for i, x in enumerate(xs)], hot, deep, glow=glow)

@icon
def claw():
    p = Pic('#b83818', '#240604', seed=137); _marks(p, (-.62, -.2, .22), '#ff4018', w=.1, lean=.7); p.lay(solid(paw(), '#ffa060', zoom=.78, at=(.3, -.26), spin=-140, tilt=(8, 14)), halo='#ff5018', halok=.4); return p

@icon
def pounce():
    p = Pic('#5a6a28', '#0c1406', seed=138, glow=(0, .2)); p.lay(model('tiger', 1.02, (-.02, .08), rim='#ffd060', tint='#2c2440', tintk=.55, light=1.1), halo='#a0a030', halok=.3); g = np.random.default_rng(7); m = stuff('#4a8a2c', .3, 12, 'brush', dark='#0c2408')
    p.lay(solid(also(*[(lambda q, x=x, t=t, h=h, z=z: [(horn(q, [(x, -1.2, z), (x + t * .4, -.8 + h * .4, z + .05), (x + t, -.8 + h, z)], .085, .006, 7), m)]) for x, t, h, z in [(g.uniform(-1.1, 1.1), g.uniform(-.4, .3), g.uniform(.25, .75), g.uniform(.4, .9)) for _ in range(15)]]), '#c0ff80')); return p

@icon
def swipe():
    p = Pic('#d07018', '#2e0c04', seed=139); p.add(slash(FIRE, (.3, -.4), 1.35, 70, 205, .32)); p.add(slash(FIRE, (.3, -.4), 1.02, 72, 203, .26, seed=3)); p.add(slash(FIRE, (.3, -.4), .74, 75, 200, .2, seed=5)); p.lay(solid(paw(), '#ffc070', zoom=.66, at=(.3, -.24), spin=-130, tilt=(8, -20)), halo='#ff8020', halok=.5); return p

@icon
def rake():
    p = Pic('#8a1414', '#1a0304', seed=140); b = splat(4, (-.2, -.3), -110, 1.0, 50, 200, 1.6); blood(p, b); p.lay(solid(talons(1, stuff('#e8d8b4', .9, 22, 'bone', dark='#5a2c18')), '#ff7050', zoom=1.32, at=(0, 0), spin=-96), halo='#ff2010', halok=.5); drops(p, [(-.58, -.62, .14), (-.24, -.78, .1)]); return p

@icon
def faeriefire():
    p = Pic('#a030c8', '#1a042c', seed=141); p.lay(solid(hand(stuff('#c080d0', .35, 12, dark='#401050'), 1.35, .1), '#ffa0ff', zoom=.86, at=(.14, -.32), spin=18), halo='#d050ff', halok=.9); p.add(fire(ARCANE, at=(-.05, -.4), h=1.4, w=.55, seed=8, k=.8)); p.add(sparks('#ffb0ff', 30, 4, (-.05, .2), .95))
    for x, y, r in ((-.5, .5, .32), (.3, .66, .24), (-.12, .16, .4), (-.72, -.06, .2)): p.add(star('#ffc0ff', (x, y), r, 1.2))
    return p

@icon
def shred():
    p = Pic('#d8741c', '#320c04', seed=142); p.add(rays('#ffb040', (0, 0), 14, k=.9)); _marks(p, (-.55, -.18, .19, .56), '#ff5a10', '#200402', .12, .55, 5); p.add(sparks('#ffa060', 24, 4)); return p

@icon
def roar():
    p = Pic('#b05868', '#280c14', seed=143, glow=(-.4, 0)); r = np.hypot(X + .1, Y - .0); a = np.degrees(np.arctan2(Y, -(X + .1)))
    for q, k in ((.62, .9), (.82, .75), (1.02, .55)): p.add(rgb('#ffb0a0') * (np.exp(-((r - q - .05 * (fbm(X * 4, Y * 4, 3) - .5)) / .03) ** 2) * smooth(75, 35, np.abs(a)) * k)[..., None])
    p.lay(model('bear', 1.12, (.2, -.04), rim='#ffb090', light=1.35, tint='#7a5a30', tintk=.2), halo='#ff7060', halok=.3); return p

@icon
def bite():
    p = Pic('#b01c18', '#200406', seed=144); b = splat(7, (0, 0), 0, .9, 40, 360, 1.5); blood(p, b); p.lay(solid(maw(stuff('#5a2a30', .8, 16)), '#ff7050', zoom=.98, tilt=(4, 16), spin=10), shadow=.6); drops(p, [(-.4, -.02, .1), (.4, -.12, .12)]); return p

@icon
def mangle():
    p = Pic('#b02818', '#220604', seed=145); b = splat(11, (-.1, -.2), -120, 1.1, 60, 200); blood(p, b); p.lay(solid(paw(stuff('#6a3e20', .1, 8, 'fur', edge=.4)), '#ff8050', zoom=1.0, at=(.16, -.14), spin=-135, tilt=(4, 18)), halo='#ff3010', halok=.5); drops(p, [(-.62, -.55, .1), (.1, -.82, .09)]); return p

@icon
def rip():
    p = Pic('#7a1010', '#160304', seed=146); p.lay(solid(talons(3), '#ff6040', zoom=.95, at=(.1, -.12), spin=-96), halo='#ff2010', halok=.4)
    b = splat(17, (-.4, .3), 135, .9, 34, 120); blood(p, b); return p

@icon
def frenziedregeneration():
    p = Pic('#2a9a38', '#062208', seed=147); p.add(fire(NATURE, h=2.0, w=1.2, seed=5, k=.7)); p.lay(model('bear', 1.2, (.12, -.06), rim='#80ff90', light=1.3), halo='#40e060', halok=.9); p.add(sparks('#b0ffb0', 26, 4)); p.add(flare('#a0ff80', (-.06, .2), .05, 1.0)); return p

@icon
def thrash():
    p = Pic('#a82014', '#200404', seed=148); _marks(p, (-.5, -.1, .3), '#ff3818', w=.085, lean=.75, s0=3); _marks(p, (-.35, .08, .5), '#ff3818', w=.085, lean=-.75, s0=8); p.add(sparks('#ff7050', 26, 4)); p.lay(solid(paw(), '#ff9060', zoom=.6, at=(.08, -.06), spin=-135, tilt=(8, 0)), halo='#ff4020', halok=.5); return p

@icon
def wildcharge():
    p = Pic('#c88a20', '#2c1606', seed=149, streak=0); p.add(slash(HOLY, (.6, .0), 1.5, 120, 240, .5, k=.5))
    for y, w in ((.62, .06), (.32, .08), (-.4, .08), (-.66, .06)): e = np.clip(1 - np.abs(Y - y - .03 * np.sin(X * 4)) / (w * smooth(-.5, 1.0, X) + .001), 0, 1); p.add(ramp(e * .9, *HOLY))
    p.lay(model('tiger', 1.08, (.0, .0), rim='#ffd070', light=1.3), halo='#ffb030', halok=.5); return p

@icon
def savageroar():
    p = Pic('#d86c18', '#300c04', seed=150); p.add(fire(h=1.9, w=1.3, seed=8, k=.45)); p.lay(model('lion', 1.12, (.0, .02), rim='#ffb040', light=1.35, sat=1.15), halo='#ff8020', halok=.6); return p

@icon
def berserk():
    p = Pic('#c81c0c', '#200202', seed=151); p.add(fire(BLOOD, h=2.1, w=1.2, seed=5, k=.75)); p.lay(model('bear', 1.24, (.12, -.06), rim='#ff5030', tint='#a01808', tintk=.85, light=1.0), halo='#ff2810', halok=.9); p.add(flare('#ffb040', (-.05, .21), .07, 1.4)); p.add(sparks('#ff8040', 24, 4)); return p

@icon
def bash():
    p = Pic('#2878c0', '#061a34', seed=152, glow=(-.4, .4)); p.add(rays('#80c8ff', (-.42, .42), 16, k=1.7, reach=1.9)); p.lay(solid(paw(FUR, out=.4), '#a0d8ff', zoom=.88, at=(.3, -.28), spin=-135, tilt=(10, 14)), halo='#50a0ff', halok=.5); p.add(flare('#90d0ff', (-.42, .42), .24, 1.1))
    for x, y, r in ((-.74, -.05, .26), (.2, .72, .22), (-.72, .74, .18)): p.add(star('#d0ecff', (x, y), r, 1.0))
    return p


# ---- the Death Knight ----

@icon
def gravegrip():
    p = Pic('#6a38a0', '#0e0420', seed=154); p.add(swirl(SHADOW, (-.05, .05), 3, 1.9, R=1.5, k=.7, eye=.01)); p.lay(solid(hand(stuff('#7a6a90', .4, 14, dark='#1c0c30'), 1.1, .75, .7, claws=stuff('#d8c8e0', .7, 20, 'bone')), '#d090ff', zoom=1.0, at=(.1, -.22), spin=18, tilt=(-14, -12)), halo='#8030e0', halok=.9); return p

@icon
def creepingrot():
    p = Pic('#6a7a20', '#141804', seed=157); p.add(smoke('#a0b830', 4, k=1.0)); l = solid(skull(stuff('#8a8a50', .35, 12, 'bone', dark='#282408'), .22, '#c8ff30'), '#d0f060', zoom=.88, at=(0, .08), tilt=(4, 20), spin=10); p.lay(l, halo='#90a820', halok=.7); _venom(p, l, 5, '#80a010', .9); p.add(smoke('#b0d030', 12, (0, -.8), .8, k=1.2, lo=.3)); return p

@icon
def thrall():
    p = Pic('#2a5a6a', '#041218', seed=158, glow=(0, .15), size=.9); d = np.hypot(X, Y - .18); m = smooth(.68, .65, d); p.paint((rgb('#b8dce0') * (.55 + .6 * fbm(X * 2.4, Y * 2.4, 6))[..., None]) * .9, m); p.add(rgb('#80d8e0') * (np.exp(-np.clip(d - .66, 0, 9) * 4) * (1 - m) * .5)[..., None]); p.lay(solid(hand(stuff('#4a6a44', .35, 14, dark='#0a1810'), 1.25, .5, .75, claws=stuff('#1c1c14', .5, 18)), '#80ff90', zoom=.92, at=(.0, -.2), spin=10), halo='#20a050', halok=.4); p.lay(solid(ground(-.62), '#70c090')); return p

def _runes(ang, at, n=4, size=.13, seed=3):
    """A row of cut runes, for `add`."""
    g = np.random.default_rng(seed); out = np.zeros((S, S), np.float32); x, y = turn(X - at[0], Y - at[1], ang)
    for i in range(n):
        yy = (i - (n - 1) / 2) * size * 2.3
        for a, b in [((0, -1), (0, 1))] + [((0, g.uniform(-.6, .9)), (g.choice((-.7, .7)), g.uniform(-.9, .9))) for _ in range(2)]:
            a, b = np.array(a) * size, np.array(b) * size; e = b - a; t = np.clip(((x - a[0]) * e[0] + (y - yy - a[1]) * e[1]) / max(1e-9, e @ e), 0, 1); out = np.maximum(out, smooth(.024, .01, np.hypot(x - a[0] - e[0] * t, y - yy - a[1] - e[1] * t)))
    return out

@icon
def gravechill():
    p = Pic('#3a6ad0', '#060e30', seed=160); p.add(rays('#90b8ff', (0, 0), 12, k=.8)); s = []
    for i in range(10): a = i / 10 * math.tau; s.append(((math.cos(a) * .95, math.sin(a) * .95, 0), (math.cos(a + .1) * (.42 + .1 * (i % 2)), math.sin(a + .1) * (.42 + .1 * (i % 2)), .25), .15))
    p.lay(solid(shards(s, stuff('#90b8ff', 1.2, 40, 'ice', glow=.25)), '#e0ecff'), halo='#5080ff'); p.add(spirit(solid(skull(jaw=.2), zoom=.5, at=(0, .03), tilt=(0, 14)), FROST, 5, 2.2, .4)); return p

@icon
def reap():
    p = Pic('#7a2090', '#12031c', seed=161); p.add(spirit(solid(skull(jaw=.35), zoom=.62, at=(-.1, -.22), tilt=(0, 24), spin=10), SHADOW, 6, 2.2, 1.4, (.3, -.6), .95)); p.lay(solid(scythe(stuff('#b0b8c8', 1.0, 24, 'metal')), '#e090ff', zoom=.98, at=(.06, .1), spin=10, tilt=(0, 6)), halo='#a030e0', halok=.7); p.add(slash(SHADOW, (.05, -.2), 1.05, 70, 190, .16, k=.8)); return p

@icon
def throttle():
    p = Pic('#2a80a8', '#041a28', seed=162); p.add(rays('#80d8ff', (-.05, .15), 14, k=1.1)); p.lay(solid(_brain, '#c0f8ff', zoom=.8, at=(-.04, .14), tilt=(0, -20)), halo='#50c0ff', halok=1.0); s = [((x, -1.15, .3), (x * .8 + dx, y, .7), w) for x, dx, y, w in ((-.85, -.05, .05, .14), (-.45, 0, -.3, .17), (0, 0, -.12, .19), (.45, .05, -.34, .17), (.85, .1, .12, .15))]; p.lay(solid(shards(s), '#f0fcff'), shadow=.6, halo='#80d8ff', halok=.6); p.add(sparks('#e0fcff', 24, 4)); return p

@icon
def defiledground():
    p = Pic('#8a2010', '#140404', seed=164, glow=(0, -.2)); p.add(smoke('#c03018', 5, (0, .1), 1.3, k=.8)); q = np.hypot(X, (Y + .52) / .42); n = fbm(X * 3, Y * 6, 5); gm = smooth(1.05, .95, q); p.paint(ramp(np.clip(.25 + n * .7, 0, 1), (0, '#160604'), (.55, '#5a1408'), (1, '#c04010')), gm); p.add(ramp(np.clip(1.15 - np.abs(q - .95) * 6 + (n - .5), 0, 1), *BLOOD) * .9); c = np.abs(fbm(X * 3, Y * 7, 9) - .5); p.add(rgb('#ff5010') * (np.exp(-c * 40) * gm * .9)[..., None])
    for x, z, a, k in ((-.5, .62, 14, 3), (.5, .56, -12, 5), (.0, .86, 4, 7)): p.lay(solid(hand(stuff('#8a8468', .35, 14, 'bone', dark='#281810'), 1.3, .4, 1.0), '#ff7040', zoom=z, at=(x, -.32 + .12 * (z > .8)), spin=a), shadow=.7, halo='#c02010', halok=.35)
    p.add(fire(BLOOD, at=(0, -1.05), h=.75, w=1.1, seed=5, k=.6)); return p

@icon
def boneward():
    p = Pic('#5a7a98', '#0c1620', seed=165); p.add(flare('#90c0e0', (0, 0), .7, .8))
    for i in range(7): a = i / 7 * math.tau + .35; p.lay(solid(bone(L=.27, r=.062), '#d0f0ff', at=(math.cos(a) * .68, math.sin(a) * .68), spin=math.degrees(a)), shadow=.7)
    p.lay(solid(skull(jaw=.05, eyes='#60d0ff'), '#c0f0ff', zoom=.56, at=(0, .04), tilt=(4, 16), spin=6), halo='#50a0e0', halok=.9); r = np.hypot(X, Y); p.add(rgb('#90d8ff') * (np.exp(-((r - .92) / .025) ** 2) * .6)[..., None]); return p

@icon
def hoarblast():
    p = Pic('#2a90c8', '#042034', seed=166)
    for c, R, a, b, w in (((.1, -.1), 1.1, 60, 250, .4), ((.05, 0), .74, 150, 380, .32), ((.0, .05), .42, 250, 480, .22)): p.add(slash(FROST, c, R, a, b, w, seed=int(R * 9), k=.95))
    p.lay(solid(shards([((.5, -.5, .1), (-.05, .05, .2), .1), ((.75, .2, .1), (.3, .38, .2), .08), ((-.2, -.75, .1), (-.42, -.3, .2), .09)]), '#f0fcff'), halo='#80d8ff', halok=.6); p.add(sparks('#f0fcff', 36, 4, inner=.1)); return p

@icon
def plaguebolt():
    p = Pic('#5a9a18', '#0c1e04', seed=168); p.add(comet(ROT, (-.2, .2), 135, .66, 2.2, 9, .95, 1.8)); l = solid(skull(jaw=.42), zoom=.7, at=(-.24, .24), tilt=(-4, 36), spin=30); p.dim(blur(l.a, .03), .85); p.add(spirit(l, ROT, 7, 2.5, .9, (.5, -.5), 1.1)); p.add(sparks('#d0ff60', 20, 4)); return p

@icon
def barrowlegion():
    p = Pic('#5a4a90', '#0c0820', seed=169, glow=(0, .4)); p.add(smoke('#8070d0', 5, k=.7))
    for x, y, z, f in ((-.56, .3, .72, False), (.6, .34, .72, True)): p.lay(model('ghoul', z, (x, y), 0, f, rim='#90b0ff', tint='#6a70a0', tintk=.5, light=1.0), shadow=.7)
    p.lay(model('ghoul', 1.2, (.0, -.3), rim='#a0c0ff', light=1.35), halo='#5060d0', halok=.6); return p


# ---- the Warrior's, one for each kind of weapon ----

_HELD = {'sword': ('moonsteel_broadsword', 1.3, .04), 'axe': ('arced_war_axe', 1.42, .2), 'mace': ('blackrock_mace', 1.5, .24), 'spear': ('relentless_edge', 1.7, .42), 'dagger': ('deadly_kris', 1.35, .06), 'fist': ('muggs_crosser', 1.14, .04)}
_GREAT = {'sword': ('icefall', 1.35, .06), 'axe': ('gorehowl', 1.55, .24), 'mace': ('volcanic_hammer', 1.6, .3), 'spear': ('vigil_maul', 1.75, .42), 'dagger': ('deadly_kris', 1.45, .06), 'fist': ('hurd_smasher', 1.05, .04)}
def _held(p, w, ang, great=False, rim='#ffe0b0', at=(0, 0), halo=None, k=1.0, flip=False):
    n, z, s = (_GREAT if great else _HELD)[w]; t = math.radians(ang); p.lay(model(n, z * k, (at[0] + math.sin(t) * s, at[1] - math.cos(t) * s), ang, flip, rim=rim, shine=.65, light=1.1), halo=halo, halok=.6)

def _heroic(w): p = Pic('#c83814', '#2c0604', seed=180); p.add(slash(FIRE, (.05, -.05), 1.0, 40, 215, .38)); _held(p, w, 42, halo='#ff6020'); p.add(sparks('#ffb060', 18, 4)); return p
def _charge(w):  # (at Cleave's angle, rushing along it: Steve 2026-12-19)
    p = Pic('#d08a1c', '#381a04', seed=181); d = np.array([math.sin(math.radians(-35)), math.cos(math.radians(-35))]); n = np.array([d[1], -d[0]])
    for side, back, L, k in ((0, .1, 1.7, .2), (-.38, -.15, 1.5, .15), (.38, -.15, 1.5, .15), (-.72, .15, 1.2, .1), (.72, .15, 1.2, .1)): h = n * side - d * back; p.add(comet(HOLY, tuple(h), 125, k, L, int(side * 20 + 30), .8, .5))
    _held(p, w, 35, halo='#ffb020'); return p
def _cleave(w): p = Pic('#48a828', '#0a2406', seed=182); p.add(slash(FEL, (0, .28), 1.05, 185, 355, .36, sq=.72)); p.add(slash(FEL, (0, .1), .9, 190, 350, .22, seed=4, sq=.72, k=.7)); _held(p, w, 35, rim='#d0ff90', halo='#60d020'); return p
def _rend(w): p = Pic('#981420', '#1c0206', seed=183); blood(p, splat(5, (.05, .05), -100, 1.1, 60, 170)); _held(p, w, 45, rim='#ff7060', at=(.0, .08), halo='#c01018'); drops(p, [(-.1, -.4, .15), (-.52, -.28, .11), (.22, -.7, .11)]); return p
def _overpower(w): p = Pic('#e08018', '#3c1204', seed=184); p.add(rays('#ffc040', (-.1, .1), 14, k=1.8)); _held(p, w, 26, True, rim='#ffe090', halo='#ffa020'); p.add(star('#fff0c0', (-.42, .55), .5, 1.1)); return p
def _execute(w): p = Pic('#980c10', '#160204', seed=185); blood(p, splat(9, (0, 0), 160, 1.1, 60, 120)); p.add(slash(BLOOD, (0, 0), 1.02, 100, 290, .4)); _held(p, w, 36, True, rim='#ff5040', halo='#e01010'); return p
def _thunderclap(w):
    p = Pic('#2868c8', '#041234', seed=186, glow=(0, -.4)); q = np.hypot(X, (Y + .6) / .34)
    for r, k in ((.45, 1.0), (.95, .9)): p.add(ramp(np.clip(1.15 - np.abs(q - r) * 6 + (fbm(X * 4, Y * 8, 3) - .5) * .7, 0, 1), *STORM) * k)
    _held(p, w, 18, rim='#a0d0ff', at=(-.02, .06), halo='#4090ff', k=.95); p.add(bolt((-.05, -.6), (-.95, .3), '#60a8ff', .035, 6, .5, 3)); p.add(bolt((.05, -.6), (.95, .25), '#60a8ff', .035, 9, .5, 3)); p.add(flare('#90c8ff', (0, -.62), .24, 1.1)); return p
for _w in ('sword', 'axe', 'mace', 'spear', 'dagger', 'fist'):
    for _n, _f in (('heroic', _heroic), ('charge', _charge), ('cleave', _cleave), ('rend', _rend), ('overpower', _overpower), ('execute', _execute), ('thunderclap', _thunderclap)): ICONS[f'{_n}_{_w}'] = (lambda f=_f, w=_w: f(w))


# ---- the later moves that show what's in hand: the Warrior's, the Rogue's, the Paladin's and the Death Knight's, one for each kind their class fights with ----

def _arm(p, w, ang, tip, own={}, great=False, k=1.0, at=(0, 0), flip=False, halo=None, halok=.6, shadow=.55, rim='#ffe0b0', shine=.7, light=1.1, **kw):
    """What's in hand, its top end `tip` from the middle (`at`), so long hafts and short blades strike the same spot. `own`: this move's own model and size for a kind."""
    n, z = own.get(w) or (_GREAT if great else _HELD)[w][:2]; z *= 1 if w in own else k; tip = min(tip, .98) if w in ('axe', 'mace') and w not in own else tip; t = math.radians(ang); s = .93 * z - tip
    l = model(n, z, (at[0] + math.sin(t) * s, at[1] - math.cos(t) * s), ang, flip, rim=rim, shine=shine, light=light, **kw); p.lay(l, halo=halo, halok=halok, shadow=shadow); return l

def _whirlwind(w):
    p = Pic('#3a94c8', '#0a2038', seed=5); p.add(swirl(STORM, arms=2, twist=1.6, R=1.4, k=.55, eye=.01)); p.add(slash(FROST, (0, -.05), .98, 200, 395, .3, tilt=0)); p.add(slash(FROST, (0, -.05), .8, 30, 190, .22, seed=3, k=.8))
    _arm(p, w, 48, 1.02, {'sword': ('moonsteel_broadsword', 1.12)}, k=.88, rim='#a0e8ff', halo='#60c0ff'); return p

def _victoryrush(w):
    p = Pic('#e8921c', '#5a1c04', seed=6, glow=(-.1, .2)); p.add(rays('#ffd060', (0, .1), 16, k=1.3)); g = stuff('#e8b030', .9, 18, 'metal', dark='#5a3006')
    def wreath(q):
        d = None
        for s in (-1, 1):
            for i in range(9):
                a = math.radians(-82 + i * 17); x, y = s * .72 * math.cos(a), .72 * math.sin(a); o = a + 1.95
                for t, L in ((o, .3), (o - 1.0, .3)): u = V(s * math.cos(t), math.sin(t), .25); u /= np.sqrt(u @ u); h = q - V(x, y, 0); k = np.clip(h @ u, 0, L); e = length(h - k[:, None] * u) - .078 * np.sin(np.clip(k / L, 0, 1) * 2.7 + .4); d = e if d is None else np.minimum(d, e)
        return [(d, g)]
    p.lay(solid(wreath, '#fff0b0', zoom=1.0, at=(0, .0)), halo='#ffb030', halok=.6); _arm(p, w, 24, 1.1, {'sword': ('worn_sword', 1.3), 'fist': ('muggs_crosser', .92)}, k=.92, rim='#ffe090', shine=.8, light=1.0, halo='#ffb030', halok=.8); p.add(star('#ffffff', (-.36, .8), .34, 1.1)); p.add(sparks('#ffe080', 20, 3)); return p

def _mortalstrike(w):
    p = Pic('#a01418', '#28040a', seed=7); blood(p, splat(5, (.35, -.35), 150, 1.2, 90, 130)); p.add(slash(BLOOD, (.05, 0), 1.0, 60, 235, .3)); _arm(p, w, 36, 1.05, great=True, rim='#ff6050', shine=.8, light=1.0, halo='#ff2010', halok=.5); drops(p, [(-.62, -.45, .11, 20), (-.35, -.72, .08, 20)]); return p

def _concussionblow(w):
    p = Pic('#e0b030', '#42240a', seed=10, glow=(-.3, .3)); p.add(rays('#fff0a0', (-.35, .3), 18, k=1.5, reach=1.8)); _arm(p, w, 40, .88, {'mace': ('vulmir', 1.75)}, True, 1.1, rim='#ffe8a0', light=1.0); p.add(flare('#ffe070', (-.52, .28), .3, 1.1))
    for x, y, r in ((-.7, .62, .28), (-.2, .78, .2), (-.8, -.1, .2)): p.add(star('#ffe890', (x, y), r))
    return p

def _bladestorm(w):
    p = Pic('#e0581c', '#340c04', seed=11); p.add(swirl(FIRE, arms=3, twist=1.8, R=1.45, k=.8, eye=.1)); z = {'sword': ('merc_sword', .82), 'fist': ('muggs_crosser', .5)}
    for i in range(6): a = i * 60 + 12; _arm(p, w, a - 24, .76, z, k=.58, at=(math.sin(math.radians(-a)) * .52, math.cos(math.radians(-a)) * .52), rim='#ffb060', shine=.8, light=1.0, shadow=.7, flip=w == 'axe', chop=False)
    p.add(flare('#ffb050', (0, 0), .22, 1.2)); return p

def _pummel(w):  # (the other end of it, but for a fist weapon, which has none)
    p = Pic('#e0641c', '#380e04', seed=12, glow=(-.4, .4)); p.add(rays('#ffc070', (-.42, .42), 17, k=1.7)); p.add(flare('#ffd080', (-.5, .5), .42, 1.4)); a = dict(rim='#ffc080', shine=.9, light=1.0, halo='#ff7020', halok=.7)
    if w == 'fist': _arm(p, w, 45, .72, k=1.1, **a)
    else: n, z = {'sword': ('worn_sword', 2.1), 'dagger': ('deadly_kris', 2.1), 'axe': ('arced_war_axe', 2.7), 'mace': ('blackrock_mace', 2.5), 'spear': ('vigil_maul', 2.9)}[w]; d = (.93 * z - .567) * .7071; k = {n_: a[n_] for n_ in ('rim', 'shine')}; p.lay(model(n, z, (d, -d), 225, **k), halo=a['halo'], halok=.7)
    p.add(star('#ffffff', (-.58, .58), .6, 1.0)); p.add(sparks('#ffd080', 28, 5, (-.42, .42), .9)); return p

def _cheapshot(w):  # (one glint, on the edge of what's held: Steve 2026-12-27)
    e = {'axe': (-.75, .13), 'mace': (-.5, .66), 'fist': (-.42, .76)}.get(w, (-.68, .68))
    p = Pic('#a86a1c', '#180c04', seed=49, glow=(.3, -.3)); p.add(rays('#ffb040', e, 13, k=.45)); _arm(p, w, 45, .91, {'dagger': ('toxic_revenger', 1.62), 'sword': ('silverwrought_champion', 1.62)}, k=1.05, rim='#ffd890', rimk=1.6, shine=1.0, light=1.0, halo='#ff9020', halok=.45, shadow=.9); p.add(star('#ffffff', e, .34, 1.0)); return p

def _sinister(w):
    p = Pic('#6a3aa8', '#10061e', seed=50); p.add(slash(SHADOW, (.05, -.05), 1.0, 60, 230, .34)); _arm(p, w, 45, 1.09, {'dagger': ('scalpel', 1.42), 'axe': ('havocs_call', 1.42)}, rim='#d0a0ff', tint='#a8a8c0', tintk=.5, light=1.0, halo='#8040e0', halok=.5); return p

def _bladeflurry(w):
    p = Pic('#c8581c', '#2c0a04', seed=51); p.add(slash(FIRE, (0, -.1), .98, 20, 175, .3, k=.95)); p.add(slash(FIRE, (0, .1), .98, 200, 355, .3, seed=4, k=.95)); z = {'dagger': ('kingsfall', 1.15), 'fist': ('muggs_crosser', .8)}; q = dict(k=.82, rim='#ffc080', light=1.0)
    x, t = (.34, .72) if w == 'fist' else (.1, 1.07); _arm(p, w, 45, t, z, at=(-x, 0), halo='#ff8030', halok=.4, **q); _arm(p, w, -45, t, z, at=(x, 0), flip=True, **q); return p

def _expose(w):
    p = Pic('#b8702c', '#28120a', seed=53); l = solid(cuirass(stuff('#8a94a4', .9, 22, 'metal'), GOLD), '#ffc080', zoom=1.02, at=(.02, .02), tilt=(0, 10)); p.lay(l, halo='#ff9040', halok=.6); rents(p, [((-.42, .62), (.5, -.55), .1, 3)], '#ff8020', '#3a0a02', '#fff0c0', 1.2); p.add(sparks('#ffd080', 20, 4, inner=.1, spread=.8))
    _arm(p, w, 45, .04, {'dagger': ('deadly_kris', .8), 'fist': ('muggs_crosser', .6)}, k=.68, rim='#ffe0b0', light=1.0); return p

def _riposte(w):
    p = Pic('#d0a040', '#2e1c08', seed=54); p.add(rays('#fff0b0', (0, .1), 14, k=1.3)); z = {'dagger': ('elven_magi', 1.3), 'sword': ('worn_sword', 1.3), 'fist': ('muggs_crosser', .85)}; x, t = (.34, .74) if w == 'fist' else (-.06, 1.2)
    for s in (1, -1): _arm(p, w, 45 * s, t, z, k=.9, at=(-x * s, -.1), flip=s < 0, rim='#ffe8a0', light=1.0)
    p.add(flare('#ffe890', (0, .06), .26, 1.4)); p.add(star('#fff8d0', (0, .06), .75, 1.0)); p.add(sparks('#ffe080', 28, 5, (0, .06), .9, inner=.1)); return p

def _eviscerate(w):
    p = Pic('#b81414', '#240306', seed=56); blood(p, splat(8, (.1, -.1), 135, 1.1, 70, 150)); p.add(slash(BLOOD, (.1, .1), 1.0, 110, 285, .36)); _arm(p, w, 30, 1.13, {'dagger': ('gutgore_ripper', 1.45), 'sword': ('merc_sword', 1.4)}, rim='#ff7060', shine=.8, light=1.0, halo='#ff2010', halok=.4); return p

def _envenom(w):
    p = Pic('#3a9a20', '#0a2406', seed=59); p.add(smoke('#80e030', 8, k=.9)); l = _arm(p, w, 45, 1.13, {'dagger': ('toxic_revenger', 1.45)}, rim='#c0ff70', shine=.8, light=1.0, halo='#50c818'); _venom(p, l, 9); drops(p, [(-.35, -.08, .15), (-.62, .22, .1), (-.02, -.42, .12), (-.3, -.62, .09)], '#4cc010', '#e8ffb0'); return p

def _sliceanddice(w):
    p = Pic('#d8a020', '#38200a', seed=62)
    for a, b, h, i in (((-1.0, .62), (.85, .5), .13, 2), ((.85, .55), (-.75, -.5), .15, 5), ((-.8, -.5), (1.0, -.62), .13, 7)): t = tear(a, b, h, i, .04, .08); p.add(ramp(np.clip(t * 1.1, 0, 1), *HOLY) * 1.1 + rgb('#ffb020') * (blur(np.clip(t, 0, 1), .06) * .9)[..., None])
    _arm(p, w, 45, .98, {'dagger': ('kingsfall', 1.25)}, k=.9, rim='#ffe080', shine=.9, light=1.0, halo='#ffc030', halok=.5); return p

def _killingspree(w):
    p = Pic('#c01410', '#1e0204', seed=63); p.add(smoke('#ff3020', 5, k=.5))
    for i, (a, x, y, k) in enumerate(((35, 0, .35, .9), (140, .1, -.1, 1), (80, -.2, 0, .8), (165, 0, -.35, .8), (15, .2, .1, .7))): t = math.radians(a); u = tear((x - math.cos(t) * 1.15, y - math.sin(t) * 1.15), (x + math.cos(t) * 1.15, y + math.sin(t) * 1.15), .07, i, .06, .05); p.add(ramp(np.clip(u, 0, 1), *BLOOD) * 1.3 * k); p.add(rgb('#ff3020') * (blur(np.clip(u, 0, 1), .04) * .9)[..., None])
    for s in (1, -1): _arm(p, w, 32 * s, .93, {'sword': ('silverwrought_champion', 1.0), 'fist': ('muggs_crosser', .78)}, k=.74, at=(-.3 * s, -.2 if w != 'fist' else -.3), flip=s < 0, rim='#ffa090', shine=1, light=1.0, shadow=.7)
    return p

def _sealcommand(w): p = Pic('#d87018', '#380e04', seed=123); r = np.hypot(X, Y); a = np.arctan2(Y, X); p.add(ramp(np.clip(np.exp(-((r - .85) / .035) ** 2) + np.exp(-((r - .64) / .022) ** 2) * .8 + (np.abs(r - .745) < .06) * (noise(a * 8, r * 14, 6) > .5) * .7, 0, 1), *HOLY) * .8); _arm(p, w, 38, .98, {'mace': ('grand_crusader', 1.5)}, rim='#ffd080', shine=.6, light=1.0, halo='#ff9020', halok=.8); p.add(slash(FIRE, (.05, -.05), 1.02, 55, 200, .3, k=.8)); return p
def _reckoning(w):
    p = Pic('#c89838', '#2c1a08', seed=126); p.add(rays('#ffe080', (0, .1), 12, k=1.2))
    for s in (1, -1): _arm(p, w, 45 * s, 1.16, {'sword': ('moonsteel_broadsword', 1.25), 'mace': ('vigil_mace', 1.25)}, k=.88, at=(.06 * s, -.1), flip=s < 0, rim='#ffe090', light=1.0)
    p.lay(model('vigil_heater', .6, (0, -.1), 0, rim='#ffe8a0', shine=.6), shadow=.9, halo='#ffc030', halok=.5); return p
def _divinestorm(w): p = Pic('#c88018', '#301204', seed=130); p.add(swirl(HOLY, (0, 0), 2, 1.5, R=1.5, k=.7, eye=.01)); p.add(slash(HOLY, (0, 0), .98, 100, 260, .22, k=.9)); p.add(slash(HOLY, (0, 0), .98, 280, 440, .22, seed=4, k=.9)); _arm(p, w, 45, 1.1, {'sword': ('icefall', 1.25), 'mace': ('dawnmaul', 1.35)}, True, .85, rim='#fff0a0', light=1.0, halo='#ffb020', halok=.7); return p
def _crusaderstrike(w): p = Pic('#e07c14', '#3c1004', seed=133); p.add(slash(FIRE, (.08, -.08), 1.05, 55, 230, .42)); _arm(p, w, 45, 1.15, {'sword': ('flarethorn', 1.5), 'mace': ('dawnmaul', 1.5)}, rim='#fff0a0', light=1.0, halo='#ffb020', halok=1.0); p.add(star('#fff8d0', (-.5, .5), .62, 1.2)); p.add(sparks('#ffe080', 24, 5)); return p

def _dread(p, w, ang, tip, sword, axe=('gorehowl', 1.5), mace=('infused_warmaul', 1.6), spear=('relentless_edge', 1.75), **kw):
    """The Death Knight's: a runeblade, or something as grim."""
    return _arm(p, w, ang, tip if w == 'sword' else min(tip, 1.0), {'sword': sword, 'axe': axe, 'mace': mace, 'spear': spear}, light=kw.pop('light', 1.0 if w == 'sword' else 1.15), **kw)
def _rimestrike(w): p = Pic('#2a78b8', '#04182c', seed=153); p.add(slash(FROST, (.1, -.1), 1.05, 60, 235, .4)); _dread(p, w, 45, 1.17, ('frostguard', 1.5), rim='#c0f0ff', tint=None if w == 'sword' else '#a0d8ff', tintk=.45, halo='#40b0ff', halok=1.0); p.lay(solid(shards([((-.3, -.95, 0), (-.72, -.3, .2), .1), ((-.05, -1.0, 0), (-.18, -.38, .2), .12), ((-.55, -1, 0), (-.95, -.62, .2), .09)]), '#f0fcff'), halo='#60c0ff', halok=.5); p.add(sparks('#e0f8ff', 24, 4)); return p
def _marrowcleave(w): p = Pic('#a01018', '#1c0206', seed=155); blood(p, splat(16, (0, 0), 135, 1.1, 70, 360)); p.lay(solid(heart(), '#ff8070', zoom=.86, at=(-.06, .02), spin=10, tilt=(0, 14)), halo='#ff1818', halok=.5); _dread(p, w, 45, .97, ('runed_soulblade', 1.35), rim='#ff7060', shine=.8, shadow=.8); drops(p, [(-.35, -.62, .11), (-.05, -.78, .09)]); return p
def _blightstrike(w): p = Pic('#4a9a1c', '#0a2004', seed=156); p.add(smoke('#80d830', 5, k=.9)); p.add(slash(FEL, (.1, -.1), 1.05, 60, 235, .32, k=.85)); _dread(p, w, 45, 1.17, ('apolyon', 1.5), rim='#c0ff60', shine=.6, halo='#60d818', halok=.8); drops(p, [(-.6, -.12, .1), (-.3, -.42, .12)], '#60c010', '#f0ffb0'); return p
def _grimanswer(w):
    p = Pic('#1c8a98', '#041c22', seed=159); p.add(slash(FROST, (0, 0), .98, 20, 200, .24)); _dread(p, w, 45, 1.17, ('scalpel', 1.45), axe=('arced_war_axe', 1.6), rim='#80fff0', tint='#4a9aa0', tintk=.4, halo='#30e0e0', halok=1.1); q = _runes(45, {'sword': (.02, .02), 'axe': (.25, -.08)}.get(w, (.16, -.16))); p.add(rgb('#60fff0') * (q * 1.4 + blur(q, .03) * 1.2)[..., None]); return p
def _gravehunger(w): p = Pic('#a01418', '#1c0206', seed=163); p.add(slash(BLOOD, (.05, 0), 1.02, 50, 235, .4)); _dread(p, w, 38, 1.1 if w == 'sword' else .93, ('runed_soulblade', 1.45), axe=('dark_edge', 1.5), rim='#ff5050', halo='#e01020', halok=.7); blood(p, splat(21, (-.25, .1) if w == 'axe' else (-.12, -.2), -100, .9 if w == 'axe' else .8, 60, 120) * .95); drops(p, [(-.62, -.4, .12), (-.3, -.62, .15), (.02, -.76, .09)]); return p
def _runebreaker(w):
    p = Pic('#1c88a8', '#041a26', seed=167); p.add(rays('#70e0ff', (-.05, .1), 14, k=1.0))
    for s in (1, -1): _dread(p, w, 45 * s, 1.07, ('gressil', 1.3), ('arced_war_axe', 1.25), ('infused_warmaul', 1.3), ('relentless_edge', 1.35), at=(-.06 * s, -.06), flip=s < 0, rim='#80f0ff', tint='#6090a8', tintk=.5, halo='#30b0e0' if s > 0 else None)
    p.add(star('#e0fcff', (0, .02), .8, 1.3)); p.add(flare('#60e0ff', (0, .02), .24, 1.2)); p.add(sparks('#a0f0ff', 24, 4, inner=.1)); return p

for _ws, _fs in ((('sword', 'axe', 'mace', 'spear', 'dagger', 'fist'), (_whirlwind, _victoryrush, _mortalstrike, _concussionblow, _bladestorm, _pummel)),
                 (('dagger', 'sword', 'axe', 'mace', 'fist'), (_cheapshot, _sinister, _bladeflurry, _expose, _riposte, _eviscerate, _envenom, _sliceanddice, _killingspree)),
                 (('sword', 'axe', 'mace', 'spear'), (_sealcommand, _reckoning, _divinestorm, _crusaderstrike, _rimestrike, _marrowcleave, _blightstrike, _grimanswer, _gravehunger, _runebreaker))):
    for _f in _fs:
        for _w in _ws: ICONS[f'{_f.__name__[1:]}_{_w}'] = (lambda f=_f, w=_w: f(w))
