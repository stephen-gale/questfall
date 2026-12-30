"""The classes' emblems (Steve 2026-12-30: "Make them look more complete and less like a quick svg icon"), beside a character's name and
on the New character screen: each a solid thing cut out on nothing, in its class's colour (CLASS_COLOUR, src/ui/classes.ts), what's
beside that kept dark or pale so the colour is what's read. Seen 56 px across and 22, so few parts, all bold. paint.py paints them (public/classes/)."""
from subjects import *
from mapmarks import Cut
from kit import horn as _horn


def _m(col, dark, shine=.7, grain='metal', edge=1.0, **k): return stuff(col, shine, 20, grain, dark=dark, edge=edge, **k)
INK = stuff('#0c0a10', .1, 8, 'none', edge=0)
def horn(p, pts, r0, r1, n=9): return _horn(p, pts, r0, r1, n + 9, .004)  # (smooth from root to tip, not ringed)
def _glow(col, k=1.6): return stuff(col, .2, 10, 'none', glow=k)


# ---- one a class ----

def knight():
    """A visored helm, plate on plate, on its gorget."""
    m, lo, hi = _m('#c08a50', '#5a3214', 1.0), _m('#94643a', '#3c200c', .9), _m('#eac28a', '#8a5a2a', 1.1)
    def parts(p):
        x, y, z = p.T; s = np.abs(x)
        dome = np.maximum(ball(p, (0, .28, 0), (.66, .72, .66)), -(y - .22 - .12 * (1 - s)))
        shell = ball(p, (0, .06, .02), (.74, .74, .76)); hi_y, lo_y = .3 + .12 * (1 - s) - y, y + .36 - .1 * s
        slits = np.min([box(p, (i * .21, -.03, .6), (.042, .2 - .02 * abs(i), .5), .03) for i in range(-2, 3)], 0)
        visor = np.maximum(np.maximum(np.maximum(shell, -hi_y), -lo_y), -slits); back = ball(p, (0, .06, 0), (.66, .66, .66))
        brow = np.maximum(np.abs(shell) - .06, np.abs(hi_y - .05) - .055); foot = np.maximum(np.abs(shell) - .05, np.abs(lo_y - .05) - .05); comb = np.maximum(np.maximum(s - .055, np.abs(ball(p, (0, .28, 0), (.66, .72, .66))) - .1), -(y - .3))
        chin = np.maximum(ball(p, (0, -.2, .02), (.56, .56, .62)), y + .3); neck = np.maximum(np.abs(np.hypot(x, z) - (.62 - .55 * (y + .72))) - .07, np.abs(y + .72 + .12 * (1 - s)) - .17)
        bolts = np.minimum(ball(p, (-.7, .06, .24), .1), ball(p, (.7, .06, .24), .1))
        return [(dome * .8, m), (visor * .7, m), (back, INK), (np.minimum(np.minimum(brow, foot), comb) * .7, hi), (chin * .8, lo), (neck * .6, m), (bolts, hi)]
    return Cut(parts, zoom=.93, at=(.0, -.01), tilt=(6, 14), rim='#ffe0b0', wear=1.25)


def archer():
    """A recurved bow, bound at the grip, an arrow on its string."""
    m, lo, pale = _m('#8cc44c', '#2c4c14', .6, 'wood'), _m('#5a8430', '#1c3008', .4, 'brush'), _m('#e2f4b8', '#6a8a3c', 1.0)
    B = [(-.78, -.3, 0), (-.98, -.12, .0), (-.86, .12, 0), (-.5, .4, .02), (0, .52, .04), (.5, .4, .02), (.86, .12, 0), (.98, -.12, .0), (.78, -.3, 0)]; B = [(a * 1.12, b + .2, c) for a, b, c in B]; c = curve(B, 26)
    def parts(p):
        d = np.min([rod(p, c[i], c[i + 1], *(.035 + .1 * math.sin(math.pi * np.clip(j / 25, 0, 1)) ** .7 for j in (i, i + 1))) for i in range(25)], 0)
        grip = np.min([hoop(rot(p - V(q, .71, .04), y=90), (0, 0, 0), .11, .045) for q in np.linspace(-.17, .17, 5)], 0); tips = np.min([rod(p, c[i], c[j], .085, .06) for i, j in ((3, 5), (22, 20))], 0)
        nock = (0, -.62, .02); string = np.minimum(rod(p, c[0], nock, .024), rod(p, c[-1], nock, .024))
        shaft = rod(p, (0, -.72, .16), (0, 1.0, .16), .05); head = plate(p, [(0, 1.42), (.24, .94), (.07, 1.02), (-.07, 1.02), (-.24, .94)], .12, .6, .16)
        f = np.minimum(plate(p, [(.03, -.4), (.2, -.58), (.2, -.98), (.03, -.8)], .04, .5, .16), plate(p, [(-.03, -.4), (-.2, -.58), (-.2, -.98), (-.03, -.8)], .04, .5, .16))
        return [(d * .8, m), (np.minimum(grip, tips), lo), (string, pale), (shaft, lo), (head * .8, pale), (f * .8, m)]
    return Cut(parts, zoom=.86, at=(-.08, -.08), spin=-45, rim='#e8ffc0', wear=1.25)


