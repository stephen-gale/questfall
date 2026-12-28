# Ulduar's machines (parts: botkit.py; rigs: outkit.py's Man for the walkers, outfliers.py's Own for the rest):
#
#   leviathan   Flame Leviathan, a siege tank: a gold plough before, two great eight-sided wheels a side under heavy guards, orange
#               fire in its lamps and at its back wheels' hubs, a gun in a turret on top
#   mimiron     V0-L7R-0N: the same tank in blue light, on it a barrel of a body with an eight-sided grille, a round riveted head with
#               bright ports, two great hands with an eye in each palm, and Mimiron himself, small and dark, at the wheel
#   xt          XT-002 Deconstructor: no head, one blue eye high in his breast, tall fins at his shoulders, hoses to huge fists, ribbed
#               cages over his knees, flared boots on grey stone feet
#   compactbot  the scrapyard's walker: two headlamps, broad shells of shoulders, a bowl of a belly with a red lamp, a wrecking ball, a drill
#   techbot     Gnomeregan's own (Techbot, and the Crowd Pummeler in orange): a peaked hood, one lamp over open gears, a long plate to a point
#   steamrigger a banded cap with goggles, a grey bowl of a belly, tall fins, a round plate and a ram for hands (and Capacitus in violet)
#   mechagnome  a gnome of dark iron with a great head: bright eyes, a moustache, round ears, a split crest, lines of light in his mail
#   arachnobot  a pot of a hull on six legs with five-sided knees and yellow spikes for feet, lamps before, a gnome in a tall cap on top
#   bomberbot   a round black bomb with a lit plate, walking on two iron boots, two lamps slung under it
#   gyrocopter  Fumblub Gearwind (a rare, 2026-12-28): a gnome of iron in an open flying machine, a long rotor on a tall mast, two grey engines
#               alight behind, a red chest at its side, a pale fin of a tail, copper skids
#
#   python scripts/blender/ulduarbots.py <KayKit Adventurers dir> <out dir> <form>
# writes <out>/<form>.glb, <form>.blend and <form>_texture.png; compactbot and arachnobot with coats. (Briefs: models branch.)
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ulduarfolk import *
from ulduarfolk import FORMS as _U
import botkit as B
from botkit import drum, box, ball, spike, rivets, lamp, plates, HULL, STEEL, BRASS, DARK, LAMP, SKIN, PIPE, TRIM, CLOTH
import outfliers as OF
from outfliers import Own, merge, sm, rt, TAU, X_, Y_, Z_
from mathutils import Quaternion as Q4
_U.clear(); FORMS = {}; OF.OUT = OUT
def form(f): FORMS[f.__name__] = f; return f
FIRE = GLOW = 10; REACH = (0, 0, 0)
Sn = lambda t, k=1, q=0.0: math.sin(TAU * (t * k + q))
def painter(C, k=1.0):      # C: hull, trim (three tones each), lamp; the rest common to all
    def paint(b):
        n1, n2 = b.noise(4.0, 3, 1), b.noise(13.0, 2, 2); lit = np.clip(0.42 + 0.3 * b.up + 0.35 * (b.g - 0.5) + 0.3 * (n1 - 0.5), 0, 1) * (0.45 + 0.55 * ss(0.05, 0.9, b.ao))
        ramp = lambda c: np.where(lit < 0.5, mix(rgb(*c[0]), rgb(*c[1]), ss(0, 0.5, lit)), mix(rgb(*c[1]), rgb(*c[2]), ss(0.5, 1.0, lit)))
        st = ramp(C.get('steel', ((30, 30, 34), (92, 92, 96), (176, 176, 172)))); hull = mix(ramp(C['hull']), st, ss(0.68, 0.76, n2) * 0.45); hull = mix(hull, hull * 0.7, ss(0.6, 0.75, n1) * 0.5)
        return b.layer(hull, ((STEEL, st), (BRASS, ramp(C.get('trim', ((92, 46, 14), (190, 118, 40), (250, 206, 112))))), (DARK, ramp(((12, 11, 14), (38, 36, 42), (88, 84, 88)))), (LAMP, rgb(*C['lamp']) * one(b)), (SKIN, ramp(C.get('skin', ((40, 22, 16), (104, 58, 40), (176, 112, 76))))), (PIPE, ramp(((60, 60, 62), (138, 138, 134), (212, 210, 200)))), (TRIM, ramp(C.get('trim2', ((70, 26, 22), (146, 70, 58), (206, 128, 106))))), (CLOTH, ramp(C.get('cloth', ((58, 34, 22), (136, 84, 50), (204, 150, 96))))), (FIRE, rgb(*C.get('fire', C['lamp'])) * one(b)))) * k
    return paint
GOLD = ((84, 40, 8), (196, 120, 28), (250, 196, 84))
def bare(name, **q): m = Man(KK, OUT, name, **{**dict(toes=0), **q}); B.kit(m.bits); return m      # a walker's rig: its flesh is left out
def done(m, C, coats=None, k=1.0, glow=(LAMP, FIRE)):
    pt = painter(C, k)
    def every(b): [K.save_tex(painter(c, k)(b), f'{OUT}/{FORM}-{n}_texture.png') for n, c in (coats or {}).items()]; return pt(b)
    N.finish(FORM, [m.bits.build()], every, glow=list(glow), strength=0.8)
def machine(form, bones):      # a rig of its own; no flesh
    o = Own(form, bones, lambda bl, tb: bl((0, 0, 0.5), 0.1), voxel=0.03, ao=0.25); B.kit(o.bits); return o
def built(o, C, clips, coats=None, k=1.0):
    pt = painter(C, k)
    def every(b): [K.save_tex(painter(c, k)(b), f'{OUT}/{FORM}-{n}_texture.png') for n, c in (coats or {}).items()]; return pt(b)
    fin = N.finish; hold = []; N.finish = lambda *a, **q: hold.append((a, q)); o.clips(*clips); N.finish = fin; fin(FORM, [o.bits.build()], every, glow=[LAMP, FIRE], strength=0.8)
def seg(b, x): return bh(f'{b}.{x}'), bt(f'{b}.{x}')
def gon(c, d, r, h, pid, bone, n=5, eye=LAMP):      # a bolted plate of n sides, a lamp in its middle
    c, d = V(c), V(d).normalized(); drum(c - d * h, c, r, r * 0.92, pid, bone, n, 0.1); drum(c, c + d * h * 0.25, r * 0.62, r * 0.55, DARK, bone, n, 0.1); eye and ball(c + d * h * 0.2, (r * 0.34,) * 3, eye, bone, g=1)


# ---- The tank ----
def tank(H='hips', gun='gun', top=True):
    """The plough, the hull, a pair of wheels a side; bones wheela.*, wheelb.* turn."""
    box((0, 0.15, 1.0), (1.7, 2.7, 0.85), STEEL, H, 0.1, (0.92, 0.96)); box((0, 0.1, 1.52), (2.2, 2.5, 0.22), HULL, H, 0.06); box((0, 0.1, 1.66), (1.9, 2.2, 0.12), STEEL, H, 0.04)
    # the plough: a gold wedge to a point, grey stone-iron cheeks folded back over it, teeth of plate either side
    pl = lambda P0, pid: (lambda n: B.P.add([V(p) for p in P0], [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 1), (4, 3, 2, 1)], pid, [1, 0.3, 0.8, 0.8, 0.3], H))(0)
    for s in (1, -1):
        f = lambda *p: [V((x * s, y, z)) for x, y, z in p]
        def quad(P0, pid, th=0.12):
            P0 = f(*P0); n = len(P0); nn = (P0[1] - P0[0]).cross(P0[2] - P0[0]).normalized(); nn = nn if nn.y < 0 else -nn; Q0 = [p - nn * th for p in P0]; cw = (P0[1] - P0[0]).cross(P0[2] - P0[0]).dot(nn) > 0; o = 1 if cw else -1
            B.P.add(P0 + Q0, [tuple(range(n))[::o], tuple(range(n, 2 * n))[::-o]] + [((i + 1) % n, i, n + i, n + (i + 1) % n)[::o] for i in range(n)], pid, [0.9, 0.5, 0.35, 0.7, 0.6][:n] * 2, H)
        quad(((0, -2.25, 0.62), (0, -2.1, 0.06), (0.62, -1.72, 0.04), (0.55, -1.7, 0.5)), HULL); quad(((0, -1.75, 1.32), (0, -2.28, 0.58), (0.6, -1.78, 0.45), (0.82, -1.35, 1.2)), STEEL)
        quad(((0.6, -1.82, 0.62), (0.62, -1.76, 0.05), (1.2, -1.62, 0.04), (1.05, -1.5, 0.55)), HULL); quad(((0.62, -1.66, 0.92), (0.72, -1.86, 0.5), (1.28, -1.62, 0.42), (1.2, -1.42, 0.95)), STEEL)
        [ball((x * s, y, z), 0.05, BRASS, H, 6, 4, g=1) for x, y, z in ((0.2, -2.05, 0.2), (0.48, -1.86, 0.18), (0.8, -1.76, 0.16), (1.06, -1.68, 0.15))]; [lamp((x * s, -1.42, 1.33), (0, -1, 0.1), 0.1, H) for x in (0.34, 0.62)]
        # wheels: eight-sided, rimmed in gold, light in the spokes; a guard arched over each
        for n, y, r, x0 in (('wheela', -0.72, 0.98, 1.0), ('wheelb', 1.12, 0.86, 1.02)):
            o = f'{n}.{"L" if s > 0 else "R"}'; c = V((x0 * s, y, r)); D = V((s, 0, 0)); drum(c - D * 0.05, c + D * 0.46, r * 0.9, r * 0.9, DARK, o, 8, 0.04); [drum(c + D * a, c + D * b_, r, r, HULL, o, 8, 0.08) for a, b_ in ((-0.04, 0.08), (0.36, 0.5))]
            drum(c + D * 0.46, c + D * 0.54, r * 0.72, r * 0.68, STEEL, o, 8, 0.05); [box(c + D * 0.55 + V((0, math.cos(a), math.sin(a))) * r * 0.45, (0.05, 0.09, 0.4 * r), LAMP, o, 0.01, rot=Q4(V((1, 0, 0)), a - math.pi / 2)) for a in [TAU * (i + 0.5) / 5 for i in range(5)]]; drum(c + D * 0.5, c + D * 0.66, r * 0.24, r * 0.18, HULL, o, 8); [ball(c + D * 0.5 + V((0, math.cos(a), math.sin(a))) * r * 0.86, 0.05, BRASS, o, 6, 4, g=1) for a in [TAU * (i + 0.5) / 8 for i in range(8)]]
            for i in range(2, 5): a = math.pi * (0.12 + 0.19 * i); box(c + D * 0.24 + V((0, -math.cos(a), math.sin(a))) * (r + 0.1), (0.66, 0.62 * r, 0.1), HULL if i % 2 == 0 else STEEL, H, 0.03, rot=Q4(V((1, 0, 0)), math.pi / 2 - a))
        gon((1.62 * s, 0.4, 1.75), (s, 0, 0.1), 0.34, 0.16, HULL, H, 8)
        c = V((1.35 * s, 1.75, 1.25)); d = V((0.9 * s, 0.55, 0.1)).normalized(); drum(c - d * 0.3, c + d * 0.12, 0.6, 0.62, HULL, H, 8, 0.1); drum(c + d * 0.1, c + d * 0.2, 0.52, 0.5, STEEL, H, 8, 0.05); ball(c + d * 0.1, (0.42, 0.42, 0.42), FIRE, H, 16, 12, g=1)
        [box((0.98 * s, -0.95 + 0.0 * i, 1.72 + 0.13 * i), (0.26, 0.16, 0.08), LAMP, H, 0.01) for i in range(4)]; box((0.98 * s, -0.88, 1.92), (0.34, 0.12, 0.62), STEEL, H, 0.03); drum((0.5 * s, 1.5, 1.4), (0.75 * s, 2.35, 1.85), 0.12, 0.15, PIPE, H, 9, hollow=True)
    if top:
        drum((0, 0.2, 1.68), (0, 0.2, 1.9), 0.52, 0.46, STEEL, H, 8); box((0, 0.3, 2.12), (0.62, 0.9, 0.5), HULL, gun, 0.08, (0.85, 0.9)); drum((0, -0.1, 2.14), (0, -1.1, 2.24), 0.24, 0.27, HULL, gun, 8, hollow=True); [drum((0, y, z), (0, y - 0.1, z + 0.01), 0.31, 0.31, BRASS, gun, 8) for y, z in ((-0.2, 2.15), (-0.72, 2.2))]; [lamp((0.22 * s, -0.16, 2.42), (0, -1, 0.1), 0.08, gun) for s in (1, -1)]
