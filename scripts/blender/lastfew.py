# The last bodies we had lent others' for (2026-12-31; each shaped beside WoW's own turned in eight views), on rigs of their own (outfliers.py's `Own`), one
# painted atlas each, and the other colours their kinds come in:
#
#   grell           the hunched grinning imps of Teldrassil and beyond (Grell, Wild Grell, Vile Familiar, Poison Sprite): ears as long as its arms with three rings in
#                   each, a studded teal vest left open over a tattooed chest, red shag on its forearms, thighs and shins, great clawed hands and three-toed feet.
#   voidterror      Netherstorm's and the Sunwell's two-headed hulk: a frog's head to each side, one slit eye apiece, seven more on stalks above, bone thorns down to an
#                   upturned tail, steel cuffs with a pyramid of amber.
#   outlandraptor   Blade's Edge's and Netherstorm's: slim and upright, a beaked dark face with a tall horn on its nose, thorns from nape to tail, great hooked toes.
#   caribou         Borean Tundra's: long and deep, its neck slung forward, white muzzle, chest and rump edged in black, shaggy dark legs on splayed hooves.
#   undeadeagle     Icecrown's: a bare skull, tattered wings bound up in linen, the backbone showing.
#
#   python scripts/blender/lastfew.py x <out dir> <form>
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from outdens import *
from outdens import Own, curve, line, rt, flyer, coat, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one, merge, sm, FORMS as _F, COATS
_F.clear(); FORMS = _F; OUT = F.OUT = os.path.abspath(sys.argv[-2]); BAND = 21; IRON = 22; CLOTH = 23
def form(f): FORMS[f.__name__] = f; return f
def side(v, s): return V((v[0] * s, v[1], v[2]))
def on(o, at, d, off=0.0, far=2.0):       # the skin met going from outside along -d, and which way it faces
    d = V(d).normalized(); loc, n = K.hit(o.bt, V(at) + d * far, -d); return (loc + n * off, n) if loc else (V(at), d)


def goer(o, legs, arms=(), tail=(), jaw=None, stance=None, diag=False, idle=3, swing=26, tamp=6, bob=0.05, rear=12, lunge=0.4, lie=0, roll=80, fall=0.6, tail_ax=Z_, tuck=20, sway=2, slash=70, frames=(48, 20, 24, 12, 30)):
    """The five clips of what goes on legs: `legs` [(bone, swing, flex as it comes forward, phase)], `arms` [(bone, swing, share of the blow)]; `stance` what's held all along, {bone: degrees about X}."""
    st = lambda k=1.0: {b: ([(X_, rad(a * k))], None) for b, a in (stance or {}).items()}
    def step(a, t, k=1):
        d = {}
        for b, sw, fx, ph in legs:
            for s, x in SIDES: q = ph + (0 if s > 0 else 0.5); d[f'{b}.{x}'] = ([(X_, rad(a * (sw * S(t, k, q) + fx * max(0, S(t, k, q - 0.25)))))], None)
        return d
    def arm(fn): return {f'{b}.{x}': ([(X_, rad(fn(s, sw, sh)))], None) for b, sw, sh in arms for s, x in SIDES}
    def wave(a, t, k=1, lift=0.0): return {b: ([(tail_ax, rad(a * (0.5 + 0.5 * i / max(1, len(tail) - 1)) * S(t, k, -0.12 * i))), (X_, rad(lift))], None) for i, b in enumerate(tail)}
    J = lambda a: {jaw: ([(X_, rad(a))], None)} if jaw else {}
    H = lambda *r, at=(0, 0, 0): {'hips': ([(ax, rad(d)) for ax, d in r], at)}
    head = lambda *r: {'head': ([(ax, rad(d)) for ax, d in r], None)}
    idle_ = lambda t: merge(st(), arm(lambda s, sw, sh: idle * S(t, 1, 0.12 * s) * sh), wave(tamp, t), J(3 + 3 * S(t)), {'chest': ([(X_, rad(idle * 0.6 * S(t)))], None)} if 'chest' in o.names else {}, H((Y_, 0), at=(0, 0, 0.008 * S(t, 1, 0.2))), head((X_, idle * S(t, 1, 0.2)), (Z_, idle * 1.6 * S(t, 1, 0.6))))
    run = lambda t: merge(step(swing, t), arm(lambda s, sw, sh: swing * sw * S(t, 1, 0.5 if s > 0 else 0)), wave(tamp * 1.6, t), J(6), H((X_, 5), (Y_, sway * S(t)), at=(0, 0, bob * abs(S(t, 1, 0.1)))), head((X_, -5 + 3 * S(t, 2))))
    def bite(t):
        w = sm(t / 0.42) * (1 - sm((t - 0.44) / 0.1)); h = sm((t - 0.44) / 0.1) * (1 - sm((t - 0.64) / 0.36))
        return merge(st(), arm(lambda s, sw, sh: sh * (-slash * w + slash * 0.75 * h)), {f'{b}.{x}': ([(X_, rad((rear * w - rear * 1.1 * h) * (sw > 0.9)))], None) for b, sw, fx, ph in legs for s, x in SIDES}, wave(tamp, t), J(30 * sm(t / 0.4) * (1 - sm((t - 0.5) / 0.06)) + 3), H((X_, -rear * w + rear * 1.1 * h), at=(0, 0.12 * w - lunge * h, 0.04 * w - 0.03 * h)), head((X_, -12 * w + 14 * h)))
    def hit(t): e = math.sin(math.pi * sm(t)); return merge(st(), arm(lambda s, sw, sh: -16 * e * sh), wave(tamp + 10 * e, t), J(16 * e), H((X_, -9 * e), (Z_, 8 * e), at=(0, 0.1 * e, 0)), head((Z_, 16 * e), (X_, -8 * e)))
    def death(t):
        k = sm(t / 0.72) ** 1.4; u = sm(t / 0.2) * (1 - sm((t - 0.2) / 0.3))
        return merge(st(1 - k), {f'{b}.{x}': ([(X_, rad((-tuck if sw > 0.9 else tuck * 1.2) * k * (1 if s > 0 else 0.6)))], None) for b, sw, fx, ph in legs for s, x in SIDES}, arm(lambda s, sw, sh: -20 * u + 14 * k * s), wave(3, t), J(20 * k), H((X_, -10 * u + lie * k), (Y_, roll * k), at=(0, 0, 0.05 * u - fall * k)), head((X_, 12 * k), (Z_, 8 * k)))
    o.clips(idle_, run, bite, hit, death, frames)


