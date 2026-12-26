"""The things the painted icons show that the game has no model of: skulls, fists, hands, paws, jaws, arrows, boots, wings...
Each is a function of points for `solid` (kit.py), about two across, facing you."""
from kit import *

RED = stuff('#a01418', 0.5, 16, 'brush'); GUM = stuff('#8c1a22', 0.9, 18, 'brush'); FUR = stuff('#7a4a26', 0.08, 8, 'fur', edge=0.4); PAD = stuff('#33201a', 0.4, 12, 'brush')
CLAW = stuff('#efe0bc', 0.8, 20, 'bone', dark='#6a4426'); BLACK = stuff('#15101a', 0.4, 14, 'brush')


def skull(m=BONE, jaw=0.0, eyes=None):
    """A skull, its jaw dropped by `jaw`; `eyes`: a glow in its sockets."""
    g = stuff(eyes, 0, 8, 'none', glow=2.6) if eyes else None
    def parts(p):
        d = ball(p, (0, .27, -.05), (.64, .6, .66)); d = join(d, ball(p, (0, -.1, .2), (.42, .34, .4)), .18)
        for s in (-1, 1):
            d = join(d, rod(p, (s * .46, -.04, .2), (s * .2, -.2, .52), .12, .1), .1); d = join(d, rod(p, (s * .44, .27, .44), (s * .1, .15, .64), .1, .08), .08)
            d = cut(d, ball(p, (s * .25, .03, .62), (.19, .165, .4)), .04); d = cut(d, ball(p, (s * .62, .1, .25), (.12, .2, .2)), .1)
        d = cut(d, join(rod(p, (-.06, -.22, .66), (0, -.04, .7), .055, .03), rod(p, (.06, -.22, .66), (0, -.04, .7), .055, .03), .03), .03)
        y = -.62 * jaw; j = join(rod(p, (-.44, -.18, .02), (-.27, -.6 + y, .34), .1), rod(p, (.44, -.18, .02), (.27, -.6 + y, .34), .1), .05); j = join(j, rod(p, (-.2, -.7 + y, .42), (.2, -.7 + y, .42), .11), .12)
        t = None
        for i in range(6):
            x = (i - 2.5) * .1; z = .58 - abs(x) * .4
            for a, b in ((-.3, -.44), (-.63 + y, -.49 + y)):
                e = rod(p, (x, a, z - .03), (x * 1.02, b, z), .05, .038); t = e if t is None else np.minimum(t, e)
        out = [(np.minimum(d, j), m), (t, FANG if m is BONE else m)]
        if g: out.append((np.minimum(ball(p, (-.25, .02, .4), .085), ball(p, (.25, .02, .4), .085)), g))
        return out
    return parts