WHEELS = [(f'{n}.*', (1.2, y, r), (1.6, y, r), 'hips') for n, y, r in (('wheela', -0.72, 0.98), ('wheelb', 1.12, 0.86))]
roll = lambda deg: {f'{n}.{x}': ([rt(X_, deg)], None) for n in ('wheela', 'wheelb') for x in 'LR'}
def tankclips(extra=None):
    ex = extra or (lambda kind, t: {})
    shudder = lambda t, a=1.0: {'hips': ([rt(X_, 0.5 * a * Sn(t, 7)), rt(Y_, 0.5 * a * Sn(t, 5, 0.2))], (0, 0, 0.02 * a * Sn(t, 6)))}
    idle = lambda t: merge(shudder(t), {'gun': ([rt(Z_, 9 * Sn(t))], None)}, ex('idle', t)); run = lambda t: merge(shudder(t, 2.4), roll(45 * t), {'gun': ([rt(Z_, 3 * Sn(t))], None)}, ex('run', t))
    def bite(t):      # it backs up, then rams
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(roll(-40 * w + 40 * h), {'hips': ([rt(X_, -5 * w + 6 * h)], (0, 0.5 * w - 0.7 * h, 0.05 * w)), 'gun': ([rt(X_, -10 * w + 6 * h)], (0, 0.12 * h, 0))}, ex('bite', t))
    hit = lambda t: merge({'hips': ([rt(X_, -4 * math.sin(math.pi * sm(t))), rt(Y_, 3 * math.sin(math.pi * sm(t)))], (0, 0.12 * math.sin(math.pi * sm(t)), 0))}, ex('hit', t))
    def death(t): j = sm(t / 0.6); q = math.exp(-5 * max(0, t - 0.5)) * math.sin(max(0, t - 0.5) * 30) * (t > 0.5); return merge({'hips': ([rt(X_, 7 * j), rt(Y_, 9 * j + 2 * q)], (0, 0, -0.34 * j)), 'gun': ([rt(X_, 20 * j), rt(Z_, 24 * j)], (0, 0, -0.1 * j)), 'wheela.L': ([rt(Y_, 24 * j)], None), 'wheelb.R': ([rt(Y_, -20 * j)], None)}, ex('death', t))
    return idle, run, bite, hit, death
STONE = ((40, 40, 40), (112, 110, 104), (186, 184, 172))


@form
def leviathan():
    o = machine('leviathan', [('hips', (0, 0, 0.9), (0, -0.5, 0.9), 'root'), ('gun', (0, 0.2, 1.9), (0, -0.4, 1.9), 'hips')] + WHEELS); tank()
    for x, y, c in ((-0.6, -0.8, 0), (0.62, -0.7, 1), (0.7, 0.9, 0)): box((x, y, 1.95), (0.2, 0.16, 0.26), TRIM, 'hips', 0.04); ball((x, y, 2.14), (0.1, 0.1, 0.1), SKIN, 'hips')      # its little crew
    built(o, dict(hull=GOLD, steel=((34, 26, 18), (92, 72, 48), (160, 130, 88)), lamp=(255, 190, 90), fire=(255, 118, 20), trim2=((60, 14, 10), (150, 40, 26), (214, 96, 66))), tankclips(), k=0.86)


@form
def mimiron():
    BN = [('hips', (0, 0, 0.9), (0, -0.5, 0.9), 'root'), ('gun', (0, 0.35, 1.8), (0, 0.35, 2.6), 'hips'), ('head', (0, 0.3, 4.05), (0, 0.3, 4.6), 'gun'), ('arm.*', (0.95, 0.3, 3.35), (1.75, 0.0, 2.95), 'gun'), ('hand.*', (1.75, 0.0, 2.95), (2.15, -0.6, 3.6), 'arm.*'), ('pilot', (-0.62, -0.95, 1.75), (-0.62, -0.95, 2.2), 'hips')] + WHEELS
    o = machine('mimiron', BN); tank(top=False); g = 'gun'; c = V((0, 0.35, 0))
    # a ringed waist, the barrel of the body, its eight-sided grille
    for i in range(4): z = 1.7 + 0.15 * i; drum(c + V((0, 0, z)), c + V((0, 0, z + 0.12)), 0.62 - 0.03 * i, 0.62 - 0.03 * i, HULL if i % 2 == 0 else STEEL, g, 14)
    K.lathe(o.bits, c + V((0, 0, 2.28)), V((0, 0, 1)), [(0, 0), (0, 0.62), (0.3, 0.92), (0.8, 1.06), (1.3, 0.98), (1.62, 0.7), (1.74, 0.46), (1.74, 0)], HULL, g, sides=14); [drum(c + V((0, 0, z)), c + V((0, 0, z + 0.08)), r, r, BRASS, g, 14, 0.05) for z, r in ((2.62, 0.97), (3.52, 1.02))]
    gc = c + V((0, -0.98, 3.05)); drum(gc + V((0, 0.2, 0)), gc + V((0, -0.08, 0)), 0.58, 0.54, STEEL, g, 8, 0.1); drum(gc + V((0, -0.06, 0)), gc + V((0, -0.1, 0)), 0.42, 0.42, DARK, g, 8, 0.04); ball(gc + V((0, -0.08, 0)), (0.12, 0.05, 0.12), LAMP, g, g=1); [box(gc + V((math.cos(a) * 0.24, -0.11, math.sin(a) * 0.24)), (0.3, 0.04, 0.05), PIPE if i % 2 else LAMP, g, 0.01, rot=Q4(V((0, 1, 0)), -a)) for i, a in enumerate([TAU * k / 8 for k in range(8)])]
    # the head: a riveted ball in bolted belts, lit ports, a jaw plate, ears of drums
    h = 'head'; hc = c + V((0, -0.05, 4.58)); drum(c + V((0, 0, 3.95)), c + V((0, 0, 4.2)), 0.3, 0.36, STEEL, h, 10); ball(hc, (0.62, 0.62, 0.56), HULL, h, 14, 10); drum(hc + V((0, 0, -0.06)), hc + V((0, 0, 0.04)), 0.65, 0.65, BRASS, h, 14, 0.05); box(hc + V((0, -0.5, -0.3)), (0.62, 0.3, 0.26), HULL, h, 0.05, (0.85, 0.8))
    for a, z in ((-0.55, 0.22), (0.55, 0.22), (-1.3, 0.05), (1.3, 0.05), (0, 0.42)): d = V((math.sin(a), -math.cos(a), z * 0.9)).normalized(); q = hc + V((d.x * 0.6, d.y * 0.6, d.z * 0.54)); drum(q - d * 0.08, q + d * 0.05, 0.19, 0.17, STEEL, h, 6, 0.08); ball(q + d * 0.02, (0.12,) * 3, LAMP, h, g=1)
    for s, x in SIDES:
        x = 'L' if s > 0 else 'R'; D = V((s, 0, 0)); drum(hc + D * 0.52, hc + D * 0.78, 0.18, 0.2, HULL, h, 8)
        a, e = V((0.95 * s, 0.35, 3.35)), V((1.75 * s, 0.0, 2.95)); ball(a, 0.4, HULL, f'arm.{x}', 12, 9); drum(a + D * 0.1, a + D * 0.34, 0.44, 0.36, STEEL, f'arm.{x}', 8); drum(a, e, 0.17, 0.17, DARK, f'arm.{x}', 9); [drum(a.lerp(e, t), a.lerp(e, t + 0.1), 0.23, 0.23, STEEL, f'arm.{x}', 9) for t in (0.45, 0.65)]
        n = f'hand.{x}'; u = V((0.1 * s, -0.12, 1)).normalized(); w = e + V((0.15 * s, -0.2, 0)); cuff = w + u * 0.05; drum(cuff - u * 0.25, cuff + u * 0.4, 0.42, 0.62, PIPE, n, 6, 0.1); box(cuff + u * 0.72, (0.86, 0.4, 0.72), HULL, n, 0.1, (1.05, 0.9)); pc = cuff + u * 0.74 + V((0, -0.2, 0)); drum(pc, pc + V((0, -0.05, 0)), 0.27, 0.25, STEEL, n, 4, 0.05); ball(pc + V((0, -0.03, 0)), (0.16, 0.07, 0.16), LAMP, n, g=1)
        for k in range(4):
            b0 = cuff + u * 1.02 + V((0.27 * (k - 1.5), 0, 0)); d1 = (u + V((0.16 * (k - 1.5), 0.05, 0))).normalized(); drum(b0, b0 + d1 * 0.3, 0.12, 0.12, HULL, n, 6); d2 = (d1 + V((0, -0.5, 0))).normalized(); drum(b0 + d1 * 0.28, b0 + d1 * 0.28 + d2 * 0.26, 0.12, 0.13, STEEL, n, 6)
        b0 = cuff + u * 0.6 + V((-0.42 * s, -0.05, 0)); d1 = V((-0.8 * s, -0.3, 0.7)).normalized(); drum(b0, b0 + d1 * 0.34, 0.13, 0.12, HULL, n, 6); drum(b0 + d1 * 0.32, b0 + d1 * 0.32 + V((0, -0.15, 0.24)), 0.12, 0.13, STEEL, n, 6)
    # Mimiron
    p = 'pilot'; q = V((-0.62, -0.95, 1.72)); box(q + V((0, 0, 0.2)), (0.32, 0.24, 0.36), SKIN, p, 0.05, (1.1, 1)); ball(q + V((0, -0.11, 0.26)), 0.07, LAMP, p, g=1); ball(q + V((0, -0.02, 0.56)), (0.2, 0.18, 0.18), SKIN, p); box(q + V((0, -0.18, 0.49)), (0.3, 0.08, 0.07), DARK, p, 0.02)
    for s in (1, -1): ball(q + V((0.08 * s, -0.17, 0.6)), 0.045, LAMP, p, g=1); ball(q + V((0.2 * s, 0, 0.56)), (0.05, 0.08, 0.08), SKIN, p); drum(q + V((0.18 * s, 0, 0.32)), q + V((0.24 * s, -0.16, 0.12)), 0.07, 0.07, SKIN, p, 7); spike(q + V((0.05 * s, 0, 0.7)), q + V((0.16 * s, 0.08, 0.92)), 0.06, DARK, p)
    def ex(kind, t):
        A = lambda l, r, lz=0, rz=0: {'arm.L': ([rt(X_, l), rt(Z_, lz)], None), 'arm.R': ([rt(X_, r), rt(Z_, rz)], None)}
        if kind == 'idle': return merge(A(5 * Sn(t), 5 * Sn(t, 1, 0.4)), {'head': ([rt(Z_, 14 * Sn(t))], None), 'hand.L': ([rt(Z_, 8 * Sn(t, 1, 0.2))], None), 'hand.R': ([rt(Z_, -8 * Sn(t, 1, 0.5))], None), 'pilot': ([rt(Z_, 12 * Sn(t, 2))], None)})
        if kind == 'run': return merge(A(9 * Sn(t), -9 * Sn(t)), {'head': ([rt(X_, 4 * Sn(t, 2))], None)})
        if kind == 'bite': w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.66) / 0.34)); return merge(A(-34 * w + 70 * h, -34 * w + 70 * h, 10 * w - 24 * h, -10 * w + 24 * h), {'gun': ([rt(X_, -12 * w + 26 * h)], None), 'head': ([rt(X_, -8 * w)], None)})
        if kind == 'hit': e = math.sin(math.pi * sm(t)); return merge(A(-14 * e, -20 * e), {'head': ([rt(Z_, 24 * e)], None), 'gun': ([rt(X_, -9 * e)], None)})
        j = sm(t / 0.75) ** 1.5; return merge(A(34 * j, 22 * j), {'gun': ([rt(X_, 24 * j)], None), 'head': ([rt(X_, 40 * j), rt(Z_, 20 * j)], (0, -0.12 * j, -0.2 * j)), 'pilot': ([rt(X_, 60 * j)], None)})
    built(o, dict(hull=GOLD, steel=STONE, lamp=(120, 240, 255), skin=((22, 14, 12), (74, 46, 38), (142, 98, 78))), tankclips(ex), k=0.86)


