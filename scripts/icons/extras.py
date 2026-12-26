"""The icons that aren't a button's: each talent that has no ability of its own to show, the pets, and grey loot.

A talent is a row: a shape (below) in the colours of what it's about. `=name` is that ability's own picture, for a
talent that betters it. paint.py paints them."""
import abilities
from abilities import *
from abilities import _marks, _totem

#        ground, its dark, light, rim, halo
P = {
    'red': ('#c82818', '#260404', BLOOD, '#ff9070', '#ff3010'), 'fire': ('#d86014', '#320a02', FIRE, '#ffc060', '#ff8010'), 'gold': ('#d09020', '#34180a', HOLY, '#ffe8a0', '#ffb820'),
    'green': ('#3c9a28', '#0a2206', NATURE, '#b0ffa0', '#40d040'), 'fel': ('#48a81c', '#0a2404', FEL, '#c0ff60', '#60e010'), 'frost': ('#2c84c4', '#061c38', FROST, '#c0f0ff', '#50b8ff'),
    'storm': ('#2c58c8', '#061034', STORM, '#b0d0ff', '#4080ff'), 'arcane': ('#8038c8', '#180634', ARCANE, '#e8b0ff', '#a850ff'), 'shadow': ('#6424a8', '#10042a', SHADOW, '#d8a0ff', '#8030e0'),
    'steel': ('#6a84a0', '#121a24', STORM, '#d8ecff', '#80a8d0'), 'earth': ('#96703c', '#20140a', HOLY, '#ffe0a8', '#c09040'), 'rot': ('#74841c', '#181c04', ROT, '#e0f870', '#a0c020'),
    'pink': ('#c84870', '#300818', BLOOD, '#ffc0d0', '#ff5080'),
}
_n = [0]  # (which row this is, so no two are strewn alike)
def pic(c, **k): h, d, r, rim, halo = P[c]; return Pic(h, d, seed=300 + _n[0], **k), r, rim, halo


def shield(c, m='vigil_heater', tint=None, z=.96):
    p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 14, k=1.1)); p.lay(model(m, z, (0, 0), 10, rim=rim, tint=tint or halo, tintk=.45 if tint else .25, shine=.6), halo=halo, halok=.9); p.add(star('#ffffff', (-.42, .46), .36, .9)); return p
def ward(c, m='highguard_heater'):
    p, r, rim, halo = pic(c); p.lay(model(m, .7, (0, -.02), 6, rim=rim, tint=halo, tintk=.55, shine=.6), halo=halo, halok=.6); q = np.hypot(X, Y); p.add(ramp(np.clip(np.exp(-((q - .86) / .04) ** 2) + np.clip(1 - np.abs(q - .8) / .3, 0, 1) ** 2 * (q < .86) * fbm(X * 3, Y * 3, 4), 0, 1), *r)); p.add(star('#ffffff', (-.58, .58), .34, .9)); return p
def chestplate(c, m=STEEL):
    p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 14, k=.9)); p.lay(solid(cuirass(m), rim, zoom=.96, at=(0, .0), tilt=(0, 18)), halo=halo, halok=.8); return p
def helmheart(c):
    p, r, rim, halo = pic(c); p.lay(model('vigil_heater', 1.0, (0, 0), 0, rim=rim, tint='#5a6478', tintk=.7, light=.8)); p.lay(solid(heart(), '#ffb090', zoom=.52, at=(0, .04), spin=8, tilt=(0, 14)), halo=halo, halok=1.2); return p
def pulse(c, col='#b0141c'):
    p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 14, k=1.3)); p.lay(solid(heart(stuff(col, .8, 18, 'brush')), rim, zoom=.9, at=(0, 0), spin=10, tilt=(0, 14)), halo=halo, halok=1.2); p.add(sparks(rim, 18, 4)); return p
def hit(c, w, z=1.35, at=(.1, -.14), ang=45, tint=None):  # (a blow, and where it lands)
    p, r, rim, halo = pic(c); p.add(slash(r, (.05, -.05), 1.02, 50, 225, .32)); p.lay(model(w, z, at, ang, rim=rim, shine=.7, tint=tint, tintk=.4), halo=halo, halok=.7); p.add(star('#ffffff', (-.52, .52), .52, 1.1)); p.add(sparks(rim, 16, 4)); return p
def wound(c, w, z=1.4, at=(.14, -.18), ang=45):
    p, r, rim, halo = pic(c); blood(p, splat(5 + _n[0], (-.05, .05), 135, 1.0, 60, 200)); p.lay(model(w, z, at, ang, rim=rim, shine=.7), halo=halo, halok=.6); drops(p, [(-.34, -.36, .13), (-.06, -.62, .1)]); return p
def poised(c, w, z=1.35, at=(.08, -.1), ang=45, tint=None):
    p, r, rim, halo = pic(c); p.add(rays(halo, (-.1, .1), 14, k=1.4)); p.lay(model(w, z, at, ang, rim=rim, shine=.7, tint=tint, tintk=.45), halo=halo, halok=1.0); p.add(sparks(rim, 14, 4)); return p
def crossed(c, a, b=None, z=1.3):
    p, r, rim, halo = pic(c); p.add(rays(halo, (0, .05), 14, k=1.0)); p.lay(model(b or a, z, (.06, -.1), 45, rim=rim, shine=.7)); p.lay(model(a, z, (-.06, -.1), -45, True, rim=rim, shine=.7), halo=halo, halok=.4); p.add(star('#ffffff', (0, .04), .42, 1.0)); return p
