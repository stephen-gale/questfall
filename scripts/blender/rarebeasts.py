# More of the rare elites' own bodies, in the broad Vanilla WoW style, each on the rig and clips of one of our finished
# mobs (its .blend on the models branch), with a new skin:
#
#   beetle         (scarab) a great armoured beetle: a faceted shell, broadest and highest before its middle, bound in thick pale
#                  bands about a stone; legs of lapped blades, each longer than the joint it covers. (Again 2026-12-26.)
#   skelraptor     (raptor) a raptor's bones and nothing else: spine, ribs, a horned skull, claws.
#   eagle          (vulture) broad feathered wings, a deep-browed head and hooked beak, a fanned tail, yellow talons.
#   macaw          Aotona (2026-12-28): the eagle's body and wings in blue going to violet at the tips, a parrot's round head, short deep
#                  black beak and a crest, a long tail.
#   manawyrm       (wind serpent) a wingless ribbon of a dragon, spined sails down its back, a beaked head with whiskers.
#   clocksquirrel  (Gnomeregan's strider) a clockwork squirrel in steel, red and brass, its tail a banded drum.
#   clockrabbit    (Gnomeregan's tank) a clockwork rabbit all of flat plates, yellow-green, steel chevrons on its nape, green-framed
#                  ears lined in ribbed steel, green lamps for eyes, four feet of black ribbed steel. (Again 2026-12-26.)
#
#   python scripts/blender/rarebeasts.py <dir with the .blends> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Brief: mobs/rarebodies/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, BODY, EYE, rgb, mix, ss
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, FORM = os.path.abspath(args[1]), args[2]; R = random.Random(5); B = K.blob
FROM = {'beetle': ('scarab', 'Scarab_Rig'), 'skelraptor': ('raptor', 'Raptor_Rig'), 'eagle': ('vulture', 'Vulture_Rig'), 'macaw': ('vulture', 'Vulture_Rig'), 'manawyrm': ('windserpent', 'WindSerpent_Rig'),
        'clocksquirrel': ('gnomestrider', 'gnomestrider_Rig'), 'clockrabbit': ('gnometank', 'gnometank_Rig')}
src, old = FROM[FORM]; K.reopen(f'{args[0]}/{src}.blend', OUT, f'{FORM}_Rig', old); K.POS = .14
A2, CLAW, LEG, BEAK, HEAD, BAND, TRIM, FEATHER, SPIKE, GUM = 3, 4, 6, 7, 8, 9, 10, 11, 12, 13
bits = Part('bits'); parts = []; seg = K.seg; one = lambda P: np.ones_like(P.pos)

def loft(p, pts, radii, pid, bones, sides=10, flat=1., g=None, n0=V((1, 0, 0))):
    """A tube through pts: radii a number, or (across, up) a point; bones one, or one a point."""
    vs, fs, gs, bn = [], [], [], []; n = len(pts)
    for i, c in enumerate(pts):
        d = (pts[min(i + 1, n - 1)] - pts[max(i - 1, 0)]).normalized(); u = (n0 - d * n0.dot(d)).normalized(); w = d.cross(u); r = radii[i]; r = r if isinstance(r, tuple) else (r, r * flat)
        for k in range(sides): a = math.tau * k / sides; vs.append(c + u * math.cos(a) * r[0] + w * math.sin(a) * r[1]); gs.append(g[i] if g else i / (n - 1)); bn.append(bones if isinstance(bones, str) else bones[i])
    for i in range(n - 1):
        for k in range(sides): fs.append((i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k))
    fs += [tuple(range(sides))[::-1], tuple(range((n - 1) * sides, n * sides))]; p.add(vs, fs, pid, gs, bn)
def sail(p, pts, ups, th, pid, bones, scallop=.3):
    """A webbed fin standing on the line pts, a spine at every point (ups), the web sagging between them."""
    vs, fs, gs, bn = [], [], [], []; n = len(pts); m = 2 * n - 1
    for j in range(m):
        i = j // 2; a, u, b = (pts[i], ups[i], bones[i]) if j % 2 == 0 else ((pts[i] + pts[i + 1]) / 2, (ups[i] + ups[i + 1]) / 2 * (1 - scallop), bones[i])
        side = V((1, 0, 0)) if abs(u.normalized().x) < .8 else V((0, 0, 1))
        for t, q in ((0, 1), (.55, .7), (1, .15)):
            for s in (1, -1): vs.append(a + u * t + side * th * q * s); gs.append(t); bn.append(b)
    for j in range(m - 1):
        for r in range(2):
            for s in (0, 1): a = j * 6 + r * 2 + s; fs.append((a, a + 2, a + 8, a + 6))
        fs.append((j * 6 + 4, j * 6 + 5, j * 6 + 11, j * 6 + 10))
    p.add(vs, fs, pid, gs, bn)
def soft(name, blobs, voxel, ratio, bone=None, pid=None, res=.03):
    mb, o = K.family(name, res)
    for b in blobs: B(mb, V(b[0]), *b[1:])
    o = K.to_mesh(o, name, voxel, ratio); parts.append(o)
    if bone: K.rigid(o, bone)
    if pid:
        for a in o.data.attributes['pid'].data: a.value = pid
    return o, K.surface([o])
glow, strength = (EYE,), .7