def mage():
    """A crystal ball on its claw-footed stand, the magic turning in it."""
    m, hi = _m('#2c9cc4', '#0a3450', .9), _m('#a0ecff', '#2c80a0', 1.1)
    def parts(p):
        x, y, z = p.T; orb = ball(p, (0, .28, 0), .68); collar = np.hypot(np.hypot(x, z) - .46, y + .4) - .1; foot = np.hypot(np.hypot(x, z) - .62, (y + .82) * 1.0) - .13; bell = np.maximum(np.hypot(x, z) - (.4 + .5 * np.clip(-.45 - y, 0, 1)), np.abs(y + .62) - .2)
        claws = np.min([horn(p, [(.42 * math.sin(a), -.42, .42 * math.cos(a)), (.68 * math.sin(a), -.22, .68 * math.cos(a)), (.72 * math.sin(a), .06, .72 * math.cos(a))], .1, .02, 6) for a in np.radians((-72, -24, 24, 72))], 0)
        return [(orb, stuff('#1c88c0', 1.6, 40, 'none', glow=.3, dark='#052a50')), (np.minimum(collar, foot), hi), (bell * .7, m), (claws, hi)]
    p = Cut(parts, zoom=.98, at=(0, -.02), tilt=(10, 0), rim='#c0f4ff', wear=.6); l = p.l; w = l.which == 0; x, y = X, Y - .24; r = np.hypot(x, y) / .66; a = np.arctan2(y, x)
    n = fbm(np.cos(a + r * 3.4) * r * 2.4 + 5, np.sin(a + r * 3.4) * r * 2.4 + 5, 5, 5); s = .5 + .5 * np.cos(a * 2 + r * 7 + 5 * (n - .5)); mist = np.clip(s ** 2.2 * smooth(1.0, .35, r) * (.4 + n), 0, 1)
    l.col += (ramp(mist, *((0, '#000000'), (.4, '#1470b8'), (.75, '#60d8ff'), (1, '#f4ffff'))) * 1.0 + star('#e0fbff', (0, .24), .3, .9, 12) + rgb('#ffffff') * (np.exp(-(((x + .27) / .13) ** 2 + ((y - .32) / .075) ** 2)) * .9)[..., None]) * (ndi.gaussian_filter(w.astype(np.float32), .7))[..., None]
    return p