@form
def grell():
    HIP, KNE, ANK, TOE = (0.13, 0.04, 0.9), (0.3, -0.27, 0.66), (0.31, 0.06, 0.34), (0.34, -0.16, 0.06); SH, EL, WR, HD = (0.21, -0.04, 1.27), (0.42, 0.14, 1.03), (0.44, -0.32, 0.88), (0.44, -0.62, 0.84)
    T = [(0, 0.12, 0.95), (0, 0.42, 0.86), (0, 0.74, 0.68), (0, 1.02, 0.52)]
    B = [('hips', (0, 0.06, 0.88), (0, 0.06, 1.08), 'root'), ('chest', (0, 0.06, 1.08), (0, -0.08, 1.36), 'hips'), ('head', (0, -0.2, 1.42), (0, -0.62, 1.48), 'chest'), ('jaw', (0, -0.34, 1.4), (0, -0.56, 1.33), 'head'), ('ear.*', (0.16, -0.3, 1.52), (0.94, -0.12, 1.62), 'head'),
         ('thigh.*', HIP, KNE, 'hips'), ('shin.*', KNE, ANK, 'thigh.*'), ('foot.*', ANK, TOE, 'shin.*'), ('arm.*', SH, EL, 'chest'), ('fore.*', EL, WR, 'arm.*'), ('hand.*', WR, HD, 'fore.*')] + [(f'tail{i}', T[i], T[i + 1], 'hips' if i == 0 else f'tail{i - 1}') for i in range(3)]
    def flesh(bl, tb):
        bl((0, 0.05, 0.93), 0.155, 1.1, 0.95, 0.85); tb((0, 0.06, 0.98), (0, 0.05, 1.12), 0.115, 0.12, 4); bl((0, -0.01, 1.2), 0.175, 1.12, 0.92, 0.95); bl((0, -0.05, 1.31), 0.155, 1.25, 0.9, 0.7); bl((0, 0.05, 1.3), 0.13, 1.3, 1, 0.9)
        tb((0, -0.08, 1.36), (0, -0.27, 1.45), 0.092, 0.085, 5)
        bl((0, -0.36, 1.53), 0.15, 1.12, 1.15, 0.92); bl((0, -0.46, 1.43), 0.12, 1.2, 0.95, 0.75); bl((0, -0.5, 1.35), 0.07, 1.15, 1, 0.8)      # skull, the grinning muzzle, a small sharp chin
        tb((0, -0.5, 1.51), (0, -0.7, 1.46), 0.05, 0.03, 6); bl((0, -0.72, 1.45), 0.033)                                                             # the long nose
        for s, _ in SIDES:
            bl((0.09 * s, -0.47, 1.575), 0.055, 1.35, 0.8, 0.6, rot=rot(Y_, -0.35 * s)); bl((0.1 * s, -0.45, 1.46), 0.055, 1, 1, 0.8); bl((0.12 * s, 0.09, 1.3), 0.075, 0.9, 0.6, 1.3)
            q = lambda v: side(v, s); bl(q(SH), 0.085); tb(q(SH), q(EL), 0.066, 0.055, 9); bl(q(EL), 0.062); tb(q(EL), q(WR), 0.075, 0.085, 11); bl(q(WR).lerp(q(HD), 0.45), 0.118, 1.05, 1.15, 0.62)
            tb(q(HIP), q(KNE), 0.12, 0.085, 9); bl(q(KNE), 0.082); tb(q(KNE), q(ANK), 0.075, 0.062, 9); tb(q(ANK), q((0.33, -0.03, 0.1)), 0.07, 0.1, 6); bl(q((0.34, -0.1, 0.08)), 0.115, 1.0, 1.2, 0.66)
            bl((0.05 * s, -0.17, 1.26), 0.075, 1.1, 0.5, 0.8)
        for i in range(3): tb(T[i], T[i + 1], 0.058 - 0.012 * i, 0.046 - 0.012 * i, 7)
        bl((0, -0.57, 1.415), 0.05, 2.3, 1.5, 0.62, neg=True, stiff=4)
    o = Own('grell', B, flesh, pos=0.1, voxel=0.0125, ratio=0.13, ao=0.14, bias={'jaw': 0.8, 'ear.L': 0.4, 'ear.R': 0.4}); tg = o.tg
    o.ball((0, -0.47, 1.408), (0.115, 0.1, 0.04), MOUTH, 'head', g=0, seg=14)
    for k in range(9):       # the grin: two rows, meeting
        u = (k - 4) / 4; x = 0.108 * u; y = -0.578 + 0.075 * u * u; z = 1.408 + 0.03 * u * u
        tg((x, y + 0.012, z + 0.036), (0.05 * u, -0.05, -1), 0.05, 0.017, TOOTH, 'head', rings=4, profile=lambda t: 0.9 + 0.3 * t - 0.9 * t ** 3); k < 8 and tg((x + 0.0135, y + 0.012, z - 0.034), (0.05 * u, -0.05, 1), 0.045, 0.017, TOOTH, 'jaw', rings=4, profile=lambda t: 0.9 + 0.3 * t - 0.9 * t ** 3)
    for s, x in SIDES:
        q = lambda v: side(v, s); loc, n = on(o, (0.078 * s, -0.4, 1.535), (0.35 * s, -1, 0.1)); o.ball(loc, (0.043, 0.022, 0.025), EYE, 'head', V((0, -1, 0)).rotation_difference(n) @ rot(Y_, -0.3 * s), 1, 12, 8)
        for j, (dx, L) in enumerate(((0.03, 0.12), (0.07, 0.17), (0.115, 0.15))): tg((dx * s + 0.01 * s, -0.5 + 0.35 * dx, 1.575 + 0.35 * dx), ((0.75 + j * 0.25) * s, -0.35, 0.62), L, 0.032, FUR, 'head', flat=0.45, rings=5, bend=V((0.3 * s, 0.3, 0.3)))
        # the ear: a long blade held out, a fold down its middle, three rings along the lower edge
        E = curve([(0.13 * s, -0.31, 1.5), (0.34 * s, -0.25, 1.56), (0.62 * s, -0.15, 1.6), (0.88 * s, -0.05, 1.55), (1.06 * s, 0.03, 1.47)], 11); W = [0.05, 0.068, 0.08, 0.084, 0.082, 0.075, 0.065, 0.053, 0.038, 0.021, 0.003]
        o.path(E, W, SHELL, f'ear.{x}', sides=10, flat=0.2, n0=(0, 0.92, 0.38)); o.path([p + V((0.02 * s, -0.022, 0.0)) for p in E[1:9]], [w * 0.62 for w in W[1:8]] + [0.01], WING2, f'ear.{x}', sides=8, flat=0.16, n0=(0, 0.92, 0.38))
        for j, i in enumerate((3, 4, 5)):
            c = E[i] + V((0.02 * s * j, 0.0, -W[i] - 0.012)); ring = [c + V((0.0, math.sin(a) * 0.042, math.cos(a) * 0.046 - 0.012)) for a in np.linspace(0, TAU, 11)]; o.path(ring, [0.0105] * 11, IRON, f'ear.{x}', sides=5, g0=0.7, g1=0.7)
        # hands: three thick fingers and a thumb, a grey claw to each
        W0, H0 = q(WR), q(HD)
        for j, dx in enumerate((-0.085, 0.0, 0.085)): a = W0.lerp(H0, 0.68) + V((dx * s, 0, 0.015)); d = V((dx * 1.6 * s, -1, -0.18)); e = a + d.normalized() * 0.17; o.path([a, a.lerp(e, 0.5) + V((0, 0, 0.022)), e], [0.05, 0.046, 0.04], LEG, f'hand.{x}', sides=8); tg(e - d.normalized() * 0.025, d + V((0, 0, -0.25)), 0.145, 0.037, HORN, f'hand.{x}', bend=V((0, 0, -1)), bendk=0.6)
        a = W0.lerp(H0, 0.35) + V((-0.09 * s, 0, -0.02)); e = a + V((-0.075 * s, -0.09, -0.035)); o.path([a, a.lerp(e, 0.5), e], [0.05, 0.044, 0.036], LEG, f'hand.{x}', sides=8); tg(e, (-0.35 * s, -1, -0.35), 0.11, 0.033, HORN, f'hand.{x}', bend=V((0, 0, -1)), bendk=0.5)
        for j, dx in enumerate((-0.08, 0.0, 0.08)): a = V(((0.34 + dx) * s, -0.17, 0.062)); e = a + V((dx * 0.7 * s, -0.11, -0.012)); o.path([a, e], [0.056, 0.046], LEG, f'foot.{x}', sides=8); tg(e - V((0, -0.02, 0)), (dx * 3 * s, -1, -0.1), 0.13, 0.04, HORN, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.35)
        tg((0.33 * s, 0.05, 0.09), (0.1 * s, 1, -0.3), 0.1, 0.035, HORN, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.5)
        # shag: locks lying down the forearm, thigh and shin, longest at the hem
        def shag(a, b, bone, rows, L, w, out):
            ax = (b - a).normalized(); u = ax.cross(V((0, 0, 1)) if abs(ax.z) < 0.8 else V((0, 1, 0))).normalized(); v = ax.cross(u)
            for r, t in enumerate(rows):
                for k in range(7):
                    an = TAU * (k + 0.5 * (r % 2)) / 7; d = u * math.cos(an) + v * math.sin(an); c = a.lerp(b, t); loc = K.hit(o.bt, c + d * 0.3, -d)[0] or c + d * 0.07; tg(loc - d * 0.012, ax + d * out, L * (0.85 + 0.3 * ((k * 5 + r) % 3) / 2), w, FUR, bone, flat=0.42, rings=5, sides=5, bend=-d, bendk=0.25)
        shag(q(EL), q(WR), f'fore.{x}', (0.05, 0.4), 0.27, 0.06, 0.1); shag(q(HIP), q(KNE), f'thigh.{x}', (0.1, 0.42), 0.27, 0.075, 0.08); shag(q(KNE), q(ANK), f'shin.{x}', (0.4,), 0.24, 0.058, 0.12); shag(q(ANK), q((0.33, -0.02, 0.1)), f'foot.{x}', (0.0,), 0.2, 0.055, 0.12)
        # the vest's edges: down the open front, round the armhole, a buckled strap at the shoulder, white studs beside the hem
        F_ = [on(o, (xx * s, 0, z), (xx * 5 * s, -1, 0.0), 0.012, 0.3) for xx, z in ((0.115, 1.37), (0.13, 1.3), (0.142, 1.22), (0.14, 1.14), (0.125, 1.05))]; o.path([p for p, _ in F_], [0.02] * 5, CLOTH, 'chest', sides=6, g0=0.8, g1=0.8)
        for (p, n), (p2, n2) in zip(F_[1:], F_[2:]): [o.ball(p.lerp(p2, t) + n * 0.012 + V((0.034 * s, 0.004, 0)), 0.0105, IRON, 'chest', g=1, seg=6, rings=4) for t in (0.15, 0.65)]
        p, n = F_[0]; t_ = V((0, -1, 0)).rotation_difference(n); o.ball(p + n * 0.014 + V((0.035 * s, 0, 0)), (0.05, 0.017, 0.066), BAND, 'chest', t_, 0.4, 8, 5)
        ring = [p + n * 0.032 + V((0.035 * s, 0, 0)) + t_ @ V((a * 0.032, 0, b * 0.036)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; o.path(ring, [0.0095] * 5, IRON, 'chest', sides=5, g0=0.8, g1=0.8)
    hem = [on(o, (0, 0.04, 1.045 - 0.03 * abs(math.sin(a / 2))), (math.sin(a), -math.cos(a), 0), 0.012, 0.2)[0] for a in np.linspace(1.0, TAU - 1.0, 19)]; o.path(hem, [0.02] * 19, CLOTH, 'chest', sides=6, g0=0.8, g1=0.8)
    for k in range(9): a = TAU * k / 9; d = V((math.cos(a) * 0.4, 0, math.sin(a) * 0.4)); tg(V(T[3]) + V((0, -0.05, 0.02)), V((0, 1, -0.55)) + d, 0.27 - 0.05 * (k % 2), 0.06, FUR, 'tail2', flat=0.5, rings=6)
    for k in range(5): tg(((k - 2) * 0.035, -0.26, 1.64 - 0.01 * abs(k - 2)), ((k - 2) * 0.1, 1, 0.05), 0.17, 0.05, FUR, 'head', flat=0.4, rings=5, bend=V((0, 0, -1)), bendk=0.5)       # the cropped hair at the back
    base = coat(skin=((92, 38, 4), (172, 96, 16), (226, 170, 50)), low=(128, 60, 8), fur=((82, 10, 18), (158, 34, 38), (222, 92, 72)), vest=((6, 40, 40), (18, 88, 82), (70, 164, 146)), ear=(170, 70, 20))
    # (WoW's own three: 1015 and 911 orange with a dark red pelt, 1185 and 6809 teal with a brown one, 2452 a sour yellow with a red one and no vest: painted as skin)
    COATS['grell'] = {'red': coat(skin=((118, 34, 2), (208, 96, 14), (240, 178, 40)), low=(150, 54, 8), fur=((40, 6, 6), (104, 20, 10), (166, 62, 28)), vest=((104, 40, 6), (176, 78, 16), (226, 132, 44)), ear=(196, 60, 10)),
                      'blue': coat(skin=((6, 56, 70), (24, 126, 140), (92, 196, 198)), low=(12, 66, 120), fur=((50, 36, 24), (118, 90, 62), (184, 152, 112)), vest=((50, 22, 14), (124, 62, 42), (196, 124, 92)), ear=(18, 150, 164)),
                      'pale': coat(skin=((80, 74, 8), (156, 148, 32), (212, 206, 84)), low=(128, 100, 24), fur=((76, 14, 8), (150, 40, 18), (206, 92, 44)), vest=((80, 74, 8), (150, 142, 32), (200, 194, 80)), ear=(150, 116, 24))}
    def paint(p, C):
        sk = p.hide(*C['skin'], 4.5) * p.occ; sk = mix(sk, C['low'] * p.occ, 0.65 * ss(0.95, 0.75, p.z)); sk = mix(sk, C['skin'][2] * p.occ, ss(0.3, 0.9, p.up) * 0.28)
        eye = np.exp(-(((p.ax - 0.08) / 0.05) ** 2 + ((p.y + 0.5) / 0.09) ** 2 + ((p.z - 1.535) / 0.035) ** 2)); sk = mix(sk, C['skin'][0] * 0.6, eye * 0.85); sk = mix(sk, C['skin'][0] * 0.5, np.exp(-(((p.z - 1.405) / 0.034) ** 2)) * ss(-0.47, -0.5, p.y) * 0.8)
        rr = p.hide(*C['fur'], 4.0) * (0.8 + 0.35 * p.strands(9.0, 5, (1, 0.3, 0.3), 24)) * p.occ; j_ = 0.07 * (p.noise(9.0) - 0.5); red = ss(0.3, 0.33, p.ax) * ss(0.13, 0.08, p.y + j_) * ss(-0.24, -0.2, p.y + j_) * ss(0.76, 0.8, p.z) * ss(1.1, 1.05, p.z)
        red = np.maximum(red, np.maximum(ss(0.94, 0.9, p.z + j_) * ss(0.68, 0.73, p.z + j_) * ss(0.2, 0.1, p.y) * ss(0.36, 0.34, p.ax) * ss(-0.22, -0.18, p.y), ss(0.53, 0.49, p.z + j_) * ss(0.2, 0.25, p.z + j_))); sk = mix(sk, rr, np.clip(red, 0, 1))
        body = ss(0.225, 0.2, p.ax) * ss(-0.26, -0.22, p.y)       # the vest, open in front, over the back and flanks; the arms bare
        front = ss(0.13, 0.115, p.ax) * ss(0.0, -0.06, p.y); v = body * ss(1.035, 1.05, p.z) * ss(1.44, 1.41, p.z - 0.1 * p.y) * (1 - front); vc = mix(mix(C['vest'][0], C['vest'][1], 0.3 + 0.7 * p.noise(4.0)), C['vest'][2], ss(0.55, 0.9, p.noise(7.0, 2, 3)) * 0.35) * p.occ; vc = vc * (1 - 0.35 * ss(0.03, 0.01, np.abs(p.x)))
        # tattoos on the breast, three black bands on each arm
        for s in (1, -1): r = np.hypot((p.x - 0.062 * s) / 1.15, p.z - 1.235); sk = mix(sk, rgb(38, 26, 20), (ss(0.012, 0.006, np.abs(r - 0.034)) + ss(0.012, 0.006, np.abs(r - 0.014))) * ss(-0.1, -0.13, p.y) * 0.8)
        arm = ss(0.24, 0.26, p.ax) * ss(1.06, 1.08, p.z) * ss(1.24, 1.22, p.z); sk = mix(sk, rgb(34, 22, 18), arm * ss(0.55, 0.75, np.sin((p.z + 0.18 * np.abs(p.y - 0.03)) * 120)) * 0.85)
        fu = mix(mix(C['fur'][0], C['fur'][1], ss(0, 0.45, p.g)), C['fur'][2], ss(0.45, 1, p.g)) * (0.82 + 0.3 * p.strands(9.0, 5, (1, 0.3, 0.3), 24)) * p.occ
        return p.layer(mix(sk, vc, np.clip(v, 0, 1)), ((FUR, fu), (SHELL, mix(p.hide(*C['skin'], 5.0), C['ear'], ss(0.7, 1, p.g) * 0.4) * p.occ), (WING2, mix(C['ear'], C['skin'][1], ss(0.2, 0.95, p.g)) * (0.8 + 0.3 * p.noise(8.0)) * p.occ), (LEG, mix(C['low'], C['skin'][1], ss(-0.3, 0.8, p.up)) * p.occ), (HORN, p.horn(rgb(78, 76, 84), rgb(150, 150, 158), rgb(226, 226, 232))),
            (CLOTH, mix(C['vest'][1], C['vest'][2], 0.35) * p.occ), (IRON, mix(rgb(96, 100, 112), rgb(232, 236, 244), ss(-0.3, 0.8, p.up)) * p.occ), (BAND, mix(rgb(52, 32, 20), rgb(116, 76, 46), ss(-0.2, 0.9, p.up)) * p.occ), (TOOTH, mix(rgb(176, 160, 120), rgb(246, 238, 208), p.g)), (MOUTH, rgb(40, 8, 8) * one(p)), (EYE, mix(rgb(255, 178, 20), rgb(255, 246, 150), ss(-0.2, 0.7, p.up)))))
    o.paint(lambda p, C=base: paint(p, C)); goer(o, [('thigh', 1, 0, 0), ('shin', 0.25, 1.4, 0), ('foot', 0.1, -0.7, 0)], [('arm', 0.7, 1.0), ('fore', 0.15, 0.4), ('hand', 0.1, 0.35)], ['tail0', 'tail1', 'tail2'], jaw='jaw',
        stance={'thigh.L': -20, 'shin.L': 12, 'foot.L': 8, 'thigh.R': 24, 'shin.R': -12, 'foot.R': -12, 'arm.L': -14, 'arm.R': 16}, tamp=14, swing=32, bob=0.05, fall=0.62, lunge=0.34, tuck=26)


@form
def voidterror():
    T = [(0, 0.72, 1.2), (0, 1.02, 1.32), (0, 1.24, 1.56), (0, 1.32, 1.96)]
    B = [('hips', (0, 0.45, 1.1), (0, 0.05, 1.3), 'root'), ('chest', (0, 0.05, 1.3), (0, -0.4, 1.4), 'hips'), ('head', (0, -0.42, 1.45), (0, -0.8, 1.5), 'chest'), ('skull.*', (0.28, -0.6, 1.42), (0.42, -1.3, 1.48), 'head'), ('maw.*', (0.4, -0.78, 1.22), (0.44, -1.25, 1.02), 'skull.*'), ('stalk', (0, -0.42, 1.75), (0, -0.8, 1.98), 'head'),
         ('arm.*', (0.42, -0.36, 1.3), (0.56, -0.34, 0.78), 'chest'), ('fore.*', (0.56, -0.34, 0.78), (0.58, -0.42, 0.22), 'arm.*'), ('paw.*', (0.58, -0.42, 0.22), (0.6, -0.72, 0.1), 'fore.*'), ('thigh.*', (0.34, 0.5, 1.05), (0.5, 0.5, 0.68), 'hips'), ('shin.*', (0.5, 0.5, 0.68), (0.5, 0.74, 0.32), 'thigh.*'), ('foot.*', (0.5, 0.74, 0.32), (0.52, 0.45, 0.08), 'shin.*')] + [(f'tail{i}', T[i], T[i + 1], 'hips' if i == 0 else f'tail{i - 1}') for i in range(3)]
    def flesh(bl, tb):
        bl((0, -0.22, 1.46), 0.48, 1.05, 1.05, 0.98); bl((0, 0.12, 1.24), 0.39, 1.05, 1.15, 0.95); bl((0, 0.5, 1.1), 0.36, 1.08, 1.05, 0.88); bl((0, -0.38, 1.02), 0.38, 1.0, 1.0, 1.0); bl((0, -0.3, 1.66), 0.27, 1.2, 1.2, 0.7)
        for i in range(3): tb(T[i], T[i + 1], (0.25, 0.17, 0.11)[i], (0.17, 0.11, 0.012)[i], 9)
        for s, _ in SIDES:
            q = lambda v: side(v, s)
            tb(q((0.22, -0.42, 1.45)), q((0.43, -1.0, 1.4)), 0.34, 0.27, 8); bl(q((0.45, -1.16, 1.53)), 0.28, 1.0, 1.15, 0.66); bl(q((0.45, -1.36, 1.5)), 0.2, 1.2, 0.8, 0.8); bl(q((0.45, -1.1, 1.08)), 0.28, 1.0, 1.1, 0.7); bl(q((0.45, -1.3, 1.02)), 0.21, 1.2, 0.85, 0.65)
            bl(q((0.45, -1.4, 1.25)), 0.125, 2.05, 2.7, 0.95, neg=True, stiff=5); bl((0, -1.25, 1.3), 0.1, 0.9, 3.5, 5, neg=True, stiff=3)
            bl(q((0.5, -0.3, 1.36)), 0.31, 0.85, 1.05, 1.15); tb(q((0.52, -0.33, 1.15)), q((0.57, -0.35, 0.7)), 0.22, 0.17, 8); tb(q((0.57, -0.35, 0.7)), q((0.58, -0.4, 0.2)), 0.18, 0.2, 9); bl(q((0.6, -0.5, 0.15)), 0.31, 1.05, 1.12, 0.58)
            bl(q((0.42, 0.52, 0.98)), 0.31, 0.85, 1.1, 1.15); bl(q((0.5, 0.42, 0.72)), 0.235, 0.95, 1.1, 1.1); tb(q((0.5, 0.52, 0.66)), q((0.5, 0.74, 0.34)), 0.2, 0.16, 8); tb(q((0.5, 0.74, 0.34)), q((0.51, 0.64, 0.12)), 0.165, 0.16, 6); bl(q((0.52, 0.56, 0.11)), 0.235, 1.05, 1.15, 0.58)
    o = Own('voidterror', B, flesh, pos=0.16, voxel=0.027, ratio=0.13, ao=0.3); tg = o.tg
    def eyeball(c, d, r, bone, slit=True):
        d = V(d).normalized(); t = V((0, -1, 0)).rotation_difference(d); o.ball(c, (r, r * 0.8, r * 0.86), EYE, bone, t, 1, 12, 8); slit and o.ball(V(c) + d * r * 0.7, (r * 0.14, r * 0.16, r * 0.62), WING2, bone, t, 0, 7, 5)
    for s, x in SIDES:
        q = lambda v: side(v, s); hb, mb_ = f'skull.{x}', f'maw.{x}'
        o.ball(q((0.45, -1.18, 1.25)), (0.235, 0.27, 0.11), MOUTH, hb, g=0, seg=14); o.path([q((0.45, -0.95, 1.15)), q((0.45, -1.18, 1.16)), q((0.45, -1.37, 1.15))], [0.1, 0.1, 0.03], HEAD, mb_, sides=8, flat=0.5)
        for k in range(9):
            u = (k - 4) / 4; xx = (0.45 + 0.235 * u) * s; y = -1.5 + 0.23 * u * u; big = k % 2 == 0; tg((xx, y + 0.045, 1.415 + 0.03 * u * u), (0.12 * u * s, -0.1, -1), 0.14 if big else 0.09, 0.044 if big else 0.032, TOOTH, hb, rings=5); tg((xx + 0.02 * s, y + 0.06, 1.1 + 0.05 * u * u), (0.22 * u * s, -0.25, 1), 0.17 if big else 0.1, 0.05 if big else 0.034, TOOTH, mb_, rings=5)
        loc, n = on(o, q((0.45, 0, 1.545)), (0, -1, 0)); t = V((0, -1, 0)).rotation_difference(n); o.ball(loc - n * 0.03, (0.165, 0.075, 0.125), HEAD, hb, t, 0.5, 14, 8); eyeball(loc - n * 0.022, n + V((0, -0.6, 0)), 0.118, hb); o.ball(loc + n * 0.02 + V((0, 0.02, 0.1)), (0.16, 0.09, 0.035), HEAD, hb, t, 0.2, 12, 6)
        for up_, z0, bn in ((1, 1.41, hb), (-1, 1.1, mb_)):       # puckered lips round the gape
            P = [on(o, q((0.45 + 0.27 * math.sin(a), -1.1, z0 + 0.05 * (1 - math.cos(a)) * up_ * -0.4)), (math.sin(a) * s, -math.cos(a), 0), -0.008, 0.36)[0] for a in np.linspace(-1.35, 1.35, 11)]; o.path(P, [0.03 + 0.013 * (i % 2) for i in range(11)], HEAD, bn, sides=6, g0=0.35, g1=0.35)
        [o.ball(on(o, q((0.45 + 0.2 * math.sin(k * 2.1), -1.0 - 0.09 * k, 1.5)), (0.35 * math.sin(k * 2.1) * s, 0, 1), -0.006)[0], (0.045, 0.05, 0.022), SPIKE if 0 else LEG, hb, g=0.3, seg=7, rings=4) for k in range(5)]
        for e in (1, -1):       # the brow's horns, back along either rim, and a frill at each corner
            for k in range(4): p, n = on(o, (0.45 * s + e * (0.16 + 0.015 * k), -1.36 + 0.17 * k, 1.5), (e * 0.4, -0.1, 1)); tg(p - n * 0.04, (e * 0.4, -0.2, 1), 0.22 - 0.015 * k, 0.062, SPIKE, hb, rings=5, bend=V((0, 0.5, 0)), bendk=0.3)
            p, n = on(o, (0.45 * s + e * 0.2, -1.34, 1.5), (e, -0.35, 0.3)); [tg(p - n * 0.02, (e * 1.0, -0.1 + 0.25 * j, 0.5 + 0.25 * j), 0.15 - 0.03 * j, 0.03, SPIKE, hb, rings=4) for j in range(3)]
        # the cuffs: cracked steel, their rims torn up into points, a pyramid of amber on the outer face
        c0, c1 = q((0.585, -0.4, 0.3)), q((0.565, -0.35, 0.74)); m, nn = 18, 5; vs, gs, fs = [], [], []
        for ins in (0, 1):
            for i in range(nn):
                for j in range(m): a = TAU * j / m; t = i / (nn - 1); r = (0.25 + 0.085 * t + 0.012 * (i == 0)) - 0.03 * ins; top = 0.1 * (abs(((j / m * 5) % 1) - 0.5) * 2) * (i == nn - 1) + 0.07 * max(0, math.cos(a)) * (t > 0.6); vs.append(c0.lerp(c1, t) + V((math.cos(a) * r * s, math.sin(a) * r * 1.05, top))); gs.append(0.35 + 0.65 * (i in (0, nn - 1)))
        N_ = m * nn; ix = lambda i, j, k: k * N_ + i * m + j % m
        for i in range(nn - 1): fs += [f for j in range(m) for f in ((ix(i, j, 0), ix(i, j + 1, 0), ix(i + 1, j + 1, 0), ix(i + 1, j, 0)), (ix(i, j, 1), ix(i + 1, j, 1), ix(i + 1, j + 1, 1), ix(i, j + 1, 1)))]
        for j in range(m): fs += [(ix(0, j, 0), ix(0, j, 1), ix(0, j + 1, 1), ix(0, j + 1, 0)), (ix(nn - 1, j, 0), ix(nn - 1, j + 1, 0), ix(nn - 1, j + 1, 1), ix(nn - 1, j, 1))]
        if s < 0: fs = [f[::-1] for f in fs]
        o.bits.add(vs, fs, IRON, gs, f'fore.{x}')
        g = q((0.575, -0.375, 0.53)) + V((0.285 * s, -0.03, 0)); D_ = [V((0, 0.115, 0)), V((0, 0, 0.14)), V((0, -0.115, 0)), V((0, 0, -0.14))]
        ring = [g + V((0.02 * s, 0, 0)) + d * 1.25 for d in D_]; o.path(ring + ring[:2], [0.018] * 6, BAND, f'fore.{x}', sides=5, g0=0.6, g1=0.6)
        o.bits.add([g + d for d in D_] + [g + V((0.13 * s, 0, 0))], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4), (3, 2, 1, 0)] if s > 0 else [(4, 1, 0), (4, 2, 1), (4, 3, 2), (4, 0, 3), (0, 1, 2, 3)], GLOW, [0.9, 0.9, 0.35, 0.2, 0.6], f'fore.{x}')
        for a in (-0.62, 0, 0.62): tg(((0.6 + 0.2 * math.sin(a)) * s, -0.52 - 0.17 * math.cos(a), 0.15), (math.sin(a) * s, -math.cos(a), -0.3), 0.36, 0.15, HORN, f'paw.{x}', flat=0.85, bend=V((0, 0, -1)), bendk=0.4, rings=7)
        for a in (-0.6, 0, 0.6): tg(((0.52 + 0.15 * math.sin(a)) * s, 0.53 - 0.13 * math.cos(a), 0.11), (math.sin(a) * s, -math.cos(a), -0.3), 0.26, 0.105, HORN, f'foot.{x}', flat=0.85, bend=V((0, 0, -1)), bendk=0.4, rings=6)
        for xx, L, r in ((0.17, 0.96, 0.062), (0.37, 1.0, 0.085), (0.55, 0.86, 0.062)):
            z = 2.2 - 0.35 * xx ** 2 - 0.06 * (r < 0.07); P = curve([q((xx * 0.55, -0.36, 1.66)), q((xx * 0.72, -0.4, z - 0.06)), q((xx * 0.9, -0.66, z + 0.02)), q((xx, -0.4 - 0.62 * L, z - 0.05))], 9); o.path(P, [r * k for k in (1.0, 0.85, 0.74, 0.7, 0.68, 0.7, 0.8, 1.05, 0.9)], LEG, 'stalk', sides=8); eyeball(P[-1] + V((0, -0.015, 0)), (0.1 * s, -1, -0.05), r * 0.98, 'stalk')
    P = curve([(0, -0.34, 1.75), (0, -0.4, 2.12), (0, -0.68, 2.28), (0, -1.05, 2.2)], 9); o.path(P, [0.09 * k for k in (1.0, 0.85, 0.74, 0.7, 0.68, 0.7, 0.8, 1.05, 0.9)], LEG, 'stalk', sides=8); eyeball(P[-1] + V((0, -0.015, 0)), (0, -1, -0.05), 0.09, 'stalk')
    for y, L, w in ((-0.18, 0.42, 0.135), (0.12, 0.34, 0.11), (0.36, 0.27, 0.09), (0.58, 0.21, 0.072), (0.78, 0.18, 0.06)): p, n = on(o, (0, y, 1.2), (0, 0, 1)); tg(p - V((0, 0, 0.05)), (0, 0.18, 1), L, w, SPIKE, 'chest' if y < 0 else 'hips' if y < 0.7 else 'tail0', rings=6)
    for a, b, i in ((0.4, 0.17, 0), (0.05, 0.15, 1), (0.55, 0.13, 1), (0.1, 0.11, 2)): c = V(T[i]).lerp(V(T[i + 1]), a); p, n = on(o, c, (0, -0.6 if i else -0.35, 0.8 if i < 2 else 0.2)); tg(p - n * 0.03, n + V((0, 0, 0.3)), b, 0.05, SPIKE, f'tail{i}', rings=5)
    base = coat(top=((14, 9, 32), (38, 27, 68), (82, 66, 122)), low=((52, 26, 54), (112, 70, 106), (172, 126, 158)), vein=(190, 152, 188))
    COATS['voidterror'] = {}
    def paint(p, C):
        n = p.noise(4.0, 3, 6); cell = np.abs(p.noise(9.0, 1, 9) - 0.5); crack = ss(0.06, 0.02, cell); top = p.hide(*C['top'], 3.2); top = mix(top, C['top'][2], crack * 0.45)
        low = p.hide(*C['low'], 3.5); low = mix(low, C['vein'], ss(0.05, 0.015, np.abs(p.noise(4.5, 2, 4) - 0.5)) * 0.65)
        under = ss(0.15, -0.45, p.up); thr = ss(0.44, 0.34, p.ax) * ss(-0.3, -0.5, p.y) * ss(1.28, 1.16, p.z); tl = ss(0.12, 0.07, p.ax) * ss(0.68, 0.8, p.y) * ss(0.2, 0.5, p.up * 0 + (p.y - 0.7) * 2 - 0.9 * (p.z - 1.3)); foot = ss(0.3, 0.12, p.z); belly = np.clip(np.maximum(under * ss(0.55, 0.42, p.ax - 0.35 * (p.y < -0.45)) * ss(0.5, 0.62, p.z), np.maximum(thr, np.maximum(tl, foot * 0.8))), 0, 1)
        face = ss(-0.95, -1.15, p.y) * ss(0.9, 1.0, p.z); sk = mix(top, low, np.clip(belly * 0.92 + face * 0.4 * ss(1.62, 1.35, p.z), 0, 1)); lip = ss(0.045, 0.02, np.abs(np.abs(p.z - 1.265) - 0.125)) * ss(-1.0, -1.15, p.y); sk = mix(sk, C['low'][2], lip * 0.55); sk = sk * p.occ
        wr = 0.5 + 0.5 * np.sin(p.z * 55 + 4 * n); sk = sk * (1 - 0.18 * wr * foot)
        steel = mix(rgb(52, 48, 60), rgb(150, 148, 162), ss(0.25, 0.95, p.noise(3.0, 3, 5))); steel = mix(steel, rgb(26, 22, 30), ss(0.035, 0.012, np.abs(p.noise(2.6, 2, 7) - 0.5)) * 0.9); steel = mix(steel, rgb(214, 214, 226), ss(0.75, 1.0, p.g) * 0.55) * p.occ
        return p.layer(sk, ((LEG, mix(C['low'][1], C['top'][2], ss(-0.2, 0.7, p.up)) * (0.8 + 0.3 * p.noise(6.0)) * p.occ), (HEAD, mix(C['low'][1], C['low'][2], p.g) * p.occ), (SPIKE, p.horn(rgb(92, 76, 80), rgb(170, 152, 138), rgb(228, 214, 192))), (HORN, p.horn(rgb(58, 46, 64), rgb(38, 32, 48), rgb(22, 18, 30))), (TOOTH, p.horn(rgb(168, 140, 106), rgb(226, 208, 170), rgb(252, 244, 220))), (IRON, steel), (BAND, rgb(40, 34, 44) * one(p)), (GLOW, mix(rgb(226, 72, 6), rgb(255, 214, 40), ss(0.25, 0.85, p.g))),
            (MOUTH, rgb(66, 10, 20) * one(p)), (WING2, rgb(40, 6, 4) * one(p)), (EYE, mix(rgb(236, 50, 4), rgb(255, 176, 40), ss(-0.3, 0.7, p.up)))))
    o.paint(lambda p, C=base: paint(p, C), glow=(EYE, GLOW)); goer(o, [('arm', 1, 0, 0), ('fore', 0.1, -1.0, 0), ('paw', 0.1, 0.8, 0), ('thigh', 1, 0, 0.5), ('shin', 0.15, 1.0, 0.5), ('foot', 0.1, -0.8, 0.5)], (), ['tail0', 'tail1', 'tail2'], tamp=7, swing=21, bob=0.05, rear=9, fall=0.62, lunge=0.42, tuck=18, sway=3)