if FORM == 'beetle':
    LEGS = [[(.36, -.46, .56), (.82, -.86, 1.08), (1.06, -1.2, .62), (1.12, -1.5, 0)], [(.44, -.08, .56), (1.06, -.1, 1.12), (1.4, -.14, .58), (1.6, -.2, 0)], [(.4, .34, .56), (.92, .66, 1.06), (1.18, .96, .56), (1.32, 1.2, 0)]]
    soft('belly', [((0, .25, .72), .46, 1.1, 1.5, .7), ((0, -.4, .66), .34, 1.1, 1, .8)], .035, .2, 'hips')
    _, ht = soft('head', [((0, -.82, .62), .27, 1.15, 1, .85), ((0, -1.0, .52), .17, 1.2, 1, .8)], .025, .25, 'head', HEAD)
    # The shell: great flat facets, and the bands that lie on their edges.
    hard, plates = Part('hard'), Part('plates'); ROW = ((-.8, .34, .3), (-.62, .84, .6), (-.12, 1.12, .84), (.62, 1.0, .66), (1.12, .74, .4), (1.34, .36, .16)); COL = (0, 34, 66, 92, 116)
    def at(i, j):       # a point on the facets: i along the rows, j out from the seam
        i0, j0 = min(int(i), 4), min(int(abs(j)), 3); a, b = i - i0, abs(j) - j0; s = 1 if j >= 0 else -1
        def c(i, j): y, w, h = ROW[i]; q = math.radians(COL[j]); return V((math.sin(q) ** .85 * w * s, y + (.1 if i < 3 else -.1) * math.sin(q) ** 4, .66 + (math.cos(q) * h if math.cos(q) > 0 else math.cos(q) * .3)))
        return c(i0, j0).lerp(c(i0, j0 + 1), b).lerp(c(i0 + 1, j0).lerp(c(i0 + 1, j0 + 1), b), a)
    ns = 9; vs = [at(i, j - 4) for i in range(6) for j in range(ns)]; mid_ = V((0, .2, .7)); o = len(vs); vs += [p.lerp(mid_, .1) for p in vs]; fs = []
    for i in range(5):
        for j in range(ns - 1): q = (i * ns + j, i * ns + j + 1, (i + 1) * ns + j + 1, (i + 1) * ns + j); fs += [q, tuple(o + k for k in q[::-1])]
    rim = list(range(ns)) + [i * ns + ns - 1 for i in range(1, 6)] + [5 * ns + j for j in range(ns - 2, -1, -1)] + [i * ns for i in range(4, 0, -1)]; fs += [(a, o + a, o + b, b) for a, b in zip(rim, rim[1:] + rim[:1])]
    hard.add(vs, fs, BODY, [1. - abs(j - 4) / 4 for i in range(6) for j in range(ns)] + [0.] * o, 'hips')
    def strip(ij, w, th=.055, pid=BAND):       # a band laid along the facets, square-edged and proud of them
        P = [at(*q) for q in ij]; n = len(P); vs, fs, gs = [], [], []
        for k, p in enumerate(P):
            d = (P[min(k + 1, n - 1)] - P[max(k - 1, 0)]).normalized(); up = (p - V((0, p.y * .8, .55))).normalized(); a = d.cross(up).normalized(); up = a.cross(d); wk = w[k] if isinstance(w, (list, tuple)) else w
            for x, h, g in ((-1, -.05, 0), (-1, th * .5, .4), (-.62, th, 1), (.62, th, 1), (1, th * .5, .4), (1, -.05, 0)): vs.append(p + a * x * wk + up * h); gs.append(g)
        for k in range(n - 1): fs += [(k * 6 + q, k * 6 + q + 1, k * 6 + 7 + q, k * 6 + 6 + q) for q in range(5)]
        fs += [tuple(range(6)), tuple(range(n * 6 - 6, n * 6))[::-1]]; hard.add(vs, fs, pid, gs, 'hips')
    strip([(0, j * .5 - 4) for j in range(17)], .1); strip([(5, j - 4) for j in range(9)], .09)
    for s in (1, -1):
        strip([(i * .5, 3.75 * s) for i in range(11)], .13); strip([(.12, .15 * s), (.6, 1 * s), (1, 1.9 * s), (1.35, 2.8 * s), (1.6, 3.6 * s)], .085)                                   # the rim; the brow
        strip([(2.0, .35 * s), (1.7, 1.2 * s), (1.35, 2.2 * s), (1.2, 2.9 * s)], [.1, .08, .075, .07]); strip([(2.3, .35 * s), (2.8, 1.2 * s), (3.3, 2.1 * s), (3.7, 2.9 * s), (3.9, 3.6 * s)], [.1, .085, .08, .08, .07]); strip([(3.0, .03 * s), (4, .03 * s), (5, .03 * s)], [.05, .06, .06])
    strip([(1.55, 0), (2.0, 0), (2.45, 0), (3.05, 0)], [.1, .21, .22, .08], .07); c = at(2.2, 0); gem = [c + V((.12 * math.cos(q), .17 * math.sin(q), .055)) for q in (k * math.tau / 6 for k in range(6))]; top_ = [c + (p - c) * .55 + V((0, 0, .08)) for p in gem]; hard.add(gem + top_, [(k, (k + 1) % 6, 6 + (k + 1) % 6, 6 + k) for k in range(6)] + [tuple(range(6, 12))], GUM, [.3] * 6 + [1.] * 6, 'hips')
    for s in (1, -1):
        S = 'L' if s > 0 else 'R'
        d = V((s * .5, -1, .35)).normalized(); loc, _ = K.hit(ht, V((s * .1, -.9, .62)) + d, -d); K.ellipsoid(bits, loc or V((s * .2, -1.05, .68)), (.055, .05, .035), EYE, 'head', seg=8, rings=6, g=1)
        K.tongue(bits, V((.17 * s, -1.02, .5)), V((.55 * s, -1, -.1)), .5, .1, SPIKE, f'jaw.{S}', bend=V((-1 * s, -.2, 0)), bendk=1.4, sides=7, rings=7)
        K.tongue(bits, V((.2 * s, -.62, .92)), V((.35 * s, -1, .35)), .42, .15, BAND, 'hips', bend=V((0, -.4, -1)), bendk=.6, sides=7, rings=5, flat=.6)
        for i, J in enumerate(LEGS):
            P = [V((x * s, y, z)) for x, y, z in J]
            for n, a, b, r0, r1 in (('thigh', P[0], P[1], .1, .12), ('shin', P[1], P[2], .11, .09), ('foot', P[2], P[3], .09, .03)): loft(bits, [a, a.lerp(b, .5), b], [r0, r0, r1], LEG, f'{n}{i}.{S}', sides=6)
            def blade(a, d, L, w, n, bone, g0=0.):       # a lance-head of shell: a ridge down it, edges to either side, a point past the joint
                d = d.normalized(); n = (n - d * n.dot(d)).normalized(); e = d.cross(n); vs, gs = [], []
                for t, k, h in ((0, .5, .1), (.3, 1, .17), (.62, .78, .13)): c = a + d * L * t; vs += [c + e * w * k, c + n * w * h * 6 * .5, c - e * w * k, c - n * w * .22]; gs += [g0 + (1 - g0) * t] * 4
                vs.append(a + d * L - n * w * .1); gs.append(1.); fs = [(3, 2, 1, 0)] + [(q * 4 + k, q * 4 + (k + 1) % 4, q * 4 + 4 + (k + 1) % 4, q * 4 + 4 + k) for q in (0, 1) for k in range(4)] + [(8 + k, 8 + (k + 1) % 4, 12) for k in range(4)]; plates.add(vs, fs, TRIM, gs, bone)
            out = V((s, (P[2].y - P[0].y) * .6, 0)).normalized(); up = V((0, 0, 1)); big = (1.08, 1.12, 1.0)[i]
            blade(P[0].lerp(P[1], .05) + up * .04, P[1] - P[0], (P[1] - P[0]).length * 1.12, .2 * big, up + out * .2, f'thigh{i}.{S}'); blade(P[1] + up * .14 - out * .12, P[2] - P[1] + out * .1, (P[2] - P[1]).length * 1.25, .235 * big, out + up * .4, f'shin{i}.{S}')
            blade(P[2] + (P[1] - P[2]) * .42 + out * .05, P[3] - P[2] + out * .12, (P[2] - P[1]).length * .8, .2 * big, out + up * .3, f'shin{i}.{S}'); blade(P[2] + up * .1 + out * .03, P[3] - P[2], (P[3] - P[2]).length * 1.12, .175 * big, out + up * .3, f'foot{i}.{S}')
    loft(bits, [V((0, -.66, .9)), V((0, -.92, .86)), V((0, -1.1, .7))], [(.33, .09), (.3, .08), (.17, .05)], TRIM, 'head', sides=6)
    parts += [hard.build(smooth=False), plates.build(smooth=False)]
    def paint(P):
        n2 = P.noise(5, 2, 4); d, m, l = rgb(66, 34, 26), rgb(142, 84, 58), rgb(202, 140, 98); grain = .5 + .5 * np.sin(P.ax * 26 + P.y * 5 + P.noise(3, 3, 8) * 9); shell = mix(P.hide(d, m, l, 3), d, grain * .28) * (.9 + .2 * n2); shell = mix(shell, l, ss(.5, 1, P.up) * .15)
        band = mix(rgb(84, 92, 104), rgb(168, 180, 192), ss(.2, 1, P.g) * (.6 + .4 * ss(-.4, .6, P.up))) * (.85 + .3 * n2) * P.occ; leg = mix(mix(rgb(56, 40, 34), rgb(116, 80, 58), ss(0, .8, P.up * .5 + .5)), rgb(60, 44, 38), ss(.8, 1, P.g) * .5)
        return P.layer(shell * P.occ, [(HEAD, P.hide(d, m, l) * P.occ), (BAND, band), (LEG, leg * P.occ), (TRIM, mix(mix(d, m, ss(-.3, .8, P.up)), l, ss(.35, 1, P.g) * .6) * (.8 + .4 * n2) * P.occ), (GUM, mix(rgb(150, 74, 16), rgb(255, 190, 60), P.g)), (SPIKE, mix(d, rgb(210, 176, 130), P.g)), (EYE, rgb(255, 120, 60) * one(P))])

