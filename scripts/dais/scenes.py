# The ten races' backdrops for the dais screen, each after its race's own character screen in WoW (docs/dais.md), filmed with
# the game's own props: public/dais/<race>.webp and its map (kit.py, film.py).
#
#   node scripts/unpack.mjs <props> <every prop named here>     (python3.11 scripts/dais/scenes.py props lists them)
#   python3.11 scripts/dais/scenes.py <props> <work> [--quick] [--grade] <race ...>
#
# --quick: small and coarse, to look at; --grade: only the sky, air and colours again, from what was last filmed.
import math
import os
import random
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
TAU = 2 * math.pi


def human():
    """Stormwind's canal walk: orange brick laid in herringbone, a parapet over the water, a lamp, an old oak, the cathedral in the haze."""
    from kit import (P, bpy, band, blade_stuff, box, glow, grass, ground, lamp, lathe, leaves, panel, pave, prop, ring, star, stuff, sun, water, world)
    world((0.42, 0.55, 0.85), (0.75, 0.52, 0.34), 0.75)
    sun((8, 8.5, -10), (1.0, 0.72, 0.42), 7, 1.5)
    panel((-4, 5, 7), (0, 1, 0), (1.0, 0.86, 0.72), 230, 4)
    brick = [stuff(f'brick{i}', c, kind='stone', size=0.8, deep=0.6, bump=0.5, blotch=0.3, dirt=0.6) for i, c in enumerate([(.50, .2, .085), (.42, .155, .07), (.58, .27, .12), (.36, .15, .085)])]
    pale = [stuff(f'pale{i}', c, kind='rock', size=0.9, deep=0.65, bump=0.5, bevel=0.012, wear=0.55, dirt=0.6) for i, c in enumerate([(.42, .39, .34), (.36, .34, .31), (.47, .43, .36)])]
    dark = stuff('joint', (.09, .07, .055), kind='dirt', size=1)
    gold = stuff('gold', (.72, .46, .15), kind='metal', size=.5, deep=.5, rough=.32, metal=1)
    blue = stuff('blue', (.035, .085, .3), kind='marble', size=.7, deep=.6, rough=.35, bump=.2)
    ground(dark, y=-.5, z=(-3.2, 9), x=(-14, 14), n=(4, 4))
    pave((-7, 7, -2.6, 5), (.44, .21), brick, y=-.4, pattern='herring', skip=lambda x, z: math.hypot(x, z) < 1.42, turn=.5, jitter=.008)
    # The dais: two steps of pale stone, a lion-blue field and a gold star.
    ring(1.05, 1.44, -.26, .3, 20, pale, bevel=.022, jitter=.006)
    ring(.66, 1.08, 0, .34, 16, pale, bevel=.022, turn=.2)
    ring(.0, .665, -.002, .3, 1, blue, bevel=.002, jitter=0)
    band(.655, .69, .0, gold)
    band(.46, .475, -.002, gold)
    star(8, .17, .45, -.002, gold)
    star(8, .09, .3, .002, pale[2], turn=TAU / 16)
    # The parapet, broken for the lamp's pier.
    for i in range(-9, 10):
        x = i * .62
        if -1.35 < x < 1.1:
            continue
        box(x, -.12, -2.95, .6, .56, .42, pale[i % 3], bevel=.03)
        box(x + .2, .2, -2.95, .6, .12, .54, pale[(i + 1) % 3], bevel=.03)
    for x in (-1.5, 1.22, 4.6):
        box(x, .05, -2.95, .62, .95, .66, pale[0], bevel=.04)
        box(x, .57, -2.95, .76, .13, .8, pale[2], bevel=.03)
    prop('lm_kr_lamp', 1.22, -2.95, 3.0, y=.63, kind='metal', glowing=9)
    lamp((1.22, 3.05, -2.75), (1, .62, .28), 60, .15)
    # (Open over the water between the piers, but for a chain.)
    iron = stuff('iron', (.05, .05, .055), kind='metal', size=.4, rough=.45, metal=.9)
    for i in range(33):
        q = i / 32
        o = lathe([(.03, .0), (.022, .012), (.014, 0), (.022, -.012), (.03, 0)], iron, 12)
        o.location, o.rotation_euler = P(-1.2 + 2.12 * q, .42 - .34 * 4 * q * (1 - q), -2.95), (math.pi / 2 * (i % 2), 0, math.pi / 2)
    # The water and the far bank.
    water((-40, 40, -60, -3), -.95, (.02, .045, .05), .08, .16, 2.4)
    for i in range(-16, 17):
        box(i * 1.5, -1.2, -15, 1.48, 1.6, .8, pale[i % 3], bevel=.05)
        box(i * 1.5 + .3, -.32, -15, 1.48, .2, 1.0, pale[(i + 1) % 3], bevel=.04)
    ground(stuff('bank', (.1, .13, .035), kind='grass', size=2), y=-.45, z=(-90, -15), x=(-60, 60), n=(4, 4))
    W = dict(kind='wood', size=1.6, deep=.5, bevel=.05, wear=.5)
    prop('t_home_b_blue', -3.1, -18.5, 6.6, .55, y=-.4, **W)
    prop('t_home_a_blue', -8.4, -20.5, 6, .2, y=-.4, **W)
    prop('t_tavern_blue', 4.6, -19.5, 6.6, -.55, y=-.4, **W)
    prop('t_tower_blue', 9.6, -26, 11, 0, y=-.4, **W)
    prop('t_home_b_blue', 2.9, -27, 7, -.2, y=-.4, **W)
    prop('t_home_a_blue', .2, -29, 6, .3, y=-.4, **W)
    lf = lambda n, b, c=None: dict(leaf=(n, b, c))
    prop('un_oak_4', -2.35, -4.6, 6.8, 1.2, y=-1.2, kind='wood', **lf(26000, .13, (.12, .2, .035)))
    prop('un_oak_2', 5.6, -11, 8.2, 2, y=-1.4, kind='wood', **lf(16000, .15, (.14, .2, .035)))
    for i, (x, z, t) in enumerate([(1.7, -17, 4.2), (-6.4, -16.6, 5), (8.4, -17, 5), (1.6, -33, 6), (-8.5, -34, 8), (5, -36, 9)]):
        prop(('un_oak_1', 'un_oak_3', 'un_oak_5')[i % 3], x, z, t, i, y=-.4, kind='wood', **lf(5000, .2, (.13, .2, .04)))
    # Leaves hanging in over the top, close by and out of focus.
    prop('un_oak_4', 3.6, 1.2, 5.2, .4, y=-.4, kind='wood', **lf(9000, .13, (.1, .17, .03)))
    # The cathedral: a great spire with its pinnacles.
    st = stuff('cath', (.5, .47, .43), kind='bricks', size=5, bump=.6)
    rf = stuff('roof', (.07, .13, .3), kind='slabs', size=4)

    def spire(x, z, r, body, top, n=8):
        for q, (a, b, c, d, m) in enumerate([(r, 0, r, body, st), (r * 1.16, body, r * 1.16, body + r * .5, st), (r * 1.1, body + r * .5, .02, top, rf)]):
            o = lathe([(0, b), (a, b), (c, d), (0, d)], m, n)
            o.location = P(x, -.4, z)
    cx, cz = -4.4, -66
    spire(cx, cz, 1.5, 9.6, 18.4)
    for dx, dz in ((-1.5, 1.2), (1.5, 1.2), (-1.5, -1), (1.5, -1)):
        spire(cx + dx, cz + dz, .4, 8, 11.6)
    for dx, h in ((-4.4, 6.4), (4.4, 6.4)):
        spire(cx + dx, cz + 1, .85, h, h + 4.4)
    box(cx, 2.6, cz, 8.6, 6, 3, st, bevel=.1)

def _snow_ground(kit, cobbles, seed=3):
    """Cobbles half under snow, drifts either side."""
    from mathutils import noise, Vector
    f = lambda x, z: noise.noise(Vector((x * .5, z * .5, seed))) * .35 + noise.noise(Vector((x * 1.7, z * 1.7, seed + 4))) * .09
    path = lambda x, z: min(1, max(0, (abs(x + .25 * math.sin(z * .5)) - 1.0) / 1.5)) ** 1.5
    snow = kit.stuff('snow', (.74, .8, .9), kind='snow', size=1.5, deep=.35, bump=.35, blotch=.1, rough=.6)
    kit.pave((-5, 5, -10, 5), (.34, .26), cobbles, y=-.42, skip=lambda x, z: math.hypot(x, z) < 1.3, jitter=.02, bevel=.035, gap=.03)
    kit.ground(kit.stuff('joint', (.12, .12, .14), kind='dirt'), y=-.5, x=(-9, 9), z=(-12, 9), n=(4, 4))
    kit.ground(snow, y=-.46, hill=lambda x, z: path(x, z) * (.3 + max(0, abs(x) - 2) * .1) + f(x, z) * (.45 + path(x, z)) - .02 + max(0, -z - 9) * .035, n=(200, 260))
    for i, (x, z, r) in enumerate([(1.5, .5, .5), (-1.55, .2, .45), (1.2, -1.1, .4), (-1.3, -1.0, .5), (-1.1, 1.25, .3), (1.9, -2.6, .7), (-2.1, -2.4, .8)]):
        kit.solid('drift', [(x + math.sin(TAU * i2 / 28) * r * q * (1 + .15 * math.sin(i2 * .7 + i)), -.44 + r * .3 * (1 - q * q) ** 1.2, z + math.cos(TAU * i2 / 28) * r * q * .8) for q in np.linspace(.02, 1, 10) for i2 in range(28)],
                  [(j * 28 + k, j * 28 + (k + 1) % 28, (j + 1) * 28 + (k + 1) % 28, (j + 1) * 28 + k) for j in range(9) for k in range(28)] + [tuple(range(28))], snow, smooth=True)
    return snow