def fan(c, w, z=1.15):  # (one blade in three places at once)
    p, r, rim, halo = pic(c); p.add(swirl(r, arms=2, twist=1.6, R=1.4, k=.4, eye=.01))
    for a, k in ((78, .35), (45 + 16, .6), (42, 1)): l = model(w, z, (math.sin(math.radians(a)) * .22, -math.cos(math.radians(a)) * .22 - .02), a, rim=rim, shine=.7); (p.lay(l, halo=halo, halok=.7) if k == 1 else p.add(l.col * k * (rgb(halo) + .3)))
    return p
def rage(c, m=SKIN, cuff=LEATHER):
    p, r, rim, halo = pic(c); p.add(fire(r, h=2.1, w=1.1, seed=_n[0], k=.8)); p.lay(solid(fist(m, cuff), rim, zoom=.82, at=(.02, -.04), spin=10, tilt=(-12, -20)), halo=halo, halok=1.0); p.add(sparks(rim, 18, 4)); return p
def blaze(c, w=1.1): p, r, rim, halo = pic(c); p.add(fire(r, h=2.1, w=w, seed=_n[0], k=1.1, lick=1.2)); p.add(fire(r, at=(0, -1.0), h=1.2, w=w * .7, seed=_n[0] + 9, k=.7)); p.add(sparks(rim, 26, 4)); return p
def deathshead(c, m=None, eyes='#ff5030', jaw=.12, z=.84):
    p, r, rim, halo = pic(c); p.add(fire(r, h=2.0, w=1.1, seed=_n[0], k=.7)); p.lay(solid(skull(stuff(m or '#c0b0a0', .4, 16, 'bone', dark='#20140c'), jaw, eyes), rim, zoom=z, at=(0, .06), tilt=(4, 18), spin=8), halo=halo, halok=.9); return p
def ghostly(c, f=None, z=.9, at=(-.05, .06), k=1.0, drift=(.35, -.25), **t): p, r, rim, halo = pic(c); p.add(swirl(r, arms=3, twist=1.8, R=1.4, k=.4, eye=.01)); l = solid(f or skull(), zoom=z, at=at, tilt=(2, 22), spin=8); p.dim(blur(l.a, .03), .6); p.add(spirit(l, r, 5, 2.5, .8, drift, k)); return p
def orb(c, n=0):
    p, r, rim, halo = pic(c); q = np.hypot(X, Y) / .62; s = np.sqrt(np.clip(1 - q * q, 0, 1)); u, v = X / .62 / (1 + s) * 2, Y / .62 / (1 + s) * 2; e = fbm(u * 1.8 + 3, v * 1.8 + n, 7); e = np.abs(e - .5) * 2; body = np.clip(1.0 - e * 2.2 + (1 - s) * .55, 0, 1) * smooth(1, .96, q); p.dim(smooth(1.02, .97, q), .9); p.add(ramp(np.clip(body * 1.05, 0, 1), *r)); p.add(rgb(halo) * (np.exp(-np.clip(q - 1, 0, 9) * 3) * (q >= .97) * .9)[..., None]); p.add(rgb('#ffffff') * np.exp(-(((X + .24) / .13) ** 2 + ((Y - .3) / .09) ** 2))[..., None] * .8); p.add(sparks(rim, 20, 4, inner=.6)); return p
def vortex(c, arms=3): p, r, rim, halo = pic(c); p.add(swirl(r, arms=arms, twist=2.0, R=1.35, k=1.1, eye=.02)); p.add(flare(halo, (0, 0), .22, 1.2)); p.add(star('#ffffff', (0, 0), .6, .9)); p.add(sparks(rim, 24, 4)); return p
def beacon(c): p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 18, k=1.7)); p.add(flare(halo, (0, 0), .34, 1.3)); p.add(star('#ffffff', (0, 0), 1.0, 1.2)); p.add(sparks(rim, 24, 5)); return p
def mind(c, body='#c87a3a'):  # (someone deep in thought, light at the brow)
    p, r, rim, halo = pic(c); p.add(rays(halo, (0, .3), 16, k=1.3)); m = stuff(body, .4, 14, 'brush')
    def bust(q): d = join(ball(q, (0, .28, 0), (.36, .47, .42)), ball(q, (0, .02, .1), (.27, .3, .33)), .12); d = join(d, rod(q, (0, .22, .42), (0, .06, .5), .05, .08), .06); d = cut(d, ball(q, (-.15, .22, .52), (.12, .035, .16)), .05); d = cut(d, ball(q, (.15, .22, .52), (.12, .035, .16)), .05); d = join(d, rod(q, (0, -.1, -.05), (0, -.5, -.08), .2), .08); d = join(d, np.minimum(rod(q, (0, -.5, -.1), (-.62, -.78, -.1), .16, .3), rod(q, (0, -.5, -.1), (.62, -.78, -.1), .16, .3)), .1); return [(join(d, ball(q, (0, -.95, -.05), (.62, .4, .3)), .1), m)]
    p.lay(solid(bust, rim, zoom=1.0, at=(0, -.06), tilt=(6, 24), rimk=2.4), halo=halo, halok=1.0); p.add(flare(halo, (-.1, .36), .14, 1.2)); p.add(star('#ffffff', (-.1, .36), .5, 1.1)); return p