@form
def xt():
    m = bare('Xt', leg=4.1, sh=0.72, arm=1.9, w=1.2, wide=2.1, spine=1.0, bend={'chest': 5}); HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD; z = CH.z + 0.18; yb = CH.y
    # the breast: a broad shield of plates coming down to the waist, ribbed, one eye high in it; a lit crest
    slab(m, sym([(0, z - 0.42), (0.36, z - 0.38), (0.56, z + 0.02), (0.56, z + 0.3), (0.34, z + 0.54), (0, z + 0.6)]), yb - 0.36, yb + 0.34, HULL, 'chest', 0.84); slab(m, sym([(0, z - 0.1), (0.2, z - 0.05), (0.36, z + 0.18), (0.2, z + 0.4), (0, z + 0.42)]), yb - 0.46, yb - 0.3, TRIM, 'chest', 0.86); slab(m, sym([(0, z + 0.05), (0.15, z + 0.1), (0.2, z + 0.24), (0.1, z + 0.35), (0, z + 0.36)]), yb - 0.52, yb - 0.4, HULL, 'chest', 0.86)
    lamp((0, yb - 0.5, z + 0.23), (0, -1, 0.05), 0.09, 'chest'); [box((0, yb - 0.44, z - 0.14 - 0.09 * i), (0.36 - 0.06 * i, 0.08, 0.06), TRIM, 'chest', 0.015) for i in range(3)]; [spike((0.09 * q, yb, z + 0.52), (0.13 * q, yb + 0.05, z + 0.86 - 0.12 * abs(q)), 0.07, LAMP, 'chest', 6) for q in (-1, 0, 1)]
    # waist: rings and hoses, a hip block with its own lamp
    [drum((0, SP.y, HP.z + 0.16 + 0.14 * i), (0, SP.y, HP.z + 0.26 + 0.14 * i), 0.2, 0.2, STEEL if i % 2 else DARK, 'spine', 10) for i in range(4)]; slab(m, sym([(0, HP.z - 0.2), (0.14, HP.z - 0.12), (0.36, HP.z + 0.12), (0.2, HP.z + 0.24), (0, HP.z + 0.2)]), HP.y - 0.26, HP.y + 0.24, HULL, 'hips', 0.85); lamp((0, HP.y - 0.3, HP.z + 0.04), (0, -1, 0), 0.11, 'hips')
    for s, x in SIDES:
        ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo = f'upperarm.{x}', f'lowerarm.{x}'
        # the fin at the shoulder, tall, turned out; the joint under it
        block(m, V((ua.x + 0.02 * s, yb + 0.02, z + 0.3)), (0.26, 0.56, 0.72), V((1, 0, -0.3 * s)).normalized(), V((0, 1, 0)), HULL, 'chest', 0.8); block(m, V((ua.x + 0.17 * s, yb + 0.02, z + 0.28)), (0.1, 0.4, 0.54), V((1, 0, -0.3 * s)).normalized(), V((0, 1, 0)), TRIM, 'chest', 0.8); ball(ua + D * 0.06, 0.17, STEEL, uo)
        P = [ua + D * 0.05, ua.lerp(la, 0.5) + V((0, -0.05, 0.02)), la]; pipe(m, [curve_(P, i / 9) for i in range(10)], lambda t: 0.085, DARK, uo); [drum(ua.lerp(la, t), ua.lerp(la, t + 0.09), 0.12, 0.12, STEEL, uo, 9) for t in (0.3, 0.5, 0.7)]
        pipe(m, [curve_([V((ua.x - 0.1 * s, yb - 0.2, z + 0.1)), ua.lerp(la, 0.6) + V((0, -0.24, -0.16)), la + V((0.1 * s, -0.2, 0))], i / 9) for i in range(10)], lambda t: 0.045, STEEL, uo, sides=6)
        # a forearm like a barrel, plated, a hexagon of light on its back; blunt iron fingers
        ball(la, 0.18, HULL, lo); drum(la + D * 0.05, le + D * 0.02, 0.24, 0.4, HULL, lo, 8, 0.12); drum(la.lerp(le, 0.5), la.lerp(le, 0.66), 0.36, 0.39, TRIM, lo, 8, 0.1); drum(le - D * 0.08, le + D * 0.08, 0.43, 0.4, TRIM, lo, 8, 0.1); c = la.lerp(le, 0.6); gon(c + V((0, -0.05, 0.4)), (0, -0.15, 1), 0.17, 0.08, STEEL, lo, 6); [box(c + V((0.0, 0.36 * q, 0.1)), (0.5, 0.07, 0.3), HULL, lo, 0.03) for q in (-1, 1)]
        n = f'hand.{x}'; ball(ha.lerp(he, 0.4), 0.2, DARK, n)
        for k in range(3): y = 0.2 * (k - 1); p = he + V((0.04 * s, y, 0)); d1 = V((s, 0.1 * (k - 1), 0.05)).normalized(); block(m, p + d1 * 0.12, (0.3, 0.17, 0.19), d1, V((0, 1, 0)), HULL, n, 0.8); d2 = V((0.7 * s, 0, -0.8)).normalized(); block(m, p + d1 * 0.28 + d2 * 0.1, (0.28, 0.15, 0.17), d2, V((0, 1, 0)), TRIM, n, 0.8)
        d1 = V((0.5 * s, -1, -0.2)).normalized(); block(m, ha + V((0.08 * s, -0.2, 0)) + d1 * 0.1, (0.3, 0.16, 0.17), d1, (V((0, 0, 1)) - d1 * d1.z).normalized(), HULL, n, 0.8); ball(ha + V((0.1 * s, 0, 0.2)), 0.08, LAMP, n, g=1)
        # the thigh a strut; a cage of ribs over the knee; a flared boot, a lit strip down it, a foot of grey stone
        u0, u1 = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); g = f'lowerleg.{x}'; drum(u0, u1, 0.13, 0.12, DARK, f'upperleg.{x}', 9); ball(u0, 0.2, HULL, f'upperleg.{x}')
        up = u0.lerp(l0, 0.05); lo_ = u0.lerp(l0, 0.72); top = lo_.z + 0.05; [ring(m.bits, p, (up - lo_).normalized(), r, 0.09, 0.05, TRIM, f'upperleg.{x}' if i == 0 else g, sides=14) for i, (p, r) in enumerate(((up, 0.22), (lo_, 0.34)))]
        for i in range(12): a = TAU * i / 12; e = V((math.sin(a), -math.cos(a), 0)); pipe(m, [up + e * 0.25, up.lerp(lo_, 0.5) + e * 0.36, lo_ + e * 0.34], lambda t: 0.055, TRIM, g, sides=5)
        K.lathe(m.bits, V((l0.x, l0.y, top)), V((0.0, 0, -1)), [(0, 0), (0, 0.27), (top * 0.3, 0.29), (top * 0.62, 0.38), (top * 0.76, 0.46), (top * 0.82, 0.42), (top * 0.82, 0)], HULL, g, sides=8); box((l0.x, l0.y - 0.33, top * 0.58), (0.13, 0.08, top * 0.42), LAMP, g, 0.02); box((l0.x, l0.y - 0.31, top * 0.58), (0.23, 0.08, top * 0.5), TRIM, g, 0.02)
        slab(m, [(f.x + a, b_) for a, b_ in ((-0.34, 0.0), (0.34, 0.0), (0.3, 0.16), (0.18, 0.3), (-0.18, 0.3), (-0.3, 0.16))], f.y - 0.52, f.y + 0.3, STEEL, f'foot.{x}', 0.82)
    done(m, dict(hull=((92, 36, 8), (206, 106, 26), (250, 178, 78)), steel=STONE, lamp=(110, 235, 255), trim2=((64, 28, 28), (138, 78, 68), (202, 142, 120))), k=0.86)


