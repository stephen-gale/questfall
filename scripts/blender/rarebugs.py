# The rare elites' eight-legged bodies that no ordinary mob has, and Silithus's colossus, in the broad Vanilla WoW
# style, on the spider rig of Quaternius's Easy Animated Enemies (KayKit has no spider), its clips kept:
#
#   tarantula          squat and shaggy: legs as thick as its head in rings of long fur, black hooks for feet, a ribbed
#                      round abdomen, two rows of black eyes and heavy hanging fangs.
#   shalespider        living rock: split shards for legs hung in the air by their magic, a blunt boulder of a body, its
#                      face a cluster of burning crystals.
#   bonespider         all shank: thin bone legs knobbed and thorned at the joints, a pale egg of an abdomen marked like
#                      a skull, a little head crowded with lit eyes.
#   silithidcolossus   the great silithid of the hives: a humped, ribbed carapace striped like a tiger over a barrel of a
#                      body, a long hooked snout, two scythes held out before it, six spikes of legs.
#
#   python scripts/blender/rarebugs.py <Spider.glb> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png. (Brief: mobs/rarebodies/reference-brief.md, models branch.)
import bpy, math, sys, os, random
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import elemkit as K, northkit as N
from elemkit import V, Part, BODY, EYE, rgb, mix, ss
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, FORM = os.path.abspath(args[1]), args[2]
assert FORM in ('tarantula', 'shalespider', 'bonespider', 'silithidcolossus')
TAR, SHA, BON, COL = (FORM == f for f in ('tarantula', 'shalespider', 'bonespider', 'silithidcolossus'))
R = random.Random(5)
rig = K.reopen(args[0], OUT, 'Bug_Rig', 'Bug_Rig') if args[0].endswith('.blend') else K.adopt(args[0], OUT, 'Bug_Rig', 'SpiderArmature'); K.POS = .16; B = K.blob
HAIR, CLAW, LEG, FANG, HEAD, HUMP, GEM, KNOB, SPIKE = 3, 4, 6, 7, 8, 9, 10, 11, 12
at = lambda n: K.seg(n)[0]
LEGS = [([f'{n}{i}.{s}' for i in ('', '2', '3')], at(f'{n}.{s}'), at(f'{n}2.{s}'), at(f'{n}3.{s}'), at({'FrontLeg': 'FrontFoot', 'MidFrontLeg': 'MidFrontFoot', 'MidBackLeg': 'MidBackFoot', 'BackLeg': 'BackFoot'}[n] + ('2' if n == 'FrontLeg' and s == 'R' else '') + f'.{s}'), n, 1 if s == 'L' else -1)
        for n in ('FrontLeg', 'MidFrontLeg', 'MidBackLeg', 'BackLeg') for s in 'LR']
legs, bits, glow = Part('legs'), Part('bits'), Part('glow'); parts = []