def dwarf():
    """Dun Morogh, before Ironforge's gate: cobbles half under snow, braziers, pines, the mountain with its great door."""
    import kit
    from kit import band, box, lamp, panel, peak, prop, ring, solid, star, stroke, stuff, sun, topped, world
    world((.34, .5, .85), (.5, .56, .7), .9)
    sun((-8, 7, -9), (.95, .84, .8), 4.6, 2)
    panel((3, 5, 7), (0, 1, 0), (.8, .88, 1.0), 130, 4)
    gran = [stuff(f'gran{i}', c, kind='rock', size=.8, deep=.65, bump=.5, bevel=.014, wear=.6, dirt=.6) for i, c in enumerate([(.24, .25, .29), (.2, .21, .25), (.29, .29, .32)])]
    cob = [stuff(f'cob{i}', c, kind='stone', size=.7, deep=.6, bump=.5, dirt=.5) for i, c in enumerate([(.24, .24, .27), (.18, .185, .21), (.3, .29, .3)])]
    gold = stuff('gold', (.78, .47, .13), kind='metal', size=.5, deep=.5, rough=.3, metal=1)
    red = stuff('red', (.24, .03, .025), kind='marble', size=.7, deep=.6, rough=.4, bump=.2)
    snow = _snow_ground(kit, cob)
    # The dais: eight-sided, dwarven, banded in gold, with a hammer.
    for r0, r1, y, h in ((1.04, 1.42, -.2, .34), (.62, 1.08, 0, .34)):
        for i in range(8):
            a0, a1, k = TAU * (i - .5) / 8, TAU * (i + .5) / 8, 1 / math.cos(TAU / 16)
            pts = [(math.sin(a) * r * k, math.cos(a) * r * k) for a, r in ((a0 + .008, r0), (a1 - .008, r0), (a1 - .006, r1), (a0 + .006, r1))]
            solid('step', [(x, y - h, z) for x, z in pts] + [(x, y, z) for x, z in pts], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)], gran[i % 3], .025)
            am = (a0 + a1) / 2
            for j in range(5):
                q = (j - 2) * .125
                x, z = math.sin(am) * (r1 + .004) + math.cos(am) * q * r1, math.cos(am) * (r1 + .004) - math.sin(am) * q * r1
                box(x, y - h * .5, z, .055 * r1, .055 * r1, .03, gold, am, .006, tilt=math.pi / 4)
    band(0, .625, -.006, red, 8, h=.004)
    band(.6, .64, -.002, gold, 8)
    band(.46, .475, -.002, gold, 64)
    star(4, .12, .43, -.003, gold, turn=TAU / 8)
    solid('hammer', [(x, .012, z) for x, z in ((-.2, -.27), (.2, -.27), (.2, -.09), (-.2, -.09))], [(0, 1, 2, 3)], gran[2])
    solid('haft', [(x, .012, z) for x, z in ((-.035, -.09), (.035, -.09), (.035, .3), (-.035, .3))], [(0, 1, 2, 3)], gran[2])
    for sx in (-1, 1):
        prop('lm_if_brazier', sx * 1.2, -2.2, 1.25, y=-.42, unlit=True, kind='rock')
        lamp((sx * 1.2, 1.25, -2.05), (1, .45, .13), 55, .16)
    G = (.07, .13, .075)
    nd = lambda n, b: (n, b, G, .3, .5, None, 2.2)
    prop('sn_pine_1', -2.6, -5.2, 5.4, y=-.2, leaf=nd(26000, .1))
    prop('sn_pine_3', 3.2, -6.4, 6.4, 1, y=-.2, leaf=nd(26000, .11))
    prop('sn_pine_2', -4.9, -11, 7.5, 2, y=0, leaf=nd(14000, .16))
    prop('sn_pine_4', 5.4, -14, 8, 2, y=0, leaf=nd(10000, .18))
    for i in range(16):
        x = (-1) ** i * (4.6 + (i * 37 % 11) * .75)
        prop('sn_pine_%d' % (i % 3 + 1), x, -19 - (i * 53 % 17), 5 + i % 4, i, y=.2, leaf=nd(3000, .3))
    prop('sn_rock_2', -1.95, -3.4, .8, .5, y=-.35, kind='rock')
    prop('sn_rock_1', 2.3, -3.6, 1.1, 2, y=-.35, kind='rock')
    # The gate in its mountain, and the peaks behind.
    prop('lm_ironforge_gate', .3, -30, 10.5, 0, y=.4, kind='rock', size=4, bevel=.06, glowing=5)
    lamp((.5, 2.6, -23), (1, .55, .2), 600, .5)
    rk = topped('alp', (.16, .19, .27), (.75, .82, .95), .2, .5, 9)
    peak(-3, -62, 26, 26, rk, seed=2)
    peak(13, -58, 20, 20, rk, seed=5)
    peak(-20, -56, 20, 19, rk, seed=8)
    peak(5, -88, 40, 38, rk, seed=12)


def gnome():
    """Dun Morogh's gnomish side: Gnomeregan's works in the snow, brass and cogs, steam, a teal dusk."""
    import kit
    from kit import band, box, lamp, lathe, panel, peak, pole, prop, ring, solid, star, stuff, sun, topped, world
    world((.2, .46, .56), (.4, .52, .55), .85)
    sun((8, 6, -10), (1.0, .78, .5), 5, 2)
    panel((-3, 5, 7), (0, 1, 0), (.8, .98, 1.0), 130, 4)
    cob = [stuff(f'cob{i}', c, kind='plates', size=.9, deep=.5, bump=.5, dirt=.5, metal=.6, rough=.5) for i, c in enumerate([(.24, .25, .26), (.17, .19, .2), (.3, .24, .17)])]
    brass = stuff('brass', (.72, .42, .13), kind='metal', size=.5, deep=.7, rough=.33, metal=1, bevel=.008, wear=.5)
    iron = stuff('iron', (.2, .23, .25), kind='plates', size=.7, deep=.7, rough=.45, metal=.85, bevel=.01, wear=.6, dirt=.5)
    dark = stuff('dark', (.06, .075, .08), kind='metal', size=.6, deep=.6, rough=.5, metal=.8)
    copper = stuff('copper', (.5, .19, .09), kind='metal', size=.5, deep=.7, rough=.35, metal=1, bevel=.008, wear=.4)
    teal = kit.glow('teal', (.12, 1, .8), 3.5)
    _snow_ground(kit, cob, 7)
    # The dais: a great cog lying in the snow, plated and riveted, a gauge's ring alight.
    n = 18
    V, F = [], []
    for i in range(n * 4):
        a = TAU * i / (n * 4)
        r = 1.4 if i % 4 in (1, 2) else 1.2
        V += [(math.sin(a) * r, -.18, math.cos(a) * r), (math.sin(a) * r, -.46, math.cos(a) * r)]
    m = n * 4
    F = [tuple(2 * i for i in range(m)), tuple(2 * i + 1 for i in range(m))[::-1]] + [(2 * i, 2 * i + 1, (2 * i + 3) % (2 * m), (2 * i + 2) % (2 * m)) for i in range(m)]
    solid('cog', V, F, brass, .02)
    ring(.6, 1.02, 0, .3, 9, iron, jitter=0, gap=.01, bevel=.014)
    band(0, .6, -.012, dark, 96, h=.004)
    band(1.0, 1.05, -.005, copper)
    band(.555, .6, -.004, brass)
    band(.5, .53, -.005, teal)
    for i in range(24):
        a = TAU * i / 24
        box(math.sin(a) * .42, -.002, math.cos(a) * .42, .012, .012, .05 if i % 6 else .1, brass, a, .002)
    ring(.0, .3, -.004, .02, 6, copper, jitter=0, gap=.012, bevel=.004)
    star(8, .07, .12, .0, brass)
    for i in range(27):
        a = TAU * (i + .5) / 27
        lathe([(0, .012), (.012, .010), (.018, 0)], brass, 8, True).location = (math.sin(a) * .97, -math.cos(a) * .97, 0)
        lathe([(0, .012), (.012, .010), (.018, 0)], brass, 8, True).location = (math.sin(a) * .65, -math.cos(a) * .65, 0)
    # Pipes and lamps of theirs either side.
    for sx in (-1, 1):
        pole((sx * 1.2, -.5, -2.1), (sx * 1.2, 1.35, -2.1), .055, copper, bevel=.006)
        for y in (.1, .8, 1.32):
            pole((sx * 1.2, y - .035, -2.1), (sx * 1.2, y + .035, -2.1), .085, brass, bevel=.01)
        bulb = kit.glow('bulb', (1, .62, .22), 14)
        o = lathe([(0, .17), (.07, .15), (.11, .08), (.1, 0), (.05, -.06)], bulb, 24, True)
        o.location, o.lightgroup = (sx * 1.2, 2.1, 1.47), 'lamps'
        for i in range(4):
            a = TAU * (i + .5) / 4
            pole((sx * 1.2 + math.sin(a) * .12, 1.36, -2.1 + math.cos(a) * .12), (sx * 1.2 + math.sin(a) * .06, 1.68, -2.1 + math.cos(a) * .06), .009, brass)
        lathe([(0, .08), (.05, .05), (.09, 0)], brass, 24, True).location = (sx * 1.2, 2.1, 1.66)
        lamp((sx * 1.2, 1.5, -1.9), (1, .6, .25), 42, .12)
    prop('lm_cog', 1.55, -4.2, 1.7, -.5, y=-.35, kind='metal')
    prop('lm_minecart', -1.45, -4, 1.0, 1, y=-.3, kind='metal')
    prop('lm_gnome_drill', -2.3, -11, 5.4, .7, y=0, kind='metal', glowing=2)
    prop('lm_gnome_tower', 1.7, -25, 8.6, -.25, y=.3, kind='metal', size=2.4, bevel=.05, glowing=3)
    lamp((1.2, 1.8, -19.5), (1, .6, .25), 300, .4)
    G = (.06, .13, .1)
    nd = lambda n, b: (n, b, G, .3, .5, None, 2.2)
    prop('sn_pine_3', 3.2, -8.6, 6.6, 1, y=-.2, leaf=nd(26000, .11))
    prop('sn_pine_1', -5.2, -14, 7, 2, y=0, leaf=nd(12000, .17))
    for i in range(14):
        x = (-1) ** i * (6 + (i * 37 % 11) * .7)
        prop('sn_pine_%d' % (i % 3 + 1), x, -20 - (i * 53 % 17), 5 + i % 4, i, y=.2, leaf=nd(3000, .3))
    rk = topped('alp', (.13, .2, .23), (.72, .84, .9), .2, .5, 9)
    peak(-8, -62, 26, 23, rk, seed=21)
    peak(15, -60, 22, 24, rk, seed=25)
    peak(3, -90, 40, 32, rk, seed=32)