@form
def compactbot(collect=False):      # (collect: the scrapyards' Collect-a-tron, scripts/blender/campbots.py: tall dark fins, a lamp on each shoulder, a hammer for a hand)
    m = bare('Compactbot', leg=1.7, sh=0.62, arm=1.45, w=1.2, wide=2.1, spine=1.0); HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD; z = CH.z; c = V((0, CH.y, 0))
    K.lathe(m.bits, c + V((0, 0, HP.z - 0.12)), V((0, 0, 1)), [(0, 0), (0, 0.2), (0.12, 0.42), (0.36, 0.6), (0.56, 0.64), (0.64, 0.58), (0.64, 0)], STEEL, 'chest', sides=12); drum(c + V((0, 0, HP.z + 0.44)), c + V((0, 0, HP.z + 0.52)), 0.67, 0.67, DARK, 'chest', 12); box(c + V((0, 0.05, z + 0.2)), (0.86, 0.74, 0.66), DARK, 'chest', 0.08, (0.8, 0.8)); [box(c + V((0, -0.36, z + 0.16 + 0.1 * i)), (0.5 - 0.05 * i, 0.12, 0.05), HULL, 'chest', 0.015) for i in range(3)]
    gon(c + V((0, -0.6, HP.z + 0.22)), (0, -1, -0.25), 0.19, 0.08, DARK, 'chest', 6, FIRE); drum(c + V((0, 0.05, z + 0.5)), c + V((0, 0.05, z + 0.72)), 0.2, 0.13, DARK, 'head', 8); box(c + V((0, -0.16, HP.z - 0.14)), (0.3, 0.3, 0.2), HULL, 'hips', 0.05)
    for s, x in SIDES:
        lamp((0.24 * s, CH.y - 0.32, z + 0.56), (0.05 * s, -1, 0.05), 0.11, 'head'); spike((0.28 * s, CH.y + 0.05, z + 0.55), (0.56 * s, CH.y + 0.2, z + 1.02), 0.13, HULL, 'head', 4)
        ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo, n = f'upperarm.{x}', f'lowerarm.{x}', f'hand.{x}'
        for i in range(2): m.ball(ua + V((0.02 * s + 0.12 * s * i, 0, 0.16 - 0.1 * i)), (0.32, 0.4, 0.28 - 0.03 * i), DARK if i else HULL, 'chest' if not i else uo, rot((0, 1, 0), 0.35 * s), 0.7, 10, 7)
        box(ua + V((0.12 * s, -0.36, -0.02)), (0.36, 0.16, 0.5), HULL, uo, 0.05, (1.25, 1)); drum(ua, la, 0.09, 0.09, STEEL, uo, 8); ball(la, 0.14, BRASS, lo); drum(la, le, 0.12, 0.15, STEEL, lo, 8); [drum(la.lerp(le, t), la.lerp(le, t + 0.1), 0.18, 0.18, HULL, lo, 8) for t in (0.2, 0.6)]
        if collect:
            spike((0.32 * s, CH.y + 0.2, z + 0.5), (0.8 * s, CH.y + 0.34, z + 1.42), 0.27, DARK, 'chest', 4); drum((0.2 * s, CH.y + 0.3, z + 0.5), (0.22 * s, CH.y + 0.36, z + 1.0), 0.09, 0.1, PIPE, 'chest', 8, hollow=True); lamp(ua + V((0.2 * s, -0.38, 0.2)), (0.3 * s, -1, 0.15), 0.12, 'chest'); m.ball(ua + V((0.06 * s, -0.04, 0.27)), (0.36, 0.46, 0.2), HULL, 'chest', rot((0, 1, 0), 0.4 * s), 0.8, 9, 6); drum(l_ := la + D * 0.02, l_ + D * 0.1, 0.24, 0.24, STEEL, lo, 6)
            if s < 0: drum(he + V((0, 0.34, 0)), he + V((0, -0.5, 0)), 0.33, 0.36, STEEL, n, 8, 0.12); drum(he + V((0, -0.5, 0)), he + V((0, -0.55, 0)), 0.3, 0.27, DARK, n, 8, 0.1); [drum(he + V((0, y_, 0)), he + V((0, y_ - 0.08, 0)), 0.38, 0.38, HULL, n, 8, 0.1) for y_ in (0.24, -0.36)]; box(he + D * -0.12, (0.3, 0.34, 0.34), HULL, n, 0.05)
            else:
                for j in range(3): a_ = TAU * j / 3; o_ = V((0, math.cos(a_), math.sin(a_))) * 0.12; drum(la + o_, he + D * 0.1 + o_, 0.085, 0.085, PIPE, lo, 7); [drum((la + o_).lerp(he + o_, t), (la + o_).lerp(he + o_, t + 0.05), 0.11, 0.11, DARK, lo, 7) for t in (0.2, 0.45, 0.7)]
                drum(he, he + D * 0.16, 0.26, 0.3, STEEL, n, 8); [box(he + D * 0.3 + V((0, 0.2 * q, 0)), (0.36, 0.13, 0.26), HULL, n, 0.04, rot=Q4(V((0, 0, 1)), 0.25 * q * s)) for q in (-1, 1)]
        elif s < 0: ball(he + D * 0.16, 0.32, STEEL, n, 12, 9); drum(he + D * 0.15, he + D * 0.22, 0.33, 0.33, DARK, n, 12); [spike(he + D * 0.16 + V((0.1 * s, math.cos(a) * 0.28, math.sin(a) * 0.28)), he + D * 0.2 + V((0.1 * s, math.cos(a) * 0.42, math.sin(a) * 0.42)), 0.06, HULL, n, 5) for a in [TAU * i / 6 for i in range(6)]]
        else: drum(he - D * 0.06, he + D * 0.34, 0.24, 0.22, STEEL, n, 8); drum(he + D * 0.34, he + D * 0.42, 0.27, 0.27, HULL, n, 8); [spike(he + D * 0.4 + V((0, math.cos(a), math.sin(a))) * 0.13, he + D * 0.78 + V((0, math.cos(a), math.sin(a))) * 0.05, 0.1, HULL, n, 5) for a in [TAU * i / 3 for i in range(3)]]
        u0, u1 = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); g = f'lowerleg.{x}'; drum(u0, l0, 0.1, 0.1, DARK, f'upperleg.{x}', 8); drum(l0 - D * 0.17, l0 + D * 0.17, 0.14, 0.14, STEEL, g, 9); drum(l0, V((f.x, f.y, 0.3)), 0.1, 0.13, STEEL, g, 8)
        slab(m, [(f.x + a, b_) for a, b_ in ((-0.26, 0.0), (0.26, 0.0), (0.24, 0.24), (0.17, 0.38), (-0.17, 0.38), (-0.24, 0.24))], f.y - 0.42, f.y + 0.24, STEEL, f'foot.{x}', 0.84); [spike((f.x + 0.15 * q, f.y - 0.12, 0.34), (f.x + 0.3 * q, f.y - 0.1, 0.6), 0.14, HULL, g, 4) for q in (-1, 1)]; [ball((f.x + 0.11 * q, f.y - 0.42, 0.1), 0.035, DARK, f'foot.{x}', 6, 4) for q in (-1, 0, 1)]
    if collect: return done(m, dict(hull=((74, 72, 42), (164, 160, 112), (236, 234, 190)), steel=((44, 48, 38), (108, 114, 94), (186, 192, 166)), lamp=(236, 250, 140), fire=(236, 236, 130)), k=0.9)
    base = dict(hull=((92, 74, 22), (186, 158, 66), (240, 222, 142)), steel=((52, 50, 46), (126, 122, 110), (200, 196, 178)), lamp=(255, 240, 140), fire=(255, 92, 50))
    done(m, base, dict(assault=dict(hull=((92, 26, 10), (212, 84, 26), (252, 164, 70)), steel=((60, 44, 32), (140, 104, 70), (212, 176, 128)), lamp=(170, 255, 90), fire=(170, 255, 90))), k=0.86)


def boot(m, x, s, f, g, cap=0.3, high=0.3):      # a great round riveted boot, a hooped skirt of plate over it
    y = f.y - 0.06; drum((f.x, y, 0.0), (f.x, y, high), 0.36, 0.31, STEEL, f'foot.{x}', 12, 0.1); drum((f.x, y, 0.02), (f.x, y, 0.07), 0.375, 0.375, PIPE, f'foot.{x}', 12, 0.05)
    for i in range(6): a = -math.pi / 2 + (i - 2.5) * 0.42; ball((f.x + 0.35 * math.cos(a), y + 0.35 * math.sin(a), high * 0.55), 0.042, DARK, f'foot.{x}', 7, 5)
    drum((f.x, y, high - 0.02), (f.x, y, high + cap), 0.42, 0.13, HULL, f'foot.{x}', 8, 0.12); drum((f.x, y, high - 0.05), (f.x, y, high + 0.03), 0.435, 0.43, TRIM, f'foot.{x}', 8, 0.05); [spike((f.x + 0.38 * q, y + 0.02, high + 0.02), (f.x + 0.5 * q, y + 0.06, high - 0.17), 0.09, HULL, f'foot.{x}', 4) for q in (-1, 1)]
    box((f.x, y - 0.24, high + cap * 0.55), (0.1, 0.14, cap * 0.7), TRIM, f'foot.{x}', 0.02, rot=Q4(V((1, 0, 0)), -0.75))