def rogue():
    """A dagger, point down, and what drips off it."""
    m, hi, lo = _m('#e8c028', '#6c4a08', 1.0), _m('#fff478', '#a88414', 1.0), _m('#a88418', '#3c2a04', .4, 'brush')
    def parts(p):
        b = plate(p, [(-.27, .3), (.27, .3), (.31, -.12), (.2, -.66), (0, -1.14), (-.2, -.66), (-.31, -.12)], .17, .62); x, y, z = p.T; groove = np.maximum(np.abs(x) - .035, np.maximum(-(y + .55), y - .22)); b = np.maximum(b, -np.maximum(groove, .1 - np.abs(z)))
        g = horn(p, [(0, .38, 0), (.3, .4, 0), (.56, .24, 0)], .15, .09, 7); g = np.minimum(g, horn(p, [(0, .38, 0), (-.3, .4, 0), (-.56, .24, 0)], .15, .09, 7)); knobs = np.minimum(ball(p, (.58, .22, 0), .13), ball(p, (-.58, .22, 0), .13))
        grip = rod(p, (0, .44, 0), (0, .9, 0), .12, .13); wraps = np.min([hoop(rot(p - V(0, q, 0), x=90 - 14), (0, 0, 0), .115, .042) for q in np.linspace(.54, .86, 4)], 0)
        return [(b * .8, hi), (np.minimum(g, knobs), m), (grip, INK), (wraps, lo), (ball(p, (0, 1.04, 0), .19), m), (ball(p, (0, .38, .1), .1), stuff('#d88a10', 1.6, 34, 'ice', glow=.4))]
    q = Cut(parts, zoom=.84, at=(-.1, .1), spin=40, rim='#fff8c0', wear=1.25)
    def drop(p, x, y, r): return join(ball(p, (x, y, 0), r), horn(p, [(x, y, 0), (x, y + r * 1.3, 0), (x, y + r * 2.5, 0)], r * .8, .004, 6), .04)
    d = Cut(lambda p: [(np.minimum(drop(p, .72, -.62, .08), drop(p, .72, -.87, .105)), stuff('#f4c820', 1.6, 34, 'none', dark='#806008'))], rim='#ffffff', wear=0); q.l = Layer(q.l.col * (1 - d.l.a[..., None]) + d.l.col, np.maximum(q.l.a, d.l.a)); return q


def priest():
    """A hooded priest, hands lifted, the sun risen behind."""
    m, lo, gold, skin = _m('#eeeaf0', '#7c7890', .25, 'brush', .9), _m('#c4c0d0', '#5c5870', .2, 'brush'), _m('#f4dc9c', '#947438', 1.0), stuff('#e8b48c', .25, 12, 'brush', dark='#8c5438', glow=.3)
    def parts(p):
        x, y, z = p.T; s = np.abs(x); q = np.stack([s, y, z], -1); a = np.arctan2(x, z)
        robe = np.maximum(np.hypot(x, z * 1.15) - (.3 + .42 * np.clip(-.1 - y, 0, 2)) * (1 + .05 * np.cos(a * 11) * smooth(-.2, -.7, y)), np.abs(y + .56) - .42) * .7; chest = join(join(ball(p, (0, -.14, 0), (.42, .34, .28)), robe, .1), rod(q, (.12, .0, .0), (.34, -.04, .0), .17), .1)
        sleeve = join(rod(q, (.3, -.08, .0), (.54, -.08, .1), .17, .2), rod(q, (.54, -.08, .1), (.7, .3, .16), .21, .15), .08); cuff = np.maximum(rod(q, (.54, -.08, .1), (.72, .36, .17), .21, .17), .3 - (y + .2 * (s - .7))) * .8
        hand = join(ball(q, (.74, .53, .18), (.1, .12, .06)), np.minimum(np.min([horn(q, [(.68 + .045 * i, .58, .18), (.66 + .055 * i, .72, .2), (.655 + .06 * i, .8 - .02 * abs(i - 1), .22)], .034, .024, 4) for i in range(4)], 0), horn(q, [(.68, .5, .18), (.6, .58, .22), (.58, .66, .24)], .036, .024, 4)), .02)
        hood = join(ball(p, (0, .36, -.02), (.36, .4, .36)), horn(p, [(0, .62, -.02), (0, .78, .04), (0, .88, .1)], .16, .03, 5), .16); hole = ball(p, (0, .28, .34), (.23, .3, .32)); cowl = np.maximum(hood, -hole); lip = np.maximum(np.abs(hood) - .045, np.abs(hole) - .045) * .7
        face = join(ball(p, (0, .28, .06), (.2, .25, .2)), rod(p, (0, .32, .24), (0, .22, .29), .025, .045), .04); face = cut(face, ball(q, (.085, .31, .27), (.05, .03, .06)), .03)
        stole = np.maximum(np.maximum(np.abs(s - .15 - .06 * np.clip(-y, 0, 1)) - .075, np.abs(chest) - .045), np.maximum(-z, np.abs(y + .5) - .44)) * .7; gem = plate(p, [(0, -.1), (.1, -.24), (0, -.42), (-.1, -.24)], .1, .9, .34)
        ring = hoop(p, (0, .42, -.34), .6, .05); disc = np.maximum(np.hypot(x, y - .42) - .58, np.abs(z + .36) - .04); ry = np.min([plate(p, [(.62 * math.sin(t - .1), .42 + .62 * math.cos(t - .1)), (L * math.sin(t), .42 + L * math.cos(t)), (.62 * math.sin(t + .1), .42 + .62 * math.cos(t + .1))], .07, .7, -.34) for i, t in enumerate(np.radians(np.linspace(-84, 84, 9))) for L in ((.94, .82)[i % 2],)], 0)
        return [(chest, m), (sleeve, m), (cowl * .8, m), (face, skin), (hand, skin), (np.minimum(np.minimum(stole, lip), cuff), gold), (ring, gold), (disc, stuff('#fff6d8', .2, 10, 'brush', glow=.55)), (ry * .8, gold), (gem * .8, stuff('#ffe060', 1.5, 34, 'ice', glow=.6))]
    return Cut(parts, zoom=.88, at=(0, -.1), rim='#ffffff', wear=1.25)