def nightelf():
    """Teldrassil by night: a moonwell's glow, a carved arch, black pines, the moon through cloud."""
    import kit
    from kit import band, glow, grass, lamp, panel, pole, prop, ring, rock, solid, star, stroke, stuff, sun, topped, water, world
    world((.05, .1, .34), (.05, .1, .17), .9)
    sun((1.6, 8, -8), (.5, .68, 1.0), 6, 1.5)
    panel((-3, 4, 7), (0, 1.1, 0), (.55, .66, 1.0), 210, 4)
    moon = [stuff(f'moon{i}', c, kind='marble', size=.8, deep=.7, bump=.4, bevel=.014, wear=.6, dirt=.7) for i, c in enumerate([(.3, .33, .45), (.25, .28, .4), (.35, .37, .5)])]
    deep = stuff('deep', (.05, .06, .15), kind='marble', size=.7, deep=.7, rough=.3, bump=.25)
    silver = stuff('silver', (.6, .68, .85), kind='metal', size=.5, deep=.4, rough=.3, metal=1)
    rune = glow('rune', (.16, .75, 1.0), 4)
    turf = stuff('turf', (.018, .05, .045), kind='grass', size=1.4, bump=.6)
    kit.ground(turf, y=-.42, hill=lambda x, z: .12 * math.sin(x * .9 + 1) * math.cos(z * .6) + max(0, abs(x) - 2.6) * .16 * min(1, max(0, .5 - z)) , n=(160, 200))
    # The dais: moonstone, a crescent in silver, runes alight round it, moss in its joints.
    ring(1.06, 1.42, -.2, .3, 24, moon, bevel=.02, jitter=.008, sag=.03)
    ring(.64, 1.09, 0, .34, 14, moon, bevel=.02)
    band(0, .645, -.008, deep, h=.004)
    band(.61, .645, -.003, silver)
    c = [(math.sin(a) * .4, math.cos(a) * .4) for a in np.linspace(-2.45, 2.45, 40)]
    d = [(math.sin(a) * .34, math.cos(a) * .34 - .13) for a in np.linspace(2.62, -2.62, 40)]
    solid('crescent', [(x, .001, z) for x, z in c + d], [(i, i + 1, 78 - i, 79 - i) for i in range(39)], silver)
    star(4, .035, .13, -.002, rune, at=(0, -.2))
    for i in range(12):
        a = TAU * i / 12
        x, z = math.sin(a) * .87, math.cos(a) * .87
        t, u = (math.cos(a), -math.sin(a)), (math.sin(a), math.cos(a))
        g = [[(-.04, -.06), (0, .06), (.04, -.06)], [(0, -.07), (0, .07)], [(-.04, .05), (.04, .02), (-.04, -.06)], [(-.045, 0), (0, .06), (.045, 0), (0, -.06), (-.045, 0)]][i % 4]
        stroke([(x + t[0] * p + u[0] * q, z + t[1] * p + u[1] * q) for p, q in g], .008, .003, rune)
    lamp((0, .12, 0), (.2, .7, 1.0), 5, .5)
    # The well, its light on everything by it.
    prop('lm_moonwell', -1.55, -5.2, 2.4, .5, y=-.35, tint=(.75, .85, 1.1), kind='marble', glowing=3.2, bevel=.03)
    lamp((-1.3, .9, -5.2), (.1, .75, 1.0), 260, .5)
    lamp((-1.1, .3, -3.6), (.12, .7, 1.0), 26, .3)
    prop('lm_moonarch', 1.35, -9, 5.4, -.25, y=-.3, tint=(.75, .82, 1.1), kind='marble', bevel=.04, glowing=4)
    lamp((1.35, 3.2, -9.6), (.25, .55, 1.0), 180, .4)
    for i in range(7):
        kit.box(1.35 + .1 * (i % 2), -.34 + i * .0, -5.4 - i * .62, 1.3, .1, .5, moon[i % 3], .06 * (-1) ** i, .03)
    bark = (.055, .05, .075)
    lf = (.03, .085, .1)
    prop('un_willow_2', -5.0, -9.4, 8, 1, y=-.4, kind='wood', tint={'Wood': bark}, leaf=(26000, .15, (.035, .075, .12)))
    prop('un_oak_4', 4.6, -6.8, 7.8, 2.2, y=-.7, kind='wood', tint={'Wood': bark}, leaf=(30000, .14, lf))
    prop('un_oak_2', -5.8, -13, 10, 2, y=0, kind='wood', tint={'Wood': bark}, leaf=(12000, .24, (.05, .06, .13)))
    rng = random.Random(8)
    for i in range(34):
        z = -15 - rng.random() * 34
        x = rng.uniform(-1, 1) * (8 - z) * .32
        if -.5 < x < 5 and z > -36:
            continue
        prop('un_pine_%d' % (i % 5 + 1), x, z, rng.uniform(5, 9), i, y=-.2, kind='wood', tint={'Wood': bark, 'Green': (.012, .04, .05)}, leaf=(2500, .3, (.012, .042, .055), .3, .5))
    st = topped('moss', (.09, .1, .15), (.02, .06, .045), .3, .7, 1.2)
    for i, (x, z, r) in enumerate([(1.75, -1.9, .42), (2.15, -1.3, .3), (-1.75, -1.5, .34), (-2.4, -2.5, .6), (2.6, -3.2, .8), (-1.7, 1.2, .25)]):
        rock(x, z, (r, r * .7, r), st, -.36, 60 + i)
    far = lambda x, z: np.hypot(x, z) > 1.45
    grass(52000, (-6, 6, -14, 4.5), (.006, .02, .022), (.045, .15, .13), (.1, .3), .012, keep=far, clump=.4)
    for i in range(26):
        a, r = rng.uniform(0, TAU), rng.uniform(1.6, 3.4)
        x, z = math.sin(a) * r, math.cos(a) * r - .8
        if z > 2.6:
            continue
        pole((x, -.42, z), (x + .02, -.12 + .06 * (i % 3), z), .005, turf)
        h = -.12 + .06 * (i % 3)
        for q in range(6):
            b = TAU * q / 6 + i
            solid('petal', [(x, h, z), (x + math.sin(b - .35) * .05, h + .035, z + math.cos(b - .35) * .05), (x + math.sin(b) * .1, h + .03, z + math.cos(b) * .1), (x + math.sin(b + .35) * .05, h + .035, z + math.cos(b + .35) * .05)], [(0, 1, 2, 3)], glow('lily', (.55, .75, 1.0), .7) if q == 0 and i == 0 else kit.bpy.data.materials['lily'])