@form
def techbot():      # Gnomeregan's guards: tall in the breast under a peaked hood, one yellow lamp over open gears, a long plate tapering between the knees
    m = bare('Techbot', leg=1.75, sh=0.6, arm=1.35, w=1.2, wide=2.15, spine=1.45); HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD; z = CH.z; c = V((0, CH.y, 0))
    box(c + V((0, 0.12, z + 0.06)), (0.78, 0.74, 0.92), HULL, 'chest', 0.08, (0.92, 0.9)); box(c + V((0, -0.25, z + 0.06)), (0.56, 0.1, 0.62), DARK, 'chest', 0.03); [box(c + V((0.33 * s, -0.29, z + 0.05)), (0.13, 0.16, 0.84), HULL, 'chest', 0.03, (0.8, 1)) for s in (1, -1)]
    drum(c + V((0, 0.06, z + 0.5)), c + V((0, -0.02, z + 0.86)), 0.52, 0.06, HULL, 'head', 6, 0.1); drum(c + V((0, 0.06, z + 0.45)), c + V((0, 0.06, z + 0.53)), 0.55, 0.54, TRIM, 'head', 6, 0.06)      # the peaked hood
    gon(c + V((0.04, -0.4, z + 0.3)), (0, -1, 0.05), 0.2, 0.09, TRIM, 'head', 6, None); lamp(c + V((0.04, -0.47, z + 0.3)), (0, -1, 0.04), 0.13, 'head')
    for x_, z_, r_ in ((-0.09, 0.03, 0.13), (0.1, -0.02, 0.1), (-0.17, -0.12, 0.09)):      # its works, bare in the opening
        q = c + V((x_, -0.32, z + z_)); drum(q, q + V((0, -0.06, 0)), r_ * 0.72, r_ * 0.72, PIPE, 'chest', 9); [box(q + V((math.cos(TAU * i / 7) * r_ * 0.85, -0.03, math.sin(TAU * i / 7) * r_ * 0.85)), (0.05, 0.055, 0.05), PIPE, 'chest', 0.008) for i in range(7)]; ball(q + V((0, -0.07, 0)), 0.03, DARK, 'chest', 6, 4)
    w0, w1 = HP.z + 0.42, 0.36      # the long belly plate, its pale panel on it, a point at its foot
    for dy, k, pid, a_, b_ in ((0.0, 1.0, HULL, 0, 0), (-0.05, 0.66, STEEL, 0.2, 0.05)):
        L_ = [(0.42, w0 - a_), (0.44, w0 - a_ - 0.2 * (1 - a_)), (0.33, w1 + 0.24), (0.16, w1 + b_)]; vs = [(x_ * k * q, -0.36 - 0.06 * (1 - i / 3) + dy + d, z_) for i, (x_, z_) in enumerate(L_) for q, d in ((-1, 0.05), (-0.45, -0.04), (0.45, -0.04), (1, 0.05))]; vs += [(v[0], v[1] + 0.12, v[2]) for v in vs]
        fs = [(4 * i + j, 4 * i + 4 + j, 4 * i + 5 + j, 4 * i + 1 + j) for i in range(3) for j in range(3)]; fs += [tuple(16 + q for q in f_[::-1]) for f_ in fs]; rim = [0, 1, 2, 3, 7, 11, 15, 14, 13, 12, 8, 4]; fs += [(rim[i], rim[(i + 1) % 12], 16 + rim[(i + 1) % 12], 16 + rim[i]) for i in range(12)]; m.bits.add([V(v) for v in vs], fs, pid, [0.6] * 32, 'hips')
    box((0, -0.12, HP.z + 0.1), (0.66, 0.42, 0.62), DARK, 'hips', 0.06, (1.1, 1)); [ball((0.055 * i, -0.47, w0 - 0.16), 0.026, PIPE, 'hips', 6, 4) for i in range(-3, 4, 2)]; drum(c + V((-0.1, 0.42, z + 0.3)), c + V((-0.1, 0.5, z + 1.05)), 0.13, 0.12, DARK, 'chest', 9, hollow=True)
    for s, x in SIDES:
        ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo, n = f'upperarm.{x}', f'lowerarm.{x}', f'hand.{x}'
        box(c + V((0.42 * s, 0.3, z + 0.62)), (0.22, 0.26, 0.56), STEEL, 'chest', 0.05, (0.8, 0.7), rot=Q4(V((0, 1, 0)), 0.42 * s)); box(c + V((0.53 * s, 0.3, z + 0.87)), (0.24, 0.28, 0.1), DARK, 'chest', 0.03, rot=Q4(V((0, 1, 0)), 0.42 * s))      # a square vent standing at each shoulder
        box(ua + V((0.12 * s, 0.02, 0.16)), (0.62, 0.78, 0.4), HULL, 'chest', 0.12, (0.66, 0.8), rot=Q4(V((0, 1, 0)), 0.3 * s)); box(ua + V((0.12 * s, -0.36, -0.03)), (0.42, 0.14, 0.52), TRIM, 'chest', 0.05, (0.85, 1), rot=Q4(V((0, 1, 0)), 0.12 * s)); box(ua + V((0.12 * s, 0.02, -0.12)), (0.4, 0.6, 0.34), DARK, 'chest', 0.06); drum(ua + V((0.4 * s, -0.02, 0.0)), ua + V((0.52 * s, -0.02, -0.03)), 0.16, 0.13, STEEL, 'chest', 8)
        drum(ua, la, 0.1, 0.1, STEEL, uo, 9); [drum(ua.lerp(la, t), ua.lerp(la, t + 0.09), 0.14, 0.14, PIPE, uo, 9) for t in (0.5, 0.78)]; ball(la, 0.16, STEEL, lo, 10, 8); drum(la, le, 0.12, 0.19, TRIM, lo, 9)
        up = V((0, 0, 1)); w = le + D * 0.06      # a bundle of pipes lying across the wrist, a hammer's square head at either end of it
        for q in (V((0, -0.09, 0)), V((0, 0.09, 0)), D * 0.13): drum(w + q - up * 0.36, w + q + up * 0.4, 0.085, 0.085, PIPE, n, 7)
        for q in (-0.36, 0.32): box(w + D * 0.05 + up * q, (0.4, 0.42, 0.22), STEEL, n, 0.05); box(w + D * 0.05 + up * q, (0.16, 0.46, 0.25), TRIM, n, 0.03)
        t0 = w + D * 0.2 + up * 0.3; drum(t0, t0 + D * 0.34, 0.1, 0.09, PIPE, n, 9); [drum(t0 + D * (0.1 + 0.09 * i), t0 + D * (0.14 + 0.09 * i), 0.125, 0.125, DARK, n, 9) for i in range(3)]; spike(t0 + D * 0.32, t0 + D * 0.68, 0.14, HULL, n, 7)      # a ribbed drill hanging outside it
        u0, _ = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); g = f'lowerleg.{x}'; drum(u0, l0, 0.14, 0.14, DARK, f'upperleg.{x}', 9); ball(l0, 0.17, STEEL, g, 10, 7); boot(m, x, s, f, g, 0.3, 0.4)
    base = dict(hull=((34, 30, 20), (86, 76, 56), (150, 140, 110)), steel=((44, 50, 42), (110, 122, 104), (196, 206, 182)), trim=((120, 112, 60), (196, 188, 120), (246, 242, 190)), trim2=((92, 88, 50), (186, 180, 118), (244, 240, 188)), lamp=(255, 246, 130))
    done(m, base, dict(pummeler=dict(hull=((66, 24, 8), (168, 74, 24), (240, 150, 74)), steel=((52, 42, 36), (126, 106, 92), (206, 188, 168)), trim=((110, 60, 14), (212, 142, 44), (252, 214, 120)), trim2=((110, 64, 20), (216, 150, 58), (252, 220, 132)), lamp=(255, 246, 130))), k=0.88)