if FORM == 'skelraptor':
    J = {n: seg(n) for n in ('Tail1', 'Tail2', 'Tail3', 'Tail4', 'Tail5', 'Back', 'Hips', 'Torso', 'Shoulders', 'Neck', 'Head', 'Jaw')}; bone = lambda a, b, r, b_, pid=BODY, r2=None: (loft(bits, [a, a.lerp(b, .12), a.lerp(b, .3), a.lerp(b, .7), a.lerp(b, .88), b], [r * .8, r * 1.35, r * .8, (r2 or r) * .8, (r2 or r) * 1.35, (r2 or r) * .8], pid, b_, sides=7))
    line = [(n, *J[n]) for n in ('Tail5', 'Tail4', 'Tail3', 'Tail2', 'Tail1')]; vert = []
    for i, (n, a, b) in enumerate(line): vert += [(b.lerp(a, t), n, .022 + .012 * (i + t)) for t in np.linspace(0, .8, 4)]
    vert += [(J['Back'][1].lerp(J['Back'][0], .5), 'Back', .085)] + [(J['Hips'][0].lerp(J['Hips'][1], t), 'Hips', .09) for t in (.1, .6)] + [(J['Torso'][0].lerp(J['Torso'][1], t) + V((0, 0, .1 * math.sin(math.pi * t))), 'Torso', .092) for t in (.05, .28, .52, .78)] + [(J['Shoulders'][0].lerp(J['Shoulders'][1], t), 'Shoulders', .08) for t in (.15, .75)] + [(J['Neck'][0].lerp(J['Neck'][1], t), 'Neck', .072) for t in (.35, .85)]
    for i, (c, n, r) in enumerate(vert):
        d = ((vert[min(i + 1, len(vert) - 1)][0]) - vert[max(i - 1, 0)][0]).normalized(); K.ellipsoid(bits, c, (r, r * 1.25, r), BODY, n, rot=V((0, 1, 0)).rotation_difference(d), seg=8, rings=6)
        up = d.cross(V((1, 0, 0))).normalized(); up = up if up.z > 0 else -up
        if r > .035: K.tongue(bits, c, up - d * .5, r * 2.5, r * .5, SPIKE, n, sides=5, rings=4, flat=.6)
        if i % 2 and .035 < r < .075 and n.startswith('Tail'):
            for s in (1, -1): K.tongue(bits, c, V((s, .3, -.1)), r * 2, r * .4, SPIKE, n, sides=5, rings=4)
    for i, (c, n, L) in enumerate([(vert[-9][0], 'Hips', .26), (vert[-8][0], 'Torso', .34), (vert[-7][0], 'Torso', .4), (vert[-6][0], 'Torso', .42), (vert[-5][0], 'Torso', .38), (vert[-4][0], 'Shoulders', .26)]):
        for s in (1, -1): loft(bits, [c + V(q) for q in ((.03 * s, 0, 0), (.62 * L * s, .02, -.1 * L), (.72 * L * s, .0, -.55 * L), (.45 * L * s, -.06, -1.05 * L), (.08 * s, -.1, -1.2 * L))], [.032, .036, .034, .03, .022], BODY, n, sides=6)
    loft(bits, [V((0, -.4, .62)), V((0, -.7, .78)), V((0, -.88, 1.0))], [.035, .045, .03], BODY, 'Torso', sides=6)
    for S, s in (('L', 1), ('R', -1)):
        a, b = seg(f'BackUpLeg.{S}'); c = seg(f'BackLowLeg.{S}')[1]; K.ellipsoid(bits, V((.17 * s, -.12, .92)), (.06, .2, .13), BODY, 'Back', seg=9, rings=6); bone(V((.18 * s, -.14, .88)), a.lerp(b, .5) + V((.02 * s, -.22, 0)), .05, f'BackUpLeg.{S}'); bone(a.lerp(b, .5) + V((.02 * s, -.22, 0)), b, .04, f'BackUpLeg.{S}'); bone(b, c + V((0, 0, .06)), .036, f'BackLowLeg.{S}')
        f = seg(f'BackFoot.{S}')[0]
        for x in (-.09, .0, .09): bone(f + V((0, 0, .03)), f + V((x, -.2, .03)), .022, f'BackFoot.{S}'); K.tongue(bits, f + V((x, -.19, .035)), V((x * 1.5, -1, .1)), .15, .026, CLAW, f'BackFoot.{S}', bend=V((0, 0, -1)), bendk=1, sides=6, rings=5)
        K.tongue(bits, f + V((-.1 * s, -.08, .06)), V((-.2 * s, -.7, .8)), .2, .035, CLAW, f'BackFoot.{S}', bend=V((0, -1, -1)), bendk=1.6, sides=6, rings=6)
        a, b = seg(f'FrontUpLeg.{S}'); c = seg(f'FrontLowLeg.{S}')[1]; bone(V((.1 * s, -.74, 1.12)), a, .03, f'FrontLeg.{S}'); bone(a, b, .03, f'FrontUpLeg.{S}'); bone(b, c, .025, f'FrontLowLeg.{S}')
        for x in (-.05, 0, .05): K.tongue(bits, c, V((x * 4, -.4, -1)), .24, .024, CLAW, f'FrontFoot.{S}', bend=V((0, .6, -.4)), bendk=.9, sides=6, rings=6)
    H, HT = J['Head']; HF = (HT - H).normalized(); UP = HF.cross(V((1, 0, 0))).normalized(); UP = UP if UP.z > 0 else -UP; SK = 1.35; hp = lambda f, x, u: H + (HF * f + V((x, 0, 0)) + UP * u) * SK; HQ = V((0, 1, 0)).rotation_difference(HF); J['Jaw'] = (J['Jaw'][0] + (J['Jaw'][0] - H) * .35, H + (J['Jaw'][1] - H) * 1.35)
    mb, o = K.family('skull', .015)
    for f, x, u, r, sx, sy, sz in ((-.02, 0, .03, .125, 1.05, 1, .9), (.16, 0, .04, .11, 1.05, 1.5, .85), (.36, 0, .02, .08, 1.05, 1.9, .8), (.48, 0, .03, .06, 1.2, 1, .8)): B(mb, hp(f, x, u), r * SK, sx, sy, sz, rot=HQ)
    for s in (1, -1): B(mb, hp(.13, .09 * s, .13), .05 * SK, .9, 1.6, .7, rot=HQ); B(mb, hp(.12, .15 * s, .045), .062 * SK, 1, 1.15, 1, neg=True, rot=HQ); B(mb, hp(.31, .11 * s, .03), .035 * SK, 1, 1.7, .8, neg=True, rot=HQ)
    o = K.to_mesh(o, 'skull', .012, .2, 2); parts.append(o); K.rigid(o, 'Head')
    for s in (1, -1):
        K.ellipsoid(bits, hp(.12, .095 * s, .05), (.03, .03, .03), EYE, 'Head', seg=8, rings=6, g=1); K.tongue(bits, hp(-.02, .11 * s, .12), V((.5 * s, .5, .7)), .3, .045, SPIKE, 'Head', bend=V((0, -.4, 1)), bendk=.5, sides=7, rings=6)
        for k in range(6): K.tongue(bits, hp(.14 + .065 * k, .075 * s * (1 - .06 * k), -.03), -UP, .075 if k != 4 else .11, .014, CLAW, 'Head', sides=5, rings=4)
        a, b = J['Jaw']; loft(bits, [a + V((.1 * s, .04, .05)), a.lerp(b, .3) + V((.095 * s, 0, -.03)), a.lerp(b, 1.0) + V((.055 * s, 0, 0)), a.lerp(b, 1.42) + V((.012 * s, 0, .01))], [.026, .034, .03, .025], BODY, 'Jaw', sides=7)
        for k in range(5): K.tongue(bits, a.lerp(b, .45 + .2 * k) + V((s * (.09 - .013 * k), 0, .0)), UP, .065, .013, CLAW, 'Jaw', sides=5, rings=4)
    K.tongue(bits, hp(.42, 0, .06), UP + HF * .3, .16, .035, SPIKE, 'Head', bend=-HF, bendk=.4, sides=6, rings=5)
    def paint(P):
        d, m, l = rgb(60, 66, 100), rgb(142, 152, 186), rgb(214, 220, 236); bone = mix(d, m, ss(.05, .75, P.ao)); bone = mix(bone, l, ss(.0, .9, P.up) * .55 + .25 * P.noise(8, 2, 4))
        return P.layer(bone * P.occ, [(SPIKE, mix(m, l, P.g) * P.occ), (CLAW, mix(m, l, P.g)), (EYE, rgb(130, 220, 255) * one(P))])