def fist(m=SKIN, cuff=None, guard=False, glove=None):
    """A fist held up, its curled fingers towards you and the thumb folded across them, each a chain of joints as a hand's are (the bag's
    gloves are made the same way: src/gearShots.ts); `guard`: a studded knuckleduster and a band at the wrist; `glove`: a fingerless glove, its
    edge turned back on each finger, strapped at the wrist."""
    F = []
    for i, (x, y, L, r) in enumerate(((-.45, .4, .46, .168), (-.145, .47, .52, .172), (.16, .43, .49, .166), (.44, .31, .42, .148))):
        u = (i - 1.5) * .035; F.append((r, [(x * .92, y - .1, -.32), (x, y + .02, .1), (x - u, y - .1, .36), (x - u * 2.4, y - L, .4), (x - u * 2.4, y - L - .06, .14)]))
    def parts(p):
        d = join(box(p, (0, .02, -.2), (.55, .4, .24), .2), ball(p, (-.3, -.42, .02), (.36, .34, .34)), .16); d = join(d, ball(p, (.3, -.4, -.02), (.32, .36, .3)), .16)  # (the hand, and the two pads of its heel)
        f = None
        for r, q in F:
            a = join(rod(p, q[0], q[1], r * 1.02, r * 1.08), rod(p, q[1], q[2], r * 1.08, r * 1.04), .05); a = join(a, rod(p, q[2], q[3], r * 1.04, r * .9), .035); a = join(a, rod(p, q[3], q[4], r * .9, r * .8), .03)
            f = a if f is None else np.minimum(f, a)
        t = join(rod(p, (-.44, -.52, .0), (-.66, -.2, .3), .2, .175), rod(p, (-.66, -.2, .3), (-.34, -.06, .62), .175, .165), .06); t = join(t, rod(p, (-.34, -.06, .62), (.04, -.13, .66), .165, .125), .03)
        w = cuff or m; arm = rod(p, (.02, -.5, -.1), (.04, -1.0, -.16), .36, .36)
        if glove:
            g = None
            for r, q in F:
                n = V(*q[3]) - V(*q[2]); c = V(*q[2]) + n * .3; n /= np.sqrt(n @ n); h = (p - c) @ n; e = np.maximum(join(rod(p, q[0], q[1], r * 1.1, r * 1.16), join(rod(p, q[1], q[2], r * 1.16, r * 1.12), rod(p, q[2], q[3], r * 1.12, r * 1.04), .03), .05), h)
                e = np.minimum(e, np.maximum(rod(p, q[2], q[3], r * 1.24, r * 1.2), np.abs(h + .03) - .035)); g = e if g is None else np.minimum(g, e)
            b = V(-.34, -.06, .62) - V(-.66, -.2, .3); c = V(-.66, -.2, .3) + b * .4; b /= np.sqrt(b @ b); h = (p - c) @ b; b0 = np.maximum(join(rod(p, (-.44, -.52, .0), (-.66, -.2, .3), .22, .2), rod(p, (-.66, -.2, .3), (-.34, -.06, .62), .2, .185), .06), h)
            g = join(np.minimum(g, b0), join(d, arm, .16) - .02, .03)
            strap = np.maximum(rod(p, (.02, -.5, -.1), (.04, -1.0, -.16), .45, .45), np.abs(p[:, 1] + .84 - p[:, 0] * .1) - .1)
            return [(np.minimum(f, t), m), (g, glove), (strap, w), (rod(p, (.04, -.98, -.16), (.08, -1.9, -.26), .4, .5), glove), (box(p, (-.12, -.85, .34), (.12, .13, .06), .03), GOLD)]
        out = [(np.minimum(join(join(d, arm, .16), f, .025), t), m), (rod(p, (.04, -.98, -.16), (.08, -1.9, -.26), .43, .54), w)]
        if guard:
            c = [(q[2][0] * .3 + q[3][0] * .7, q[2][1] * .85 + q[3][1] * .15 + .05, q[2][2] + r + .0) for r, q in F]; k = rod(p, (c[0][0] - .14, c[0][1] - .1, c[0][2] - .12), c[0], .06, .085)
            for a, b in zip(c, c[1:]): k = join(k, rod(p, a, b, .085), .03)
            k = join(k, rod(p, c[3], (c[3][0] + .13, c[3][1] - .08, c[3][2] - .14), .085, .06), .03)
            for x, y, z in c: k = join(k, rod(p, (x, y, z), (x, y + .03, z + .13), .1, .045), .03)
            out.append((k, guard)); out.append((hoop(rot(p - V(.04, -.98, -.16), x=90), (0, 0, 0), .42, .075), guard))
        return out
    return parts