@form
def steamrigger():      # a boiler of a bot: a banded cap with goggles between two lamps, a grey bowl of a belly, tall fins, a great round plate for one hand and a ram for the other
    m = bare('Steamrigger', leg=1.95, sh=0.64, arm=1.35, w=1.2, wide=1.85, spine=1.15); HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD; z = CH.z; c = V((0, CH.y, 0)); b0 = HP.z - 0.02
    K.lathe(m.bits, c + V((0, 0, b0)), V((0, 0, 1)), [(0, 0), (0, 0.3), (0.06, 0.4), (0.3, 0.6), (0.46, 0.62), (0.5, 0.55), (0.5, 0)], STEEL, 'chest', sides=10); drum(c + V((0, 0, b0 + 0.44)), c + V((0, 0, b0 + 0.56)), 0.63, 0.6, HULL, 'chest', 10, 0.08)
    drum(c + V((0, 0, b0 + 0.54)), c + V((0, 0, z + 0.42)), 0.5, 0.42, HULL, 'chest', 10, 0.06); box(c + V((0, -0.33, b0 + 0.72)), (0.42, 0.2, 0.2), STEEL, 'chest', 0.04); [box(c + V((0, -0.4, z + 0.16 + 0.09 * i)), (0.48 - 0.05 * i, 0.12, 0.035), TRIM, 'chest', 0.01) for i in range(3)]
    K.lathe(m.bits, c + V((0, 0, z + 0.4)), V((0, 0, 1)), [(0, 0), (0, 0.33), (0.2, 0.33), (0.4, 0.24), (0.52, 0.12), (0.54, 0)], HULL, 'head', sides=10); [drum(c + V((0, 0, z + t)), c + V((0, 0, z + t + 0.045)), r_, r_ - 0.02, TRIM, 'head', 10) for t, r_ in ((0.66, 0.315), (0.77, 0.27), (0.42, 0.36))]
    box(c + V((0, -0.3, z + 0.53)), (0.4, 0.12, 0.13), DARK, 'head', 0.03); [ball(c + V((0.09 * s, -0.36, z + 0.53)), 0.055, SKIN, 'head', 8, 6) for s in (1, -1)]      # (goggles, green)
    gon(c + V((0, -0.6, b0 + 0.26)), (0, -1, -0.25), 0.21, 0.09, HULL, 'chest', 6, FIRE); drum(c + V((0, 0, b0 - 0.16)), c + V((0, 0, b0 - 0.04)), 0.4, 0.44, HULL, 'hips', 10, 0.1); drum(c + V((0, 0, b0 - 0.28)), c + V((0, 0, b0 - 0.1)), 0.2, 0.26, STEEL, 'hips', 10); drum(c + V((0.1, 0.36, z + 0.2)), c + V((0.1, 0.42, z + 0.98)), 0.1, 0.09, DARK, 'chest', 8, hollow=True)
    for s, x in SIDES:
        ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo, n = f'upperarm.{x}', f'lowerarm.{x}', f'hand.{x}'
        lamp(c + V((0.34 * s, -0.34, z + 0.48)), (0.05 * s, -1, 0.03), 0.11, 'head'); drum(c + V((0.32 * s, -0.05, z + 0.47)), c + V((0.32 * s, -0.33, z + 0.48)), 0.06, 0.06, STEEL, 'head', 7); box(c + V((0.4 * s, 0.2, z + 0.62)), (0.16, 0.2, 0.42), STEEL, 'chest', 0.04, (0.8, 0.7), rot=Q4(V((0, 1, 0)), 0.35 * s))
        fin = [(0.46, 0.3), (0.84, 0.34), (0.92, 0.66), (1.0, 1.16), (0.66, 0.72)]; vs = [V((x_ * s, 0.12 + dy, z + z_ - 0.04)) for dy in (-0.07, 0.07) for x_, z_ in fin]; m.bits.add(vs, [tuple(range(5)) if s > 0 else tuple(range(5))[::-1], tuple(range(5, 10))[::-1] if s > 0 else tuple(range(5, 10))] + [((i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i)[::-1] if s > 0 else (i, (i + 1) % 5, 5 + (i + 1) % 5, 5 + i)) for i in range(5)], HULL, [0.7] * 10, 'chest')
        m.ball(ua + V((0.12 * s, 0, 0.06)), (0.36, 0.42, 0.34), TRIM, 'chest', rot((0, 1, 0), 0.35 * s), 0.7, 12, 8); drum(ua + V((0.14 * s, 0, 0.12)), ua + V((0.2 * s, 0, 0.34)), 0.41, 0.24, HULL, 'chest', 10, 0.1); box(ua + V((0.12 * s, -0.36, -0.12)), (0.17, 0.12, 0.42), STEEL, 'chest', 0.04, (1.2, 1))
        drum(ua, la, 0.09, 0.09, STEEL, uo, 8); ball(la, 0.15, STEEL, lo); drum(la, le, 0.1, 0.13, STEEL, lo, 8); box(la + V((0.1 * s, 0, 0.16)), (0.3, 0.26, 0.16), HULL, lo, 0.04)
        if s < 0: h = he + D * 0.12; drum(h + V((0, 0.13, 0)), h + V((0, -0.13, 0)), 0.42, 0.42, STEEL, n, 10, 0.1); drum(h + V((0, -0.12, 0)), h + V((0, -0.16, 0)), 0.33, 0.31, DARK, n, 12, 0.05); drum(h + V((0, 0.02, 0)), h + V((0, -0.05, 0)), 0.45, 0.45, HULL, n, 10, 0.05); [ball(h + V((0.375 * math.cos(a), -0.14, 0.375 * math.sin(a))), 0.026, PIPE, n, 6, 4) for a in [TAU * i / 10 for i in range(10)]]
        else:
            h = he + D * 0.02; [drum(h + V((0, 0.1 * math.cos(a), 0.1 * math.sin(a))) - D * 0.14, h + V((0, 0.1 * math.cos(a), 0.1 * math.sin(a))) + D * 0.36, 0.085, 0.085, PIPE, n, 7) for a in [TAU * i / 5 for i in range(5)]]; [drum(h + D * t, h + D * (t + 0.07), 0.215, 0.215, DARK, n, 10) for t in (-0.12, 0.3)]
            for i in range(3): a = TAU * i / 3; q = V((0, math.cos(a), math.sin(a))); k0 = h + D * 0.36 + q * 0.12; k1 = k0 + D * 0.2 + q * 0.2; drum(k0, k1, 0.05, 0.05, STEEL, n, 6); box(k1, (0.2, 0.17, 0.17), HULL, n, 0.04); spike(k1 + D * 0.05, k1 + D * 0.3 - q * 0.1, 0.07, HULL, n, 5)
        u0, _ = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); g = f'lowerleg.{x}'; drum(V((0.2 * s, 0, u0.z)), V((u0.x + 0.06 * s, 0, u0.z)), 0.15, 0.13, HULL, 'hips', 8); drum(u0, l0, 0.09, 0.09, STEEL, f'upperleg.{x}', 8); box(u0.lerp(l0, 0.35), (0.22, 0.24, 0.16), STEEL, f'upperleg.{x}', 0.03); ball(l0, 0.13, STEEL, g, 9, 7); boot(m, x, s, f, g, 0.2, 0.33)
    base = dict(hull=((104, 44, 6), (226, 124, 26), (255, 206, 104)), steel=((46, 48, 46), (118, 122, 116), (204, 206, 196)), trim=((96, 60, 20), (188, 140, 60), (246, 220, 140)), trim2=((92, 20, 8), (196, 60, 26), (250, 138, 76)), skin=((20, 70, 10), (70, 200, 40), (170, 255, 120)), lamp=(255, 246, 170), fire=(255, 176, 70))
    done(m, base, dict(capacitus=dict(hull=((44, 28, 78), (124, 92, 178), (212, 186, 248)), steel=((34, 34, 50), (100, 100, 128), (188, 188, 214)), trim=((50, 40, 90), (140, 116, 200), (226, 208, 255)), trim2=((54, 28, 86), (132, 84, 176), (218, 178, 246)), skin=((40, 60, 200), (110, 140, 255), (210, 225, 255)), lamp=(150, 180, 255), fire=(240, 150, 255))), k=0.9)


@form
def mechagnome():
    m = bare('Mechagnome', leg=1.25, sh=0.33, arm=1.12, w=0.9, wide=1.35, spine=0.9); HP, SP, CH, HD = m.HP, m.SP, m.CH, m.HD; y = CH.y; z = CH.z
    slab(m, sym([(0, HP.z + 0.1), (0.2, HP.z + 0.14), (0.3, z + 0.04), (0.26, z + 0.22), (0, z + 0.26)]), y - 0.24, y + 0.2, HULL, 'chest', 0.84); slab(m, sym([(0, HP.z + 0.18), (0.13, HP.z + 0.24), (0.19, z + 0.08), (0, z + 0.2)]), y - 0.28, y - 0.18, STEEL, 'chest', 0.86); drum((0, y - 0.26, z + 0.02), (0, y - 0.31, z + 0.02), 0.1, 0.09, HULL, 'chest', 12); ball((0, y - 0.3, z + 0.02), (0.065, 0.03, 0.065), LAMP, 'chest', g=1); slab(m, sym([(0, HP.z - 0.14), (0.12, HP.z - 0.04), (0.23, HP.z + 0.12), (0, HP.z + 0.12)]), y - 0.2, y + 0.18, STEEL, 'hips', 0.85)
    h = V((0, HD.y - 0.02, HD.z + 0.26)); ball(h, (0.27, 0.25, 0.25), HULL, 'head', 14, 10); box(h + V((0, -0.17, -0.18)), (0.2, 0.18, 0.12), HULL, 'head', 0.03); ball(h + V((0, -0.26, -0.03)), (0.05, 0.07, 0.05), HULL, 'head'); box(h + V((0, -0.22, 0.1)), (0.44, 0.1, 0.06), STEEL, 'head', 0.02)
    for s, x in SIDES:
        drum(h + V((0.1 * s, -0.19, 0.03)), h + V((0.105 * s, -0.255, 0.03)), 0.075, 0.07, STEEL, 'head', 10); ball(h + V((0.105 * s, -0.25, 0.03)), (0.055, 0.025, 0.055), LAMP, 'head', g=1); drum(h + V((0.24 * s, 0, 0)), h + V((0.33 * s, 0.01, 0.02)), 0.09, 0.115, HULL, 'head', 10); spike(h + V((0.02 * s, -0.27, -0.09)), h + V((0.23 * s, -0.22, -0.06)), 0.055, DARK, 'head', 6)
        pipe(m, [curve_([h + V((0.03 * s, -0.18, 0.18)), h + V((0.08 * s, -0.08, 0.32)), h + V((0.2 * s, 0.06, 0.46))], i / 6) for i in range(7)], lambda t: 0.055 * (1 - 0.6 * t), DARK, 'head', sides=6)
        ua, ue = seg('upperarm', x); la, le = seg('lowerarm', x); ha, he = seg('hand', x); D = V((s, 0, 0)); uo, lo, n = f'upperarm.{x}', f'lowerarm.{x}', f'hand.{x}'
        ball(ua + V((0.03 * s, 0, 0.02)), (0.13, 0.13, 0.12), HULL, uo); drum(ua, la, 0.065, 0.065, DARK, uo, 8); [drum(ua.lerp(la, t), ua.lerp(la, t + 0.1), 0.085, 0.085, LAMP if t > 0.5 else STEEL, uo, 8) for t in (0.4, 0.62)]; drum(la, le + D * 0.02, 0.1, 0.14, HULL, lo, 8, 0.12); drum(la.lerp(le, 0.5), la.lerp(le, 0.62), 0.135, 0.14, STEEL, lo, 8); ball(ha.lerp(he, 0.4), (0.09, 0.09, 0.07), DARK, n); [drum(he + V((-0.02 * s, 0.06 * q, 0)), he + V((0.12 * s, 0.08 * q, -0.06)), 0.03, 0.028, STEEL, n, 6) for q in (-1, 0, 1)]
        u0, u1 = seg('upperleg', x); l0 = bh(f'lowerleg.{x}'); f = bh(f'foot.{x}'); g = f'lowerleg.{x}'; drum(u0, l0, 0.1, 0.09, HULL, f'upperleg.{x}', 8); box((u0.x, u0.y - 0.1, u0.lerp(l0, 0.5).z), (0.035, 0.03, 0.14), LAMP, f'upperleg.{x}', 0.006); drum(l0 + V((0, 0, 0.05)), V((f.x, f.y, 0.1)), 0.16, 0.13, HULL, g, 8, 0.12); drum(l0 + V((0, 0, -0.03)), l0 + V((0, 0, 0.0)), 0.167, 0.167, LAMP, g, 8); slab(m, [(f.x + a, b_) for a, b_ in ((-0.13, 0.0), (0.13, 0.0), (0.12, 0.1), (0.05, 0.17), (-0.05, 0.17), (-0.12, 0.1))], f.y - 0.28, f.y + 0.1, STEEL, f'foot.{x}', 0.8)
    done(m, dict(hull=((26, 26, 20), (82, 80, 62), (148, 144, 114)), steel=((40, 32, 26), (104, 82, 62), (170, 140, 106)), lamp=(170, 255, 170)), dict(red=dict(hull=((40, 16, 12), (112, 52, 40), (178, 104, 80)), steel=((36, 24, 20), (96, 62, 48), (160, 116, 90)), lamp=(120, 255, 210))), k=0.9)