if FORM in ('eagle', 'macaw'):
    MAC = FORM == 'macaw'
    b, bt = soft('body', [((0, .12, 1.34), .25, 1, 1.25, 1.1), ((0, -.08, 1.5), .23, 1.05, 1.05, 1.1), ((0, .34, 1.12), .16, 1, 1.2, .9), ((0, -.22, 1.72), .17, 1, 1, 1.15), ((0, -.33, 1.87), .15, 1, 1.15, .95)], .02, .16)
    K.soft_weights(b, ['hips', 'chest', 'neck_0', 'neck_1', 'neck_2', 'tail_0'], power=5); fe = lambda c, d, L, w, bone, g0=0., g1=1., flat=.22, bend=V((0, 0, -1)), bk=.2: K.tongue(bits, c, d, L, w, FEATHER, bone, bend=bend, bendk=bk, sides=6, rings=5, flat=flat, g0=g0, g1=g1, profile=lambda t: (.55 + .75 * t) if t < .6 else 1.0 * (1 - ((t - .6) / .45) ** 2))
    for S, s in (('L', 1), ('R', -1)):
        W = [seg(f'wing{i}.{S}') for i in (1, 2, 3)]; pts = [W[0][0], W[0][1], W[1][1], W[2][0].lerp(W[2][1], .5)]; loft(bits, pts, [.11, .085, .07, .03], BODY, [f'wing{i}.{S}' for i in (1, 1, 2, 3)], sides=8)
        def on(t): i = min(2, int(t * 3)); q = t * 3 - i; a, b_ = W[i]; b_ = b_ if i < 2 else a.lerp(b_, .55); return a.lerp(b_, q), f'wing{i + 1}.{S}'
        for k in range(17):                                                                      # the flight feathers, fanning out to the fingers at the tip
            t = k / 16; c, bn = on(t); q = max(0, (t - .55) / .45); K_ = V((s * (.12 + 1.35 * q ** 1.4), 1 - .75 * q, -.05)); w = .085 if t < .6 else .07; a = K_.normalized(); side = a.cross(V((0, 0, 1))).normalized()
            L = .62 + .45 * math.sin(min(1, t * 1.15) * math.pi / 2) ** 2
            vs = []; fs = []; gs = []
            for j, (u, ww) in enumerate(((0, .5), (.3, 1.), (.75, 1.), (.93, .6), (1, .1))):
                for e, z in ((-1, 0), (0, .014), (1, 0), (0, -.014)): vs.append(c + a * L * u + side * w * ww * e + V((0, 0, z * (1 - u) - .02 - .03 * u * u + .006 * (k % 2)))); gs.append(u)
            for j in range(4):
                for e in range(4): fs.append((j * 4 + e, j * 4 + (e + 1) % 4, j * 4 + 4 + (e + 1) % 4, j * 4 + 4 + e))
            fs += [(3, 2, 1, 0), (16, 17, 18, 19)]; bits.add(vs, fs, FEATHER, gs, bn)
        for r, (n, L) in enumerate(((13, .4), (12, .26))):                                             # two rows of coverts over them
            for k in range(n): t = (k + .5) / n * .97; c, bn = on(t); q = max(0, (t - .55) / .45); K.tongue(bits, c + V((0, 0, .045 + .025 * r)), V((s * (.1 + .9 * q), 1 - .5 * q, -.12)), L, .085, A2, bn, bend=V((0, 0, -1)), bendk=.15, sides=6, rings=5, flat=.3, profile=lambda t: (.7 + .6 * t) if t < .5 else 1.0 * (1 - ((t - .5) / .55) ** 2))
        # legs: short feathered breeches, yellow shanks, black talons
        a, b_ = seg(f'thigh.{S}'); c = seg(f'shin.{S}')[1]; e = seg(f'tarsus.{S}')[1]; c = b_.lerp(c, .5); e = c + V((0, -.02, -.07))
        loft(bits, [a, a.lerp(b_, .6), b_, b_.lerp(c, .55)], [.12, .16, .125, .06], BODY, f'thigh.{S}', sides=8); loft(bits, [b_, c, e], [.045, .045, .046], LEG, [f'shin.{S}', f'shin.{S}', f'tarsus.{S}'], sides=7)
        for x, y in ((-.6, -1), (0, -1), (.6, -1), (0, 1)): d = V((x, y, -.15)).normalized(); K.tongue(bits, e, d, .19, .046, LEG, f'toes.{S}', sides=6, rings=4, profile=lambda t: 1 - .4 * t); K.tongue(bits, e + d * .16, d, .17, .038, CLAW, f'toes.{S}', bend=V((0, 0, -1)), bendk=1.4, sides=6, rings=5)
    for k in range(9): x = (k - 4) / 4; d = V((x * .55, 1, -.42)); fe(seg('tail_0')[0] + V((x * .06, .08, -.02 + .01 * (k % 2))), d, (1.3 - .35 * abs(x) if MAC else .85 - .12 * abs(x)), .085, 'tail_1' if k % 2 else 'tail_0')
    for i in range(60):                                                                       # the breast and neck, shingled in feathers
        z = 1.08 + .8 * (i / 59); a = i * 2.4; q = V((math.sin(a), math.cos(a) * .9, .0)); cy = .2 - .55 * ss(1.1, 1.85, z); loc, n = K.hit(bt, V((0, cy, z)) + q, -q)
        if loc: K.tongue(bits, loc - n * .02, V((0, .2, -1)) + n * .3, .19, .06, A2, min(('hips', 'chest', 'neck_0', 'neck_1', 'neck_2'), key=lambda m: K.dist_seg(loc, *seg(m))), sides=5, rings=4, flat=.4, profile=lambda t: 1 - t ** 2)
    H = V((0, -.45, 1.95)); o, ht = soft('head', [((0, -.42, 1.96), .125, 1, 1.25, .9), ((0, -.54, 1.95), .085, .95, 1.1, .9)], .012, .2, 'head', HEAD, .015)
    if MAC:      # a parrot's: the upper beak deep and hooked straight down over the lower, a pale bare face, a crest standing up
        loft(bits, [V((0, -.56, 1.99)), V((0, -.67, 1.985)), V((0, -.745, 1.92)), V((0, -.755, 1.83)), V((0, -.72, 1.75))], [(.075, .085), (.07, .085), (.05, .06), (.03, .036), .006], BEAK, 'head', sides=8); loft(bits, [V((0, -.55, 1.9)), V((0, -.63, 1.865)), V((0, -.67, 1.84))], [(.06, .05), (.05, .045), .012], BEAK, 'jaw', sides=8)
        for k in range(7): K.tongue(bits, V(((k % 3 - 1) * .03, -.47 + .035 * k, 2.06 - .004 * k)), V(((k % 3 - 1) * .15, .25 + .12 * k, 1)), .3 - .02 * k, .04, HEAD, 'head', sides=5, rings=5, flat=.5, bend=V((0, 1, -.3)), bendk=.7)
    else: loft(bits, [V((0, -.58, 1.96)), V((0, -.68, 1.965)), V((0, -.77, 1.93)), V((0, -.8, 1.85)), V((0, -.785, 1.79))], [(.055, .065), (.052, .062), (.04, .05), (.025, .032), .006], BEAK, 'head', sides=8); K.tongue(bits, V((0, -.56, 1.905)), V((0, -1, -.12)), .2, .042, BEAK, 'jaw', sides=7, rings=5, flat=.6)
    for s in (1, -1): K.ellipsoid(bits, V((.082 * s, -.53, 1.985)), (.018, .026, .022), EYE, 'head', seg=8, rings=6, g=1); K.tongue(bits, V((.075 * s, -.6, 2.0)), V((.15 * s, 1, .22)), .2, .032, HEAD, 'head', sides=6, rings=5, flat=.6)
    for k in range(5): K.tongue(bits, V(((k - 2) * .035, -.33, 2.03)), V(((k - 2) * .2, 1, .15)), .24, .045, HEAD, 'head', sides=5, rings=4, flat=.5)
    def paint(P):
        d, m, l = rgb(104, 82, 58), rgb(176, 146, 106), rgb(226, 204, 164); s = P.strands(10, 9, (1, .3, 1), 24); f = mix(mix(d, m, ss(.0, .5, P.g)), l, ss(.35, 1, P.g) * .4 + .2 * s); q = mix(mix(l, m, ss(0, .45, P.g)), d * .75, ss(.45, .95, P.g)) * (.9 + .15 * s)
        yel = mix(rgb(156, 96, 20), rgb(246, 190, 60), ss(-.4, .8, P.up)); return P.layer(P.fur(d, m, l) , [(A2, f * P.occ), (FEATHER, q * P.occ), (HEAD, mix(l * .8, rgb(244, 236, 214), ss(-.3, .8, P.up)) * P.occ), (BEAK, mix(yel, rgb(60, 46, 40), ss(.6, 1, P.g) * .7)), (LEG, yel * P.occ), (CLAW, mix(rgb(30, 26, 28), rgb(110, 100, 96), P.g)), (EYE, rgb(255, 214, 80) * one(P))])
    def parrot(P):
        d, m, l = rgb(6, 40, 92), rgb(24, 106, 178), rgb(90, 188, 226); s = P.strands(10, 9, (1, .3, 1), 24); cy, vi = rgb(70, 206, 216), rgb(150, 44, 190); f = mix(mix(d, m, ss(.0, .5, P.g)), l, ss(.35, 1, P.g) * .5 + .2 * s); q = mix(mix(mix(m, cy, ss(0, .3, P.g)), vi, ss(.38, .6, P.g)), rgb(196, 90, 226), ss(.8, 1, P.g) * .5) * (.88 + .2 * s)
        q = np.where(P.y > .6, mix(m, d, ss(.5, 1, P.g)) * (.9 + .2 * s), q)      # (the tail blue)
        return P.layer(P.fur(d, m, l), [(A2, f * P.occ), (FEATHER, q * P.occ), (HEAD, mix(m, l, ss(-.2, .9, P.up)) * P.occ), (BEAK, mix(rgb(22, 24, 30), rgb(96, 100, 110), ss(-.2, .9, P.up))), (LEG, mix(rgb(50, 54, 62), rgb(130, 136, 146), ss(-.4, .8, P.up)) * P.occ), (CLAW, mix(rgb(20, 20, 24), rgb(80, 82, 90), P.g)), (EYE, rgb(250, 226, 130) * one(P))])
    if MAC: paint = parrot
    strength = .4