def hand(m=SKIN, spread=1.0, curl=0.0, bony=0.0, cuff=None, claws=None):
    """An open hand, palm towards you, fingers up; `curl` brings them forward, `bony` thins them to a dead man's."""
    r = .135 * (1 - .42 * bony)
    def parts(p):
        k = .1 if bony < .5 else .05; c = None; d = box(p, (0, -.3, 0), (.36, .36, .13), .13) if bony < .5 else np.minimum.reduce([rod(p, (x, -.04, 0), (x * .45, -.62, 0), .075, .085) for x in (-.3, -.1, .11, .31)])
        for i, (x, a, L) in enumerate(((-.3, 17, .62), (-.1, 5, .74), (.11, -6, .7), (.31, -18, .54))):
            a = math.radians(a * spread); u = (-math.sin(a), math.cos(a)); q = [(x, -.02, 0), (x + u[0] * L * .5, u[1] * L * .5, .05 + curl * .28), (x + u[0] * L * (1 - .3 * curl), u[1] * L * (1 - .45 * curl), .1 + curl * .85)]
            f = horn(p, q, r, r * .72, 7, .02)
            if bony:
                for j in (0, 1): f = join(f, ball(p, q[j], r * 1.45), .05)
            d = join(d, f, k)
            if claws: e = horn(p, [q[2], (q[2][0] + u[0] * .13, q[2][1] + u[1] * .13, q[2][2] + .04), (q[2][0] + u[0] * .2, q[2][1] + u[1] * .27, q[2][2] + .16)], r * .75, .01, 5); c = e if c is None else np.minimum(c, e)
        q = [(.3, -.42, .04), (.58, -.22, .14 + curl * .2), (.74, .08, .2 + curl * .5)]; d = join(d, horn(p, q, r * 1.2, r * .8, 7), k)
        if claws: c = np.minimum(c, horn(p, [q[2], (.79, .2, .26 + curl * .5), (.79, .34, .36 + curl * .5)], r * .75, .01, 5))
        d = join(d, rod(p, (0, -.55, -.02), (0, -1.5, -.1), .25, .3), .12) if bony < .5 else join(d, np.minimum.reduce([ball(p, (0, -.66, 0), (.22, .12, .12)), rod(p, (-.11, -.72, 0), (-.15, -1.6, -.1), .085, .11), rod(p, (.12, -.72, 0), (.15, -1.6, -.1), .07, .09)]), .05); out = [(d, m)]
        if claws: out.append((c, claws))
        if cuff: out.append((rod(p, (0, -.98, -.05), (0, -1.6, -.1), .37, .46), cuff))
        return out
    return parts


def paw(m=FUR, claws=CLAW, out=1.0):
    """A beast's paw coming down at you, claws out."""
    def parts(p):
        d = join(ball(p, (0, .3, -.35), (.68, .75, .5)), ball(p, (0, .02, -.05), (.6, .45, .4)), .25); c = None
        for x, y in ((-.5, -.2), (-.18, -.36), (.18, -.36), (.5, -.2)):
            d = join(d, ball(p, (x, y, .16), (.215, .26, .27)), .07)
            e = horn(p, [(x, y - .06, .34), (x * 1.08, y - .26, .52), (x * 1.1, y - .42 - .22 * out, .42)], .1, .008, 7); c = e if c is None else np.minimum(c, e)
        return [(d, m), (c, claws)]
    return parts


def talons(n=3, m=CLAW, base=FUR):
    """Hooked claws from above, side by side."""
    def parts(p):
        c = b = None
        for i in range(n):
            x = (i - (n - 1) / 2) * (1.36 / n); y = -.08 * abs(i - (n - 1) / 2)
            e = horn(p, [(x + .3, .62 + y, 0), (x + .16, .2 + y, .32), (x - .12, -.3 + y, .22), (x - .42, -.74 + y, -.05)], .185, .008, 10, power=.8); c = e if c is None else np.minimum(c, e)
            f = ball(p, (x + .32, .74 + y, -.1), (.27, .3, .3)); b = f if b is None else join(b, f, .1)
        return [(c, m), (join(b, ball(p, (.35, 1.1, -.3), (.9, .5, .4)), .15), base)]
    return parts