@form
def arachnobot(hull=None, C=None):      # (hull: draws another on the same six legs)
    J = {'f': ((0.34, -0.4, 0.92), (0.52, -0.95, 1.05), (0.8, -1.6, 0.0)), 'm': ((0.52, 0.05, 1.0), (1.35, -0.12, 1.42), (2.2, -0.45, 0.0)), 'b': ((0.42, 0.5, 1.0), (1.1, 0.95, 1.4), (1.7, 1.6, 0.0))}
    o = machine('arachnobot', [('hips', (0, 0, 1.0), (0, -0.5, 1.0), 'root'), ('driver', (0, 0.1, 1.75), (0, 0.1, 2.3), 'hips')] + [q for k, (a, b_, c) in J.items() for q in ((f'{k}up.*', a, b_, 'hips'), (f'{k}low.*', b_, c, f'{k}up.*'))]); H = 'hips'
    if hull: hull()
    else:
        K.lathe(o.bits, V((0, 0.05, 0.62)), V((0, 0, 1)), [(0, 0), (0, 0.34), (0.2, 0.6), (0.44, 0.68), (0.62, 0.62), (0.62, 0)], STEEL, H, sides=12); K.lathe(o.bits, V((0, 0.05, 1.18)), V((0, 0, 1)), [(0, 0), (0, 0.64), (0.3, 0.6), (0.58, 0.42), (0.66, 0.3), (0.66, 0)], HULL, H, sides=12); [drum((0, 0.05, zz), (0, 0.05, zz + 0.06), r, r, BRASS, H, 12) for zz, r in ((1.2, 0.68), (1.56, 0.55))]; [box((0, -0.5 + 0.06 * i, 1.32 + 0.11 * i), (0.5 - 0.05 * i, 0.12, 0.05), BRASS, H, 0.015) for i in range(3)]
        gon((0, -0.62, 1.02), (0, -1, 0.05), 0.16, 0.1, STEEL, H, 6)
        d = 'driver'; ball((0, 0.05, 1.98), (0.21, 0.19, 0.2), SKIN, d, 12, 9); box((0, -0.13, 1.9), (0.3, 0.1, 0.1), CLOTH, d, 0.03); drum((0, 0.06, 2.06), (0, 0.08, 2.52), 0.22, 0.17, STEEL, d, 10); drum((0, 0.08, 2.5), (0, 0.08, 2.62), 0.24, 0.24, HULL, d, 6)
    for s in (1, -1):
        if not hull: lamp((0.36 * s, -0.42, 1.68), (0.08 * s, -1, 0.05), 0.12, H); ball((0.08 * s, -0.13, 2.02), 0.04, LAMP, d, g=1); drum((0.3 * s, 0.4, 1.5), (0.42 * s, 0.75, 1.95), 0.09, 0.11, PIPE, H, 9, hollow=True)
        x = 'L' if s > 0 else 'R'
        for k, (a, b_, c) in J.items():
            a, b_, c = (V((q[0] * s, q[1], q[2])) for q in (a, b_, c)); u, l = f'{k}up.{x}', f'{k}low.{x}'; out = V((b_.x - a.x, b_.y - a.y, 0)).normalized(); ball(a, 0.2, STEEL, H); drum(a, b_, 0.11, 0.1, DARK, u, 8); [drum(a.lerp(b_, t), a.lerp(b_, t + 0.12), 0.15, 0.15, STEEL, u, 8) for t in (0.25, 0.48)]
            gon(b_ + V((0, -0.14, 0.0)) if k == 'm' else b_ + out * 0.12, (0, -1, 0.1) if k == 'm' else out, 0.27, 0.26, STEEL, l, 5, TRIM if hull else BRASS); e = b_.lerp(c, 0.45); drum(b_, e, 0.12, 0.15, PIPE, l, 8); [drum(b_.lerp(c, t), b_.lerp(c, t + 0.05), 0.17, 0.17, DARK, l, 8) for t in (0.2, 0.32)]; spike(e, c, 0.2, BRASS, l, 6)
    def legs(fn): return {f'{k}{q}.{x}': (r, None) for i, k in enumerate('fmb') for x, X in (('L', 1), ('R', -1)) for q, r in zip(('up', 'low'), fn(i, X))}
    idle = lambda t: merge({'hips': ([rt(X_, 1 * Sn(t))], (0, 0, 0.04 * Sn(t))), 'driver': ([rt(Z_, 16 * Sn(t))], None)}, legs(lambda i, X: [[rt(Y_, X * 2.5 * Sn(t))], []]))
    def run(t):
        def leg(i, X): p = TAU * t + (0 if (i % 2 == 0) == (X > 0) else math.pi); up = max(0, math.cos(p)); return [[rt(Z_, -X * 17 * math.sin(p)), rt(Y_, -X * 14 * up)], [rt(Y_, X * 10 * up)]]
        return merge(legs(leg), {'hips': ([rt(Y_, 2.5 * Sn(t))], (0, 0, 0.05 * math.cos(2 * TAU * t))), 'driver': ([rt(X_, 6 * math.cos(2 * TAU * t))], None)})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.45) / 0.1)); h = sm((t - 0.45) / 0.1) * (1 - sm((t - 0.65) / 0.35)); return merge(legs(lambda i, X: [[rt(X_, -44 * w + 6 * h)], [rt(X_, 26 * w - 6 * h)]] if i == 0 else [[rt(X_, 9 * w - 3 * h)], []]), {'hips': ([rt(X_, -15 * w + 7 * h)], (0, 0.12 * w - 0.32 * h, 0.16 * w - 0.06 * h)), 'driver': ([rt(X_, -10 * w + 16 * h)], None)})
    hit = lambda t: (lambda e: merge({'hips': ([rt(X_, -8 * e), rt(Z_, 6 * e)], (0, 0.14 * e, -0.05 * e)), 'driver': ([rt(X_, 20 * e)], None)}, legs(lambda i, X: [[rt(Y_, -X * 6 * e)], []])))(math.sin(math.pi * sm(t)))
    def death(t): k = sm(t / 0.5); q = math.exp(-5 * max(0, t - 0.45)) * math.sin(max(0, t - 0.45) * 30) * (t > 0.45); return merge(legs(lambda i, X: [[rt(Y_, -X * 32 * k)], [rt(Y_, -X * 26 * k)]]), {'hips': ([rt(X_, 5 * k), rt(Y_, 6 * k + 3 * q)], (0, 0, -0.56 * k + 0.05 * q)), 'driver': ([rt(X_, 52 * k), rt(Y_, 14 * k)], None)})
    if hull: return built(o, C, (idle, run, bite, hit, death), k=0.88)
    built(o, dict(hull=((104, 46, 14), (206, 132, 40), (252, 214, 110)), steel=((62, 66, 68), (146, 152, 150), (218, 222, 214)), lamp=(255, 246, 150), trim=((110, 82, 20), (212, 178, 60), (255, 236, 140))), (idle, run, bite, hit, death), dict(blue=dict(hull=((58, 62, 70), (150, 156, 164), (232, 236, 236)), steel=((30, 52, 92), (74, 116, 172), (156, 194, 228)), lamp=(255, 236, 140), trim=((90, 80, 60), (170, 156, 124), (226, 216, 186)))), k=0.86)


@form
def bomberbot():
    o = machine('bomberbot', [('hips', (0, 0, 0.75), (0, -0.4, 0.75), 'root'), ('bomb', (0, 0.05, 0.95), (0, 0.05, 1.6), 'hips'), ('leg.*', (0.2, 0.02, 0.62), (0.26, 0.0, 0.0), 'hips')]); H, b0 = 'hips', 'bomb'; C = V((0, 0.05, 1.42))
    ball(C, 0.6, DARK, b0, 20, 14, 0.5); d = V((0, -0.86, 0.5)).normalized(); p = C + d * 0.52; drum(p, p + d * 0.1, 0.32, 0.27, HULL, b0, 6, 0.08); gon(p + d * 0.12, d, 0.17, 0.05, STEEL, b0, 6); d2 = V((-0.25, 0.1, 0.95)).normalized(); drum(C + d2 * 0.55, C + d2 * 0.78, 0.13, 0.13, STEEL, b0, 8); pipe_ = [C + d2 * 0.78, C + d2 * 0.95 + V((-0.05, 0, 0.02)), C + d2 * 1.02 + V((-0.18, 0, 0.05))]; o.path([curve_(pipe_, i / 5) for i in range(6)], [0.035] * 6, PIPE, b0, sides=5); ball(pipe_[-1], 0.06, FIRE, b0, g=1)
    box((0, 0.0, 0.76), (0.42, 0.36, 0.18), STEEL, H, 0.04); box((0, -0.24, 0.72), (0.2, 0.14, 0.12), HULL, H, 0.03)
    for s, x in ((1, 'L'), (-1, 'R')):
        lamp((0.18 * s, -0.36, 0.84), (0.05 * s, -1, 0.05), 0.17, H); spike((0.38 * s, -0.3, 0.78), (0.47 * s, -0.34, 1.2), 0.09, HULL, H, 5); n = f'leg.{x}'; drum((0.2 * s, 0.02, 0.68), (0.25 * s, 0.0, 0.26), 0.06, 0.07, STEEL, n, 8); [drum((0.22 * s, 0.01, zz), (0.22 * s, 0.01, zz + 0.06), 0.1, 0.1, DARK, n, 8) for zz in (0.42, 0.52)]
        box((0.29 * s, -0.1, 0.12), (0.44, 0.64, 0.24), STEEL, n, 0.05, (0.86, 0.8)); box((0.29 * s, -0.06, 0.34), (0.4, 0.5, 0.26), HULL, n, 0.06, (0.7, 0.62)); [ball((0.29 * s + 0.12 * q, -0.41, 0.11), 0.03, DARK, n, 6, 4) for q in (-1, 0, 1)]
    st = lambda a: {'leg.L': ([rt(X_, a)], None), 'leg.R': ([rt(X_, -a)], None)}
    idle = lambda t: {'hips': ([], (0, 0, 0.02 * Sn(t))), 'bomb': ([rt(Y_, 4 * Sn(t)), rt(X_, 3 * Sn(t, 2))], None)}; run = lambda t: merge(st(30 * Sn(t)), {'hips': ([rt(Y_, 7 * Sn(t))], (0, 0, 0.05 * abs(math.cos(TAU * t)))), 'bomb': ([rt(X_, 9 + 4 * Sn(t, 2))], None)})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return {'hips': ([rt(X_, -10 * w + 12 * h)], (0, 0.14 * w - 0.4 * h, -0.08 * w + 0.12 * h)), 'bomb': ([rt(X_, -24 * w + 44 * h)], None), 'leg.L': ([rt(X_, -16 * h)], None)}
    hit = lambda t: (lambda e: {'hips': ([rt(X_, -10 * e)], (0, 0.14 * e, 0)), 'bomb': ([rt(X_, -16 * e), rt(Z_, 14 * e)], None)})(math.sin(math.pi * sm(t)))
    death = lambda t: (lambda j: merge({'leg.L': ([rt(Y_, 40 * j)], None), 'leg.R': ([rt(Y_, -40 * j)], None)}, {'hips': ([rt(X_, 8 * j)], (0, 0, -0.42 * j)), 'bomb': ([rt(X_, 70 * j)], (0, -0.2 * j, -0.12 * j))}))(sm(t / 0.6))
    built(o, dict(hull=((100, 40, 10), (214, 112, 34), (252, 184, 86)), steel=((60, 58, 56), (140, 138, 132), (212, 210, 200)), lamp=(255, 246, 150), fire=(255, 140, 40)), (idle, run, bite, hit, death), k=0.9)