if FORM == 'manawyrm':
    ch = ['tail_5', 'tail_4', 'tail_3', 'tail_2', 'tail_1', 'tail_0', 'hips', 'chest', 'neck_0', 'neck_1', 'neck_2']; pts, bn = [], []
    for n in ch:
        a, b = seg(n); a, b = (b, a) if n.startswith('tail') else (a, b); pts += [a, a.lerp(b, .5)]; bn += [n, n]
    pts.append(seg('neck_2')[1]); bn.append('neck_2'); m = len(pts); rad = [.015 + .165 * math.sin(min(1, (i / (m - 1)) * 1.35) * math.pi / 2) ** 1.1 - .05 * max(0, i / (m - 1) - .8) / .2 for i in range(m)]
    loft(bits, pts, [(r * .85, r * 1.05) for r in rad], BODY, bn, sides=12)
    dirs = [(pts[min(i + 1, m - 1)] - pts[max(i - 1, 0)]).normalized() for i in range(m)]; back = [d.cross(V((1, 0, 0))).normalized() for d in dirs]; back = [u if u.y > 0 or (abs(u.y) < .3 and u.z < 0) else -u for u in back]
    # (the tail thrown forward into one great open coil, tapering back round to its fluke)
    a0, d0 = pts[0], (pts[0] - pts[2]).normalized(); coil = [a0 + V((.05 * math.sin(q), -.42 + .42 * math.cos(q), -.42 * math.sin(q))) + V((.16 * q / 6.3, 0, 0)) for q in np.linspace(0, 5.4, 16)]; loft(bits, [pts[2]] + coil, [rad[2] * .9] + [.075 * (1 - .8 * (k / 15)) + .012 for k in range(16)], BODY, 'tail_5', sides=9)
    out = [(c - (a0 + V((0, -.42, 0)))).normalized() for c in coil]; sail(bits, coil[1:], [q * (.13 if k < 11 else .13 + .07 * (k - 10)) for k, q in enumerate(out[1:])], .009, FEATHER, ['tail_5'] * 15)
    # (down the back the sail is highest behind the shoulders; its spines stand up past the web)
    idx = list(range(3, m)); hgt = lambda i: .1 + .5 * math.exp(-((i - m + 6) / 3.2) ** 2) + .2 * math.exp(-((i - 9) / 1.6) ** 2)
    sail(bits, [pts[i] + back[i] * rad[i] * .7 for i in idx], [(back[i] * 1. + dirs[i] * -.35) * hgt(i) for i in idx], .012, FEATHER, [bn[i] for i in idx])
    for i in idx[::1]: K.tongue(bits, pts[i] + back[i] * rad[i] * .7, back[i] - dirs[i] * .35, hgt(i) * 1.32, .022, SPIKE, bn[i], bend=-dirs[i], bendk=.2, sides=5, rings=5)
    H, HT = seg('head'); HF = (HT - H).normalized(); UP = HF.cross(V((1, 0, 0))).normalized(); UP = UP if UP.z > 0 else -UP; hp = lambda f, x, u: H + HF * f + V((x, 0, 0)) + UP * u; HQ = V((0, 1, 0)).rotation_difference(HF)
    mb, o = K.family('head', .015)
    for f, u, r, sx, sy, sz in ((.0, .02, .17, .95, 1.1, .95), (.2, .03, .125, .95, 1.5, .85), (.44, .02, .075, .9, 2.0, .85), (.62, .0, .045, .9, 1.3, 1)): B(mb, hp(f, 0, u), r, sx, sy, sz, rot=HQ)
    o = K.to_mesh(o, 'head', .012, .16, 2); parts.append(o); K.rigid(o, 'head'); ht = K.surface([o])
    for a in o.data.attributes['pid'].data: a.value = HEAD
    K.tongue(bits, hp(.6, 0, .02), HF - UP * .2, .22, .045, BEAK, 'head', bend=-UP, bendk=1.2, sides=7, rings=6); loft(bits, [hp(.08, 0, -.1), hp(.28, 0, -.13), hp(.5, 0, -.13), hp(.66, 0, -.12)], [(.1, .05), (.085, .045), (.06, .035), .012], HEAD, 'jaw', sides=8)
    K.tongue(bits, hp(.55, 0, -.15), -UP + HF * .1, .5, .032, SPIKE, 'jaw', bend=V((0, .5, 0)), bendk=.5, sides=6, rings=7)
    for s, S in ((1, 'L'), (-1, 'R')):
        d = V((s, 0, 0)) + UP * .4 + HF * .3; loc, _ = K.hit(ht, hp(.18, 0, .05) + d, -d); K.ellipsoid(bits, loc, (.02, .045, .028), EYE, 'head', rot=HQ, seg=8, rings=6, g=1)
        K.tongue(bits, hp(.02, .1 * s, .1), V((.35 * s, .8, .55)), .6, .045, SPIKE, 'head', bend=V((0, .5, 1)), bendk=.5, sides=6, rings=7); K.tongue(bits, hp(-.02, .13 * s, .0), V((.8 * s, .7, .05)), .4, .035, SPIKE, 'head', bend=V((0, .6, .4)), bendk=.5, sides=6, rings=6)
        c = seg(f'wing1.{S}')[0]; E = [V((.5 * s, .15, .42)), V((.72 * s, .3, .12)), V((.6 * s, .38, -.22)), V((.3 * s, .3, -.38))]; vs = [c + V((0, 0, .1)), c + V((0, 0, -.12))]                      # small fins for steering, where wings would be
        for a, t in zip([c + V((0, 0, .1 - .06 * k)) for k in range(4)], E): K.tongue(bits, a, t, t.length * 1.1, .02, SPIKE, f'wing1.{S}', sides=5, rings=5)
        sail(bits, [c + V((.02 * s, 0, .1 - .06 * k)) for k in range(4)], E, .009, FEATHER, [f'wing1.{S}'] * 4, .25)
        for k in range(4): K.tongue(bits, hp(.36 + .07 * k, .05 * s, -.045), -UP, .06, .012, CLAW, 'head', sides=5, rings=4)
    def paint(P):
        d, m, l = rgb(24, 52, 128), rgb(46, 116, 214), rgb(120, 206, 250); n = P.noise(4, 2, 3); front = ss(-.1, -.7, P.nrm[..., 1:2] * .9 + P.up * .2 - .1); body = mix(P.hide(d, m, l, 5), rgb(196, 226, 246), front * .6 * (P.pid == BODY)[..., None]); rung = ss(.3, .9, np.sin(P.z * 60)) * front; body = body * (1 - .18 * rung)
        fin = mix(mix(d, m, ss(0, .5, P.g)), rgb(150, 236, 255), ss(.3, 1, P.g) * .75) * (.9 + .2 * n)
        return P.layer(body * P.occ, [(FEATHER, fin), (SPIKE, mix(m, d, P.g * .8)), (HEAD, mix(P.hide(d, m, l), d, ss(.6, 1, n) * .5) * P.occ), (BEAK, mix(d, rgb(24, 24, 50), P.g)), (CLAW, rgb(236, 240, 248) * one(P)), (EYE, rgb(190, 250, 255) * one(P))])