def maw(m=GUM, teeth=FANG, gape=1.0):
    """Jaws agape, seen from the front: gums and fangs round a dark throat."""
    def parts(p):
        g = t = None
        for up in (1, -1):
            pts = [(math.cos(a) * .86, up * (.3 * gape + .34 * math.sin(a)), .1 + .28 * math.sin(a)) for a in np.linspace(.05, math.pi - .05, 7)]
            e = horn(p, pts, .17, .17, 11, .06); g = e if g is None else np.minimum(g, e)
            for i, a in enumerate(np.linspace(.16, math.pi - .16, 9)):
                L = (.2, .52, .26, .2, .2, .2, .26, .52, .2)[i] * (1 if up > 0 else .85); x, y, z = math.cos(a) * .84, up * (.22 * gape + .34 * math.sin(a)), .2 + .28 * math.sin(a)
                f = horn(p, [(x, y, z), (x * .98, y - up * L * .55, z + .1), (x * .9, y - up * L, z + .04)], .1 if L > .3 else .075, .008, 5); t = f if t is None else np.minimum(t, f)
        return [(g, m), (t, teeth)]
    return parts


def arrow(head=STEEL, shaft=WOOD, wing=None, long=2.4, big=1.0, barbs=1.0, fletch=True):
    """An arrow pointing up, its head in the middle of the picture's top half."""
    w = wing or stuff('#b02020', .1, 8, 'fur')
    H = [(0, .95), (.2 * big, .5), (.3 * big, .16 - .1 * barbs), (.13 * big, .22), (.07, .1), (-.07, .1), (-.13 * big, .22), (-.3 * big, .16 - .1 * barbs), (-.2 * big, .5)]
    def parts(p):
        out = [(plate(p, H, .09, .55), head), (rod(p, (0, .2, 0), (0, .3 - long, 0), .05), shaft), (np.minimum(hoop(rot(p, x=90), (0, 0, -.08), .06, .03), hoop(rot(p, x=90), (0, 0, 0), .06, .03)), GOLD)]
        if fletch:
            y = .3 - long; f = plate(p, [(.04, y + .62), (.24, y + .4), (.24, y - .02), (.04, y + .14)], .03); f = np.minimum(f, plate(p, [(-.04, y + .62), (-.24, y + .4), (-.24, y - .02), (-.04, y + .14)], .03)); out.append((f, w))
        return out
    return parts


def boot(m=LEATHER, sole=stuff('#2a1a12', .2, 10, 'brush'), trim=GOLD):
    """A boot, toe to the left, sole down."""
    def parts(p):
        x, y, z = p.T; leg = rod(p, (.26, -.35, 0), (.36, .8, 0), .27, .4); d = join(leg, rod(p, (.24, -.46, 0), (-.46, -.55, 0), .29, .24), .22); d = join(d, ball(p, (-.5, -.52, 0), (.3, .22, .26)), .1)
        d = np.maximum(d, -(y + .7)); d = np.maximum(d, y - .86); d = cut(d, rod(p, (.36, .78, 0), (.38, 1.3, 0), .3), .03)
        foot = np.maximum(join(rod(p, (.24, -.46, 0), (-.46, -.55, 0), .34, .29), ball(p, (-.5, -.55, 0), (.36, .3, .31)), .1), np.abs(y + .73) - .055); s = np.minimum(foot, box(p, (.3, -.84, 0), (.23, .13, .27), .04))
        cuff = np.maximum(np.maximum(leg - .055, -(leg + .06)), np.abs(y - .74 + .1 * x) - .13); strap = np.maximum(np.maximum(leg - .045, -(leg + .06)), np.abs(y - .02 + .35 * (x - .3)) - .07)
        buck = np.abs(box(p, (.2, .06, .33), (.1, .1, .03), .02)) - .025; return [(d, m), (s, sole), (cuff, m if trim is None else trim), (strap, sole), (buck, GOLD)]
    return parts