def deathless():
    """Tirisfal's murk: a crypt's lit door, leaning graves, an iron fence, dead trees, a lantern of the Undercity's."""
    import kit
    from kit import band, glow, grass, lamp, panel, pole, prop, ring, rock, solid, star, stroke, stuff, sun, topped, world
    world((.09, .24, .22), (.08, .15, .12), .9)
    sun((-5, 8, -9), (.62, .95, .8), 2.6, 3)
    panel((3, 4.5, 7), (0, 1.1, 0), (.75, .95, .85), 190, 4)
    gr = [stuff(f'gr{i}', c, kind='cracked', size=.9, deep=.8, bump=.7, bevel=.014, wear=.5, dirt=.8) for i, c in enumerate([(.2, .23, .22), (.16, .19, .185), (.25, .27, .25)])]
    iron = stuff('iron', (.05, .055, .06), kind='metal', size=.5, deep=.6, rough=.5, metal=.8)
    old = stuff('old', (.22, .15, .28), kind='marble', size=.7, deep=.8, rough=.5)
    bone = stuff('bone', (.5, .46, .36), kind='stone', size=.5, deep=.4, bevel=.006, wear=.3, dirt=.7)
    turf = stuff('turf', (.045, .055, .03), kind='litter', size=1.6, deep=.9, bump=.9)
    kit.ground(turf, y=-.42, hill=lambda x, z: .1 * math.sin(x * 1.1 + 2) * math.cos(z * .7) + max(0, abs(x) - 2.4) * .14 * min(1, max(0, .5 - z)), n=(160, 200))
    # The dais: tombstone, split across, a violet ring the Forsaken wear.
    ring(1.05, 1.44, -.22, .3, 13, gr, bevel=.022, jitter=.014, sag=.07)
    ring(.62, 1.09, 0, .34, 11, gr, bevel=.022, jitter=.004)
    ring(0, .625, -.002, .1, 5, gr, bevel=.006, jitter=.002, gap=.014)
    band(.6, .635, .0, iron)
    band(.36, .52, .0, old, h=.003)
    for i in range(3):
        a = TAU * i / 3 + math.pi
        stroke([(math.sin(a + q) * .44, math.cos(a + q) * .44) for q in (-.32, -.1, .1, .32)], [.004, .022, .022, .004], .004, bone)
    star(3, .05, .2, .001, bone, turn=math.pi)
    stroke([(-1.05, .2), (-.6, .33), (-.35, .24), (.1, .42), (.5, .38), (1.06, .62)], .009, -.001, stuff('crack', (.01, .012, .012), kind='dirt'))
    # Lamps, graves, the fence.
    prop('lm_uc_lamp', 1.35, -2.8, 3.1, -2.6, y=-.4, kind='metal', glowing=7)
    lamp((1.05, 1.75, -2.65), (1, .66, .25), 55, .12)
    prop('hw_gravestone', -1.2, -2.7, 1.2, .4, y=-.45, kind='cracked', lean=-.08)
    prop('hw_grave_a', -1.75, -4.6, 1.5, .25, y=-.45, kind='cracked', lean=.05)
    prop('hw_gravestone', 1.75, -5.2, 1.3, -.4, y=-.45, kind='cracked', lean=-.12)
    prop('hw_grave_a', .5, -7.6, 1.4, -.1, y=-.4, kind='cracked')
    prop('hw_gravestone', -1.0, -8.8, 1.3, .2, y=-.4, kind='cracked', lean=.1)
    for i in range(-10, 11):
        for q in range(5):
            x = i * 1.3 + q * .26
            if -1.0 < x < 2.0:
                continue
            pole((x, -.4, -10.2), (x, .85 + .08 * math.sin(x * 9), -10.2), .022, iron, n=6)
            pole((x, .85, -10.2), (x, 1.05, -10.2), .04, iron, .002, 4)
        x = i * 1.3
        if -2 < x < 2:
            continue
        for y in (0, .7):
            pole((x, y, -10.2), (x + 1.3, y, -10.2), .022, iron, n=6)
    prop('hw_crypt', 1.8, -17, 7.4, -.3, y=-.3, kind='cracked', size=2, bevel=.05, tint=(.8, .85, .8))
    lamp((1.05, 1.5, -13.9), (.62, .3, 1.0), 240, .3)
    lamp((.4, 1.6, -12.9), (1, .62, .25), 70, .15)
    prop('lm_uc_lamp', -.55, -13, 3.2, .4, y=-.4, kind='metal', glowing=5)
    bark = {'Wood': (.05, .045, .04)}
    prop('un_dead_2', -2.3, -6, 7.2, .4, y=-.5, kind='wood', tint=bark)
    prop('un_dead_1', 3.3, -9, 7.6, 2.1, y=-.5, kind='wood', tint=bark)
    prop('un_dead_2', -6.2, -14, 10, 2.6, y=-.3, kind='wood', tint=bark)
    rng = random.Random(4)
    for i in range(26):
        z = -21 - rng.random() * 30
        x = rng.uniform(-1, 1) * (8 - z) * .3
        prop('un_pine_%d' % (i % 5 + 1), x, z, rng.uniform(7, 13), i, y=-.2, kind='wood', tint={'Wood': (.05, .045, .04), 'Green': (.03, .055, .04)}, leaf=(2000, .34, (.03, .055, .038), .3, .5))
    st = topped('moss', (.12, .14, .13), (.05, .075, .035), .4, .8, 1.2)
    for i, (x, z, r) in enumerate([(1.9, -1.4, .3), (-1.9, -1.0, .24), (-2.6, -2.6, .5), (2.4, -3.0, .5)]):
        rock(x, z, (r, r * .7, r), st, -.36, 80 + i)
    prop('hw_skull', -1.5, 1.0, .2, .5, y=-.42, kind='stone')
    prop('hw_skull', 1.62, .3, .2, -.6, y=-.42, kind='stone')
    far = lambda x, z: np.hypot(x, z) > 1.47
    grass(40000, (-6, 6, -13, 4.5), (.02, .024, .013), (.12, .125, .06), (.08, .3), .011, keep=far, clump=.55, bend=.9)