def warlock():
    """A cultist deep in a pointed cowl, eyes alight, his mantle torn into points."""
    m, lo, trim = _m('#7674d8', '#201c50', .3, 'brush', .9), _m('#4c48a0', '#141034', .2, 'brush'), _m('#c4c2ff', '#5450a4', 1.0)
    def parts(p):
        x, y, z = p.T; s = np.abs(x); q = np.stack([s, y, z], -1); folds = .02 * np.cos(np.arctan2(x, z) * 9)
        hood = join(ball(p, (0, .3, -.02), (.5, .52, .5)), horn(p, [(0, .62, -.02), (0, .9, .04), (0, 1.12, .12)], .3, .03, 7), .22); mouth = join(ball(p, (0, .2, .42), (.33, .42, .42)), rod(p, (0, .5, .5), (0, .72, .5), .14, .02), .12)
        cowl = np.maximum(hood, -mouth) + folds * .6; lip = np.maximum(np.abs(hood) - .05, np.abs(mouth) - .05) * .7
        body = np.maximum(np.hypot(x * .92, z * 1.25) - (.4 + .5 * np.clip(-y - .1, 0, .9)) - folds, np.abs(y + .52 + .07 * np.cos(x * 16)) - .44) * .7
        def cape(hem, R, k, th): e = -hem - .13 * np.abs(((np.arctan2(x, z) / math.tau * 14 + .5) % 1) * 2 - 1); return np.maximum(np.abs(np.hypot(x * .92, z * 1.2) - (R + k * np.sqrt(np.clip(-y - .02, 0, 1)))) - th - folds * .5, np.maximum(y + .02, e - y)) * .5, np.abs(y - e - .02) - .022
        sp, h1 = cape(.36, .22, .62, .05); s2, h2 = cape(.62, .2, .68, .04); edge = np.minimum(np.maximum(h1, sp - .02), np.maximum(h2, s2 - .02)) * .5; sp = np.minimum(sp, s2)
        eyes = ball(rot(q - V(.13, .22, .3), z=-18), (0, 0, 0), (.085, .038, .05)); gem = ball(p, (0, -.3, .66), (.11, .14, .08))
        return [(cowl * .8, m), (body, lo), (sp, m), (edge, _m('#9c98ec', '#38347c', .8)), (hood + .1, stuff('#08060f', 0, 8, 'none', edge=0)), (lip, trim), (eyes, _glow('#c8ff70', 2.4)), (gem, stuff('#90f040', 1.4, 34, 'ice', glow=.8))]
    return Cut(parts, zoom=.92, at=(0, -.04), rim='#d0ccff', wear=1.25)