if FORM in ('clocksquirrel', 'clockrabbit'):
    ST, RED, BRASS, DARK = BODY, A2, BAND, LEG
    def plate(c, r, pid, bone, rot=None): K.ellipsoid(bits, V(c), r, pid, bone, rot=rot, seg=14, rings=9)
    def belt(c, d, r, w, pid, bone, th=.035, squash=None): K.lathe(bits, V(c) - V(d).normalized() * w / 2, V(d), [(0, r), (0, r + th), (w, r + th), (w, r)], pid, bone, sides=16)
if FORM == 'clocksquirrel':
    loft(bits, [V((0, .12, .78)), V((0, .1, 1.0)), V((0, .02, 1.35)), V((0, -.1, 1.7)), V((0, -.22, 1.95)), V((0, -.3, 2.08))], [.26, .46, .44, .33, .25, .15], ST, 'hips', sides=16); loft(bits, [V((0, -.2, 1.85)), V((0, -.36, 2.1)), V((0, -.52, 2.28))], [.2, .19, .17], DARK, ['neck_0', 'neck_0', 'head'], sides=12); belt((0, .06, 1.18), (0, -.1, 1), .45, .2, RED, 'hips'); belt((0, .05, 1.31), (0, -.12, 1), .445, .06, BRASS, 'hips', .06); belt((0, .08, 1.05), (0, -.08, 1), .455, .06, BRASS, 'hips', .06); belt((0, -.2, 1.88), (0, -.4, 1), .27, .1, RED, 'neck_0'); belt((0, -.23, 1.95), (0, -.4, 1), .25, .05, BRASS, 'neck_0', .06)
    for s, S in ((1, 'L'), (-1, 'R')):
        t0, t1 = seg(f'thigh.{S}'); plate((.36 * s, -.02, 1.02), (.2, .36, .38), ST, f'thigh.{S}'); K.lathe(bits, V((.5 * s, -.02, 1.02)), V((s, 0, 0)), [(-.02, .25), (.05, .25), (.07, .2), (.07, .12), (.05, .1)], BRASS, f'thigh.{S}', sides=16); plate((.54 * s, -.02, 1.02), (.05, .11, .11), RED, f'thigh.{S}')
        loft(bits, [t1, seg(f'shin.{S}')[1]], [.12, .1], DARK, f'shin.{S}', sides=9); loft(bits, [seg(f'foot.{S}')[0], seg(f'foot.{S}')[1] + V((0, 0, .04))], [.1, .1], DARK, f'foot.{S}', sides=9)
        f = seg(f'toes.{S}')[0]; plate((f.x, f.y - .12, .12), (.17, .36, .13), ST, f'toes.{S}'); belt((f.x, f.y - .1, .13), (0, 1, 0), .15, .05, BRASS, f'toes.{S}', .03)
        loft(bits, [V((.28 * s, -.2, 1.72)), V((.36 * s, -.42, 1.5)), V((.24 * s, -.72, 1.52))], [.1, .085, .07], DARK, 'hips', sides=9); plate((.31 * s, -.22, 1.74), (.14, .15, .15), ST, 'hips'); plate((.22 * s, -.8, 1.53), (.09, .13, .07), ST, 'hips')
        for x in (-.05, 0, .05): K.tongue(bits, V((.22 * s + x, -.88, 1.53)), V((x, -1, .1)), .13, .025, DARK, 'hips', bend=V((0, 0, -1)), bendk=.8, sides=5, rings=4)
        plate((.19 * s, -.78, 2.36), (.085, .15, .15), BRASS, 'head'); K.ellipsoid(bits, V((.25 * s, -.8, 2.36)), (.05, .1, .1), EYE, 'head', seg=12, rings=8, g=1); K.tongue(bits, V((.16 * s, -.52, 2.52)), V((.45 * s, .5, 1)), .36, .11, BRASS, 'head', bend=V((0, .5, 1)), bendk=.3, sides=7, rings=5, flat=.4)
    plate((0, -.68, 2.32), (.24, .32, .24), ST, 'head'); loft(bits, [V((0, -.85, 2.27)), V((0, -1.08, 2.2)), V((0, -1.2, 2.17))], [.17, .11, .05], ST, 'head', sides=12); plate((0, -1.22, 2.18), (.05, .04, .04), DARK, 'head'); belt((0, -.5, 2.27), (0, -1, .2), .2, .07, RED, 'head')
    for x in (.035, -.035): K.tongue(bits, V((x, -1.13, 2.12)), V((0, -.1, -1)), .12, .03, SPIKE, 'head', sides=5, rings=4)
    T = [V((0, .4, .95)), V((0, .72, 1.05)), V((0, .92, 1.35)), V((0, .98, 1.75)), V((0, 1.0, 2.15)), V((0, 1.12, 2.5)), V((0, 1.32, 2.68))]; loft(bits, T, [.1, .22, .34, .4, .4, .32, .12], ST, 'tail', sides=16)      # the tail: a drum of plates, banded
    for i, r in ((1, .24), (2, .36), (3, .42), (4, .42), (5, .34)): d = (T[i + 1] - T[i - 1]).normalized(); belt(T[i], d, r, .13, RED, 'tail'); belt(T[i] + d * .09, d, r, .045, BRASS, 'tail', .055); belt(T[i] - d * .09, d, r, .045, BRASS, 'tail', .055)