def palm(c, m=SKIN, cuff=LEATHER, **k): p, r, rim, halo = pic(c); p.lay(solid(hand(m, 1.15, .2, cuff=cuff, **k), rim, zoom=.88, at=(.1, -.26), spin=16), halo=halo, halok=.8); p.add(swirl(r, (0, -.14), 2, 1.8, R=.6, k=.7, eye=.02)); p.add(flare(halo, (.0, -.14), .2, 1.1)); p.add(star('#ffffff', (.0, -.14), .5, .9)); return p
def grasp(c, m='#8a7a90'): p, r, rim, halo = pic(c); p.add(swirl(r, arms=3, twist=1.8, R=1.4, k=.6, eye=.01)); p.lay(solid(hand(stuff(m, .4, 14, dark='#181020'), 1.1, .7, .8, claws=stuff('#e0d0c0', .7, 20, 'bone')), rim, zoom=.98, at=(.08, -.2), spin=16, tilt=(-12, -10)), halo=halo, halok=.8); return p
def crystals(c, burst=False):
    p, r, rim, halo = pic(c); m = stuff(halo, 1.2, 40, 'ice', glow=.2); g = np.random.default_rng(_n[0]); s = []
    if burst: s = [((math.cos(a) * .3, math.sin(a) * .3, .1), (math.cos(a) * L, math.sin(a) * L, .2), w) for a, L, w in [(i / 11 * math.tau + g.uniform(-.15, .15), g.uniform(.6, 1.0), g.uniform(.09, .16)) for i in range(11)]]; p.add(rays(halo, (0, 0), 14, k=1.3))
    else: s = [((x, -1.15, 0), (x * 1.5, h, .2), w) for x, h, w in ((-.4, .25, .19), (0, .8, .25), (.38, .4, .2), (-.66, -.3, .15), (.66, -.2, .16))]
    p.lay(solid(shards(s, m), rim), halo=halo, halok=1.0); (p.add(flare(halo, (0, 0), .26, 1.5)) if burst else p.add(star('#ffffff', (.0, .6), .4, .9))); p.add(sparks(rim, 20, 4)); return p
def beast(c, n, z=1.2, at=(.08, -.02), tint=None, tk=.5, glow=.7, flames=True, eye=None):
    p, r, rim, halo = pic(c); p.add(fire(r, h=2.0, w=1.2, seed=_n[0], k=.6) if flames else rays(halo, (0, 0), 14, k=.9)); p.lay(model(n, z, at, rim=rim, tint=tint, tintk=tk, light=1.35, sat=1.1), halo=halo, halok=glow)
    if eye: p.add(flare(halo, eye, .06, 1.4))
    return p
def ring(c, w=None):
    p, r, rim, halo = pic(c, glow=(0, -.4)); q = np.hypot(X, (Y + .45) / .4)
    for R, k in ((.4, 1.0), (.72, .95), (1.04, .7)): p.add(ramp(np.clip(1.15 - np.abs(q - R) * 7 + (fbm(X * 4, Y * 8, 3) - .5) * .8, 0, 1), *r) * k)
    if w: p.lay(model(w, 1.25, (.0, .1), 8, rim=rim, shine=.6), halo=halo, halok=.7)
    p.add(flare(halo, (0, -.45), .26, 1.2)); p.add(sparks(rim, 20, 4, (0, -.3))); return p
def bolts(c, col='#5a98ff', n=3): p, r, rim, halo = pic(c); [p.add(bolt((-1.0 + i * .5, 1.05), (-.35 + i * .45, -.95), col, .042 - .008 * abs(i - 1), 60 + i + _n[0], .5, 3)) for i in range(n)]; p.add(smoke(halo, 5, (0, .7), 1.0, k=.7)); return p
def arrows(c, n=3, blood_=False):
    p, r, rim, halo = pic(c); p.add(comet(r, (-.3, .3), 135, .5, 1.9, 5, .6))
    if blood_: blood(p, splat(7, (-.3, .3), 135, .9, 50, 160))
    for i in range(n): k = (i - (n - 1) / 2); p.lay(solid(arrow(big=1.2), rim, zoom=.86, at=(k * .3, k * .3), spin=45 + k * -9), halo=halo if i == n - 1 else None, halok=.6)
    return p
def target(c):
    p, r, rim, halo = pic(c); q = np.hypot(X + .1, Y - .1); e = sum(np.exp(-((q - R) / .03) ** 2) for R in (.3, .62)) + np.exp(-(np.minimum(np.abs(X + .1), np.abs(Y - .1)) / .02) ** 2) * (q > .2) * (q < .9); p.add(ramp(np.clip(e, 0, 1), *r)); p.lay(solid(arrow(big=1.3), rim, zoom=.95, at=(.34, -.34), spin=45), halo=halo, halok=.6); p.add(star('#ffffff', (-.12, .12), .5, 1.1)); return p