def feathers(m, sides=(1,), n=8, root=(0.1, -.45), long=1.25):
    """A wing (or a pair), its feathers fanned up and out."""
    def parts(p):
        d = None
        for s in sides:
            for row, (k, zz) in enumerate(((1.0, 0), (.62, .1))):
                for i in range(n):
                    a = math.radians(8 + i * 88 / (n - 1)); L = long * k * (1 - .32 * (i / (n - 1)) ** 1.5); q = p - V(s * (root[0] + .1 * math.cos(a)), root[1] + .5 * (1 - i / (n - 1)) * .9, zz + .012 * i)
                    ux, uy = s * math.sin(a), math.cos(a); u = q[:, 0] * ux + q[:, 1] * uy; v = q[:, 0] * uy - q[:, 1] * ux; t = np.clip(u / L, 0, 1)
                    w = .115 * np.sin(np.clip(t, 0, 1) ** .7 * math.pi * .93 + .12) ** .6; e = np.maximum(np.maximum(np.abs(v) - w, u - L), -u); e = np.maximum(e, np.abs(q[:, 2]) - .03 + .22 * np.abs(v)) * .8; d = e if d is None else np.minimum(d, e)
        return [(d, m)]
    return parts


def heart(m=stuff('#b0141c', .8, 18, 'brush')):
    def parts(p):
        d = join(ball(p, (-.27, .22, 0), (.36, .36, .34)), ball(p, (.27, .22, 0), (.36, .36, .34)), .12); return [(join(d, horn(p, [(0, .1, 0), (.02, -.3, .02), (0, -.68, 0)], .44, .06, 7, .1), .16), m)]
    return parts


def rock(m=STONE, r=.7, seed=3, rough=.3):
    def parts(p):
        n = fbm(p[:, 0] * 1.5 + p[:, 2], p[:, 1] * 1.5 - p[:, 2] * .7, seed, 3) - .5; d = length(p) - r + n * rough
        for i in range(9): a = np.random.default_rng(seed * 31 + i).normal(size=3); a /= np.linalg.norm(a); d = np.maximum(d, p @ a.astype(np.float32) - r * .86)
        return [(d * .75, m)]
    return parts


def chain(path, m=STEEL, size=.2, thick=.055):
    """Links along a line of (x, y) points."""
    def parts(p):
        d = None; pts = curve([(x, y, 0) for x, y in path], 60); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(pts[:, :2], axis=0).T))]); n = max(2, int(s[-1] / (size * 1.28)))
        for i in range(n + 1):
            t = i / n * s[-1]; x, y = np.interp(t, s, pts[:, 0]), np.interp(t, s, pts[:, 1]); x2, y2 = np.interp(min(t + .02, s[-1]), s, pts[:, 0]), np.interp(min(t + .02, s[-1]), s, pts[:, 1]); x1, y1 = np.interp(max(t - .02, 0), s, pts[:, 0]), np.interp(max(t - .02, 0), s, pts[:, 1])
            q = rot(p - V(x, y, 0), z=math.degrees(math.atan2(y2 - y1, x2 - x1))); q = rot(q, x=70 if i % 2 else 12); q[:, 0] = np.sign(q[:, 0]) * np.maximum(np.abs(q[:, 0]) - size * .32, 0); e = hoop(q, (0, 0, 0), size * .52, thick); d = e if d is None else np.minimum(d, e)
        return [(d, m)]
    return parts


def lock(m=STEEL, bow=DARKSTEEL):
    def parts(p):
        d = box(p, (0, -.3, 0), (.6, .46, .22), .12); d = cut(d, np.minimum(ball(p, (0, -.2, .25), .12), box(p, (0, -.4, .25), (.05, .18, .1), .02)), .02)
        b = hoop(p, (0, .25, 0), .38, .1); b = np.maximum(b, -(p[:, 1] - .2)); b = np.minimum(b, np.minimum(rod(p, (-.38, .22, 0), (-.38, 0, 0), .1), rod(p, (.38, .22, 0), (.38, 0, 0), .1)))
        r = np.minimum.reduce([ball(p, (x, y, .2), .06) for x in (-.46, .46) for y in (-.62, .02)]); return [(d, m), (b, bow), (r, GOLD)]
    return parts