def limb(p, a, b, ra, rb, pid, bone, sides=8, rows=5, swell=.0, g0=0., g1=1., flat=1., shape=None):
    d = (b - a).normalized(); u, w = K.frame(d); vs, fs, gs = [], [], []
    for i in range(rows):
        t = i / (rows - 1); r = (ra + (rb - ra) * t) * (1 + swell * math.sin(math.pi * t)) * (shape(t) if shape else 1)
        for k in range(sides): q = math.tau * k / sides; vs.append(a.lerp(b, t) + (u * math.cos(q) + w * math.sin(q) * flat) * r); gs.append(g0 + (g1 - g0) * t)
    for i in range(rows - 1):
        for k in range(sides): fs.append((i * sides + k, i * sides + (k + 1) % sides, (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k))
    fs += [tuple(range(sides))[::-1], tuple(range((rows - 1) * sides, rows * sides))]; p.add(vs, fs, pid, gs, bone)
def shard(p, a, b, r, pid, bone, peak=.4, flat=.55, seed=0, sides=5):
    """A split of rock: faceted, thickest at `peak`, coming to a chisel at either end."""
    q = random.Random(seed); d = (b - a).normalized(); u, w = K.frame(d)
    if abs(w.z) > abs(u.z): u, w = w, u
    vs, gs = [a], [0.]
    for t, k in ((.08, .5), (peak, 1.), (.85, .55)):
        for i in range(sides): x = math.tau * i / sides + .4 * q.uniform(-1, 1); m = r * k * q.uniform(.8, 1.2); vs.append(a.lerp(b, t) + u * math.cos(x) * m + w * math.sin(x) * m * flat); gs.append(t)
    vs.append(b); gs.append(1.); e = len(vs) - 1; fs = [(0, 1 + (i + 1) % sides, 1 + i) for i in range(sides)]
    for j in range(2):
        for i in range(sides): o = 1 + j * sides; fs.append((o + i, o + (i + 1) % sides, o + sides + (i + 1) % sides, o + sides + i))
    fs += [(1 + 2 * sides + i, 1 + 2 * sides + (i + 1) % sides, e) for i in range(sides)]; p.add(vs, fs, pid, gs, bone)
def furry(a, b, r, bone, rings, L):
    d = (b - a).normalized(); u, w = K.frame(d)
    for i in range(rings):
        t = (i + .15) / rings
        for k in range(7): q = math.tau * (k + .5 * (i % 2)) / 7; o = u * math.cos(q) + w * math.sin(q); K.tongue(legs, a.lerp(b, t) + o * r * .75, d + o * .2, L * 1.25, r * .62, HAIR, bone, bend=d, bendk=.5, sides=3, rings=3, flat=.6, profile=lambda t: 1.08 - t ** 1.8) # (hundreds of them: as few triangles as show)

C = V((0, .3, .95))
if TAR:
    mb, o = K.family('body', .05); B(mb, V((0, 1.3, 1.35)), .78, 1, 1.12, .95); body = K.to_mesh(o, 'abdomen', .04, .16); K.rigid(body, 'Abdomen'); bt = K.surface([body])
    for a in body.data.attributes['pid'].data: a.value = HUMP
    mb, o = K.family('fore', .05); B(mb, V((0, .15, 1.0)), .55, 1.05, 1.15, .75); B(mb, V((0, -.32, 1.02)), .38, 1.1, .9, .85); fore = K.to_mesh(o, 'fore', .035, .16); K.rigid(fore, 'Body'); ft = K.surface([fore]); parts += [body, fore]
    for n, a, b, c, d, name, s in LEGS:
        a = C + (a - C) * .8; k = 1.1 if 'Front' in name else 1.
        e = c.lerp(d, .62); limb(legs, a, b, .2 * k, .25 * k, LEG, n[0]); limb(legs, b, c, .25 * k, .2 * k, LEG, n[1]); limb(legs, c, e, .2 * k, .12 * k, LEG, n[2])
        for p, q, bone, L in ((a, b, n[0], .5), (b, c, n[1], .5), (c, e, n[2], .4)): furry(p, q, .24 * k, bone, 3 if p is not c else 2, L)
        limb(legs, b - (b - a).normalized() * .05, b + (c - b).normalized() * .12, .27 * k, .27 * k, KNOB, n[1], rows=3, swell=.2)
        K.tongue(legs, c.lerp(d, .5), d - c, (d - c).length * .56, .13 * k, CLAW, n[2], bend=V((0, 0, -1)), bendk=.25, sides=7, rings=6)
    for s in (1, -1):
        K.tongue(bits, V((.17 * s, -.6, 1.0)), V((.12 * s, -.7, -.5)), .75, .15, FANG, 'Head', bend=V((-.3 * s, .3, -1)), bendk=1.0, sides=8, rings=7)
        limb(bits, V((.36 * s, -.4, .9)), V((.5 * s, -.95, .75)), .1, .13, LEG, 'Head'); furry(V((.36 * s, -.4, .9)), V((.5 * s, -.95, .75)), .11, 'Head', 2, .28); K.tongue(bits, V((.5 * s, -.95, .75)), V((-.05 * s, -.3, -1)), .42, .12, HAIR, 'Head', sides=6, rings=5)
        for x, z, r in ((.1, .3, .08), (.25, .26, .06), (.12, .14, .05), (.31, .12, .045)):
            loc, m = K.hit(ft, V((x * s, -.32, 1.02 + z * .6)) + V((0, -2, .5)), V((0, 1, -.25)))
            if loc: K.ellipsoid(bits, loc, (r, r, r), EYE, 'Head', seg=8, rings=6, g=1)
    for i in range(26):
        x, y = R.uniform(-1, 1), R.uniform(-.9, 1); q = V((x, y, 1.3)).normalized(); loc, m = K.hit(bt, V((0, 1.3, 1.35)) + q * 2, -q)
        if loc: K.tongue(bits, loc - m * .04, m * .35 + V((0, 1, .1)), .34, .07, HAIR, 'Abdomen', bend=V((0, .5, -1)), bendk=.5, sides=3, rings=3, flat=.6)
if BON:
    mb, o = K.family('body', .05); B(mb, V((0, .95, 1.42)), .6, .95, 1.1, .95); B(mb, V((0, 1.45, 1.45)), .66, .95, 1.15, .95); B(mb, V((0, 1.95, 1.3)), .42, .9, 1.2, .9); body = K.to_mesh(o, 'abdomen', .04, .16); K.rigid(body, 'Abdomen'); bt = K.surface([body])
    for a in body.data.attributes['pid'].data: a.value = HUMP
    mb, o = K.family('fore', .04); B(mb, V((0, .22, 1.0)), .36, 1, 1.25, .7); B(mb, V((0, -.2, .98)), .27, 1.05, 1.1, .85); fore = K.to_mesh(o, 'fore', .03, .16); K.rigid(fore, 'Body'); ft = K.surface([fore]); parts += [body, fore]
    for n, a, b, c, d, name, s in LEGS:
        a = C + (a - C) * .6; b = b + V((.0, 0, .34)); c = c.lerp(d, -.12) + V((.06 * s, 0, .1))                       # (knees well above its back)
        for p, q, r0, r1, bone in ((a, b, .062, .075, n[0]), (b, c, .072, .06, n[1])):                                # long bones, thick at either end, the shaft thin between
            limb(legs, p, q, r0, r1, LEG, bone, sides=7, rows=8, shape=lambda t: .62 + .75 * abs(2 * t - 1) ** 3)
        K.tongue(legs, c, d - c, (d - c).length * 1.0, .058, LEG, n[2], bend=V((0, 0, -1)), bendk=.15, sides=7, rings=7, g0=.3, profile=lambda t: 1.0 - .85 * t ** 1.6)
        for p, r, bone, up in ((b, .125, n[1], V((s * .3, 0, 1))), (c, .105, n[2], V((s, -.3, .6)))):
            K.ellipsoid(legs, p, (r, r * 1.05, r), KNOB, bone, seg=9, rings=6, g=.6)
            for q in (up, up + V((.5 * s, .6, -.2)), up + V((.2 * s, -.7, -.1))): K.tongue(legs, p + q.normalized() * r * .6, q, .24, .045, SPIKE, bone, sides=6, rings=4)
    for s in (1, -1):
        K.tongue(bits, V((.09 * s, -.4, .9)), V((.1 * s, -.6, -.6)), .5, .07, FANG, 'Head', bend=V((-.2 * s, .4, -1)), bendk=1.0, sides=6, rings=6)
        for x, z, r in ((.07, .13, .058), (.18, .1, .045), (.09, .03, .038), (.21, .01, .034)):
            loc, m = K.hit(ft, V((x * s, -2, 1.2 + z)), V((0, 1, -.12)))
            if loc: K.ellipsoid(bits, loc, (r, r, r), EYE, 'Head', seg=8, rings=6, g=1)
    for i in range(9):
        q = V((.35 * (-1) ** i * (i % 3), .35 + .2 * i, 1)); loc, m = K.hit(bt, V((0, 1.25, 1.45)) + q * 2, -q)
        if loc: K.tongue(bits, loc - m * .03, m * .7 + V((0, .6, .3)), .42, .075, SPIKE, 'Abdomen', sides=6, rings=4)
if SHA:
    shard(bits, V((0, .9, 1.25)), V((0, -.45, .95)), .62, BODY, 'Body', peak=.55, flat=.85, seed=3, sides=7)
    shard(bits, V((.1, .75, 1.75)), V((0, .0, .75)), .5, BODY, 'Body', peak=.4, flat=.8, seed=9, sides=6)
    for i, (x, z, L, w) in enumerate(((0, 1.25, .62, .13), (.2, 1.15, .5, .11), (-.2, 1.18, .52, .11), (.36, 1.0, .38, .09), (-.36, 1.02, .4, .09), (.1, .98, .36, .09), (-.12, .96, .34, .08), (.18, 1.42, .42, .1), (-.2, 1.42, .4, .1))):
        o = V((x, -.12, z - .1)); shard(glow, o, o + V((x * .5, -.42, .5 + .3 * (z - 1))).normalized() * L, w, GEM, 'Head', peak=.45, flat=1, seed=i, sides=5)
    for k, (n, a, b, c, d, name, s) in enumerate(LEGS):
        a = C + (a - C) * .95; b = b + V((0, 0, .1))
        if name == 'FrontLeg':                                      # the front pair: blades hung beside the face
            shard(legs, a + V((0, .1, .3)), b + V((-.2 * s, .2, .05)), .17, LEG, n[0], seed=k); shard(legs, b + V((-.2 * s, .15, .35)), d + V((-.55 * s, .55, 0)), .27, LEG, n[2], peak=.3, seed=k + 20); continue
        w = 1.25 if name != 'MidBackLeg' else .95
        shard(legs, a, a.lerp(b, .9), .2 * w, LEG, n[0], peak=.55, seed=k); shard(legs, b.lerp(a, .12) + V((0, 0, .22)), c.lerp(b, .15), .24 * w, LEG, n[1], peak=.5, seed=k + 10); shard(legs, c + (c - d) * .35, d, .33 * w, LEG, n[2], peak=.38, seed=k + 20, flat=.5)
if COL:
    mb, o = K.family('body', .06); B(mb, V((0, .55, 1.55)), .95, 1.02, 1.1, .85); B(mb, V((0, 1.35, 1.3)), .74, 1.1, 1.0, .8); B(mb, V((0, .0, 1.35)), .72, 1.0, .95, .9); B(mb, V((0, -.45, 1.15)), .5, 1.05, .9, 1.0); body = K.to_mesh(o, 'belly', .045, .16); K.rigid(body, 'Body')
    parts.append(body); bt = K.surface([body])
    # The carapace: hoops of shell lapping one over the next from the brow to the rump, highest at the middle.
    H = [(-.55, 1.9, .62), (-.22, 2.2, .98), (.18, 2.42, 1.22), (.6, 2.42, 1.3), (1.02, 2.2, 1.2), (1.42, 1.85, .98), (1.75, 1.45, .66)]
    for i, (y, z, w) in enumerate(H):
        vs, fs, gs = [], [], []; h = z - 1.05
        for j, (dy, k) in enumerate(((-.24, .8), (-.2, 1.0), (.1, 1.05), (.34, .97), (.34, .86))):
            for q in range(15):
                a = math.radians(-112 + 224 * q / 14); vs.append(V((math.sin(a) * w * k, y + dy + .16 * abs(math.sin(a)) ** 2, 1.05 + math.cos(a) * h * k * (1 if math.cos(a) > 0 else .7)))); gs.append(j / 4)
        for j in range(4):
            for q in range(14): fs.append((j * 15 + q, j * 15 + q + 1, (j + 1) * 15 + q + 1, (j + 1) * 15 + q))
        fs += [(q + 1, q, 60 + q, 61 + q) for q in range(14)] + [(0, 15, 30, 45, 60), (14, 74, 59, 44, 29)]; bits.add(vs, fs, HUMP, gs, 'Abdomen' if i > 3 else 'Body')
    # The head: low under the first hoop, its snout drawn out into a long hooked beak, jaws beneath.
    mb, o = K.family('head', .04); B(mb, V((0, -.85, 1.4)), .42, 1.05, 1.0, .85); B(mb, V((0, -1.2, 1.32)), .28, .9, 1.2, .8); head = K.to_mesh(o, 'head', .03, .18); K.rigid(head, 'Head'); parts.append(head); ht = K.surface([head])
    for a in head.data.attributes['pid'].data: a.value = HEAD
    K.tongue(bits, V((0, -1.2, 1.4)), V((0, -1, -.05)), 1.25, .24, HEAD, 'Head', bend=V((0, -.1, -1)), bendk=.9, sides=9, rings=9, g0=.2)
    for s in (1, -1):
        K.tongue(bits, V((.2 * s, -1.1, 1.18)), V((.35 * s, -1, -.5)), .62, .12, FANG, 'Head', bend=V((-.8 * s, 0, -.3)), bendk=1.1, sides=7, rings=6)
        d = V((s, -.35, .3)).normalized(); loc, m = K.hit(ht, V((.1 * s, -1.0, 1.42)) + d, -d)
        if loc: K.ellipsoid(bits, loc, (.05, .09, .06), EYE, 'Head', seg=8, rings=6, g=1)
        K.tongue(bits, V((.3 * s, -.75, 1.65)), V((.8 * s, -.3, .7)), .5, .12, SPIKE, 'Head', bend=V((0, -1, .3)), bendk=.7, sides=7, rings=6)
    for n, a, b, c, d, name, s in LEGS:
        a = V((a.x * 1.15, a.y, a.z + .35)); b = b + V((.05 * s, 0, .25))
        if name == 'FrontLeg':                                      # the scythes
            b = V((1.25 * s, -1.0, 1.5)); limb(legs, a + V((.1 * s, 0, .2)), b, .3, .2, LEG, n[0], swell=.25); K.tongue(legs, b + V((-.05 * s, .1, -.05)), V((.75 * s, -.6, .35)), 1.75, .24, CLAW, n[1], bend=V((-1.1 * s, -1, .15)), bendk=1.5, sides=8, rings=10, flat=.5, profile=lambda t: (1 - t ** 1.7) * (.8 + .5 * math.sin(t * 3)))
            for t in (.3, .55, .8): K.tongue(legs, a.lerp(b, t) + V((.05 * s, -.15, 0)), V((.2 * s, -1, -.5)), .26, .07, SPIKE, n[0], sides=6, rings=4)
            continue
        limb(legs, a, b, .3, .24, LEG, n[0], swell=.3)
        for t in (.35, .6, .85): K.tongue(legs, a.lerp(b, t) - V((0, 0, .16)), V((.5 * s, 0, -1)), .26, .08, SPIKE, n[0], sides=6, rings=4)
        K.ellipsoid(legs, b, (.27, .27, .25), LEG, n[1], seg=9, rings=6, g=.8); K.tongue(legs, b, c - b, (c - b).length * 1.12, .21, CLAW, n[1], sides=8, rings=6, g0=0, g1=.5, profile=lambda t: 1 - .35 * t if t < .95 else .5); K.tongue(legs, c, d - c, (d - c).length, .165, CLAW, n[2], bend=V((0, 0, -1)), bendk=.2, sides=8, rings=7, g0=.4)
for p in (legs, bits, glow):
    if p.verts: parts.append(p.build(smooth=not SHA))

def paint(P):
    n1, n2 = P.noise(2.5), P.noise(6.0, 2, 4); one = np.ones_like(P.pos)
    if TAR:
        d, m, l = rgb(44, 24, 22), rgb(116, 66, 52), rgb(178, 116, 90); st = P.strands(8, 9, (1, 1, 1), 26)
        hair = mix(mix(d, m, .45 + .55 * st * ss(0, .4, P.g)), l, ss(.55, 1, P.g) * .22) * (.6 + .4 * P.occ); r = P.y * 1.0 + P.z * .35; band = ss(.2, .75, .5 + .5 * np.cos(r * math.tau / .36)); hump = mix(d * .7, mix(m, l, .35 * np.clip(P.up, 0, 1) + .2 * st), .25 + .75 * band) * P.occ
        blk = mix(rgb(22, 20, 26), rgb(104, 98, 108), ss(.0, .5, P.g) * ss(-.4, .9, P.up)); return P.layer(P.hide(d, m, l) * P.occ, [(LEG, mix(d, m, .5) * P.occ), (HAIR, hair), (HUMP, hump), (KNOB, rgb(34, 28, 32) * P.occ), (CLAW, blk), (FANG, mix(rgb(70, 30, 34), rgb(26, 16, 22), P.g)), (EYE, mix(rgb(20, 14, 18), rgb(210, 200, 210), ss(.7, .95, P.up)))])
    if BON:
        d, m, l = rgb(100, 72, 58), rgb(186, 152, 124), rgb(234, 212, 182); bone = mix(d, m, ss(.0, .5, .5 + .5 * P.up)); bone = mix(bone, l, ss(.3, 1, P.up) * .5 + .3 * n2) * P.occ
        hump = P.hide(d, m, l, 3.0); y = P.y - 1.25; top = ss(-.1, .35, P.up); skin = rgb(150, 74, 44)
        rib = ss(.35, .75, np.sin((y * 1.0 - P.ax * .55) * 17)) * ss(.12, .22, P.ax) * ss(.1, .3, y); hump = mix(hump, skin * P.occ, ss(.35, .62, P.ax + .25 * (y - .3) + (n1 - .5) * .3) * .75 * ss(-.35, -.05, y)); hump = mix(hump, d * .8, rib * .8)        # rust-red hide at its sides, ribs behind
        blot = lambda x0, y0, w, h, e=2: np.exp(-(np.abs((P.ax - x0) / w) ** e + np.abs((y - y0) / h) ** e))
        face = np.exp(-((P.ax / .42) ** 4 + ((y + .12) / .5) ** 4)) * top; hump = mix(hump, l * P.occ, face * .75)                      # a skull on its back: brow, sockets, nose and teeth
        for x0, y0, w, h in ((.17, -.05, .1, .13), (.045, -.27, .035, .07)): hump = mix(hump, rgb(48, 26, 26) * one, np.clip(blot(x0, y0, w, h, 4) * 1.4, 0, 1) * top)
        hump = mix(hump, d * .7, ss(.55, .9, np.sin(P.ax * 62)) * np.exp(-((y + .47) / .07) ** 2) * ss(.26, .2, P.ax) * .9)
        return P.layer(P.hide(d, m * .85, l) * P.occ, [(LEG, bone * (.75 + .35 * P.g)), (KNOB, bone * 1.05), (SPIKE, mix(m, d * .7, P.g)), (HUMP, hump * P.occ), (FANG, mix(d, rgb(40, 24, 24), P.g)), (EYE, rgb(140, 255, 120) * one)])
    if SHA:
        d, m, l = rgb(42, 56, 78), rgb(96, 120, 142), rgb(180, 200, 206); face = P.nrm[..., 2:3] * .5 + P.nrm[..., 0:1] * .25 - P.nrm[..., 1:2] * .2; col = mix(d, m, ss(-.6, .3, face)); col = mix(col, l, ss(.25, .8, face) * .7)
        col = col * (.85 + .3 * n2); col = mix(col, d * .7, ss(.1, .03, np.abs(np.sin(P.noise(1.8, 3, 7) * 16))) * .7); warm = rgb(214, 150, 70); near = np.exp(-(((P.pos - np.array([0, -.3, 1.15], np.float32)) ** 2).sum(-1, keepdims=True)) / .9); col = mix(col, warm, near * .6)
        col = mix(col, warm, ss(.35, .0, P.g) * .25 * (P.pid == LEG)[..., None]); return P.layer(col * (.7 + .3 * P.occ), [(GEM, mix(rgb(255, 178, 30), rgb(255, 246, 170), P.g))])
    d, m, l, k = rgb(28, 66, 128), rgb(40, 116, 206), rgb(66, 206, 214), rgb(28, 22, 64)
    base = mix(m, l, ss(1.75, 1.0, P.z)); base = mix(base, d, ss(.6, .1, P.ao) * .7); wob = P.noise(2.2, 3, 8); st = ss(.52, .72, .5 + .5 * np.sin((P.y * 1.1 + wob * 1.2) * 13)) * ss(.35, .55, P.noise(1.7, 2, 3)) * ss(1.3, 1.85, P.z)
    shell = mix(base, k, st * .92) * (.72 + .4 * ss(.0, .45, P.g)) * (1 - .45 * ss(.82, 1, P.g)); blade = mix(k, rgb(84, 62, 140), ss(.0, .6, P.g)); blade = mix(blade, rgb(196, 180, 226), ss(.55, 1.0, P.up) * .5 + ss(.75, 1, P.g) * .35)
    return P.layer(base * P.occ, [(HUMP, shell * (.55 + .45 * P.occ)), (HEAD, mix(base, k, ss(.5, 1, P.g) * .4 + st * .6) * P.occ), (LEG, mix(base, k, ss(.55, .75, n1) * .6) * P.occ), (SPIKE, mix(m, l, P.g)), (CLAW, blade * P.occ), (FANG, mix(m, k, P.g)), (EYE, rgb(255, 210, 90) * one)])
N.finish(FORM, parts, paint, glow={'tarantula': (), 'shalespider': (GEM,), 'bonespider': (EYE,), 'silithidcolossus': (EYE,)}[FORM], strength=.7)