def stride(c): p, r, rim, halo = pic(c); p.add(slash(r, (.5, -.1), 1.2, 120, 235, .4, k=.6)); p.lay(solid(boot(), rim, zoom=.9, at=(.06, 0), spin=12), halo=halo, halok=.7); [p.add(ramp(np.clip(1 - np.abs(Y - y - .04 * np.sin(X * 5)) / (.07 * smooth(-.1, 1, X) + .001), 0, 1) * .85, *r)) for y in (.45, .12, -.3)]; return p
def strike(c, spin=-135): p, r, rim, halo = pic(c); p.add(slash(r, (.3, -.3), 1.2, 75, 200, .3)); p.lay(solid(paw(), rim, zoom=.84, at=(.24, -.22), spin=spin, tilt=(8, 14)), halo=halo, halok=.7); return p
def claws(c, n=3): p, r, rim, halo = pic(c); p.add(rays(halo, (-.3, .3), 12, k=.8)); p.lay(solid(talons(n), rim, zoom=.95, at=(.1, -.12), spin=-96), halo=halo, halok=.7); return p
def slashes(c, hot): p, r, rim, halo = pic(c); _marks(p, (-.5, -.05, .4), hot, w=.12, lean=.7); p.add(sparks(rim, 24, 4)); return p
def wings(c, m='#f8dc98', dark='#a05a14', core=None):
    p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 16, k=1.2)); p.lay(solid(feathers(stuff(m, .5, 14, 'brush', dark=dark, edge=.9), (-1, 1), 8, long=1.3), rim, zoom=.86, at=(0, -.02)), halo=halo, halok=.9); (p.lay(solid(core, rim, zoom=.5, at=(0, 0), tilt=(0, 14)), halo=halo, halok=1.0) if core else p.add(star('#ffffff', (0, -.1), .7, 1.1))); return p
def web(c): p, r, rim, halo = pic(c); a = np.arctan2(Y, X); q = np.hypot(X, Y); s = 9; f = np.abs((a / math.tau * s) % 1 - .5) * 2; d = np.minimum((1 - f) * q * math.pi / s, np.abs(((q * (1 + .16 * f ** 2)) * 4.4) % 1 - .5) / 4.4 * 1.0 + .0); p.add(ramp(np.clip(1.1 - d / .035, 0, 1) * .9, *r)); p.lay(model('spider', .62, (.02, 0), rim=rim, light=1.2), halo=halo, halok=.7); return p
def jaws(c): p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 12, k=.8)); p.lay(solid(maw(DARKSTEEL, STEEL, 1.05), rim, zoom=.98, spin=6), halo=halo, halok=.7); p.add(flare(halo, (0, 0), .22, 1.0)); return p
def bound(c, core=None): p, r, rim, halo = pic(c); (p.lay(solid(core, rim, zoom=.8, at=(0, .02), spin=8, tilt=(0, 16)), halo=halo, halok=.8) if core else p.add(flare(halo, (0, 0), .4, 1.0))); p.lay(solid(also(chain([(-1.2, .75), (0, .02), (1.2, -.75)], DARKSTEEL, .27, .068), chain([(-1.2, -.6), (0, -.04), (1.2, .7)], DARKSTEEL, .27, .068)), rim, at=(0, 0)), shadow=.9); return p
def pelt(c): p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 14, k=1.1)); p.lay(solid(_hide, rim, zoom=1.05, tilt=(0, 14)), halo=halo, halok=.8); return p
def tide(c):
    p, r, rim, halo = pic(c)
    for o, k in ((0, 1.0), (.3, .8), (.56, .6)): p.add(slash(r, (.35, -.75), 1.5 - o, 70, 190, .4, seed=int(o * 40) + 2, k=.9 * k))
    drops(p, [(.38, -.2, .2), (.66, .3, .12), (.0, -.6, .12)], '#40b0f0', '#ffffff'); return p
def leafed(c, core=None): p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 14, k=1.0)); p.lay(solid(leaf(stuff('#5ab030', .4, 14, 'brush', dark='#123008')), rim, zoom=.98, spin=38), halo=halo, halok=.8); p.add(star('#ffffff', (-.3, .3), .5, 1.0)); p.add(sparks(rim, 22, 4)); return p
def leaf(m):
    def f(q): x, y, z = q.T; w = .46 * np.clip(1 - ((y - .02) / .86) ** 2, 0, 1) ** .7 * (1 - .25 * y); b = np.abs(x) - w; d = np.maximum(b * .7, np.abs(z - .22 * (1 - (x / .5) ** 2) + .03 * np.abs(np.sin((y - np.abs(x) * .9) * 11))) - .05); return [(np.minimum(d * .6, horn(q, [(0, -1.15, .1), (.02, -.6, .24), (0, .75, .25)], .06, .012, 8)), m)]
    return f
def imp(c): return beast(c, 'imp', 1.18, (.04, .02), '#c0401c', .55)
def demonform(c): return beast(c, 'hornskull', 1.15, (0, 0), '#5a2a70', .55, eye=None)
def rain(c, n=7):
    p, r, rim, halo = pic(c); g = np.random.default_rng(_n[0])
    for i in range(n): x = -1 + 2 * (i + .5) / n; y = g.uniform(-.5, .7); p.add(comet(r, (x - .1, y), 238, g.uniform(.13, .24), 1.2, i + 3, 1.0))
    return p
def same(name): return abilities.ICONS[name]


# ---- the talents, class by class ----