def paladin():
    """A warhammer before a blazing sun."""
    m, hi, lo = _m('#ee7cae', '#7c2450', .9), _m('#ffd4e6', '#b0587c', 1.1), _m('#a8426c', '#481028', .5, 'brush')
    def parts(p):
        x, y, z = p.T; r = np.hypot(x, y); disc = np.maximum(r - .6, np.abs(z + .3) - .07); ring = hoop(p, (0, 0, -.22), .6, .055); ry = None
        for i in range(16):
            t = i * math.tau / 16; L, w = (1.06, .125) if i % 2 == 0 else (.88, .09); u, v = (math.sin(t), math.cos(t)), (math.cos(t), -math.sin(t)); e = plate(p, [(u[0] * .6 + v[0] * w, u[1] * .6 + v[1] * w), (u[0] * L, u[1] * L), (u[0] * .6 - v[0] * w, u[1] * .6 - v[1] * w)], .1, .7, -.3); ry = e if ry is None else np.minimum(ry, e)
        q = rot(p, z=38); X_, Y_, Z_ = q.T; head = box(q, (0, .42, .12), (.4, .2, .2), .05); caps = np.minimum(box(q, (-.42, .42, .12), (.075, .27, .26), .04), box(q, (.42, .42, .12), (.075, .27, .26), .04)); boss = ball(q, (0, .42, .3), (.14, .14, .08))
        haft = rod(q, (0, .66, .12), (0, -.78, .12), .075); wr = np.min([hoop(rot(q - V(0, k, .12), x=90 - 12), (0, 0, 0), .07, .03) for k in np.linspace(-.66, -.24, 6)], 0); pom = ball(q, (0, -.86, .12), .13)
        return [(disc, m), (ring, hi), (ry * .8, m), (head, hi), (caps, m), (boss, stuff('#fff4c0', 1.4, 30, 'none', glow=.7)), (haft, lo), (wr, hi), (pom, hi)]
    return Cut(parts, zoom=.93, rim='#ffe0ee', wear=1.25)


def shaman():
    """A carved totem's face, feathered, lightning in its eyes."""
    m, lo, hi = _m('#2c78d8', '#0a2458', .35, 'wood'), _m('#1a4c9c', '#061840', .3, 'wood'), _m('#a8d4ff', '#3468a8', .7, 'bone')
    def parts(p):
        x, y, z = p.T; s = np.abs(x); q = np.stack([s, y, z], -1); f = join(box(p, (0, -.1, 0), (.62, .82, .36), .22), ball(p, (0, .4, .02), (.72, .5, .42)), .12)
        eye = ball(rot(q - V(.33, .22, .46), z=20), (0, 0, 0), (.24, .15, .26)); gob = box(p, (0, -.48, .5), (.46, .27, .3), .1); f = cut(cut(f, eye, .05), gob, .04)
        brow = horn(q, [(.04, .36, .46), (.34, .54, .44), (.68, .44, .26)], .1, .07, 8); nose = join(rod(p, (0, .34, .44), (0, .0, .54), .08, .13), ball(q, (.12, -.04, .5), .09), .06); lips = np.maximum(np.abs(gob) - .05, np.abs(z - .38) - .07)
        teeth = np.min([box(q, (i, j, .34), (.085, .1, .1), .035) for i in (.1, .31) for j in (-.36, -.6)], 0); tusk = horn(q, [(.42, -.62, .42), (.56, -.44, .56), (.5, -.14, .56)], .09, .015, 7)
        marks = np.maximum(np.min([np.abs(y + .0 + .11 * i - .3 * (s - .55)) - .028 for i in range(3)], 0), np.maximum(np.abs(f) - .025, .44 - s)); marks = np.maximum(marks, -z) * .7
        fe = None
        for t, L in ((0, .62), (24, .58), (48, .5)):
            t = math.radians(t); u, v = (math.sin(t), math.cos(t)), (math.cos(t), -math.sin(t)); b = (.5 * u[0], .42 + .32 * u[1]); o = [(b[0] + u[0] * a * L + v[0] * w, b[1] + u[1] * a * L + v[1] * w) for a, w in ((0, .07), (.6, .13), (1, .0), (.6, -.13), (0, -.07))]; e = plate(q, o, .07, .5, -.1); fe = e if fe is None else np.minimum(fe, e)
        return [(f * .85, m), (np.minimum(brow, nose), m), (lips, lo), (np.minimum(teeth, tusk), hi), (marks, hi), (ball(rot(q - V(.33, .2, .28), z=20), (0, 0, 0), (.15, .08, .12)), _glow('#c8f0ff', 2.2)), (box(p, (0, -.1, -.02), (.5, .7, .24), .1), INK), (fe * .8, hi)]
    return Cut(parts, zoom=.86, at=(0, -.1), tilt=(4, 12), rim='#b0dcff', wear=1.25)