def orc():
    """A crag over Durotar under a burning sky: spears and banners planted, tusks, Orgrimmar's gate far below."""
    import kit
    from kit import band, box, horn, lamp, mesa, panel, pole, prop, ring, rock, solid, star, strata, stroke, stuff, sun, world
    world((.5, .24, .3), (.6, .22, .09), .85)
    sun((-7, 5, -11), (1.0, .46, .16), 7.5, 2)
    panel((3, 5, 7), (0, 1.1, 0), (1.0, .8, .68), 130, 4)
    st = [stuff(f'st{i}', c, kind='rock', size=.9, deep=.8, bump=.8, bevel=.016, wear=.45, dirt=.7) for i, c in enumerate([(.2, .13, .11), (.17, .115, .1), (.25, .16, .125)])]
    iron = stuff('iron', (.13, .12, .125), kind='metal', size=.45, deep=.8, rough=.42, metal=.9, bevel=.008, wear=.6)
    hide = stuff('hide', (.26, .13, .06), kind='dirt', size=.5, deep=.5, rough=.9)
    red = stuff('red', (.33, .025, .015), kind='wood', size=.5, deep=.7, rough=.8)
    bone = stuff('bone', (.62, .54, .4), kind='wood', size=.5, deep=.35, rough=.5, dirt=.5)
    wood = stuff('wood', (.13, .07, .04), kind='wood', size=.6, deep=.8)
    earth = stuff('earth', (.27, .1, .05), kind='cracked', size=1.8, deep=.9, bump=1.0)
    crag = strata('crag', [(.3, .11, .055), (.24, .085, .045), (.36, .15, .075), (.27, .1, .055)], .35, 1.6)
    kit.ground(earth, y=-.42, hill=lambda x, z: .07 * math.sin(x * 1.7) * math.cos(z * 1.2) - max(0, -z - 4.4 + .5 * math.sin(x * 1.3)) ** 1.2 * 1.6, z=(-9, 9), x=(-12, 12), n=(140, 140))
    # The dais: hewn slabs bound in iron and spikes, the Horde's mark in red.
    ring(1.04, 1.42, -.2, .34, 10, st, bevel=.03, jitter=.02, gap=.03)
    ring(.0, 1.08, 0, .34, 1, st[0], bevel=.03, jitter=0)
    ring(.62, 1.05, .002, .1, 8, st, bevel=.016, jitter=.003, gap=.02)
    band(1.06, 1.105, -.06, iron, 64, h=.045)
    for i in range(16):
        a = TAU * (i + .5) / 16
        pole((math.sin(a) * 1.08, -.09, math.cos(a) * 1.08), (math.sin(a) * 1.24, -.07, math.cos(a) * 1.24), .034, iron, .003, 8)
    band(0, .62, .0, hide, h=.004)
    band(.57, .62, .0, iron)
    for s in (-1, 1):
        stroke([(s * .05, .3), (s * .24, .2), (s * .34, 0), (s * .3, -.2), (s * .14, -.36)], [.035, .06, .055, .04, .006], .003, red)
    stroke([(0, .42), (0, -.1)], [.03, .045], .004, red)
    star(3, .06, .13, .004, red, at=(0, -.15), turn=math.pi)
    # What's planted round it.
    def spear(x, z, tall, lx, lz, flag=False):
        a, b = (x, -.5, z), (x + lx, tall, z + lz)
        pole(a, b, .022, wood)
        pole(b, (b[0] + lx * .1, b[1] + .3, b[2] + lz * .1), .055, iron, .002, 4)
        pole((b[0], b[1] - .06, b[2]), (b[0], b[1] + .01, b[2]), .035, red)
    for q in ((-1.0, -2.3, 1.7, -.2, 0), (-1.7, -2.5, 2.2, .16, -.1), (1.6, -2.8, 1.9, .2, 0), (1.95, -3.6, 2.2, -.2, 0), (-2.4, -4, 2.4, -.3, 0), (.62, -4.4, 1.0, .22, 0)):
        spear(*q)
    prop('lm_org_banner', 1.18, -2.5, 3.5, -.25, y=-.45, kind='wood', size=.7)
    prop('lm_pt_banner', -1.4, -3.3, 3.6, .3, y=-.5, kind='wood', size=.7)
    prop('lm_if_brazier', -1.02, -1.75, .62, 0, y=-.42, kind='metal', unlit=True, tint=(.5, .4, .4))
    lamp((-1.0, .55, -1.6), (1, .42, .1), 32, .15)
    for s in (-1, 1):
        horn((s * 1.22, -.5, -1.15), 1.7, .11, bone, (s, -.1), .9)
        rock(s * 1.22, -1.15, (.27, .2, .27), st[1], -.42, 3 + s)
    prop('pk_skull', -1.35, .95, .2, .5, y=-.43, kind='stone')
    prop('pk_skulls', -2.3, -1.5, .35, .8, y=-.45, kind='stone')
    for i, (x, z, r) in enumerate([(2.3, -2.2, .5), (-2.7, -2.4, .7), (3.2, -3.6, 1.1), (-3.6, -4, 1.3), (.3, -4.6, .5), (1.9, .9, .24), (-1.1, -4.4, .4)]):
        rock(x, z, (r, r * .8, r), crag, -.5, 20 + i, cut=4)
    # Durotar below: bluffs, the gate, smoke.
    far = strata('far', [(.34, .11, .05), (.24, .075, .04), (.42, .16, .07), (.29, .09, .045)], 1.1, 5)
    kit.ground(stuff('plain', (.34, .13, .06), kind='sand', size=6), y=-7, x=(-90, 90), z=(-160, -9), n=(4, 4))
    mesa(-9.5, -30, 6, 13.5, far, -7, 3)
    mesa(10, -34, 6.5, 15.5, far, -7, 6)
    mesa(-14, -54, 9, 20, far, -7, 9)
    mesa(16, -62, 10, 19, far, -7, 14)
    mesa(3.4, -92, 8, 21, far, -7, 17)
    prop('lm_orgrimmar_gate', -.6, -46, 9.5, .05, y=-7, kind='wood', size=2, bevel=.05, glowing=6)
    lamp((-.6, -3, -38), (1, .45, .12), 900, .6)
    prop('lm_org_watch', 5.0, -26, 6.4, -.4, y=-6.8, kind='wood', size=1.4, bevel=.04, glowing=4)