TALENTS = {
    'knight': dict(
        cruelty=lambda: hit('red', 'havocs_call', 1.45), toughness=lambda: chestplate('steel'), flurry=lambda: fan('fire', 'moonsteel_broadsword'), shieldMastery=lambda: shield('steel'), impCharge='=charge_sword', cleave='=cleave_axe',
        bloodCraze=lambda: pulse('red'), impale=lambda: wound('red', 'relentless_edge', 1.7, (.3, -.34)), unbridled=lambda: blaze('red'), shockwave=lambda: ring('earth', 'volcanic_hammer'), sweep=lambda: slashes('fire', '#ff7a18'), battleFury=lambda: rage('red'),
        executioner=lambda: crossed('gold', 'arced_war_axe', 'moonsteel_broadsword', 1.4), unbreakable=lambda: helmheart('gold')),
    'archer': dict(
        unleashedFury=lambda: beast('red', 'wolf', 1.15, tint='#a02818', tk=.5), toughness=lambda: beast('green', 'bear', 1.15, flames=False), lethalShots=lambda: target('red'), enduranceTraining=lambda: beast('green', 'wolf', 1.15), impMultishot='=multishot',
        serpentSwift='=sting', entrapment=lambda: web('green'), mortalShots=lambda: arrows('red', 1, True), evasion=lambda: crossed('storm', 'merc_sword'), invigoration=lambda: strike('green'), trapMastery=lambda: jaws('frost'), marksman=lambda: arrows('gold'),
        survivalInstincts=lambda: beast('gold', 'raptor', 1.12, flames=False)),
    'mage': dict(
        arcaneFocus=lambda: beacon('arcane'), impFrostbolt='=frostbolt', netherwind=lambda: vortex('storm'), frostWarding=lambda: ward('frost'), criticalMass=lambda: orb('fire'), impMissiles='=missiles', frostbite=lambda: palm('frost', stuff('#7ab0d8', .8, 24, 'ice', dark='#143050')),
        burningSoul=lambda: ghostly('fire', drift=(.1, .5)), meditation=lambda: mind('arcane', '#a070c0'), iceShards=lambda: crystals('frost'), arcaneInstability=lambda: orb('arcane', 4), firePower=lambda: blaze('fire'), arcaneShielding=lambda: ward('arcane'),
        shatter=lambda: crystals('frost', True), arcanePower=lambda: rage('arcane', stuff('#b080d0', .4, 14), GOLD)),
    'rogue': dict(
        malice=lambda: deathshead('red'), fleet=lambda: stride('gold'), lightningReflexes=lambda: poised('gold', 'kingsfall'), deflection=lambda: crossed('storm', 'scalpel', z=1.2), relentless=lambda: fan('red', 'kingsfall'), impBladeFlurry='=bladeflurry',
        impCheapShot='=cheapshot', lethality=lambda: wound('red', 'gutgore_ripper', 1.3), vigor=lambda: rage('gold'), combatPotency=lambda: hit('gold', 'shard_virtuous'), kidneyShot=lambda: palm('red', DARKSTEEL), bloodSpatter=lambda: wound('red', 'deadly_kris', 1.3), aggression=lambda: hit('fire', 'viskag'),
        endurance=lambda: ghostly('shadow')),
    'priest': dict(
        holySpec=lambda: beacon('gold'), toughness=lambda: palm('gold', cuff=GOLD), divineFury=lambda: blaze('gold'), impShield='=pwshield', darkness=lambda: orb('shadow'), impHolyNova=lambda: ward('gold'), mentalAgility=lambda: mind('gold'),
        shadowPower=lambda: deathshead('shadow', '#7a5a98', '#ff80ff'), meditation2=lambda: mind('frost', '#7090b8'), vampiric=lambda: pulse('shadow', '#7a1450'), enlightenment=lambda: wings('gold'), shadowForm=lambda: ghostly('shadow', _figure, .98, (0, -.02)), forceOfWill=lambda: ward('shadow'), rapture=lambda: vortex('gold')),
    'warlock': dict(
        demonicEmbrace=lambda: grasp('fel'), devastation=lambda: orb('fire', 2), impImp=lambda: imp('red'), siphonLife=lambda: pulse('fel', '#7a1420'), impRainOfFire=lambda: rain('fire'), felStamina=lambda: beast('fel', 'felhound_jaws', 1.05), shadowMastery=lambda: orb('shadow', 3),
        ruin=lambda: deathshead('fire', '#3a2018', '#ffb030'), grimReach=lambda: grasp('shadow'), soulHarvest='=drainsoul', cataclysm=lambda: vortex('fel'), eradication=lambda: ghostly('shadow', drift=(.5, -.4)), shadowAndFlame=lambda: _twofires(), demonicPact=lambda: beast('shadow', 'voidwalker', 1.1), demonicEmpower=lambda: demonform('fel')),
    'paladin': dict(
        toughness=lambda: chestplate('gold'), conviction=lambda: hit('gold', 'flarethorn', 1.4), redoubt=lambda: shield('gold', 'highguard_heater'), impSealCommand='=sealcommand', benediction=lambda: beacon('gold'), guardiansFavor=lambda: palm('gold', cuff=STEEL), vengeance=lambda: rage('gold', SKIN, STEEL),
        righteous=lambda: ring('gold', 'vigil_mace'), fanaticism=lambda: fan('gold', 'silverwrought_champion'), divineStrength=lambda: mind('gold', '#d09048'), holyShield=lambda: ward('gold', 'vigil_heater'), twoHandSpec=lambda: poised('fire', 'dawnmaul', 1.5, (.2, -.28), 40), devotion=lambda: wings('gold', core=cuirass())),
    'shaman': dict(
        thundering=lambda: hit('storm', 'infused_warmaul', 1.55, (.26, -.34), 40), toughness=lambda: mind('frost', '#8a9a70'), anticipation=lambda: stride('storm'), impChain='=chainlightning', shFlurry=lambda: fan('storm', 'arced_war_axe', 1.3), tidalFocus=lambda: tide('frost'), elementalFury=lambda: orb('fire', 6),
        reverberation=lambda: ring('storm'), earthsGrasp=lambda: palm('earth', STONE, None), callOfThunder=lambda: bolts('storm'), unleashedRage=lambda: rage('storm', stuff('#6a8a50', .4, 14)), ancestral=lambda: leafed('green'), manaTide=lambda: _tidetotem()),
    'druid': dict(
        fleet=lambda: beast('gold', 'tiger', 1.05, (0, 0), flames=False), sharpenedClaws=lambda: claws('red'), thickHide=lambda: pelt('gold'), feralInstinct=lambda: beast('green', 'tiger', 1.05, (0, 0), '#30284a', .65), bloodFrenzy=lambda: slashes('red', '#ff3418'), impSwipe='=swipe', feralCharge='=wildcharge',
        primalFury=lambda: beast('fire', 'bear', 1.15), brutalImpact=lambda: strike('gold'), predatory=lambda: jawsof('red'), furor=lambda: strike('red'), naturesGrace=lambda: leafed('green'), heartOfTheWild=lambda: pulse('green', '#a83018'), survivalOfFittest=lambda: beast('earth', 'lion', 1.1, (0, 0), flames=False)),
    'dreadknight': dict(
        deepMarrow=lambda: chestplate('shadow', DARKSTEEL), redThirst=lambda: _bloodfall(), keenEdge=lambda: hit('red', 'runed_soulblade'), tightLeash=lambda: beast('shadow', 'ghoul', 1.1, (0, 0)), wideReach=lambda: wound('red', 'gorehowl', 1.55, (.24, -.3)), coldHaste=lambda: claws('frost'), longArm=lambda: bound('shadow', fist(stuff('#7a6a90', .4, 14), DARKSTEEL)),
        cruelWinter=lambda: deathshead('frost', '#a0c0d8', '#60d0ff'), gatheringDread=lambda: ghostly('frost'), parrying=lambda: crossed('frost', 'frostguard', z=1.2), unbowed=lambda: chestplate('frost', DARKSTEEL), masterOfArms=lambda: poised('frost', 'lich_blade'), stitchedHide=lambda: beast('rot', 'ghoul', 1.1, (0, 0), '#8a9a40', .5)),
}