@form
def outlandraptor():
    T = [(0, 0.34, 1.3), (0, 0.8, 1.26), (0, 1.25, 1.17), (0, 1.7, 1.1), (0, 2.1, 1.08)]; HIP, KNE, ANK, TOE = (0.2, 0.06, 1.14), (0.29, -0.27, 0.78), (0.28, 0.16, 0.44), (0.3, -0.12, 0.08); SH, EL, WR = (0.17, -0.5, 1.22), (0.29, -0.4, 0.96), (0.3, -0.76, 0.84)
    B = [('hips', (0, 0.12, 1.24), (0, -0.28, 1.27), 'root'), ('chest', (0, -0.28, 1.27), (0, -0.62, 1.38), 'hips'), ('neck', (0, -0.62, 1.38), (0, -0.92, 1.62), 'chest'), ('head', (0, -0.92, 1.64), (0, -1.45, 1.62), 'neck'), ('jaw', (0, -0.98, 1.56), (0, -1.38, 1.5), 'head'), ('thigh.*', HIP, KNE, 'hips'), ('shin.*', KNE, ANK, 'thigh.*'), ('foot.*', ANK, TOE, 'shin.*'), ('arm.*', SH, EL, 'chest'), ('hand.*', EL, WR, 'arm.*')] + [(f'tail{i}', T[i], T[i + 1], 'hips' if i == 0 else f'tail{i - 1}') for i in range(4)]
    def flesh(bl, tb):
        bl((0, 0.1, 1.24), 0.27, 0.92, 1.2, 1.02); bl((0, -0.22, 1.25), 0.235, 0.92, 1.2, 0.98); bl((0, -0.5, 1.29), 0.2, 0.95, 1.1, 1.0); tb((0, -0.56, 1.34), (0, -0.9, 1.6), 0.17, 0.125, 8)
        for i, (a, b) in enumerate(((0.25, 0.19), (0.19, 0.13), (0.13, 0.08), (0.08, 0.03))): tb(T[i], T[i + 1], a, b, 9)
        bl((0, -0.98, 1.665), 0.165, 1.0, 1.2, 1.0); tb((0, -1.08, 1.66), (0, -1.36, 1.645), 0.135, 0.115, 7); bl((0, -1.42, 1.62), 0.1, 0.85, 0.9, 1.15); tb((0, -1.0, 1.55), (0, -1.36, 1.5), 0.078, 0.045, 7)
        bl((0, -1.33, 1.555), 0.05, 1.9, 3.2, 0.42, neg=True, stiff=4)
        for s, _ in SIDES:
            q = lambda v: side(v, s); bl((0.085 * s, -1.06, 1.72), 0.055, 0.8, 1.7, 0.7); bl((0.095 * s, -0.94, 1.6), 0.075, 0.8, 1.2, 1.0)
            tb(q(HIP), q(KNE), 0.185, 0.105, 10); bl(q(KNE), 0.1); tb(q(KNE), q(ANK), 0.092, 0.062, 11); tb(q(ANK), q(TOE), 0.07, 0.1, 10); bl(q((0.3, -0.12, 0.09)), 0.12, 1.05, 1.15, 0.75)
            tb(q(SH), q(EL), 0.085, 0.062, 8); tb(q(EL), q(WR), 0.068, 0.07, 9); bl(q(WR), 0.085, 1.05, 1.25, 0.8)
    o = Own('outlandraptor', B, flesh, pos=0.12, voxel=0.0165, ratio=0.13, ao=0.18, bias={'jaw': 0.8}); tg = o.tg; hk = V((0, 0.8, 0.3))
    o.ball((0, -1.2, 1.56), (0.075, 0.2, 0.028), MOUTH, 'head', g=0, seg=12)
    tg((0, -1.37, 1.67), (0, -0.35, 1), 0.33, 0.085, SPIKE, 'head', bend=V((0, 0.8, 0)), bendk=0.35, rings=8); tg((0, -1.44, 1.6), (0, -0.6, -1), 0.15, 0.05, HEAD, 'head', bend=V((0, 0.5, 0)), bendk=0.4)       # the nose's horn, the beak's hook
    tg((0, -1.25, 1.72), (0, 0.15, 1), 0.12, 0.045, SPIKE, 'head')
    for s, x in SIDES:
        q = lambda v: side(v, s); loc, n = on(o, (0.1 * s, -1.09, 1.7), (1 * s, -0.45, 0.1)); o.ball(loc - n * 0.004, (0.056, 0.02, 0.032), EYE, 'head', V((0, -1, 0)).rotation_difference(n) @ rot(Y_, 0.3 * s), 1, 10, 7)
        tg((0.075 * s, -1.16, 1.735), (0.3 * s, 1, 0.4), 0.27, 0.055, SPIKE, 'head', flat=0.6, rings=7); tg((0.1 * s, -0.95, 1.71), (0.5 * s, 1, 0.55), 0.24, 0.055, SPIKE, 'head', flat=0.6); tg((0.11 * s, -0.92, 1.61), (0.7 * s, 1, 0.0), 0.2, 0.05, SPIKE, 'head', flat=0.6); tg((0.09 * s, -0.96, 1.54), (0.55 * s, 1, -0.35), 0.15, 0.04, SPIKE, 'head', flat=0.6)
        for k in range(5): y = -1.38 + 0.075 * k; big = k == 0; tg((0.062 * s + 0.005 * k * s, y, 1.575), (0.12 * s, -0.1, -1), 0.15 if big else 0.065, 0.026 if big else 0.018, TOOTH, 'head', rings=4); k and tg((0.05 * s + 0.004 * k * s, y - 0.03, 1.535), (0.1 * s, -0.1, 1), 0.055, 0.016, TOOTH, 'jaw', rings=4)
        for k in range(3): tg((0.03 * s, -1.34 + 0.06 * k, 1.48), (0.15 * s, -0.4, -1), 0.09 - 0.012 * k, 0.022, SPIKE, 'jaw', rings=4)       # barbs under the chin
        for a in (-0.5, 0.0, 0.5):       # three long talons to a hand
            c = q(WR) + V((0.045 * math.sin(a) * s, -0.05, 0.0)); d = V((math.sin(a) * s, -1, -0.25)); e = c + d.normalized() * 0.1; o.path([c, e], [0.036, 0.03], LEG, f'hand.{x}', sides=6); tg(e - d.normalized() * 0.02, d + V((0, 0, 0.1)), 0.28, 0.042, HORN, f'hand.{x}', bend=V((0, 0, -1)), bendk=0.9, rings=7)
        tg(q(EL) + V((0, 0.02, 0)), (0.2 * s, 1, 0.1), 0.16, 0.045, SPIKE, f'arm.{x}', flat=0.6)
        # the feet: a toe to each side, and the great inner claw held up like a sickle
        for dx, L, w in ((-0.085, 0.27, 0.068), (0.03, 0.33, 0.078), (0.14, 0.27, 0.068)): c = V(((0.3 + dx * 0.7) * s, -0.16, 0.085)); d = V((dx * 2.2 * s, -1, -0.12)); e = c + d.normalized() * 0.15; o.path([c, c.lerp(e, 0.55) + V((0, 0, 0.03)), e], [0.06, 0.058, 0.05], LEG, f'foot.{x}', sides=7); tg(e - d.normalized() * 0.03, d + V((0, 0, 0.35)), L * 1.05, w * 1.25, HORN, f'foot.{x}', bend=V((0, 0, -1)), bendk=0.85, flat=0.8, rings=7)
        c = V((0.225 * s, -0.12, 0.16)); tg(c, (-0.05 * s, -0.75, 1), 0.46, 0.115, HORN, f'foot.{x}', bend=V((0, -0.9, -0.9)), bendk=1.5, flat=0.6, rings=9)
        for k in range(3): t = 0.3 + 0.28 * k; c = q(KNE).lerp(q(ANK), t); p, n = on(o, c, (0.1 * s, 0.75, 0.55)); tg(p - n * 0.02, (0.15 * s, 1, 0.45), 0.12, 0.04, SPIKE, f'shin.{x}', flat=0.6)
    ys = [-0.92, -0.78, -0.64, -0.48, -0.31, -0.14, 0.04, 0.2, 0.36, 0.5, 0.64, 0.78, 0.91, 1.04, 1.17, 1.29, 1.41, 1.53]      # the thorns: tallest over the shoulders, a low saw down the tail
    for i, y in enumerate(ys):
        zz = 1.1 + max(0, -0.45 - y) * 1.0; p, n = on(o, (0, y, zz), (0, 0.15 if y > -0.6 else 0.8, 1)); L = 0.23 if y < -0.3 else 0.16 if y < 0.3 else 0.13; L *= (1.15, 0.85)[i % 2]; b = 'neck' if y < -0.6 else 'chest' if y < -0.28 else 'hips' if y < 0.34 else f'tail{min(3, int((y - 0.34) / 0.45))}'
        tg(p - n * 0.04, (0, 0.85, 1), L + 0.05, 0.105 if y < 0.3 else 0.085, SPIKE, b, flat=0.3, rings=6, bend=V((0, -0.3, 1)), bendk=0.4)
        if y < -0.3 or i % 3 == 0 and y < 0.3: [tg(on(o, (0.07 * s, y + 0.05, zz), (0.4 * s, 0.3, 1))[0], (0.45 * s, 0.9, 0.75), L * 0.7, 0.05, SPIKE, b, flat=0.45, rings=5) for s in (1, -1)]
    for k, (a, y) in enumerate([(a, y) for y in (1.66, 1.86, 2.02) for a in (0.2, 1.25, 2.3, 3.35, 4.4, 5.45)]): a += 0.5 * (k // 6); d = V((math.sin(a), 0, math.cos(a))); tg(V((0, y, 1.1)) + d * 0.03, d * 0.75 + V((0, 1, 0.05)), 0.3 - 0.03 * (k // 6), 0.042, SPIKE, 'tail3', flat=0.6, rings=6)
    tg((0, 2.05, 1.08), (0, 1, 0), 0.3, 0.05, SPIKE, 'tail3')
    base = coat(side=((54, 36, 4), (138, 102, 18), (194, 160, 54)), back=((22, 7, 8), (54, 20, 20), (102, 50, 46)), belly=((168, 54, 12), (240, 116, 38)), foot=(66, 54, 16), eye=(255, 206, 40))
    COATS['outlandraptor'] = {'green': coat(side=((22, 46, 24), (66, 116, 52), (140, 176, 88)), back=((12, 22, 26), (34, 56, 58), (84, 110, 104)), belly=((130, 110, 40), (206, 188, 96)), foot=(32, 54, 34), eye=(255, 120, 30))}
    def paint(p, C):
        n = p.noise(5.0, 3, 6); scale = 0.5 + 0.5 * np.sin(p.x * 95 + 8 * n) * np.sin((p.z + p.y) * 95); sd = p.hide(*C['side'], 4.0) * (0.86 + 0.18 * scale)
        bk = p.hide(*C['back'], 4.0); spine = 1.3 + 0.42 * ss(-0.5, -0.95, p.y) - 0.09 * ss(0.4, 1.6, p.y); fl = p.z - spine + 0.02; jag = 0.27 * np.abs(((p.y * 5.2 + 0.7 * p.z + 0.25 * n) % 1) - 0.5) * 2      # ragged stripes run down over the sides
        back = ss(-0.04, 0.0, fl + jag - 0.13 + 0.42 * ss(0.2, 0.42, p.y)); body = ss(0.75, 0.95, p.z); c = mix(sd, bk, back * body); thigh = (1 - body); c = mix(c, bk, ss(0.2, 0.0, np.abs(((p.z * 7 + n) % 1) - 0.5)) * ss(-0.05, 0.1, p.y) * thigh * 0.7)
        bel = ss(0.2, 0.15, p.ax) * ss(0.25, -0.2, p.up) * ss(1.0, 1.04, p.z) * ss(0.15, 0.0, p.y) * ss(-1.0, -0.9, p.y); c = mix(c, mix(*C['belly'], 0.5 + 0.5 * np.sin((p.z - p.y) * 85)) , np.clip(bel * 1.1, 0, 1)); c = mix(c, C['foot'], np.maximum(ss(0.5, 0.2, p.z), ss(-0.55, -0.72, p.y) * ss(0.2, 0.23, p.ax) * ss(1.0, 0.95, p.z)) * 0.75)
        hd = ss(-1.1, -1.17, p.y - 0.25 * (p.z - 1.62)); c = mix(c, bk, np.clip(hd + ss(1.71, 1.75, p.z) * ss(-0.86, -0.92, p.y), 0, 1)); c = mix(c, C['back'][0], np.exp(-(((p.ax - 0.11) / 0.05) ** 2 + ((p.y + 1.1) / 0.075) ** 2 + ((p.z - 1.69) / 0.035) ** 2)) * 0.9); c = mix(c, C['back'][0] * 0.7, np.exp(-(((p.y + 1.38) / 0.025) ** 2 + ((p.z - 1.635) / 0.018) ** 2)) * ss(0.03, 0.05, p.ax))
        return p.layer(c * p.occ, ((SPIKE, p.horn(C['back'][0], C['back'][1], C['back'][2])), (HEAD, bk * p.occ), (HORN, p.horn(C['back'][1], C['back'][1] * 0.9, C['back'][2] * 0.9)), (LEG, mix(C['foot'], C['side'][1], ss(0, 0.9, p.up)) * p.occ), (TOOTH, p.horn(rgb(170, 146, 110), rgb(236, 222, 190), rgb(255, 250, 232))), (MOUTH, rgb(70, 16, 20) * one(p)), (EYE, mix(C['eye'], rgb(255, 250, 170), ss(-0.1, 0.7, p.up) * 0.6))))
    o.paint(lambda p, C=base: paint(p, C)); goer(o, [('thigh', 1, 0, 0), ('shin', 0.2, 1.3, 0), ('foot', 0.15, -1.0, 0)], [('arm', 0.35, 0.45), ('hand', 0.1, 0.4)], ['tail0', 'tail1', 'tail2', 'tail3'], jaw='jaw', stance={'thigh.L': -9, 'shin.L': 4, 'foot.L': 5, 'thigh.R': 10, 'shin.R': -5, 'foot.R': -5}, tamp=6, swing=34, bob=0.07, rear=11, fall=0.92, lunge=0.42, tuck=24)


@form
def caribou():
    FS, FK, FA = (0.17, -0.46, 0.98), (0.17, -0.44, 0.56), (0.17, -0.45, 0.14); HS, HK, HO, HA = (0.17, 0.46, 0.98), (0.19, 0.4, 0.7), (0.18, 0.58, 0.48), (0.18, 0.54, 0.14)
    B = [('hips', (0, 0.4, 1.08), (0, -0.1, 1.08), 'root'), ('chest', (0, -0.1, 1.08), (0, -0.5, 1.1), 'hips'), ('neck', (0, -0.5, 1.1), (0, -0.86, 1.34), 'chest'), ('head', (0, -0.86, 1.36), (0, -1.2, 1.16), 'neck'), ('tail', (0, 0.62, 1.2), (0, 0.86, 1.16), 'hips'), ('fa.*', FS, FK, 'chest'), ('fb.*', FK, FA, 'fa.*'), ('fc.*', FA, (0.17, -0.55, 0.02), 'fb.*'), ('ba.*', HS, HK, 'hips'), ('bb.*', HK, HO, 'ba.*'), ('bc.*', HO, HA, 'bb.*'), ('bd.*', HA, (0.18, 0.44, 0.02), 'bc.*')]
    def flesh(bl, tb):
        bl((0, -0.34, 1.02), 0.265, 0.9, 1.05, 1.08); bl((0, -0.06, 1.0), 0.265, 0.95, 1.2, 1.0); bl((0, 0.2, 1.01), 0.255, 0.95, 1.1, 0.98); bl((0, 0.44, 1.07), 0.235, 0.98, 1.0, 0.92); bl((0, -0.5, 1.0), 0.19, 0.8, 0.8, 1.15); bl((0, -0.42, 1.18), 0.15, 0.85, 1.2, 0.8)
        tb((0, -0.5, 1.1), (0, -0.86, 1.38), 0.18, 0.098, 9); bl((0, -0.9, 1.41), 0.128, 0.95, 1.1, 1.0); tb((0, -0.96, 1.37), (0, -1.19, 1.17), 0.1, 0.064, 7); bl((0, -1.22, 1.145), 0.06, 1.05, 1.0, 0.95); bl((0, -0.95, 1.28), 0.075, 0.95, 1.2, 0.9)
        tb((0, 0.6, 1.2), (0, 0.84, 1.17), 0.06, 0.02, 6)
        for s, _ in SIDES:
            q = lambda v: side(v, s); bl(q((0.13, -0.42, 0.98)), 0.17, 0.75, 0.95, 1.3); tb(q((0.165, -0.45, 0.85)), q(FK), 0.105, 0.07, 9); bl(q(FK), 0.072); tb(q(FK), q((0.17, -0.45, 0.16)), 0.058, 0.075, 11)
            bl(q((0.14, 0.44, 0.94)), 0.2, 0.75, 1.0, 1.25); tb(q((0.17, 0.43, 0.82)), q(HK), 0.135, 0.1, 7); tb(q(HK), q(HO), 0.09, 0.062, 8); bl(q(HO), 0.066); tb(q(HO), q((0.18, 0.54, 0.16)), 0.056, 0.076, 10); bl((0.065 * s, -0.96, 1.45), 0.04, 0.8, 1.2, 0.7)
    o = Own('caribou', B, flesh, pos=0.1, voxel=0.0145, ratio=0.13, ao=0.16); tg = o.tg
    for s, x in SIDES:
        q = lambda v: side(v, s); loc, n = on(o, (0.08 * s, -0.985, 1.4), (1 * s, -0.4, 0.1)); t = V((0, -1, 0)).rotation_difference(n); o.ball(loc - n * 0.006, (0.05, 0.016, 0.04), TOOTH, 'head', t, 0.5, 10, 7); o.ball(loc + n * 0.002, (0.039, 0.02, 0.033), EYE, 'head', t, 1, 10, 7)
        tg((0.095 * s, -0.83, 1.47), (0.7 * s, 0.25, 1), 0.23, 0.06, FUR, 'head', flat=0.45, rings=7, profile=lambda u: 0.55 + 1.6 * u - 2.1 * u ** 2.2); tg((0.105 * s, -0.846, 1.48), (0.7 * s, 0.2, 1), 0.18, 0.036, WING2, 'head', flat=0.4, rings=6, profile=lambda u: 0.55 + 1.6 * u - 2.1 * u ** 2.2)
        o.ball((0.026 * s, -1.272, 1.165), (0.017, 0.013, 0.012), MOUTH, 'head', g=0, seg=8, rings=5)
        # antlers: a beam back, out and up in one sweep, the brow tines thrust forward over the face, the crown breaking into broad palmed points
        A = curve([(0.055 * s, -0.9, 1.5), (0.14 * s, -0.8, 1.64), (0.32 * s, -0.68, 1.82), (0.46 * s, -0.72, 2.08), (0.46 * s, -0.9, 2.3)], 11); o.path(A, [0.055, 0.052, 0.05, 0.048, 0.047, 0.047, 0.05, 0.056, 0.062, 0.052, 0.024], HORN, 'head', sides=7, flat=0.7)
        tine = lambda a, d, L, w: (lambda u: o.path([a, a + u * L * 0.4 + V((0, 0, 0.02)), a + u * L * 0.8 + V((0, 0, 0.055)), a + u * L + V((0, 0, 0.1))], [w * 1.15, w, w * 0.85, 0.004], HORN, 'head', sides=6, flat=0.75, g0=0.2, g1=0.95))(V(d).normalized())
        for i, d, L, w in ((1, (0.1 * s, -1, 0.35), 0.34, 0.036), (3, (0.35 * s, -0.95, 0.6), 0.36, 0.034), (6, (0.5 * s, 0.75, 0.6), 0.24, 0.03), (8, (0.75 * s, -0.1, 0.9), 0.3, 0.036), (9, (-0.25 * s, -0.3, 1), 0.3, 0.036), (10, (0.15 * s, -1, 0.5), 0.28, 0.036)): tine(A[i], d, L, w * 1.15)
        e = A[1] + V((0.1 * s, -1, 0.35)).normalized() * 0.3 + V((0, 0, 0.06)); [tine(e, (k * 0.5, -0.7, 0.8), 0.16, 0.03) for k in (1, -1)]; e = A[3] + V((0.35 * s, -0.95, 0.6)).normalized() * 0.3 + V((0, 0, 0.05)); [tine(e, (k * 0.55 * s, -0.5, 0.9), 0.17, 0.03) for k in (1, -1)]
        for y, bone in ((-0.45, 'fc'), (0.54, 'bd')):       # splayed cloven hooves under a white fringe, dewclaws behind
            xx = 0.17 if y < 0 else 0.18
            for e in (1, -1): c = V(((xx + 0.038 * e) * s, y - 0.02, 0.1)); o.path([c, c + V((0.012 * e * s, -0.05, -0.045)), c + V((0.022 * e * s, -0.1, -0.082))], [0.052, 0.056, 0.04], SPIKE, f'{bone}.{x}', sides=8, flat=1.0, g0=0, g1=1); tg(c + V((0.018 * e * s, -0.08, -0.06)), (0.2 * e * s, -1, -0.18), 0.09, 0.036, SPIKE, f'{bone}.{x}', rings=4); tg(((xx + 0.035 * e) * s, y + 0.06, 0.13), (0.2 * e * s, 0.5, -1), 0.07, 0.022, SPIKE, f'{bone}.{x}', rings=4)
            for k in range(8): a = TAU * k / 8; d = V((math.cos(a), math.sin(a), 0)); tg(V((xx * s, y, 0.2)) + d * 0.052, d * 0.42 + V((0, 0, -1)), 0.09, 0.042, SHELL, f'{bone[0]}{"b" if y < 0 else "c"}.{x}', flat=0.5, rings=4)
    o.ball((0, -1.27, 1.17), (0.044, 0.03, 0.034), MOUTH, 'head', g=0.4, seg=12, rings=8)
    tg((0, 0.62, 1.22), (0, 1, -0.08), 0.33, 0.085, SHELL, 'tail', flat=0.5, rings=7, sides=8, bend=V((0, 0, 1)), bendk=0.25, profile=lambda t: 0.7 + 1.1 * t - 1.75 * t ** 2.2)
    base = coat(fur=((58, 34, 18), (118, 80, 42), (172, 132, 78)), leg=((26, 15, 12), (62, 38, 28)), white=((170, 158, 150), (246, 242, 236)), horn=((26, 14, 10), (70, 42, 28), (128, 88, 58)))
    COATS['caribou'] = {}
    def paint(p, C):
        c = p.hide(*C['fur'], 3.0) * (0.86 + 0.2 * p.noise(12.0, 2, 3)) * p.occ; c = mix(c, C['fur'][2] * p.occ, 0.3 * ss(0.3, 0.05, np.abs(p.z - 0.98)) * ss(-0.35, -0.1, p.y) * ss(0.6, 0.3, p.y)); c = mix(c, C['fur'][0] * p.occ, 0.55 * ss(1.2, 1.32, p.z - 0.1 * p.y) * ss(-0.9, -0.5, p.y)); c = mix(c, C['fur'][0] * p.occ, 0.45 * ss(-0.35, -0.5, p.y) * ss(-0.9, -0.7, p.y) * (0.4 + 0.6 * p.noise(6.0)))
        leg = mix(C['leg'][0], C['leg'][1], p.noise(9.0, 3, 5)) * p.occ; c = mix(c, leg, ss(0.88, 0.62, p.z + 0.12 * p.noise(5.0)))
        c = mix(c, C['fur'][2] * p.occ, 0.55 * ss(0.0, -0.6, p.up) * ss(0.7, 0.76, p.z) * ss(0.5, 0.3, np.abs(p.y))); c = mix(c, C['fur'][0] * p.occ, 0.4 * ss(0.5, 0.7, p.noise(3.5, 2, 8)) * ss(0.2, 0.7, p.up)); c = mix(c, C['fur'][2] * p.occ, 0.5 * ss(0.19, 0.225, p.z + 0.03 * p.noise(9.0)) * ss(0.24, 0.21, p.z)); wh = mix(C['white'][0], C['white'][1], 0.45 + 0.55 * p.noise(10.0, 2, 4)) * p.occ
        rump = ss(0.135, 0.115, p.ax + 0.03 * p.noise(7.0)) * ss(0.5, 0.58, p.y + 0.12 * (p.z > 1.2)) * ss(0.7, 0.76, p.z); edge = ss(0.175, 0.15, p.ax) * ss(0.46, 0.55, p.y) * ss(0.62, 0.7, p.z); c = mix(c, C['leg'][0] * p.occ, np.clip(edge, 0, 1)); c = mix(c, wh, np.clip(rump * (1 - 0.9 * ss(0.05, 0.03, p.ax) * ss(0.95, 0.88, p.z)), 0, 1))
        w = 0.09 * ss(0.78, 1.1, p.z) + 0.01; blaze = ss(w + 0.02, w - 0.015, p.ax) * ss(-0.05, -0.4, p.front * 0 - (p.y < -0.5) * 1.0) * ss(-0.1, -0.35, p.up * 0.6 - 0.25) * ss(1.26, 1.2, p.z + 0.35 * (p.y + 0.8)); c = mix(c, wh, np.clip(blaze, 0, 1) * (p.y > -0.95))
        hd = ss(-0.86, -0.92, p.y); face = mix(C['fur'][1], C['fur'][2], ss(0.02, 0.09, p.ax) * 0.8) * p.occ; c = mix(c, face, hd * 0.6); mz = ss(-1.13, -1.2, p.y - 0.35 * np.minimum(0, p.up)) * 0.95; str_ = 0.8 * ss(0.026, 0.012, p.ax) * ss(0.0, 0.3, p.up) * ss(-0.95, -1.0, p.y); c = mix(c, wh, np.clip(mz + str_ * 0.9, 0, 1)); c = mix(c, wh, np.exp(-(((p.ax - 0.085) / 0.03) ** 2 + ((p.y + 0.985) / 0.055) ** 2 + ((p.z - 1.4) / 0.045) ** 2)) * 0.8)
        return p.layer(c, ((FUR, mix(C['fur'][0], C['fur'][1], p.g) * p.occ), (WING2, mix(C['fur'][1], rgb(214, 180, 150), p.g) * p.occ), (HORN, mix(p.horn(*C['horn']), C['horn'][0], 0.5 * ss(0.5, 0.8, p.strands(8.0, 5, (1, 1, 0.25), 20)))), (SPIKE, mix(rgb(56, 46, 82), rgb(26, 20, 40), p.g) * (0.8 + 0.3 * ss(0, 0.8, p.up))), (SHELL, mix(*C['white'], ss(0.1, 0.8, p.g)) * p.occ), (TOOTH, rgb(232, 224, 212) * p.occ), (MOUTH, mix(rgb(16, 12, 14), rgb(74, 64, 66), ss(0.3, 1, p.up)) * one(p)), (EYE, mix(rgb(18, 14, 18), rgb(90, 84, 104), ss(0.5, 0.95, p.up)))))
    o.paint(lambda p, C=base: paint(p, C), glow=()); goer(o, [('fa', 1, 0, 0), ('fb', 0.1, 1.3, 0), ('fc', 0, 0.6, 0), ('ba', 1, 0, 0.5), ('bb', 0.1, 1.1, 0.5), ('bc', 0.1, -0.9, 0.5), ('bd', 0, 0.6, 0.5)], (), ['tail'], tamp=16, swing=27, bob=0.06, rear=13, fall=0.8, lunge=0.36, tuck=22, idle=4)


@form
def undeadeagle():
    B = [('hips', (0, 0.2, 1.62), (0, -0.3, 1.68), 'root'), ('head', (0, -0.42, 1.72), (0, -0.88, 1.72), 'hips'), ('jaw', (0, -0.7, 1.64), (0, -0.92, 1.56), 'head'), ('tail_0', (0, 0.42, 1.52), (0, 0.8, 1.3), 'hips'), ('tail_1', (0, 0.8, 1.3), (0, 1.35, 0.95), 'tail_0'), ('wing.*', (0.17, -0.14, 1.8), (0.78, -0.1, 2.14), 'hips'), ('tip.*', (0.78, -0.1, 2.14), (1.7, 0.2, 2.1), 'wing.*'), ('leg.*', (0.13, 0.12, 1.45), (0.17, -0.02, 1.08), 'hips')]
    LE = lambda s: curve([(0.14 * s, -0.16, 1.78), (0.42 * s, -0.22, 1.98), (0.78 * s, -0.18, 2.15), (1.15 * s, -0.06, 2.18), (1.55 * s, 0.1, 2.1)], 21)
    def flesh(bl, tb):
        bl((0, -0.12, 1.65), 0.22, 0.95, 1.25, 1.0); bl((0, 0.16, 1.57), 0.175, 0.95, 1.4, 0.95); tb((0, -0.32, 1.7), (0, -0.58, 1.73), 0.135, 0.1, 5); bl((0, -0.66, 1.76), 0.125, 0.95, 1.12, 0.9); bl((0, -0.6, 1.69), 0.08)
        for s, _ in SIDES:
            tb((0.12 * s, 0.1, 1.48), (0.15 * s, 0.02, 1.26), 0.1, 0.06, 5); tb((0.15 * s, 0.02, 1.26), (0.17 * s, -0.04, 1.08), 0.034, 0.03, 5); bl((0.085 * s, -0.735, 1.765), 0.05, 0.9, 1.1, 1.0, neg=True, stiff=5)
            L_ = LE(s); [tb(L_[i], L_[i + 2], max(0.045, 0.085 - 0.0032 * i), max(0.045, 0.08 - 0.0032 * i), 4) for i in range(0, 20, 2)]
    o = Own('undeadeagle', B, flesh, pos=0.12, voxel=0.0165, ratio=0.12, ao=0.16, bias={'head': 1.3}); tg = o.tg; fe = lambda t: 0.55 + 1.0 * t - 1.5 * t ** 5
    P = curve([(0, -0.74, 1.79), (0, -0.86, 1.795), (0, -0.95, 1.73), (0, -0.96, 1.6)], 8); o.path(P, [0.072, 0.074, 0.07, 0.061, 0.048, 0.033, 0.018, 0.003], HORN, 'head', sides=9); o.path(curve([(0, -0.7, 1.655), (0, -0.82, 1.63), (0, -0.93, 1.6)], 5), [0.055, 0.055, 0.048, 0.034, 0.008], HORN, 'jaw', sides=8, flat=0.6); o.ball((0, -0.78, 1.69), (0.045, 0.12, 0.02), MOUTH, 'head', g=0)
    for s, x in SIDES:
        q = lambda v: side(v, s); L_ = LE(s); bone = lambda i: f'wing.{x}' if i < 10 else f'tip.{x}'
        o.ball((0.07 * s, -0.73, 1.765), (0.04, 0.05, 0.045), MOUTH, 'head', g=0, seg=10, rings=7); o.ball((0.082 * s, -0.752, 1.768), (0.013, 0.016, 0.015), EYE, 'head', g=1, seg=8, rings=5)
        tg((0.07 * s, -0.8, 1.82), (0.25 * s, 1, 0.25), 0.18, 0.034, HEAD, 'head', flat=0.6); [o.ball((0.066 * s, -0.68 + 0.04 * j, 1.675), (0.012, 0.02, 0.026), HEAD, 'head', g=0.6, seg=6, rings=5) for j in range(3)]
        for i in range(15):       # the long feathers: worn thin and gapped, no two the same length, some snapped
            t = i / 14; c = L_[1 + int(round(t * 19))]; f = max(0, (t - 0.45) / 0.55); d = V(((0.1 + 1.15 * f) * s, 1 - 0.62 * f, -0.38 + 0.22 * f)); L = (0.52 + 0.42 * math.sin(min(1, t * 1.2) * math.pi / 2)) * (1.0, 0.78, 0.95, 0.88)[i * 7 % 4]; i % 6 == 4 and (L := L * 0.72)
            tg(c + V((0, 0.02, -0.01)), d, L, 0.088, WING, bone(1 + int(round(t * 19))), flat=0.17, rings=7, sides=6, profile=fe, bend=V((0, 0, -1)), bendk=0.25)
        for r, (n_, L, w) in enumerate(((13, 0.33, 0.062), (12, 0.2, 0.055))):
            for i in range(n_): t = (i + 0.4) / n_; j = 1 + int(round(t * 15)); f = max(0, (t - 0.45) / 0.55); tg(L_[j] + V((0, -0.01, (0.03 + 0.02 * r) * (1 - 0.95 * t))), ((0.1 + 0.9 * f) * s, 1 - 0.5 * f, -0.3), L * (0.8 + 0.4 * ((i * 5) % 3) / 2), w, FUR, bone(j), flat=0.28, rings=5, profile=fe)
        # linen, wound round the wing in three places, an end left hanging
        for j, w in ((5, 3), (10, 4), (16, 2)):
            for k in range(w): i = j + 0; ax = (L_[i + 1] - L_[i - 1]).normalized(); c = L_[i] + ax * 0.062 * (k - (w - 1) / 2); u = ax.cross(V((0, 0, 1))).normalized(); v = ax.cross(u); r = 0.098 - 0.0028 * i; o.path([c + ax * 0.02 * math.sin(a + k) + u * math.cos(a) * r * 1.5 * (1 if math.cos(a) > 0 else 1.0) + v * math.sin(a) * r for a in np.linspace(0, TAU, 13)], [0.009] * 13, CLOTH, bone(i), sides=6, flat=3.6, n0=ax, g0=0.4 + 0.2 * (k % 2), g1=0.4 + 0.2 * (k % 2))
            tg(L_[j] + V((0, -0.08, -0.06)), (0.15 * s, -0.1, -1), 0.24, 0.03, CLOTH, bone(j), flat=0.25, rings=5, profile=lambda t: 1 - 0.3 * t)
        for a in (-0.6, 0.0, 0.6): c = q((0.17, -0.05, 1.08)); d = V((math.sin(a) * s, -math.cos(a), -0.3)); e = c + d.normalized() * 0.11; o.path([c, c.lerp(e, 0.5), e], [0.03, 0.022, 0.028], LEG, f'leg.{x}', sides=6); tg(e - d.normalized() * 0.02, d, 0.17, 0.034, HORN, f'leg.{x}', bend=V((0, 0, -1)), bendk=1.4, rings=6)
        c = q((0.17, 0.0, 1.08)); tg(c, (0, 1, -0.4), 0.17, 0.034, HORN, f'leg.{x}', bend=V((0, 0, -1)), bendk=1.2)
        for k in range(4): y = -0.2 + 0.1 * k; pts = [on(o, (0, y + 0.02 * j, 1.65), (math.sin(a) * s, 0.12, math.cos(a)), 0.006)[0] for j, a in enumerate((0.35, 0.8, 1.25, 1.7))]; o.path(pts, [0.018, 0.021, 0.018, 0.007], HEAD, 'hips', sides=5)       # ribs through the hide
    for k in range(9):       # the backbone
        y = -0.4 + 0.1 * k; p, n = on(o, (0, y, 1.5), (0, 0.1, 1)); o.ball(p + V((0, 0, 0.006)), (0.034, 0.04, 0.03), HEAD, 'head' if y < -0.36 else 'hips', g=0.7, seg=8, rings=6); tg(p, (0, 0.5, 1), 0.1, 0.022, HEAD, 'head' if y < -0.36 else 'hips', rings=4)
    for r_, (y, z, rr, n_, L) in enumerate(((-0.46, 1.71, 0.12, 9, 0.24), (-0.3, 1.68, 0.17, 10, 0.27), (-0.08, 1.64, 0.2, 11, 0.27), (0.14, 1.58, 0.17, 10, 0.27), (0.32, 1.54, 0.13, 9, 0.27))):
        for k in range(n_):
            a = TAU * (k + 0.5 * (r_ % 2)) / n_
            if math.cos(a) > 0.86: continue
            d = V((math.sin(a), 0, math.cos(a))); p, n = on(o, (0, y, z), d); tg(p - n * 0.015, d * 0.35 + V((0, 1, -0.25)), L * (0.75 + 0.5 * ((k * 7 + r_) % 4) / 3), 0.06, FUR, 'hips' if r_ else 'head', flat=0.3, rings=5, sides=5, profile=lambda t: 1 - t ** 2.4)
    for y, z, tilt in ((-0.5, 1.72, 0.05), (-0.42, 1.71, -0.04), (-0.33, 1.695, 0.03), (-0.12, 1.65, 0.12), (-0.02, 1.63, -0.1), (0.1, 1.6, 0.08)):       # wound round neck and breast, aslant
        ring = [on(o, (0, y + tilt * math.cos(a) * 1.0, z), (math.sin(a), 0, math.cos(a)), 0.024)[0] for a in np.linspace(0, TAU, 17)]; o.path(ring, [0.01] * 17, CLOTH, 'head' if y < -0.4 else 'hips', sides=6, flat=3.8, n0=(0, 1, 0), g0=0.5, g1=0.5)
    for k in range(9):       # the tail: forked, its two middle feathers long and ragged
        u = (k - 4) / 4; L = 0.62 if abs(u) > 0.9 else 0.9 if k % 2 else 0.74; a = V((0.05 * u, 0.4, 1.52)); d = V((0.42 * u, 0.85, -0.5)).normalized(); tg(a, d, 0.52, 0.066, FUR, 'tail_0', flat=0.18, rings=5, profile=lambda t: 0.7 + 0.3 * t); tg(a + d * 0.2 - V((0, 0.0, 0.015)), d + V((0.15 * u, 0, -0.2)), L * 0.75, 0.062, WING, 'tail_1', flat=0.18, rings=7, profile=lambda t: 1 - 0.75 * t ** 2 + 0.12 * math.sin(t * 22))
    COATS['undeadeagle'] = {}; base = coat(fe=((16, 15, 9), (50, 48, 30), (118, 122, 92)), bone=((74, 66, 40), (168, 154, 104), (222, 212, 166)))
    def paint(p, C):
        q = lambda k: mix(mix(C['fe'][0], C['fe'][1], ss(0, 0.5, p.g)), C['fe'][2], ss(0.4, 0.95, p.g) * k) * (0.72 + 0.4 * p.strands(10, 9, (1, 0.3, 1), 24)); bn = p.hide(*C['bone'], 6.0) * p.occ
        sk = p.hide(*C['fe'], 5.0) * p.occ; hd = ss(-0.55, -0.6, p.y); sk = mix(sk, bn, hd); sk = mix(sk, C['bone'][0] * 0.5, ss(0.03, 0.01, np.abs(p.noise(3.0, 2, 5) - 0.5)) * hd * 0.7); sk = mix(sk, bn, ss(1.3, 1.24, p.z)); sk = mix(sk, rgb(24, 18, 10), np.exp(-(((p.ax - 0.075) / 0.04) ** 2 + ((p.y + 0.73) / 0.055) ** 2 + ((p.z - 1.765) / 0.045) ** 2)) * 0.95)
        return p.layer(sk, ((WING, mix(q(0.75), rgb(92, 116, 96), ss(0.5, 0.9, p.g) * 0.25)), (FUR, q(0.4) * p.occ), (HEAD, bn), (LEG, bn), (HORN, mix(mix(rgb(206, 128, 30), rgb(150, 74, 14), ss(0.5, 1, p.g)), C['bone'][1], ss(1.3, 1.2, p.z) * 0.8) * (0.85 + 0.25 * p.noise(6.0)) * (0.6 + 0.4 * p.occ)), (CLOTH, mix(rgb(82, 72, 50), rgb(172, 156, 118), 0.25 + 0.75 * p.noise(6.0, 3, 4)) * (0.75 + 0.3 * p.strands(12, 6, (1, 1, 1), 30)) * p.occ), (MOUTH, rgb(16, 10, 8) * one(p)), (EYE, rgb(236, 210, 90) * one(p))))
    o.paint(lambda p, C=base: paint(p, C)); flyer(o, [('wing', 1, 0), ('tip', 0.8, 0.13)], ['tail_0', 'tail_1'], tamp=6, idle_flap=26, run_flap=36, fall=1.25, jaw='jaw', idle_beats=2, bob=0.1, tail_ax=X_, wing_fall=-9)


# Each moves as a kind the game has (view.ts CLIPS), so its clips go by that kind's names.
AS = {'grell': {'Run': 'Running_A', 'Bite': 'Spellcast_Shoot', 'Hit': 'Hit_A', 'Death': 'Death_A'}, 'voidterror': {'Run': 'Gallop', 'Bite': 'Attack', 'Hit': 'Idle_HitReact_Left'},
      'caribou': {'Run': 'Gallop', 'Bite': 'Attack_Headbutt', 'Hit': 'Idle_HitReact_Left'}, 'undeadeagle': {'Run': 'Fly', 'Bite': 'Rake'}}
# (the clips are keyed before the export: finish() writes the file, so it waits for them; each other coat is painted on the same maps)
if __name__ == '__main__':
    done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORM = sys.argv[-1]; FORMS[FORM]()
    for (name, parts, painter, *r), k in done:
        for was, now in AS.get(name, {}).items(): bpy.data.actions[was].name = now
        if name == 'caribou': bpy.data.actions['Gallop'].copy().name = 'Walk'
        def every(brush, painter=painter):
            for c, pal in COATS.get(name, {}).items(): K.save_tex(painter(brush, pal), f'{OUT}/{name}-{c}_texture.png')
            return painter(brush)
        fin(name, parts, every, *r, **k)