def sword(m=STEEL, hilt=GOLD, grip=LEATHER, w=.17, long=1.5):
    """A plain sword, point up; its hilt is at the bottom."""
    B = [(0, long * .62), (w * .85, long * .62 - .3), (w, -.55), (-w, -.55), (-w * .85, long * .62 - .3)]
    def parts(p): return [(plate(p, B, .075, .55), m), (np.minimum(rod(p, (-.42, -.58, 0), (.42, -.58, 0), .075), ball(p, (0, -1.12, 0), .12)), hilt), (rod(p, (0, -.6, 0), (0, -1.05, 0), .07), grip)]
    return parts


def cuirass(m=STEEL, trim=GOLD):
    """A breastplate, muscled."""
    O = [(-.62, .72), (-.34, .82), (-.2, .6), (0, .52), (.2, .6), (.34, .82), (.62, .72), (.66, .3), (.56, -.1), (.52, -.52), (.6, -.82), (0, -.96), (-.6, -.82), (-.52, -.52), (-.56, -.1), (-.66, .3)]
    def parts(p):
        x, y, z = p.T; e = poly(p, O); s = .34 - .42 * x * x - .1 * y * y; pec = .1 * np.exp(-(((np.abs(x) - .28) / .24) ** 2 + ((y - .26) / .22) ** 2)); ab = .045 * np.exp(-((np.abs(x) - .14) / .1) ** 2) * (np.sin((y + .1) * 17) > 0) * (y < 0) * (y > -.6)
        face = s + pec + ab * .8 - .04 * np.exp(-(x / .03) ** 2) * (y < .4); d = np.maximum(e, np.abs(z - face + .06) - .07) * .6; r = np.maximum(np.abs(e + .035) - .04, np.abs(z - face + .02) - .07) * .6
        return [(d, m), (r, trim)]
    return parts


def orbit(n, R, part, tip=62):
    """`n` of a thing in a ring that leans away from you."""
    def parts(p):
        q = rot(p, x=tip); out = {}
        for i in range(n):
            a = i / n * 360
            for d, m in part(rot(q, z=a) - V(R, 0, 0)):
                out[id(m)] = (np.minimum(out[id(m)][0], d), m) if id(m) in out else (d, m)
        return list(out.values())
    return parts


def bone(m=BONE, L=.55, r=.075):
    def parts(p):
        d = rod(p, (0, -L, 0), (0, L, 0), r)
        for s in (-1, 1):
            for x in (-1, 1): d = join(d, ball(p, (x * r * 1.05, s * (L + r * .3), 0), r * 1.35), .05)
        return [(d, m)]
    return parts


def scythe(m=STEEL, shaft=WOOD):
    O = [(math.cos(a) * 1.05 - .15, math.sin(a) * .78 + .12) for a in np.linspace(1.15, 2.95, 12)]; I = [(math.cos(a) * .92 - .02, math.sin(a) * .5 + .1) for a in np.linspace(2.9, 1.0, 12)]
    def parts(p): return [(plate(p, O + I, .06, .5), m), (np.minimum(rod(p, (.42, .95, 0), (.62, -1.6, 0), .065), box(p, (.36, .7, 0), (.13, .17, .1), .04)), shaft)]
    return parts


def ground(h=-.45, m=stuff('#4a3524', .05, 8, 'stone'), seed=5, bump=.25):
    def parts(p): return [((p[:, 1] - h - (fbm(p[:, 0] * 1.6, p[:, 2] * 1.6, seed, 3) - .5) * bump + .25 * p[:, 0] ** 2) * .7, m)]
    return parts


def also(*fs): return lambda p: [x for f in fs for x in f(p)]
def moved(f, at=(0, 0, 0), k=1.0, **r):
    """A subject set elsewhere: turned (x, y, z in degrees), `k` times the size."""
    return lambda p: [(d * k, m) for d, m in f(rot(p - V(*at), **r) / k)]