def jawsof(c): p, r, rim, halo = pic(c); p.add(rays(halo, (0, 0), 12, k=.9)); p.lay(solid(maw(), rim, zoom=.95, spin=8, tilt=(4, 14)), halo=halo, halok=.6); return p
def _figure(q): d = join(ball(q, (0, .56, 0), .22), rod(q, (0, .22, 0), (0, -.6, 0), .3, .24), .1); d = join(d, rod(q, (-.26, .2, 0), (-.62, -.3, .15), .12, .08), .06); return [(join(d, rod(q, (.26, .2, 0), (.62, -.3, .15), .12, .08), .06), BONE), (np.minimum(ball(q, (-.09, .58, .2), .045), ball(q, (.09, .58, .2), .045)), stuff('#ffffff', 0, 8, 'none', glow=4))]
def _twofires(): p, *_ = pic('shadow'); m = smooth(-.12, .12, X + .25 * Y + .16 * np.sin(Y * 5))[..., None]; p.add(fire(SHADOW, h=2.1, w=1.1, seed=4, k=1.1) * (1 - m) + fire(FIRE, h=2.1, w=1.1, seed=8, k=1.1) * m); p.add(flare('#ffb0d0', (0, -.2), .2, .7)); p.add(sparks('#ffc0a0', 24, 4)); return p
def _tidetotem(): p, *_ = pic('frost'); p.add(swirl(FROST, (0, .1), 3, 1.8, R=1.4, k=.8, eye=.01)); _totem(p, '#3060b0', '#80d0ff', at=(0, .02), k=.65); drops(p, [(-.66, .3, .13), (.68, .1, .11), (-.6, -.4, .1)], '#40a0f0', '#ffffff'); return p
def _bloodfall(): p, *_ = pic('red'); blood(p, splat(23, (0, .1), 90, 1.0, 40, 360)); drops(p, [(-.02, -.1, .42)]); return p


# ---- the pets, by family (PET_FAMILIES, tuning.ts) ----