def druid():
    """A bear's head, turned to look at you."""
    fur, pale, dark = stuff('#e8720c', .1, 8, 'fur', dark='#5c2002', edge=.5), stuff('#ffb064', .1, 8, 'fur', dark='#9c4c10', edge=.5), stuff('#1c0c08', .9, 18, 'brush')
    def parts(p):
        x, y, z = p.T; s = np.abs(x); q = np.stack([s, y, z], -1)
        d = join(ball(p, (0, .16, -.05), (.68, .6, .55)), ball(q, (.42, -.22, -.1), (.42, .46, .44)), .16); d = join(d, ball(p, (0, .44, .16), (.42, .26, .34)), .14); d = join(d, rod(q, (.1, .26, .5), (.34, .34, .36), .1, .09), .07); d = cut(d, ball(q, (.27, .16, .56), (.13, .09, .16)), .05)
        ear = cut(ball(q, (.56, .66, -.08), (.25, .27, .15)), ball(q, (.56, .66, .08), (.14, .16, .12)), .04); inner = ball(q, (.56, .65, -.02), (.15, .17, .1))
        muz = join(ball(p, (0, -.16, .54), (.31, .26, .38)), ball(q, (.14, -.24, .72), (.19, .16, .19)), .08); jaw = ball(p, (0, -.52, .42), (.24, .14, .34)); mouth = ball(p, (0, -.38, .5), (.25, .14, .34)); nose = join(ball(p, (0, -.02, .92), (.17, .115, .1)), rod(p, (0, -.1, .92), (0, -.22, .91), .025), .03)
        ruff = join(ball(q, (.36, -.3, -.22), (.52, .56, .36)), ball(p, (0, -.62, -.2), (.5, .34, .36)), .15)
        fang = np.minimum(horn(q, [(.17, -.34, .78), (.17, -.42, .82), (.155, -.53, .8)], .05, .006, 5), horn(q, [(.1, -.5, .7), (.1, -.44, .72), (.1, -.38, .72)], .035, .006, 5))
        return [(np.minimum(d, ruff), fur), (ear, fur), (inner, pale), (muz, pale), (jaw, pale), (mouth, stuff('#7c1410', .4, 12, 'brush')), (nose, dark), (fang, FANG), (ball(q, (.255, .17, .475), .062), _glow('#ffe070', 1.3)), (ball(q, (.245, .168, .528), (.03, .034, .03)), INK)]
    c = Cut(parts, zoom=.95, at=(0, -.02), tilt=(2, 20), rim='#ffd8a0', wear=1.25); l = c.l; f = furry(l, 0, .9, 3, .16); k = ndi.gaussian_filter(np.isin(l.which, (4, 5, 6, 7, 8, 9)).astype(np.float32), .8)[..., None]; c.l = Layer(f.col * (1 - k) + l.col * k, f.a); return c


def dreadknight():
    """A death's head, crowned, cold light in its sockets."""
    m, lo, hi = _m('#b43048', '#3c0814', .4, 'bone'), _m('#8c1c30', '#30060e', 1.0), _m('#e06878', '#741428', 1.0); S0 = skull(m, eyes='#a8f0ff')
    def parts(p):
        x, y, z = p.T; b = S0(p * V(1, 1, 1) + V(0, .1, 0)); a = np.arctan2(x, z); R = np.hypot(x, z * 1.02); sp = np.abs(((a / math.tau * 8 + .5) % 1) - .5) * 2
        top = .62 + .56 * (1 - sp) - .06; crown = np.maximum(np.abs(R - (.64 + .16 * np.clip(y - .3, 0, 1))) - .045, np.maximum(y - top, .32 - y)) * .5; band = np.maximum(np.abs(R - .665) - .06, np.abs(y - .4 + .1 * smooth(.3, 0, np.abs(x))) - .085) * .7
        rims = np.maximum(np.abs(R - (.665 + .16 * np.clip(y - .3, 0, 1))) - .055, np.abs(y - top + .03) - .035) * .45; gem = plate(p, [(0, .62), (.14, .4), (0, .16), (-.14, .4)], .12, .8, .72); setg = plate(p, [(0, .7), (.2, .4), (0, .08), (-.2, .4)], .08, .8, .69)
        return b + [(crown, lo), (np.minimum(band, rims), hi), (gem * .8, stuff('#70d8ff', 1.6, 34, 'ice', glow=.7)), (setg * .8, hi)]
    return Cut(parts, zoom=.88, at=(0, -.11), tilt=(3, 12), rim='#ffb0b8', wear=1.25)


ICONS = {f'classes/{f.__name__}': f for f in (knight, archer, mage, rogue, priest, warlock, paladin, shaman, druid, dreadknight)}