def troll():
    """The Echo Isles at sundown: palms over a still bay, a tiki's green stare, torches, isles in the gold."""
    import kit
    from kit import band, box, grass, horn, lamp, mesa, panel, pole, prop, ring, rock, solid, star, stroke, stuff, sun, topped, water, world
    world((.2, .42, .55), (.85, .45, .25), .85)
    sun((6, 5, -11), (1.0, .56, .24), 7, 2)
    panel((-3, 5, 7), (0, 1.1, 0), (1.0, .86, .74), 130, 4)
    wood = [stuff(f'wood{i}', c, kind='wood', size=.7, deep=.9, bump=.7, bevel=.012, wear=.5, dirt=.6) for i, c in enumerate([(.28, .15, .07), (.22, .115, .055), (.34, .19, .09)])]
    bone = stuff('bone', (.66, .58, .43), kind='wood', size=.5, deep=.35, rough=.5, dirt=.5)
    rope = stuff('rope', (.42, .29, .13), kind='wood', size=.25, deep=.9)
    teal = stuff('teal', (.02, .27, .25), kind='wood', size=.5, deep=.8, rough=.7)
    red = stuff('red', (.42, .05, .02), kind='wood', size=.5, deep=.8, rough=.7)
    st = [stuff(f'st{i}', c, kind='rock', size=.8, deep=.8, bump=.7, bevel=.014, wear=.4, dirt=.7) for i, c in enumerate([(.2, .2, .16), (.16, .165, .135)])]
    sand = stuff('sand', (.5, .34, .18), kind='sand', size=1.4, deep=.7, bump=.8)
    kit.ground(sand, y=-.42, hill=lambda x, z: .06 * math.sin(x * 1.3 + z) * math.cos(z * .9) - max(0, -z - 4.2 + .9 * math.sin(x * .55 + 1)) * .16, z=(-16, 9), x=(-16, 16), n=(160, 160))
    # The dais: old stone under, boards bound with rope over it, a mask of theirs painted in the middle, tusks round.
    ring(1.05, 1.42, -.2, .34, 14, st, bevel=.03, jitter=.016, gap=.024, sag=.04)
    lathe_r = 1.07
    for i in range(-7, 8):
        z = i * .145
        hw = math.sqrt(max(0, lathe_r ** 2 - z * z))
        if hw > .2:
            box(0, -.13, z, hw * 2, .26, .138, wood[i % 3], 0, .014)
    ring(.93, 1.09, .012, .3, 36, wood, bevel=.012, jitter=.002, gap=.006)
    band(1.082, 1.115, -.09, rope, 96, h=.06)
    band(1.082, 1.115, -.2, rope, 96, h=.05)
    band(.62, .69, .0, teal, h=.003)
    band(.71, .73, .0, bone, h=.003)
    for s in (-1, 1):
        solid('eye', [(s * .08, .004, -.1), (s * .3, .004, -.2), (s * .34, .004, -.08), (s * .2, .004, .0)], [(0, 1, 2, 3)], teal)
        stroke([(s * .16, .14), (s * .3, .22), (s * .36, .38), (s * .28, .5)], [.05, .045, .03, .004], .004, bone)
        stroke([(s * .05, -.28), (s * .3, -.36), (s * .46, -.22)], [.03, .04, .006], .003, red)
    stroke([(0, -.5), (0, .06)], [.05, .03], .003, red)
    solid('mouth', [(-.17, .004, .12), (.17, .004, .12), (.1, .004, .3), (-.1, .004, .3)], [(0, 1, 2, 3)], red)
    for i in range(8):
        a = TAU * (i + .5) / 8
        if math.cos(a) > .8:
            continue
        horn((math.sin(a) * 1.24, -.24, math.cos(a) * 1.24), .42, .045, bone, (math.sin(a), math.cos(a)), .8)
    prop('lm_tiki', -1.3, -3.0, 3.0, .45, y=-.45, kind='wood', size=.8, glowing=2)
    lamp((-1.1, 1.35, -2.45), (.3, 1, .25), 9, .1, '')
    for x, z in ((1.2, -2.2), (-2.0, -5.4)):
        pole((x, -.5, z), (x, 1.2, z), .045, wood[0], .04)
        pole((x, 1.18, z), (x, 1.42, z), .06, rope, .13, 12)
        pole((x, .5, z), (x, .58, z), .056, red)
        lamp((x, 1.62, z + .1), (1, .45, .12), 48, .14)
    fr = lambda n, b: (n // 4, b * 1.5, (.1, .22, .03), .02, .9, lambda c, mi, nn: (c[:, 1] > c[:, 0] * 1.15) & (c[:, 1] > c[:, 2] * 1.4), 3.2)
    prop('pk_palm_1', 2.05, -4.6, 5.6, .6, y=-.6, kind='wood', leaf=fr(9000, .13))
    prop('pk_palm_2', -2.6, -6.2, 6.2, 2, y=-.6, kind='wood', leaf=fr(9000, .14))
    prop('pk_palm_3', 4.8, -8.6, 7, 1, y=-.8, kind='wood', leaf=fr(7000, .17))
    water((-120, 120, -200, -4), -.62, (.01, .11, .12), .07, .22, 1.7)
    isle = topped('isle', (.2, .15, .1), (.07, .13, .03), .25, .6, 3)
    mesa(-7.5, -32, 5, 6.5, isle, -2, 3)
    mesa(9, -44, 7, 9.5, isle, -2, 7)
    mesa(-13, -66, 9, 12, isle, -2, 11)
    mesa(1.5, -100, 10, 9, isle, -2, 15)
    for i, (x, z, t) in enumerate([(-6.2, -28, 5), (-8.6, -29, 6), (7.4, -38, 6), (10, -38, 7), (4.6, -39, 4.6), (-11, -58, 7)]):
        prop('pk_palm_%d' % (i % 3 + 1), x, z, t, i, y=-.9 if i in (0, 4) else 1.5, kind='wood', leaf=fr(1800, .3))
    prop('lm_troll_huts', -4.2, -25, 3.6, .3, y=-1.0, kind='wood', glowing=4)
    lamp((-3.4, .6, -21.5), (1, .5, .15), 160, .3)
    for i, (x, z, r) in enumerate([(2.2, -2.8, .4), (-2.4, -1.6, .3), (3.1, -3.7, .8), (-1.0, -4.8, .35), (.7, -5.6, .5), (1.75, .6, .18)]):
        rock(x, z, (r, r * .7, r), st[i % 2], -.5, 30 + i, cut=4)
    far = lambda x, z: (np.hypot(x, z) > 1.5) & (np.abs(x) > 1.4 + .3 * np.sin(z * 2))
    grass(9000, (-5, 5, -4.4, 3), (.05, .075, .015), (.3, .32, .08), (.12, .4), .014, keep=far, clump=.92, bend=.8)


def tauren():
    """Mulgore at the day's end: gold grass to the knee, a painted totem, hide tents, red bluffs under a violet sky."""
    import kit
    from kit import band, box, grass, horn, lamp, mesa, panel, pole, prop, ring, rock, solid, star, strata, stroke, stuff, sun, world
    world((.32, .4, .8), (.85, .55, .25), .85)
    sun((-7, 5.5, -10), (1.0, .66, .3), 7.5, 2)
    panel((3, 5, 7), (0, 1.1, 0), (1.0, .88, .76), 130, 4)
    wood = [stuff(f'wood{i}', c, kind='wood', size=.6, deep=.9, bump=.7, bevel=.012, wear=.45, dirt=.6) for i, c in enumerate([(.27, .14, .07), (.21, .11, .055), (.33, .18, .085)])]
    hide = stuff('hide', (.62, .47, .3), kind='sand', size=.8, deep=.6, rough=.85, blotch=.3)
    red = stuff('red', (.42, .06, .025), kind='wood', size=.5, deep=.8, rough=.8)
    teal = stuff('teal', (.03, .27, .27), kind='wood', size=.5, deep=.8, rough=.8)
    rope = stuff('rope', (.4, .27, .12), kind='wood', size=.25, deep=.9)
    turf = stuff('turf', (.2, .14, .04), kind='grass', size=1.5, bump=.6)
    kit.ground(turf, y=-.42, hill=lambda x, z: .08 * math.sin(x * .8) * math.cos(z * .6) + max(0, -z - 8) * .012, n=(120, 160))
    # The dais: a great drum, its hide painted with the sun, laced to a ring of logs.
    n = 26
    for i in range(n):
        a = TAU * i / n
        x, z = math.sin(a) * 1.27, math.cos(a) * 1.27
        pole((x, -.5, z), (x, -.19 + .012 * math.sin(i * 5), z), .135, wood[i % 3], n=14, bevel=.02)
    ring(.0, 1.06, -.02, .34, 1, wood[1], bevel=.02, jitter=0)
    band(0, 1.0, -.02, hide, 96, h=.02)
    band(1.0, 1.075, -.03, rope, 96, h=.036)
    band(1.075, 1.1, -.17, red, 96, h=.05)
    for i in range(30):
        a, b = TAU * i / 30, TAU * (i + .5) / 30
        for q in (a, a + TAU / 30):
            pole((math.sin(q) * 1.075, .0, math.cos(q) * 1.075), (math.sin(b) * 1.09, -.24, math.cos(b) * 1.09), .009, rope, n=5)
    band(.76, .8, 0, red, h=.003)
    band(.84, .86, 0, teal, h=.003)
    star(16, .42, .7, .0, red, h=.003)
    band(0, .4, .0, hide, h=.004)
    band(.31, .36, .0, teal, h=.006)
    star(4, .08, .27, .0, red, h=.006)
    for i in range(16):
        a = TAU * (i + .5) / 16
        star(4, .015, .035, 0, teal, h=.003, at=(math.sin(a) * .72, math.cos(a) * .72))
    prop('lm_tb_totem', -1.3, -3.8, 3.9, .4, y=-.45, kind='wood', size=.8)
    prop('lm_totem', 1.2, -2.9, 2.7, -.35, y=-.45, kind='wood', size=.7)
    prop('lm_pt_tepee', 2.7, -11, 6.0, -.5, y=-.45, kind='sand', size=1.4, bevel=.04)
    prop('lm_tb_home_b', -4.2, -17, 6.5, .5, y=-.4, kind='sand', size=1.4, bevel=.04)
    prop('lm_tb_bonfire', .95, -7.2, .9, 0, y=-.4, kind='wood', unlit=True)
    lamp((.95, .5, -7.0), (1, .5, .15), 120, .3)
    prop('lm_tb_mill', 6.6, -30, 8.5, -.3, y=-.2, kind='wood', size=1.4, bevel=.05)
    far = strata('far', [(.42, .16, .07), (.31, .11, .055), (.5, .22, .1), (.36, .13, .06)], 1.3, 6)
    mesa(-9, -56, 6.5, 13, far, -.5, 4)
    mesa(-1.5, -80, 8, 15.5, far, -.5, 8)
    mesa(13, -64, 7, 11.5, far, -.5, 12)
    mesa(23, -90, 10, 17, far, -.5, 16)
    mesa(-24, -88, 12, 17, far, -.5, 19)
    G = (.17, .16, .035)
    for i, (x, z, t) in enumerate([(-9.5, -27, 7), (9, -24, 7.5), (2.6, -44, 8), (-4, -40, 7)]):
        prop('un_oak_%d' % (i % 3 + 1), x, z, t, i, y=-.3, kind='wood', leaf=(5000, .24, G))
    st = stuff('st', (.3, .17, .11), kind='rock', size=.8, bump=.8, dirt=.6)
    for i, (x, z, r) in enumerate([(2.2, -1.9, .3), (-2.5, -2.5, .5), (3.0, -4.8, .8), (-1.7, .7, .18)]):
        rock(x, z, (r, r * .7, r), st, -.46, 50 + i, cut=4)
    keep = lambda x, z: np.hypot(x, z) > 1.55
    grass(75000, (-7, 7, -20, 5), (.13, .075, .018), (.75, .5, .15), (.2, .62), .011, keep=keep, clump=.3, bend=.8)
    grass(22000, (-24, 24, -60, -18), (.2, .12, .03), (.8, .52, .16), (.4, .9), .04, seed=9, bend=.7)


def bloodelf():
    """Silvermoon at dusk: marble inlaid with gold, a phoenix on its plinth, a white arch and domes, rose clouds."""
    import kit
    from kit import P, band, box, glow, lamp, lathe, panel, pave, pole, prop, ring, solid, star, stroke, stuff, sun, world
    world((.7, .4, .62), (.95, .62, .42), .85)
    sun((7, 6, -11), (1.0, .62, .38), 6.5, 2)
    panel((-3, 5, 7), (0, 1.1, 0), (1.0, .88, .82), 130, 4)
    mar = [stuff(f'mar{i}', c, kind='marble', size=1.1, deep=.8, bump=.2, rough=.28, bevel=.01, wear=.3, dirt=.5, blotch=.12) for i, c in enumerate([(.66, .56, .46), (.6, .5, .42), (.7, .61, .51)])]
    gold = stuff('gold', (.95, .58, .17), kind='metal', size=.5, deep=.4, rough=.22, metal=1)
    red = stuff('red', (.4, .025, .03), kind='marble', size=.8, deep=.7, rough=.2, bump=.15)
    wine = stuff('wine', (.2, .02, .045), kind='marble', size=.8, deep=.7, rough=.25, bump=.15)
    ruby = kit.gem('ruby', (1.0, .06, .05), 5)
    kit.ground(wine, y=-.44, z=(-22, 9), x=(-16, 16), n=(4, 4))
    out = lambda x, z: math.hypot(x, z) < 2.02
    pave((-9, 9, -22, 6), (1.0, 1.0), mar[:2] + [mar[2]], y=-.4, gap=.03, jitter=.001, skip=out, bevel=.006, turn=TAU / 8)
    # The dais: three rings of marble, a red floor, a sun with a phoenix's wings in gold.
    ring(1.42, 2.0, -.4, .1, 24, [wine, red], bevel=.006, jitter=0, gap=.02)
    band(1.98, 2.05, -.4, gold)
    lathe([(0, -.2), (1.4, -.2), (1.43, -.23), (1.4, -.26), (1.36, -.3), (1.36, -.36), (1.42, -.4), (1.42, -.5)], mar[0], 96)
    band(1.33, 1.36, -.2, gold)
    lathe([(0, 0), (1.06, 0), (1.09, -.02), (1.07, -.05), (1.03, -.08), (1.03, -.15), (1.09, -.2)], mar[2], 96)
    band(1.0, 1.025, 0, gold, h=.004)
    for i in range(24):
        a = TAU * i / 24
        star(4, .014, .045, 0, gold, h=.003, at=(math.sin(a) * .93, math.cos(a) * .93))
        box(math.sin(a + .13) * 1.36, -.33, math.cos(a + .13) * 1.36, .05, .05, .03, gold, a + .13, .004, tilt=math.pi / 4)
    band(0, .86, 0, red, h=.003)
    band(.83, .86, 0, gold, h=.006)
    star(24, .24, .34, 0, gold, h=.005)
    band(0, .2, 0, wine, h=.007)
    for s in (-1, 1):
        for k in range(6):
            a0 = .5 + k * .3
            pts = [(s * math.sin(a0 + q * .5) * (.36 + q * .42), -math.cos(a0 + q * .5) * (.36 + q * .42)) for q in np.linspace(0, 1, 8)]
            stroke(pts, [.012, .026, .033, .034, .03, .022, .012, .002], .004, gold)
    W = dict(kind='marble', size=1.2, deep=.45, bump=.15, rough=.4, bevel=.02, dirt=.6, wear=.2)
    prop('lm_sm_statue', 1.25, -4, 3.7, -.35, y=-.4, **W)
    # A wall curling round, urns and ruby lamps on it.
    for i in range(16):
        a = -2.6 + i * .1
        x, z = math.sin(a) * 5.2 - .2, math.cos(a) * 5.2 - .6
        if z > -1.4 or x > .7:
            continue
        box(x, -.05, z, .56, .7, .34, mar[i % 3], a, .02)
        box(x, .34, z, .58, .09, .46, mar[2], a, .02)
        box(x, .27, z, .57, .035, .42, gold, a, .004)
    for x, z in ((-1.15, -2.4), (2.1, -5.2)):
        o = lathe([(0, 1.05), (.12, 1.05), (.15, 1.0), (.1, .9), (.07, .5), (.09, .2), (.17, .08), (.2, -.4), (0, -.4)], mar[2], 32, True)
        o.location = P(x, 0, z)
        for y, r in ((1.02, .155), (.88, .105), (.12, .175)):
            lathe([(r, .02), (r + .015, 0), (r, -.02)], gold, 32, True).location = P(x, y, z)
        for i in range(4):
            a = TAU * (i + .5) / 4
            kit.horn((x + math.sin(a) * .1, 1.04, z + math.cos(a) * .1), .34, .022, gold, (-math.sin(a) * -.5, -math.cos(a) * -.5), .9)
        kit.crystal(x, z, .5, .075, ruby, 1.12)
        lamp((x, 1.45, z + .2), (1, .16, .12), 26, .1)
    prop('lm_sm_tree_b', -2.0, -5, 5.0, .5, y=-.4, leaf=(26000, .1, (.42, .05, .03), .35, .25, lambda c, mi, nn: (c[:, 0] > c[:, 1] * 3) & (c[:, 0] > .3)), **W)
    prop('lm_sm_tree_a', 3.6, -9, 6.0, 2, y=-.4, leaf=(20000, .14, (.6, .3, .03), .35, .25, lambda c, mi, nn: (c[:, 0] > .5) & (c[:, 2] < .15) & (c[:, 1] > .25)), **W)
    prop('lm_sm_gate', -.2, -17, 8.0, 0, y=-.4, **W)
    prop('lm_sm_home_b', -6.6, -26, 11, .2, y=-.4, **W)
    prop('lm_sm_sanctum', 2.6, -40, 11.5, -.15, y=0, **{**W, 'size': 2.4, 'bevel': .05})
    prop('lm_sunspire', -5.6, -62, 18, .4, y=0, **{**W, 'size': 3, 'bevel': .08})
    prop('lm_sm_home_b', 9.5, -34, 13, .2, y=-.4, **W)
    for i, (x, z, t) in enumerate([(-4.4, -20, 5.6), (5.5, -22, 6), (-9, -32, 8), (1.0, -34, 5), (9, -46, 9)]):
        prop('lm_sm_tree_a', x, z, t, i, y=-.4, leaf=(6000, .2, (.62, .32, .04), .35, .25, lambda c, mi, nn: (c[:, 0] > .5) & (c[:, 2] < .15) & (c[:, 1] > .25)), **W)


def draenei():
    """Azuremyst by the Exodar's wreck: its hull and roundels in the haze, violet crystal grown up through blue woods."""
    import kit
    from kit import P, band, box, crystal, gem, glow, grass, lamp, lathe, panel, prop, ring, rock, solid, star, stroke, stuff, sun, topped, world
    world((.2, .2, .62), (.42, .28, .55), .9)
    sun((-6, 7, -10), (.9, .66, 1.0), 4.4, 2)
    panel((3, 5, 7), (0, 1.1, 0), (.85, .82, 1.0), 200, 4)
    hull = [stuff(f'hull{i}', c, kind='plates', size=.9, deep=.7, bump=.4, rough=.38, metal=.35, bevel=.014, wear=.6, dirt=.6) for i, c in enumerate([(.24, .2, .38), (.2, .165, .33), (.28, .24, .43)])]
    brass = stuff('brass', (.75, .48, .24), kind='metal', size=.5, deep=.5, rough=.3, metal=1)
    deep = stuff('deep', (.05, .035, .13), kind='marble', size=.7, deep=.7, rough=.18, bump=.1)
    pink = glow('pink', (1.0, .22, .75), 4)
    blue = glow('blue', (.25, .6, 1.0), 4)
    vio = gem('vio', (.42, .1, 1.0), 1.7)
    ros = gem('ros', (1.0, .14, .6), 1.6)
    turf = stuff('turf', (.03, .065, .09), kind='grass', size=1.4, bump=.6)
    kit.ground(turf, y=-.42, hill=lambda x, z: .1 * math.sin(x * .9 + 1) * math.cos(z * .6) + max(0, abs(x) - 2.5) * .12 * min(1, max(0, .5 - z)), n=(160, 200))
    # The dais: the ship's own deck, brass-bound, a naaru's sign alight in it.
    lathe([(0, -.2), (1.3, -.2), (1.42, -.27), (1.42, -.33), (1.32, -.5)], hull[1], 12)
    ring(.6, 1.07, 0, .3, 6, hull, bevel=.02, jitter=0, gap=.03, flare=.08)
    band(1.12, 1.15, -.2, pink, h=.004)
    band(0, .6, -.004, deep, h=.003)
    band(.57, .61, .0, brass)
    band(.49, .505, .0, pink, h=.004)
    for i in range(6):
        a = TAU * i / 6
        stroke([(math.sin(a) * r, math.cos(a) * r) for r in (.66, 1.02)], .008, .002, blue)
        star(4, .03, .075, .002, brass, at=(math.sin(a + TAU / 12) * .83, math.cos(a + TAU / 12) * .83), turn=a + TAU / 12)
        stroke([(math.sin(a + q * .9) * (.12 + .3 * q), math.cos(a + q * .9) * (.12 + .3 * q)) for q in np.linspace(0, 1, 7)], [.004, .018, .024, .024, .018, .01, .002], .001, brass)
    star(6, .05, .13, .002, blue)
    lamp((0, .1, 0), (1, .35, .8), 4, .5)
    for i, (x, z, t, w, lx, m) in enumerate([(-1.3, -2.0, 1.5, .15, -.12, vio), (-1.0, -2.2, .85, .1, .15, ros), (-1.5, -1.7, .7, .09, -.3, vio), (-1.5, -2.4, 1.1, .11, -.25, vio),
                                              (1.3, -2.6, 1.9, .18, .1, vio), (1.6, -2.4, 1.15, .13, .25, ros), (1.05, -2.45, .8, .1, -.12, vio), (1.75, -2.9, 1.5, .14, .2, vio),
                                              (1.62, .5, .3, .045, .2, ros), (1.72, .4, .2, .035, .4, vio), (-1.62, .75, .26, .04, -.2, vio)]):
        crystal(x, z, t, w, m, -.45, (lx, .05), i)
    lamp((-1.6, .5, -1.5), (.65, .25, 1.0), 26, .3)
    lamp((1.8, .6, -2.0), (.75, .28, 1.0), 34, .3)
    H = dict(kind='plates', size=1.6, deep=.5, bump=.3, bevel=.04, wear=.4, rough=.5)
    prop('lm_ex_arch', 1.9, -14, 5.6, -.3, y=-.4, glowing=2.2, **H)
    lamp((2.1, 1.8, -11.6), (1, .3, .8), 190, .4)
    prop('lm_exodarhull', -2.6, -36, 14.5, .35, y=-.4, glowing=2.5, **{**H, 'size': 4, 'bevel': .1})
    lamp((-2.6, 3, -26), (1, .3, .85), 900, .6)
    prop('lm_ex_lamp', 1.75, -5.8, 2.8, .3, y=-.4, glowing=4, **H)
    lamp((1.7, 1.9, -5.4), (1, .35, .8), 40, .15)
    bark = {'Wood': (.07, .06, .1)}
    prop('un_oak_4', -3.4, -6.8, 7.4, 1.2, y=-.6, kind='wood', tint=bark, leaf=(30000, .14, (.05, .1, .2)))
    prop('un_willow_2', 7.6, -13, 9, 2, y=-.5, kind='wood', tint=bark, leaf=(22000, .2, (.075, .075, .2)))
    rng = random.Random(6)
    for i in range(28):
        z = -17 - rng.random() * 32
        x = rng.uniform(-1, 1) * (8 - z) * .32
        if -6 < x < 4 and z > -38:
            continue
        prop('un_pine_%d' % (i % 5 + 1), x, z, rng.uniform(5, 8.5), i, y=-.2, kind='wood', tint={'Wood': (.07, .06, .1), 'Green': (.03, .06, .11)}, leaf=(2500, .3, (.032, .065, .12), .3, .5))
    for i, (x, z, t) in enumerate([(5.2, -22, 6), (6.2, -23, 4), (-6.5, -26, 6.5), (3.4, -34, 6), (9, -36, 9)]):
        crystal(x, z, t, t * .1, vio, -.5, (.15 * (-1) ** i, 0), i)
    st = topped('moss', (.12, .1, .19), (.035, .08, .1), .3, .7, 1.2)
    for i, (x, z, r) in enumerate([(2.0, -1.5, .3), (-2.3, -1.2, .3), (2.7, -3.3, .7), (-2.7, -3.0, .7), (-1.3, -2.3, .4), (1.4, -2.7, .45)]):
        rock(x, z, (r, r * .7, r), st, -.42, 70 + i)
    keep = lambda x, z: np.hypot(x, z) > 1.45
    grass(50000, (-6, 6, -15, 4.5), (.012, .028, .05), (.1, .22, .33), (.1, .32), .012, keep=keep, clump=.4)


SKY = dict(
    human=dict(thick=.85, most=.86, air=(.46, .5, .62), air_sun=(1.0, .68, .42), shafts=.7, expose=1.22, colour=1.2, shadows=(.004, .006, .028), lights=(1.03, 1.0, .95),
               sky=dict(top=(.06, .19, .52), mid=(.3, .42, .62), low=(1.05, .74, .5), horizon=.47, light=(.8, .27), shine=(.9, .5, .22), halo=.14, cover=.6, bright=(1.25, .86, .58), shade=(.3, .3, .44))),
    dwarf=dict(thick=1.1, most=.8, air=(.34, .47, .76), air_sun=(.72, .66, .74), shafts=.6, expose=1.0, colour=1.16, shadows=(0, .008, .035), lights=(1.0, 1.0, 1.02),
               sky=dict(top=(.05, .16, .46), mid=(.2, .38, .7), low=(.8, .68, .7), horizon=.47, light=(.18, .3), shine=(.75, .48, .34), halo=.16, cover=.58, bright=(1.0, .85, .84), shade=(.24, .33, .54), seed=3)),
    gnome=dict(thick=1.2, most=.8, air=(.2, .46, .5), air_sun=(.8, .66, .46), shafts=.6, expose=1.0, colour=1.16, shadows=(0, .014, .026), lights=(1.02, 1.0, .97),
               sky=dict(top=(.02, .16, .24), mid=(.11, .4, .46), low=(.9, .7, .45), horizon=.47, light=(.8, .32), shine=(.9, .55, .24), halo=.15, cover=.58, bright=(.95, .8, .6), shade=(.11, .29, .35), seed=5)),
    nightelf=dict(thick=1.6, most=.85, air=(.035, .1, .26), air_sun=(.08, .22, .44), shafts=.6, shaft_c=(.2, .36, .7), expose=1.35, colour=1.12, shadows=(.004, .008, .03), bloom=1.1, bloom_from=.8,
                  sky=dict(top=(.008, .014, .08), mid=(.02, .055, .22), low=(.05, .19, .36), horizon=.47, light=(.66, .16), shine=(.16, .27, .55), halo=.11, disc=.062, disc_c=(1.5, 1.7, 2.0), stars=420, cover=.5, bright=(.2, .29, .55), shade=(.018, .033, .12), thick=.8, seed=8)),
    deathless=dict(thick=1.9, most=.88, air=(.045, .14, .115), air_sun=(.12, .25, .18), shafts=.6, shaft_c=(.2, .4, .3), expose=1.35, colour=1.14, shadows=(.004, .014, .014), bloom=1.1, bloom_from=.8,
                   sky=dict(top=(.008, .03, .036), mid=(.025, .09, .08), low=(.09, .21, .155), horizon=.47, light=(.3, .17), shine=(.1, .22, .15), halo=.15, disc=.05, disc_c=(.75, 1.1, .85), cover=.62, bright=(.15, .28, .21), shade=(.016, .05, .048), thick=.85, seed=12)),
    orc=dict(thick=.95, most=.72, air=(.5, .17, .15), air_sun=(1.05, .4, .13), shafts=.8, expose=1.05, colour=1.16, shadows=(.02, .002, .018), lights=(1.04, .99, .92),
             sky=dict(top=(.13, .035, .11), mid=(.5, .1, .09), low=(1.35, .5, .14), horizon=.5, light=(.3, .34), shine=(1.1, .4, .09), halo=.15, disc=.045, disc_c=(3.2, 2.0, .9), cover=.66, bright=(1.35, .42, .15), shade=(.16, .04, .08), rim=1.0, seed=15)),
    troll=dict(thick=1.05, most=.75, air=(.28, .4, .43), air_sun=(1.05, .56, .26), shafts=.7, expose=1.05, colour=1.18, shadows=(0, .012, .024), lights=(1.03, 1.0, .95),
               sky=dict(top=(.03, .17, .32), mid=(.2, .42, .48), low=(1.3, .62, .24), horizon=.47, light=(.62, .37), shine=(1.1, .48, .15), halo=.15, disc=.05, disc_c=(3.4, 2.4, 1.2), cover=.55, bright=(1.4, .68, .33), shade=(.24, .2, .33), rim=.9, seed=19)),
    tauren=dict(thick=1.0, most=.72, air=(.46, .34, .48), air_sun=(1.05, .6, .3), shafts=.7, expose=1.0, colour=1.17, shadows=(.012, .002, .03), lights=(1.03, 1.0, .95),
                sky=dict(top=(.05, .08, .4), mid=(.27, .23, .56), low=(1.25, .62, .36), horizon=.47, light=(.2, .32), shine=(1.0, .5, .18), halo=.15, cover=.56, bright=(1.35, .7, .45), shade=(.24, .17, .4), rim=.9, seed=23)),
    bloodelf=dict(thick=.8, most=.68, air=(.6, .32, .44), air_sun=(.95, .58, .38), shafts=.6, expose=.95, colour=1.14, shadows=(.014, 0, .02), lights=(1.02, 1.0, .97),
                  sky=dict(top=(.24, .09, .36), mid=(.66, .21, .4), low=(1.05, .58, .4), horizon=.47, light=(.76, .33), shine=(.9, .45, .2), halo=.15, cover=.58, bright=(1.4, .72, .62), shade=(.45, .16, .36), rim=.8, seed=27)),
    draenei=dict(thick=1.3, most=.82, air=(.13, .11, .38), air_sun=(.45, .26, .6), shafts=.6, expose=1.2, colour=1.14, shadows=(.006, .002, .03), bloom=1.0, bloom_from=.85,
                 sky=dict(top=(.018, .022, .15), mid=(.1, .075, .38), low=(.55, .27, .56), horizon=.47, light=(.24, .26), shine=(.4, .2, .45), halo=.16, disc=.04, disc_c=(1.7, 1.5, 1.9), stars=260, cover=.56, bright=(.6, .32, .66), shade=(.07, .055, .26), seed=31)),
)

SCENES = {f.__name__: f for f in (human, dwarf, gnome, nightelf, deathless, orc, troll, tauren, bloodelf, draenei)}

if __name__ == '__main__':
    if sys.argv[1] == 'props':
        print(' '.join(sorted(set(re.findall(r"prop\(\(?'(\w+)'", open(__file__).read())) | set(re.findall(r"'((?:un|sn|lm|hw|pk|sv|t)_\w+)'", open(__file__).read())))))
        sys.exit()
    props, work, *rest = sys.argv[1:]
    quick, grade = '--quick' in rest, '--grade' in rest
    import film
    for race in [r for r in rest if not r.startswith('--')]:
        exr = f"{work}/{race}{'-q' if quick else ''}.exr"
        if not grade:
            import kit
            random.seed(1)
            kit.begin(props, 560 if quick else 1260, 24 if quick else 36)
            SCENES[race]()
            kit.shoot(exr)
        film.make(exr, exr[:-4], SKY[race], SKY[race].get('quality', 82))
        print('made', race, os.path.getsize(exr[:-4] + '.webp') // 1000, 'KB', flush=True)