def _pet(n, c, z=1.1, at=(0, 0), **k): return lambda: beast(c, n, z, at, flames=False, glow=.5, **k)
PETS = dict(wolf=_pet('wolf', 'steel', 1.12, (.08, -.02)), bear=_pet('bear', 'earth', 1.1, (.12, -.04)), cat=_pet('tiger', 'green', 1.05), boar=_pet('boar', 'earth', 1.1, (.04, -.02)), raptor=_pet('raptor', 'green', 1.1, (.06, 0)), spider=_pet('spider', 'shadow', 1.02), crab=_pet('crab', 'frost', 1.05),
    bat=_pet('bat', 'red', 1.05), imp=_pet('imp', 'fire', 1.15, (.04, .02), tint='#c0401c', tk=.55), voidwalker=_pet('voidwalker', 'shadow', 1.1), searing=lambda: abilities.ICONS['searing'](), succubus=_pet('succubus', 'pink', 1.15), felhound=_pet('felhound', 'fel', 1.1), thrall=_pet('ghoul', 'steel', 1.1))


# ---- grey loot (JUNK, tuning.ts): dull things, plainly lit ----

DULL = '#8a8880'
def _junk(f, z=.92, spin=0, tilt=(0, 14), at=(0, 0), hot='#5c5852', dark='#141312'): return lambda: (lambda p: (p.lay(solid(f, '#d8d0c0', zoom=z, at=at, spin=spin, tilt=tilt), shadow=.9, halo=DULL, halok=.35), p)[1])(Pic(hot, dark, seed=900 + int(z * 100) + spin))
_J = lambda c, s=.3, g='brush', **k: stuff(c, s, 14, g, **k)
def _fang(q): return [(horn(q, [(.34, .82, 0), (.42, .2, .1), (.12, -.4, .16), (-.4, -.86, .1)], .27, .01, 10, power=.8), _J('#d8ccac', .7, 'bone', dark='#5a4a30')), (ball(q, (.33, .84, 0), (.3, .17, .28)), _J('#8a4a40', .5))]
def _hide(q):
    x, y, z = q.T; a = np.arctan2(y, x); R = .66 + .1 * np.cos(a * 4 + .8) + .09 * np.sin(a * 7) + .06 * np.sin(a * 13 + 1); d = np.maximum((np.hypot(x, y * .86) - R) * .6, np.abs(z - .12 * np.sin(x * 4 + y * 2) - .06 * np.sin(y * 7)) - .06); return [(d * .7, _J('#8a6038', .1, 'fur', dark='#2a180c'))]
def _claw3(q): return [(np.minimum.reduce([horn(q, [(x, -.7, 0), (x - .1, -.1, .3), (x - .34, .4, .2), (x - .5, .78, -.05)], .17, .008, 9, power=.8) for x in (-.24, .2, .64)]), _J('#4a4238', .8, 'bone', dark='#14100c')), (join(ball(q, (.2, -.78, 0), (.68, .2, .24)), ball(q, (.2, -.9, 0), (.4, .2, .24)), .1), _J('#7a5236', .1, 'fur'))]
def _feather(q): x, y, z = q.T; w = .3 * np.clip(1 - ((y - .1) / .84) ** 2, 0, 1) ** .55; n = .03 * np.sin((y + np.abs(x) * 1.2) * 34); d = np.maximum((np.abs(x) - w - n) * .6, np.abs(z - .1 * (1 - (x / .3) ** 2) + n * .4) - .035); return [(d * .6, _J('#b8b0a4', .2, dark='#4a443c')), (horn(q, [(0, -1.05, .12), (0, 0, .15), (0, .8, .12)], .045, .012, 8), _J('#e0d8c4', .4))]
def _shell(q):
    x, y, z = q.T; a = np.arctan2(x, y + .75); R = np.hypot(x, y + .75); d = ball(q, (0, -.02, -.2), (.86, .8, .48)) - .035 * np.cos(a * 22) * smooth(.2, .8, R); return [(np.maximum(d, -(y + .72)) * .7, _J('#b89880', .5, dark='#4a2c22')), (join(ball(q, (0, -.7, .05), (.2, .15, .16)), box(q, (0, -.74, 0), (.28, .07, .1), .05), .05), _J('#8a6a58', .4))]
def _chitin(q):
    d = None
    for i in range(5): e = np.maximum(ball(q, (0, .62 - i * .3, -.25 + .05 * i), (.62 - .06 * abs(i - 1.5), .34, .5)), -(q[:, 1] - (.62 - i * .3) + .26)); d = e if d is None else np.minimum(d, e)
    return [(d, _J('#5a5040', 1.0, dark='#181410')), (np.minimum.reduce([horn(q, [(s * .5, .5 - i * .32, -.1), (s * .8, .42 - i * .32, .05), (s * .94, .2 - i * .32, .0)], .07, .01, 6) for s in (-1, 1) for i in range(3)]), _J('#3a3226', .8))]
def _cloth(q):
    x, y, z = q.T; f = .07 * np.sin(x * 9 + 2 * np.sin(y * 3)) + .05 * np.sin(y * 6 + x * 3); e = .05 * noise(x * 6 + 9, y * 6, 3) + .06 * np.sin(x * 11) * .5; d = np.maximum(np.maximum(np.abs(x + .1 * y) - .64 - e, np.abs(y) - .7 - e * 1.6) * .7, np.abs(z - f) - .035); return [(d * .55, _J('#8a8474', .05, dark='#38342c'))]
