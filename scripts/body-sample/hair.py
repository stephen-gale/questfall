# WoW's hair for its Human men, as big overlapping locks over a close cap: make(<style>, <build.py's own names>)
import math, numpy as np
unit = lambda v: v / max(np.linalg.norm(v), 1e-9); r = math.radians
def make(style, G):
    scalp, HC, loft, PID = G['scalp'], G['HC'], G['loft'], 7
    rng = np.random.default_rng(7); j = lambda s: float(rng.uniform(-s, s))
    S = lambda a, e, o: scalp(r(a), r(e), o)
    def D(a, dy, o, y0=-4):      # (hanging free: as far out as his head is at the ears, dy below its middle)
        p = scalp(r(a), r(y0), o); return np.array([p[0], HC[1] + dy, p[2]])
    def strand(P, wide, thick, root=.6, tip=.04, n=8, pid=PID):
        P = [np.array(p, float) for p in P]; P = [2 * P[0] - P[1]] + P + [2 * P[-1] - P[-2]]; C_, m = [], len(P) - 3
        for i in range(n):
            t = i / (n - 1) * m; k = min(int(t), m - 1); u = t - k; a, b, c, d = P[k:k + 4]; C_.append(.5 * (2 * b + (c - a) * u + (2 * a - 5 * b + 4 * c - d) * u * u + (3 * b - a - 3 * c + d) * u ** 3))
        R = []
        for i, c in enumerate(C_):
            t = i / (n - 1); tan = unit(C_[min(i + 1, n - 1)] - C_[max(i - 1, 0)]); ref = c - HC; ref = ref * [1, .15 if ref[1] < 0 else 1, 1]; up = unit(ref - tan * (ref @ tan)); sd = np.cross(tan, up)
            k = root + (1 - root) * min(t / .35, 1) if t < .55 else max(tip, 1 - ((t - .55) / .45) ** 1.6)
            R.append([c + sd * wide * k, c + sd * wide * .5 * k + up * thick * k, c + up * thick * 1.3 * k, c - sd * wide * .5 * k + up * thick * k, c - sd * wide * k, c - up * thick * .5 * k])
        loft('lock', R, pid + j(.4), 'head', cap=True)
    if style in ('loose', 'long'):      # parted in the middle, hanging to the jaw (or the shoulders, swept off the brow)
        L = -.165 if style == 'loose' else -.225
        for sg in (1, -1):
            for a, w, o, cut in ((52, .030, .006, 0), (70, .036, .020, .022), (88, .034, .008, -.012), (108, .040, .024, .016), (128, .036, .010, -.004), (148, .040, .025, .020), (168, .036, .012, 0)):
                a_ = a + j(3); end = L + cut + j(.010); fr = 5 + a * .12; bow = .010 + j(.006); lean = (6 if a < 80 else -5) + j(4)
                strand([S(sg * fr, 80 - (a < 75) * 18, o * .5), S(sg * (18 + a * .54), 58 - (a < 75) * 12, o + .010), S(sg * a_, 22, o + .014), D(sg * (a_ - lean * .3), -.05, o + .010), D(sg * (a_ + 1), (end - .05) / 2 - .01, o + .006 + bow), D(sg * (a_ - lean), end, o + (-.012 if style == 'loose' else .010))], w, .012, root=.7)
            for a, y0, w in ((60, -.04, .012), (98, -.05, .014), (138, -.05, .014)):      # (a few loose ends between them)
                strand([S(sg * a, 34, .024), S(sg * (a + 4), 10, .030), D(sg * (a + 2), -.07, .032), D(sg * (a - 4), L + .035 + j(.015), .024)], w, .006, tip=.02)
            if style == 'loose':      # (the fringe: locks falling from the parting across his brow)
                strand([S(sg * 2, 66, .014), S(sg * 17, 48, .030), S(sg * 36, 24, .030), D(sg * 45, -.050, .022), D(sg * 45, -.135, .010)], .024, .010)
                strand([S(sg * 2, 60, .012), S(sg * 10, 45, .026), S(sg * 22, 26, .024), S(sg * 30, 4, .016), S(sg * 32, -10, .006)], .014, .007)
            else: strand([S(sg * 6, 56, .010), S(sg * 24, 50, .032), S(sg * 50, 32, .032), D(sg * 66, -.03, .022), D(sg * 64, -.12, .016), D(sg * 58, -.20, .012)], .028, .011)
        strand([S(180, 84, .010), S(180, 50, .022), S(180, 15, .024), D(180, -.06, .022), D(180, L + .01, .010)], .040, .012)
    if style == 'tail':      # swept back to a tie high at the back, the tail falling to his shoulders, a lock either side of his face
        tie = S(180, 26, .040); back = unit(np.array([0, .22, -1.]))
        for sg in (1, -1):
            for n_, (a, e) in enumerate(((7, 38), (22, 37), (38, 33), (54, 24), (70, 10), (86, 2), (104, -6), (124, -28), (148, -44), (170, -50))):
                o = .010 + .008 * (n_ % 2); P = [S(sg * a, e, .001)]
                for t in (.25, .5, .75): a2 = a + (180 - a) * t ** (.75 if e < 20 else 1.5); e2 = (e + (26 - e) * t) + (34 if a < 60 else 22 if a < 90 else 6) * math.sin(math.pi * t); P.append(S(sg * a2, e2, o + .010 * t))
                strand(P + [tie - back * .012], .027, .009, root=.8, tip=.5)
            strand([S(sg * 30, 42, .008), S(sg * 48, 30, .026), D(sg * 58, -.02, .024), D(sg * 57, -.10, .020), D(sg * 50, -.185, .008)], .018, .008)
            strand([S(sg * 40, 36, .006), S(sg * 60, 20, .020), D(sg * 66, -.05, .016), D(sg * 64, -.125, .006)], .010, .005)
        ring = [[tie + back * q + np.array([math.cos(t), math.sin(t), 0]) * w for t in np.arange(8) * math.pi / 4] for q, w in ((-.014, .016), (-.010, .028), (.012, .028), (.018, .018))]; loft('tie', ring, 10, 'head', cap=True)
        for k, (x, L, w) in enumerate(((0, .27, .044), (.045, .24, .036), (-.045, .25, .036), (.080, .18, .028), (-.080, .19, .028), (.025, .30, .030), (-.030, .22, .034), (.0, .16, .040))):
            o = .016 * (k % 3); strand([tie + back * .004, tie + back * (.060 + o) + [x * .5, .022, 0], tie + back * (.100 + o) + [x, -.04, 0], tie + back * (.092 + o) + [x * 1.25, -.04 - (L - .04) * .5, 0], tie + back * (.050 + o) + [x * 1.1, -L, 0]], w, .015, root=.45)
    if style == 'spiky':      # stood up off the brow in great tufts, thrown back at the sides, sideburns to the jaw
        for lay, (e0, n, L, lean, w) in enumerate(((38, 5, .125, .30, .029), (56, 5, .150, .6, .033), (76, 4, .145, 1.0, .036))):
            for i in range(n):
                a = (i - (n - 1) / 2) * (24 if lay == 0 else 38 if lay == 1 else 58); e = e0 - abs(a) * (.16 if lay == 0 else .26); p = S(a, e, -.004); d = unit(unit(p - HC) * [1.2, 1, .7] + [0, .55, -lean]); q = p + d * L * (1 + j(.16)) + [0, .012, 0]
                strand([p, p + unit(p - HC) * L * .28 + d * L * .1, p * .42 + q * .58 + unit(p - HC) * .014, q], w, .015, root=.8, n=6)
        for sg in (1, -1):
            for a, e, dx, dy, dz, w in ((58, 26, .050, .115, -.05, .027), (74, 14, .055, .085, -.085, .029), (96, 8, .050, .050, -.11, .030), (84, 36, .045, .120, -.09, .033), (116, 22, .035, .075, -.13, .035), (146, 34, .015, .090, -.13, .037), (112, -10, .035, .000, -.11, .029), (138, 4, .012, .025, -.125, .035), (165, 10, .0, .040, -.13, .036), (134, -26, .012, -.050, -.080, .030), (162, -22, .0, -.050, -.085, .034), (150, -42, .0, -.085, -.035, .028)):
                p = S(sg * a, e, -.003); o_ = unit(p - HC); q = p + np.array([sg * dx, dy, dz]) * (1 + j(.1)); strand([p, p + o_ * .020 + (q - p) * .22, (p + q) / 2 + o_ * .020, q], w, .013, root=.85, n=6)
            strand([S(sg * 70, 20, .004), S(sg * 75, 2, .012), D(sg * 75, -.045, .011), D(sg * 68, -.115, .003)], .021, .008, root=.9)
        strand([S(180, 62, 0), S(180, 52, .035), S(180, 44, .085), S(180, 40, .150)], .038, .015, root=.85, n=6)
    if style == 'long':      # (a full short beard and moustache)
        for lay in (0, 1):
            for a in np.arange(-66, 67, 12) + 6 * lay:
                if abs(a) > 66: continue
                f = 1 - abs(a) / 90; e = np.interp(abs(a), [0, 20, 45, 66], [-48, -46, -39, -28]) - 5 * lay
                p = S(a, e, .001); strand([p, S(a, e - 7, .012 + .006 * f), S(a * .95, e - 15 - 5 * f, .014 + .012 * f)], .019, .007, root=.8, n=5)
        for sg in (1, -1): strand([S(sg * 2, -36.5, .002), S(sg * 11, -38, .008), S(sg * 21, -44, .008), S(sg * 23, -54, .008)], .008, .005, root=.8, n=6)