@form
def gyrocopter():
    o = machine('gyrocopter', [('hips', (0, 0, 1.0), (0, -0.4, 1.0), 'root'), ('rotor', (0, 0.18, 2.5), (0, 0.18, 2.75), 'hips'), ('head', (0, -0.22, 1.5), (0, -0.22, 1.75), 'hips')]); H = 'hips'
    # the frame: a short hull, a rounded nose with a fin on it, the engine heaped up behind the seat, a mast out of it
    box((0, 0.0, 0.98), (0.44, 1.0, 0.2), STEEL, H, 0.05); drum((0, -0.35, 1.12), (0, -0.92, 1.18), 0.32, 0.17, HULL, H, 12, 0.35); spike((0, -0.62, 1.4), (0, -0.5, 1.66), 0.07, DARK, H, 5); rivets((0, -0.4, 1.12), (0, 1, 0), 0.325, 10, H, 0.022)
    box((0, 0.28, 1.36), (0.5, 0.36, 0.56), STEEL, H, 0.08, (0.8, 0.8)); [drum((-0.27, 0.3, 1.24 + 0.13 * i), (0.27, 0.3, 1.24 + 0.13 * i), 0.19, 0.19, HULL, H, 10, 0.2) for i in range(3)]; drum((0, 0.44, 1.6), (0, 0.72, 1.66), 0.13, 0.17, TRIM, H, 10, 0.1, hollow=True)
    drum((0, 0.18, 1.6), (0, 0.18, 2.5), 0.07, 0.05, STEEL, H, 8); drum((0, 0.18, 2.02), (0, 0.18, 2.08), 0.17, 0.17, BRASS, H, 10); drum((0, 0.18, 2.1), (0, 0.18, 2.14), 0.13, 0.13, BRASS, H, 10)
    # the rotor: a hub, two long narrow blades with steel tips, two short broad ones across them
    R = 'rotor'; drum((0, 0.18, 2.44), (0, 0.18, 2.66), 0.12, 0.09, BRASS, R, 10)
    for s in (1, -1):
        box((0.82 * s, 0.18, 2.58), (1.5, 0.13, 0.035), CLOTH, R, 0.012); spike((1.55 * s, 0.18, 2.58), (1.78 * s, 0.18, 2.58), 0.07, STEEL, R, 6); drum((0.08 * s, 0.18, 2.58), (0.3 * s, 0.18, 2.58), 0.045, 0.04, STEEL, R, 7)
        drum((0, 0.18 + 0.08 * s, 2.54), (0, 0.18 + 0.36 * s, 2.52), 0.03, 0.03, STEEL, R, 6); box((0, 0.18 + 0.52 * s, 2.51), (0.2, 0.36, 0.035), CLOTH, R, 0.012)
        # an engine a side, its mouth before, its fire behind
        E = 0.52 * s; box((0.3 * s, -0.3, 0.92), (0.36, 0.16, 0.08), STEEL, H, 0.02); drum((E, -0.05, 0.86), (E, -0.78, 0.9), 0.17, 0.22, HULL, H, 12, 0.3); drum((E, -0.76, 0.9), (E, -0.84, 0.9), 0.17, 0.1, DARK, H, 12); [box((E + 0.1 * math.cos(a), -0.87, 0.9 + 0.1 * math.sin(a)), (0.05, 0.04, 0.16), BRASS, H, 0.01, rot=Q4(V((0, 1, 0)), a)) for a in (0, 2.1, 4.2)]; ball((E, -0.02, 0.86), (0.13, 0.1, 0.13), LAMP, H, 10, 7, 1.0); spike((E, 0.04, 0.86), (E, 0.36, 0.84), 0.09, FIRE, H, 7)
        # skids on struts, the booms of the tail, a chest strapped to the side
        drum((0.18 * s, 0.05, 0.9), (0.3 * s, 0.1, 0.42), 0.035, 0.03, STEEL, H, 7); drum((0.18 * s, -0.25, 0.9), (0.3 * s, -0.3, 0.42), 0.035, 0.03, STEEL, H, 7); K.tongue(B.P, V((0.3 * s, 0.45, 0.38)), V((0, -1, 0)), 1.25, 0.05, BRASS, H, sides=6, rings=6, bend=V((0, 0, 1)), bendk=0.25, profile=lambda t: 1 - 0.4 * t); box((0.3 * s, 0.1, 0.41), (0.12, 0.3, 0.07), DARK, H, 0.02)
        drum((0.2 * s, 0.35, 1.0), (0.05 * s, 1.12, 1.12), 0.035, 0.03, STEEL, H, 7); box((0.34 * s, 0.12, 1.12), (0.18, 0.4, 0.3), TRIM, H, 0.03); box((0.34 * s, 0.12, 1.2), (0.2, 0.42, 0.04), BRASS, H, 0.01)
    slab_ = lambda P0, w: B.P.add([V((x, y, z)) for x in (-w, w) for y, z in P0], [tuple(range(len(P0)))[::-1], tuple(range(len(P0), 2 * len(P0)))] + [(i, (i + 1) % len(P0), len(P0) + (i + 1) % len(P0), len(P0) + i) for i in range(len(P0))], PIPE, 0.7, H)
    slab_([(1.1, 1.08), (1.2, 1.6), (1.5, 1.68), (1.48, 1.1), (1.46, 0.72), (1.24, 0.8)], 0.025); box((0, 1.2, 1.12), (0.7, 0.24, 0.04), PIPE, H, 0.012); drum((0, 1.02, 1.12), (0, 1.18, 1.12), 0.07, 0.05, BRASS, H, 8)
    # the pilot, a gnome of dark iron at a wheel: round head, two lamps of eyes, a moustache, lines of light
    box((0, -0.14, 1.28), (0.26, 0.2, 0.34), DARK, H, 0.05, (1.1, 1)); ball((0, -0.25, 1.33), (0.05, 0.03, 0.05), LAMP, H, 8, 5, 1.0); [drum((0.15 * s, -0.16, 1.4), (0.17 * s, -0.42, 1.3), 0.05, 0.045, DARK, H, 7) for s in (1, -1)]; ring_ = 12; [drum((0.13 * math.cos(TAU * i / ring_), -0.47, 1.31 + 0.13 * math.sin(TAU * i / ring_)), (0.13 * math.cos(TAU * (i + 1) / ring_), -0.47, 1.31 + 0.13 * math.sin(TAU * (i + 1) / ring_)), 0.022, 0.022, BRASS, H, 5) for i in range(ring_)]
    ball((0, -0.2, 1.66), (0.2, 0.19, 0.2), SKIN, 'head', 14, 10, 0.6); [ball((0.08 * s, -0.37, 1.69), (0.045, 0.03, 0.045), LAMP, 'head', 8, 6, 1.0) for s in (1, -1)]; [drum((0.18 * s, -0.19, 1.66), (0.25 * s, -0.19, 1.66), 0.07, 0.08, SKIN, 'head', 9) for s in (1, -1)]; [spike((0.02 * s, -0.4, 1.6), (0.17 * s, -0.4, 1.53), 0.045, PIPE, 'head', 6) for s in (1, -1)]; ball((0, -0.4, 1.635), 0.035, SKIN, 'head', 7, 5, 0.9)
    spin = lambda t, n: {'rotor': ([rt(Z_, 360 * n * t)], None)}; hov = lambda t, a=0.05: {'hips': ([rt(Y_, 2.5 * Sn(t))], (0, 0, a * Sn(t)))}
    idle = lambda t: merge(spin(t, 6), hov(t), {'head': ([rt(Z_, 16 * Sn(t, 1, 0.1))], None)}); run = lambda t: merge(spin(t, 3), {'hips': ([rt(X_, 12), rt(Y_, 4 * Sn(t))], (0, 0, 0.04 * Sn(t)))})
    def bite(t): w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36)); return merge(spin(t, 5), {'hips': ([rt(X_, -14 * w + 20 * h)], (0, 0.2 * w - 0.5 * h, 0.16 * w - 0.12 * h))})
    hit = lambda t: (lambda e: merge(spin(t, 2), {'hips': ([rt(X_, -12 * e), rt(Z_, 10 * e)], (0, 0.16 * e, 0.06 * e))}))(math.sin(math.pi * sm(t)))
    death = lambda t: (lambda j: {'rotor': ([rt(Z_, 700 * (1 - (1 - t) ** 2))], None), 'hips': ([rt(Z_, 70 * j), rt(Y_, 24 * j), rt(X_, 9 * j)], (0, 0, 0.12 * math.sin(math.pi * j) - 0.34 * j)), 'head': ([rt(X_, 26 * j)], None)})(sm(t / 0.75))
    built(o, dict(hull=((64, 58, 54), (142, 134, 126), (212, 206, 198)), steel=((44, 40, 38), (112, 104, 98), (188, 180, 170)), trim=((92, 48, 20), (178, 108, 50), (240, 188, 116)), trim2=((96, 26, 10), (190, 62, 30), (244, 132, 76)), skin=((34, 38, 30), (92, 100, 78), (170, 178, 142)), lamp=(150, 235, 255), fire=(120, 220, 255), cloth=((56, 34, 20), (124, 82, 48), (188, 138, 92))), (idle, run, bite, hit, death), k=0.9)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