def _trinket(q): return [(hoop(q, (0, .28, 0), .52, .05), _J('#a89060', .9, 'metal')), (np.minimum(ball(q, (0, -.44, .05), (.3, .34, .2)), hoop(q, (0, -.44, .1), .34, .055)), _J('#6a7a8a', 1.1)), (np.minimum(ball(q, (-.42, -.02, 0), .1), ball(q, (.42, -.02, 0), .1)), _J('#b0a080', .6))]
_shard = shards([((.24, -.95, 0), (-.2, .92, .1), .3), ((.5, -.8, .1), (.62, .1, .2), .17), ((-.12, -.9, .15), (-.58, .02, .3), .16)], _J('#8a94a0', 1.0, 'ice', dark='#2a3038'))
def _slime(q): d = join(ball(q, (0, -.3, 0), (.72, .44, .5)), ball(q, (-.1, .1, 0), (.46, .4, .4)), .2); d = join(d, ball(q, (.12, .5, 0), (.2, .22, .2)), .14); d = join(d, rod(q, (-.45, -.4, .2), (-.52, -.86, .2), .13, .1), .08); return [(join(d, rod(q, (.34, -.45, .3), (.38, -.92, .3), .11, .09), .08), _J('#7a8a50', 1.4, 'none', dark='#28301a'))]
def _gear(q): x, y, z = q.T; a = np.arctan2(y, x); R = np.hypot(x, y); d = np.maximum(R - .6 - .13 * np.clip(np.cos(a * 8) * 2.5, -1, 1), np.abs(z) - .13); d = np.maximum(d, .2 - R); d = np.maximum(d, -np.maximum(np.abs(R - .4) - .09, .5 - np.abs(np.cos(a * 2.5)) )); return [(d * .6, _J('#8a7a62', 1.0, 'metal', dark='#2a2018'))]
def _horns(q): return [(horn(q, [(-.5, -.8, 0), (.2, -.62, .15), (.62, -.02, .1), (.36, .68, 0), (-.1, .92, -.1)], .3, .012, 14, power=.9) + .012 * np.sin(np.hypot(q[:, 0] + .4, q[:, 1]) * 40), _J('#a8987c', .5, 'bone', dark='#3a2e20')), (ball(q, (-.52, -.82, 0), (.2, .28, .28)), _J('#5a4636', .2))]
def _scale(q): x, y, z = q.T; d = ball(q, (0, .05, -.25), (.6, .85, .48)); d = join(d, ball(q, (0, -.35, -.2), (.42, .7, .42)), .1) - .02 * np.sin(np.hypot(x, y - .8) * 26); return [(d * .8, _J('#6a7468', .9, dark='#1c2420'))]
def _vial(q): d = join(ball(q, (0, -.3, 0), .52), rod(q, (0, .1, 0), (0, .58, 0), .16), .1); return [(d, _J('#6a7a70', 1.6, 'none', dark='#1c2620')), (np.minimum(hoop(np.stack([q[:, 0], q[:, 2], q[:, 1]], -1), (0, 0, .56), .17, .05), hoop(np.stack([q[:, 0], q[:, 2], q[:, 1]], -1), (0, 0, .2), .19, .045)), _J('#8a7a5a', .8, 'metal')), (rod(q, (0, .6, 0), (0, .82, 0), .14, .16), _J('#8a6a48', .1))]
def _shroom(q):
    def one(x, y, k): cap = np.maximum(ball(q, (x, y, 0), (.52 * k, .42 * k, .48 * k)), -(q[:, 1] - y + .06 * k)); return cap, horn(q, [(x, y, 0), (x + .03, y - .4 * k, .02), (x - .02, y - .95 * k, 0)], .13 * k, .19 * k, 5)
    a, b, c = one(-.12, .28, 1.0), one(.5, -.2, .6), one(-.62, -.34, .45); return [(np.minimum.reduce([a[0], b[0], c[0]]), _J('#8a5a48', .5, dark='#341c14')), (np.minimum.reduce([a[1], b[1], c[1]]), _J('#c8bca0', .2, dark='#5a4c38'))]
def _bones(q): return also(moved(bone(_J('#c8bca0', .4, 'bone', dark='#4a3c2a'), .62, .1), (0, 0, .1), z=48), moved(bone(_J('#b8ac90', .4, 'bone', dark='#4a3c2a'), .62, .1), (0, 0, -.12), z=-48))(q)
JUNKS = dict(fang=_junk(_fang), hide=_junk(_hide), claw=_junk(_claw3), bone=_junk(_bones), feather=_junk(_feather, spin=40), shell=_junk(_shell), chitin=_junk(_chitin, spin=30), cloth=_junk(_cloth, spin=12), trinket=_junk(_trinket), shard=_junk(_shard), slime=_junk(_slime), leaf=_junk(leaf(_J('#6a7048', .2, dark='#22260f')), spin=36), gear=_junk(_gear, tilt=(-16, 24)),
    horn=_junk(_horns), scale=_junk(_scale, spin=20), vial=_junk(_vial, spin=16), mushroom=_junk(_shroom))

def _row(i, f):
    def go(): _n[0] = i; return f()
    return go
_ALL = {**{f'talents/{c}_{t}': (same(f[1:]) if isinstance(f, str) else f) for c, ts in TALENTS.items() for t, f in ts.items()}, **{f'pets/{k}': f for k, f in PETS.items()}, **{f'junk/{k}': f for k, f in JUNKS.items()}}
ICONS = {k: _row(i + 1, f) for i, (k, f) in enumerate(_ALL.items())}