if FORM == 'clockrabbit':
    TB = K.rig.data.bones.keys(); root = 'hull' if 'hull' in TB else 'body' if 'body' in TB else 'hips'; hd = next((b for b in ('turret', 'head') if b in TB), root); tr = lambda S: next((b for b in TB if b.lower().startswith(('track', 'tread', 'wheel')) and b.endswith(S)), root)
    def hull(rows, pid, bone, n=8):      # flat plates round a line of (y, middle z, half width, half height)
        vs = [V((math.sin(a) * w, y, z + math.cos(a) * h)) for y, z, w, h in rows for a in [math.tau * (k + .5) / n for k in range(n)]]; bits.add(vs, [(q * n + k, q * n + (k + 1) % n, q * n + n + (k + 1) % n, q * n + n + k) for q in range(len(rows) - 1) for k in range(n)] + [tuple(range(n)), tuple(range(len(rows) * n - 1, (len(rows) - 1) * n - 1, -1))], pid, [.25 + .5 * (k % 2) for _ in rows for k in range(n)], bone)
    def slab(o, u, v, w, out, pid, bone, g=.5):    # a flat piece: its outline out, in (across u, up v), w thick
        k = len(out); t = u.cross(v).normalized() * w; vs = [o + u * a + v * b + t * e for e in (-1, 1) for a, b in out]; bits.add(vs, [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(q, (q + 1) % k, k + (q + 1) % k, k + q) for q in range(k)], pid, g, bone)
    hull([(1.08, .82, .3, .26), (.86, .92, .6, .52), (.35, .98, .74, .66), (-.2, .98, .72, .64), (-.52, .92, .52, .5)], RED, root)
    for y, w, h in ((.62, .69, .61), (.08, .755, .675)): hull([(y + .045, .955, w, h), (y - .045, .955, w, h)], BRASS, root)
    X, UPZ = V((1, 0, 0)), V((0, 0, 1))
    for k in range(4): y = -.62 + .13 * k; z = 1.2 + .125 * k; slab(V((0, y, z)), X, V((0, .62, .5)), .028, [(-.36 - .03 * k, -.05), (0, -.26), (.36 + .03 * k, -.05), (.36 + .03 * k, .1), (0, -.1), (-.36 - .03 * k, .1)], BRASS, root)        # steel chevrons lapping from the nape on to the back
    plate((0, 1.1, .95), (.15, .15, .15), ST, root); K.ellipsoid(bits, V((0, .5, 1.62)), (.15, .15, .1), EYE, root, seg=10, rings=6, g=1)
    hull([(-.45, 1.0, .36, .36), (-.72, 1.0, .42, .38), (-1.0, .9, .38, .33), (-1.24, .74, .27, .2), (-1.34, .68, .16, .1)], RED, hd); slab(V((0, -1.33, .74)), X, UPZ, .03, [(-.06, .04), (.06, .04), (0, -.05)], DARK, hd)
    for s, S in ((1, 'L'), (-1, 'R')):
        n = V((.55 * s, -1, .32)).normalized(); c = V((.25 * s, -1.12, .99)); a_ = n.cross(UPZ).normalized(); b_ = a_.cross(n); slab(c, a_, b_, .055, [(math.cos(q) * .165, math.sin(q) * .165) for q in np.linspace(.39, .39 + math.tau, 9)[:-1]], BRASS, hd); K.lathe(bits, c, n, [(.0, .125), (.075, .11), (.1, .06), (.105, 0)], EYE, hd, sides=12, g=lambda q, k: 1)
        base = V((.2 * s, -.6, 1.28)); up = V((.62 * s, .42, 1)).normalized(); side = up.cross(V((0, -1, .3))).normalized(); fr = side.cross(up); fr = fr if fr.y < 0 else -fr      # the ears: a green frame, dark within, ribbed
        slab(base, side, up, .045, [(-.09, 0), (.09, 0), (.21, .92), (.15, 1.06), (-.15, 1.06), (-.21, .92)], RED, hd); slab(base + fr * .035, side, up, .025, [(-.05, .12), (.05, .12), (.125, .86), (.07, .95), (-.07, .95), (-.125, .86)], DARK, hd, .2)
        for k in range(3): w = .065 + .027 * k; slab(base + fr * .055, side, up, .022, [(-w, .24 + .23 * k), (w, .24 + .23 * k), (w + .02, .41 + .23 * k), (-w - .02, .41 + .23 * k)], ST, hd)
        slab(V((.36 * s, -.55, 1.08)), V((0, 1, 0)), UPZ, .05, [(-.2, -.3), (.05, -.3), (.05, .2), (-.12, .2)], BRASS, hd)
        for k in range(3): K.tongue(bits, V((.17 * s, -1.24, .74 - .06 * k)), V((s, -.25, .16 - .2 * k)), .46, .026, ST, hd, sides=4, rings=3, profile=lambda t: 1 - .4 * t); K.ellipsoid(bits, V((.2 * s, -1.2, .74 - .06 * k)), (.05, .05, .035), DARK, hd, seg=6, rings=4)
        for y in (-.5, .62):                                                                     # the feet: blocks of black steel, ribbed, wide at the ground
            b = tr(S)
            for k in range(5): q = (k - 2) * .155; vs = [V((.62 * s + (o * (.14 if t else .25)) + (.0 if t else .07 * s), y + q * (.8 if t else 1.12) + e * (.05 if t else .072), .56 * t)) for t in (0, 1) for o, e in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; bits.add(vs, [(3, 2, 1, 0), (4, 5, 6, 7)] + [(u, (u + 1) % 4, 4 + (u + 1) % 4, 4 + u) for u in range(4)], DARK, [.1] * 4 + [.9] * 4, b)
            slab(V((.6 * s, y, .52)), V((0, 1, 0)), UPZ, .17, [(-.34, -.08), (.34, -.08), (.3, .06), (-.3, .06)], ST, b)
if FORM in ('clocksquirrel', 'clockrabbit'):
    RB = FORM == 'clockrabbit'
    def paint(P):
        scr = P.noise(9, 3, 4); met = lambda d, l: mix(d, l, ss(-.7, .9, P.up * .8 + P.front * .35)) * (.86 + .28 * scr) * P.occ; steel, red, brass, dark = met(rgb(70, 76, 84), rgb(196, 204, 210)), met(rgb(84, 14, 14), rgb(196, 44, 34)), met(rgb(120, 76, 14), rgb(246, 200, 70)), met(rgb(28, 30, 36), rgb(92, 98, 108))
        if RB: red, brass = met(rgb(58, 74, 18), rgb(156, 176, 58)), met(rgb(38, 46, 50), rgb(116, 128, 134))
        if RB: steel, dark = met(rgb(52, 62, 66), rgb(150, 162, 166)), met(rgb(20, 24, 28), rgb(72, 80, 86)); red = mix(red, rgb(92, 96, 34), ss(.55, .8, P.noise(3, 3, 6)) * .5)
        rivet = 1.; return P.layer(steel, [(A2, red), (BAND, brass), (LEG, dark), (SPIKE, rgb(240, 236, 220) * one(P)), (EYE, mix(rgb(4, 112, 18), rgb(40, 214, 50), ss(.2, 1, P.front)))])
parts.append(bits.build()); N.finish(FORM, parts, paint, glow=glow, strength=strength)
