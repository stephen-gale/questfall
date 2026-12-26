# The high elves' building kit, for the country round Silvermoon (lm_eversong.py, lm_ghostlands.py): the round house under its shallow
# red dome, the winged sanctum with its orrery, the red-eyed pylons, crook lamps, bowed fences, clipped trees, floating dishes. Each
# comes in its place's colours (`Look`): Eversong's cream and red, the ruins' grey, the Ghostlands' blue-white under brown and ivy.
from capitalkit import *
from capital_silvermoon import crest, cypress, GO, OCH, RED, GLASS, GREENC, CREAM, HEDGE, CYP
from lm_draenor import spline

class Look:
    def __init__(self, wall, dome, vein, trim=OCH, gold=GO, glass=None, curl=None, foot=None, ivy=None, door=None, seam=None):
        self.wall, self.dome, self.vein, self.trim, self.gold = wall, dome, vein, trim, gold
        self.glass, self.curl, self.foot, self.ivy, self.door, self.seam = glass or GLASS, curl or RED, foot or wall, ivy, door or VOID, seam or curl or RED

VIOLETP = lit('#5a50e8', '#3828c0', 0.32, top='#8a70ff'); CYANP = lit('#50d8d0', '#28a8a0', 0.34); LAMPB = lit('#70e8f0', '#30b8c8', 0.42); ORB = Paint('#d82410', top='#f05028', dark=0.6, blotch=0.15, glow=('#a01808', 0.22), smooth=True)
IVY = Paint('#3c5a24', top='#66883a', dark=0.55, blotch=0.45, smooth=True); STONEB = Paint('#8a8478', top='#a8a294', dark=0.62, blotch=0.3, smooth=True)
WALL = P('#c6ae90', '#e2ccac', 0.72, 0.16, var='#b8a084'); FOOT = P('#a8967e', '#c2b094', 0.72, 0.2); REDD = P('#861e18', '#a83024', 0.7, 0.2, var='#701812')
LIVE = Look(WALL, REDD, P('#a06a28', '#bc8436', 0.75, 0.2), foot=FOOT, door=VIOLETP)
RUIN = Look(P('#8e8678', '#a69e8c', 0.68, 0.3, var='#7c7468'), P('#6c2c26', '#84403a', 0.68, 0.3), P('#8a6a34', '#a5823f'), trim=P('#8a5c30', '#a57440', 0.7, 0.28), gold=P('#9c7a38', '#b8924a', 0.7, 0.25), glass=P('#5a1c26', '#70282f', 0.8, 0.3), foot=P('#7c766a', '#928a7c', 0.68, 0.3), ivy=IVY)
GHOST = Look(P('#8c96a0', '#aab4ba', 0.66, 0.25, var='#7c8690'), P('#5e4236', '#7a584a', 0.66, 0.3, var='#50372d'), P('#3e2a24', '#4c352d'), trim=P('#7c6a3a', '#968450', 0.66, 0.3), gold=P('#8c7a3c', '#ac9a58', 0.68, 0.25), glass=Paint('#8a2838', dark=0.9, blotch=0.4, glow=('#601420', 0.12)), curl=P('#4c4446', '#5e5658'), foot=P('#76808c', '#8e98a2', 0.66, 0.28), ivy=Paint('#3c5434', top='#60803e', dark=0.55, blotch=0.45, smooth=True))
DAWN = Look(P('#bcc6d6', '#e0e8f2', 0.7, 0.14, var='#aeb8ca'), P('#94602a', '#b8803c', 0.7, 0.22), P('#a02a20', '#b83a2c'), trim=P('#a88a34', '#ccac48'), gold=P('#c0a038', '#e0c456'), glass=Paint('#e02c58', dark=1.0, blotch=0.35, glow=('#b01438', 0.28)), foot=P('#98a4b6', '#b4c0ce', 0.7, 0.2))

class Quel(Cap):
    def tube(self, pts, r, paint, **q):
        """(As the kit's, but its thicknesses may be fewer than its points: they're spread along it.)"""
        if isinstance(r, (list, tuple)) and len(r) != len(pts): n = len(pts) - 1; L = len(r) - 1; r = [r[min(L, int(i / n * L))] + (r[min(L, int(i / n * L) + 1)] - r[min(L, int(i / n * L))]) * (i / n * L % 1) for i in range(n + 1)]
        return super().tube(pts, r, paint, **q)
    def round(self, T, x, y, r, h, turn=0, n=8, doors=(0,), dome=0.42, cols=True, z=0, clere=0.5, veins=True, eyes=True, over=1.26):
        """The round house: splayed columns under swagged arches, a red eye in each panel, a flared eave, a band of red glass, a
        shallow dome veined in gold."""
        m = self.mark(); s = r / 3; st = 360 / n; w = 2 * r * math.sin(math.radians(st / 2)); F = -r * math.cos(math.radians(st / 2))
        self.lathe([(r * 1.24, 0), (r * 1.2, 0.18), (r * 1.06, 0.34)], (0, 0, 0), 24, T.foot); self.lathe([(r * 0.97, 0.1), (r * 0.9, h * 0.6), (r * 0.94, h)], (0, 0, 0), 24, T.wall)
        for i in range(n):
            q = self.mark()
            if cols: self.lathe([(0.46 * s, 0.1), (0.34 * s, h * 0.3), (0.25 * s, h * 0.72), (0.3 * s, h)], (0, -r * 0.98, 0), 9, T.wall); self.cyl(0.33 * s, 0.33 * s, 0.12, (0, -r * 0.98, h * 0.74), n=9, paint=T.gold); self.tube(spline([(-0.3 * s, -r * 0.98 - 0.34 * s, 0.35), (0.14 * s, -r * 0.98 - 0.36 * s, h * 0.26), (-0.1 * s, -r * 0.98 - 0.27 * s, h * 0.56)], 3), 0.075 * s, T.curl, n=5)
            self.at(q, 0, 0, 0, (i + 0.5) * st); q = self.mark(); f = F * 0.99
            self.prism([(-w / 2, h * 0.7), (-w * 0.3, h * 0.84), (0, h * 0.92), (w * 0.3, h * 0.84), (w / 2, h * 0.7), (w / 2, h), (-w / 2, h)], f - 0.12, f + 0.1, T.trim); self.prism([(-w / 2, h * 0.76), (-w * 0.28, h * 0.89), (0, h * 0.97), (w * 0.28, h * 0.89), (w / 2, h * 0.76), (w / 2, h * 0.9), (0, h * 1.02), (-w / 2, h * 0.9)], f - 0.2, f - 0.1, T.seam)
            if i * st in doors or (i * st - 360) in doors:
                dw, dh = w * 0.62, h * 0.8; self.hole(f - 0.06, dw, dh, 0, 0.16, dh * 0.3, T.door, 0.3); self.arch(f - 0.22, f + 0.1, dw, dh, 0.13 * s, T.wall, 0, 0.16, dh * 0.3); self.arch(f - 0.28, f - 0.2, dw, dh, 0.05 * s, T.gold, 0, 0.16, dh * 0.3)
                self.mesh([(-dw * 0.62, f - 0.1, 0.34), (dw * 0.62, f - 0.1, 0.34), (dw * 0.8, f - 1.15 * s - 0.5, 0.02), (-dw * 0.8, f - 1.15 * s - 0.5, 0.02)], [[3, 2, 1, 0]], T.foot)
            elif eyes: z0 = h * 0.42; self.prism([(0, z0 - 0.5 * s), (0.34 * s, z0), (0, z0 + 0.5 * s), (-0.34 * s, z0)], f - 0.1, f + 0.12, T.trim); self.prism([(0, z0 - 0.34 * s), (0.2 * s, z0), (0, z0 + 0.34 * s), (-0.2 * s, z0)], f - 0.17, f - 0.08, T.glass)
            self.at(q, 0, 0, 0, i * st)
        self.lathe([(r * 0.98, h - 0.08), (r * 1.16, h + 0.12), (r * 1.22, h + 0.3), (r * 1.0, h + 0.36)], (0, 0, 0), 24, T.wall); self.lathe([(r * 1.215, h + 0.2), (r * 1.25, h + 0.28), (r * 1.2, h + 0.36), (r * 1.0, h + 0.38)], (0, 0, 0), 24, T.gold)
        c = clere * s; t = h + 0.34; self.lathe([(r * 0.95, t), (r * 0.97, t + c)], (0, 0, 0), 24, T.glass)
        for i in range(n * 2): a = (i + 0.5) / (n * 2) * math.tau; self.box((0.2 * s, 0.2 * s, c), (math.cos(a) * r * 0.97, math.sin(a) * r * 0.97, t), rot=(0, 0, math.degrees(a)), paint=T.wall, taper=0.8)
        if dome: self.shallow(T, 0, 0, t + c, r * over, r * dome, veins)
        self.at(m, x, y, z, turn); return z + t + c + (r * dome if dome else 0)
    def shallow(self, T, x, y, z, r, h, veins=True, lip=0.24):
        """A shallow dome with a thick turned lip, gold scrolls run over it."""
        L = lip * r / 3.6; self.lathe([(r * 0.78, -0.02), (r * 0.99, L * 0.2), (r * 1.02, L)], (x, y, z), 26, T.trim); prof = [(r * 1.0 * math.cos(math.pi / 2 * i / 6) + 0.03, L + h * math.sin(math.pi / 2 * i / 6)) for i in range(7)]; self.lathe(prof, (x, y, z), 26, T.dome); self.lathe([(r * 1.0, L * 0.86), (r * 1.045, L * 0.95), (r * 1.0, L * 1.14)], (x, y, z), 26, T.gold)
        if veins:
            def on(a, t): q = math.pi / 2 * t; return (x + math.cos(a) * r * math.cos(q) * 1.005, y + math.sin(a) * r * math.cos(q) * 1.005, z + L + h * math.sin(q) + 0.02)
            w = 0.045 * r / 3
            for j in range(7):
                a = j / 7 * math.tau + 0.3; self.tube(spline([on(a, 0.04), on(a + 0.13, 0.2), on(a - 0.02, 0.4), on(a + 0.3, 0.66), on(a + 0.75, 0.74), on(a + 0.8, 0.62)], 3), [w, w, w, w * 0.8, w * 0.6, 0.012], T.vein, n=4)
                self.tube(spline([on(a + 0.03, 0.34), on(a - 0.22, 0.44), on(a - 0.4, 0.34), on(a - 0.34, 0.22), on(a - 0.24, 0.28)], 3), [w, w * 0.8, w * 0.7, w * 0.5, 0.012], T.vein, n=4)
    def wing(self, x, y, z, h, s, T=LIVE, back=0.0):
        """A tall gilded wing: a quill and its feathers, laid one over the other."""
        self.fin([(x, y, z), (x + s * h * 0.03, y + back * 0.4, z + h * 0.5), (x + s * h * 0.13, y + back, z + h)], [h * 0.12, h * 0.13, 0.03], [h * 0.06, h * 0.05, 0.02], T.gold)
        for j in range(7): u = 0.06 + j * 0.115; X = x + s * h * (0.03 + 0.02 * j) ; self.fin([(X, y - 0.02 - 0.015 * (j % 2), z + h * u), (X + s * h * 0.12, y - 0.02, z + h * (u + 0.08)), (X + s * h * (0.15 - 0.006 * j), y + 0.02, z + h * (u + 0.2))], [h * 0.09, h * 0.1, 0.02], [h * 0.04, h * 0.035, 0.015], T.gold if j % 2 else T.trim)
    def disc_face(self, x, y, z, r, T):
        """The sun disc, facing the front: an ochre plate, a gold rim, a red wheel cut on it."""
        pl = lambda q, n=18: [(x + math.cos(i / n * math.tau) * q, z + math.sin(i / n * math.tau) * q) for i in range(n)]
        self.prism(pl(r * 1.08), y - 0.06, y + 0.2, T.gold); self.prism(pl(r), y - 0.12, y, T.trim)
        for i in range(8): a = i / 8 * math.tau; self.tube([(x + math.cos(a) * r * 0.62, y - 0.14, z + math.sin(a) * r * 0.62), (x + math.cos(a + 0.79) * r * 0.62, y - 0.14, z + math.sin(a + 0.79) * r * 0.62)], 0.05 * r, T.curl if T is LIVE else T.vein, n=4)
        for i in range(4): a = i / 4 * math.tau; self.fin([(x + math.cos(a) * r * 0.55, y - 0.14, z + math.sin(a) * r * 0.55), (x + math.cos(a) * r * 0.92, y - 0.14, z + math.sin(a) * r * 0.92)], [r * 0.24, 0.02], [0.08, 0.04], T.curl if T is LIVE else T.vein, side=(-math.sin(a), 0, math.cos(a)))
        self.star(x, y - 0.1, z, r * 0.24, T.gold, 4, 0.08)
    def hoop(self, c, r, t, paint, tilt=0, turn=0, a0=0, a1=360, n=18):
        """A ring in the air, or a part of one."""
        m = self.mark(); self.tube([(math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r, math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r, 0) for i in range(n + 1)], t, paint, n=5); self.group(m, rot=(tilt, 0, turn)); self.group(m, loc=c)
    def orrery(self, x, y, z, s, T, ball=None):
        """The sanctums' model of the heavens: grey worlds on gilded arms."""
        G = ball or P('#6e685e', '#8c867a', 0.62, 0.35, var='#5e584e'); self.cyl(0.3 * s, 0.22 * s, 1.3 * s, (x, y, z), n=9, paint=T.wall); self.cyl(0.36 * s, 0.36 * s, 0.16 * s, (x, y, z + 1.2 * s), n=9, paint=T.gold)
        self.ball(0.85 * s, (x, y, z + 2.2 * s), paint=G, sub=2); self.hoop((x, y, z + 2.2 * s), 1.05 * s, 0.09 * s, T.gold, 78, 20, -150, 80)
        self.tube(spline([(x - 0.1, y, z + 3.0 * s), (x + 0.5 * s, y, z + 3.5 * s), (x + 0.4 * s, y, z + 4.1 * s)], 3), 0.1 * s, T.gold, n=5); self.ball(0.5 * s, (x + 0.1 * s, y, z + 4.2 * s), paint=G, sub=2)
        self.tube([(x, y, z + 0.7 * s), (x + 1.1 * s, y - 0.1, z + 0.75 * s)], 0.13 * s, T.wall, n=6); self.ball(0.72 * s, (x + 1.95 * s, y - 0.1, z + 0.95 * s), paint=G, sub=2); self.hoop((x + 1.95 * s, y - 0.1, z + 0.95 * s), 0.98 * s, 0.085 * s, T.gold, 14, 0)
        for a, b, c, r in ((3.2, -0.3, 1.2, 0.36), (-1.6, 0.2, 0.7, 0.38), (-1.0, -0.6, 1.5, 0.16), (1.1, 0.7, 2.9, 0.16)): self.ball(r * s, (x + a * s, y + b * s, z + c * s), paint=G, sub=2)
    def sanctum(self, T, x=0, y=0, s=1.0, turn=0, ruined=False):
        """A sanctum: a round hall splayed at its foot, a second storey stepped back under a red dome, gold pillars and two tall wings at its
        door with the sun disc between them."""
        m = self.mark(); r = 3.5; self.lathe([(5.0, 0), (4.9, 0.25), (4.2, 1.1), (3.75, 1.35)], (0, 0, 0), 8, T.foot, turn=0.5); self.lathe([(3.85, 1.3), (3.95, 1.45), (3.7, 1.6)], (0, 0, 0), 20, T.trim); self.lathe([(3.55, 1.4), (3.4, 3.4), (3.7, 3.7)], (0, 0, 0), 20, T.wall)
        self.lathe([(3.6, 3.55), (4.25, 3.95), (4.35, 4.3), (3.6, 4.36)], (0, 0, 0), 20, T.wall); self.lathe([(4.33, 4.12), (4.42, 4.24), (4.3, 4.38), (3.6, 4.4)], (0, 0, 0), 20, T.gold); self.lathe([(3.35, 4.3), (3.4, 5.1)], (0, 0, 0), 20, T.glass)
        for i in range(12): a = (i + 0.5) / 12 * math.tau; self.box((0.3, 0.3, 0.85), (math.cos(a) * 3.42, math.sin(a) * 3.42, 4.32), rot=(0, 0, math.degrees(a)), paint=T.wall, taper=0.8)
        self.shallow(T, 0, 0, 5.1, 4.15, 0.95)
        for a in (-62, 62, -118, 118, 180): q = self.mark(); self.hole(-3.62, 1.7, 1.25, 0, 2.15, 0.1, T.glass, 0.4); self.arch(-3.72, -3.4, 1.7, 1.25, 0.2, T.wall, 0, 2.15, 0.1); self.arch(-3.78, -3.68, 1.7, 1.25, 0.08, T.curl, 0, 2.15, 0.1); self.box((2.2, 0.4, 0.16), (0, -3.6, 1.95), paint=T.trim); self.at(q, 0, 0, 0, a)
        for q in (-1, 1): self.fin([(q * 3.7, -0.8, 3.0), (q * 4.35, -0.9, 4.0), (q * 4.3, -0.9, 5.1), (q * 4.0, -0.9, 6.0)], [0.4, 0.5, 0.4, 0.03], [0.24, 0.22, 0.16, 0.02], T.curl); self.wing(q * 4.15, -0.9, 4.6, 1.7, q, T)
        F = -4.3; self.box((3.2, 1.6, 3.7), (0, -3.4, 0.2), paint=T.wall, taper=0.86); self.hole(F + 0.08, 1.3, 2.7, 0, 0.3, 0.9, T.door, 0.3); self.arch(F - 0.1, F + 0.3, 1.3, 2.7, 0.2, T.wall, 0, 0.3, 0.9); self.arch(F - 0.17, F - 0.06, 1.3, 2.7, 0.09, T.gold, 0, 0.3, 0.9)
        for q in (-1, 1): X = q * 1.55; self.lathe([(0.42, 0), (0.4, 0.4), (0.3, 1.3), (0.26, 3.4), (0.4, 3.75)], (X, F - 0.35, 0), 8, T.gold); self.lathe([(0.34, 1.35), (0.31, 3.2)], (X, F - 0.35, 0), 8, T.wall); self.wing(X, F - 0.35, 3.7, 4.2, q, T, 0.3)
        self.disc_face(0, F - 0.1, 4.25, 0.92, T); self.lathe([(2.6, 0), (2.5, 0.2)], (0, F - 0.7, 0), 14, T.foot)
        if ruined: [self.rock(0.5 + 0.12 * (i % 3), (math.cos(a) * 5.4, math.sin(a) * 5.0, 0.1), paint=T.foot, sub=1, rough=0.3) for i, a in enumerate((0.4, 1.1, 2.4, 3.0, 5.6))]
        self.at(m, x, y, 0, turn, s)
    def pylon(self, x, y, s=1.0, turn=0, T=LIVE):
        """A pylon: a pale trunk bowed forward under an ochre hood that curls to a horn, a red orb in either side of its head."""
        m = self.mark(); side = spline([(0.45, 0, 0), (0.3, 0, 1.1), (0.0, 0, 2.0), (-0.35, 0, 2.6)], 3); self.fin(side, [1.15, 0.86, 0.9, 1.2], [0.95, 0.74, 0.74, 0.7], T.wall); self.cyl(0.8, 0.7, 0.2, (0.42, 0, 0), n=9, paint=T.foot)
        self.fin([(0.62, 0, 2.0), (0.35, 0, 2.95), (-0.5, 0, 3.1), (-1.05, 0, 2.55), (-0.95, 0, 1.95)], [0.24, 0.3, 0.32, 0.26, 0.16], [0.86, 0.98, 1.0, 0.94, 0.8], T.trim); self.fin([(0.5, 0, 2.85), (0.85, 0, 3.4), (0.62, 0, 3.95), (0.3, 0, 4.0)], [0.5, 0.34, 0.2, 0.03], [0.5, 0.34, 0.2, 0.03], T.trim)
        for q in (-1, 1): self.ball(0.5, (-0.32, q * 0.42, 2.42), scale=(1, 0.62, 1), paint=ORB, sub=2); self.hoop((-0.32, q * 0.45, 2.42), 0.54, 0.075, T.gold, 90, 0)
        self.group(m, rot=(0, 0, turn + 90), scale=s); self.group(m, loc=(x, y, 0))
    def crook(self, x, y, s=1.0, turn=0, T=LIVE, h=2.3):
        """A street lamp: a pale crook, a blue lantern hung from its curl."""
        m = self.mark(); self.cyl(0.17, 0.12, 0.4, (0, 0, 0), n=7, paint=T.foot); self.tube(spline([(0, 0, 0.3), (0.05, 0, h * 0.6), (0.18, 0, h * 0.92), (0.55, 0, h), (0.82, 0, h * 0.86), (0.66, 0, h * 0.72), (0.5, 0, h * 0.8)], 3), [0.11, 0.1, 0.09, 0.08, 0.07, 0.05, 0.02], T.wall, n=6); X, Z = 0.78, h * 0.58
        self.tube([(X, 0, h * 0.8), (X, 0, Z + 0.3)], 0.025, T.gold, n=4); self.cyl(0.24, 0.05, 0.14, (X, 0, Z + 0.2), n=8, paint=T.gold); self.ball(0.18, (X, 0, Z + 0.08), scale=(1, 1, 0.9), paint=LAMPB, sub=2); self.cyl(0.05, 0.2, 0.09, (X, 0, Z - 0.14), n=8, paint=T.gold); self.at(m, x, y, 0, turn, s)
    def rails(self, pts, T=LIVE, h=0.75):
        """A low bowed fence."""
        W = P('#a08058', '#bc9c70', 0.7, 0.25)
        for a, b in zip(pts, pts[1:]):
            for p in (a, b): self.cyl(0.12, 0.09, h * 1.15, (*p, 0), n=6, paint=W); self.ball(0.11, (*p, h * 1.2), paint=T.trim, sub=1)
            for z in (0.4, 0.85): self.tube([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t, h * z - math.sin(t * math.pi) * 0.16) for t in (0, 0.25, 0.5, 0.75, 1)], 0.06, W, n=5)
    def clipped(self, x, y, kind=0, s=1.0, leaf=None):
        """A clipped tree: a cone, balls on a stem, or a winding screw."""
        L = leaf or (CYP if kind == 0 else HEDGE); self.cyl(0.08 * s, 0.06 * s, 1.8 * s if kind else 0.5, (x, y, 0), n=6, paint=P('#8a7a60', '#a4947a', 0.7, 0.2))
        if kind == 0: self.lathe([(0.15 * s, 0.3 * s), (0.46 * s, 0.75 * s), (0.4 * s, 1.5 * s), (0.2 * s, 2.3 * s), (0.02, 2.9 * s)], (x, y, 0), 9, L)
        elif kind == 1: [self.ball(q * s, (x, y, z * s), scale=(1, 1, 0.85), paint=L, sub=2, jitter=0.04) for q, z in ((0.5, 0.8), (0.4, 1.5), (0.28, 2.1))]
        else: self.tube([(x + math.cos(t * 1.25) * (0.42 - 0.042 * t) * s, y + math.sin(t * 1.25) * (0.42 - 0.042 * t) * s, (0.35 + t * 0.23) * s) for t in range(9)], [(0.3 - 0.025 * t) * s for t in range(9)], L, n=7)
    def dish(self, x, y, z, r, T, deep=0.9, rail=False):
        """A floating platform: a dish of stone, its keel drawn to a point."""
        self.lathe([(0.03, -deep * r), (r * 0.13, -deep * r * 0.62), (r * 0.2, -deep * r * 0.5), (r * 0.72, -deep * r * 0.2), (r, -0.12), (r, 0.0), (r * 0.94, 0.04)], (x, y, z), 18, T.dome); self.lathe([(r * 0.99, -0.16), (r * 1.05, -0.06), (r * 1.0, 0.08), (r * 0.9, 0.06)], (x, y, z), 18, T.trim); self.disc(r * 0.93, (x, y, z + 0.07), n=18, paint=T.foot)
        if rail:
            for i in range(9): a = i / 9 * math.tau; b = (i + 1) / 9 * math.tau; self.tube([(x + math.cos(a) * r * 0.93, y + math.sin(a) * r * 0.93, z), (x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95, z + 0.75)], 0.045, T.gold, n=4); self.ball(0.08, (x + math.cos(a) * r * 0.95, y + math.sin(a) * r * 0.95, z + 0.8), paint=T.glass, sub=1); self.tube([(x + math.cos(a) * r * 0.94, y + math.sin(a) * r * 0.94, z + 0.62), (x + math.cos((a + b) / 2) * r * 0.94, y + math.sin((a + b) / 2) * r * 0.94, z + 0.4), (x + math.cos(b) * r * 0.94, y + math.sin(b) * r * 0.94, z + 0.62)], 0.03, T.curl, n=4)
    def lantern_top(self, T, x, y, z, r, s=1.0, spike=True):
        """The heads of their towers and pavilions: a ring of short columns under a heavy scalloped ochre dome with red panes in its gables."""
        for i in range(6): a = (i + 0.5) / 6 * math.tau; self.lathe([(0.16 * s, 0), (0.1 * s, 0.8 * s), (0.16 * s, 1.3 * s)], (x + math.cos(a) * r * 0.78, y + math.sin(a) * r * 0.78, z), 6, T.wall)
        self.lathe([(r * 0.8, 1.2 * s), (r * 1.22, 1.38 * s), (r * 1.26, 1.55 * s), (r * 0.95, 2.05 * s), (r * 0.45, 2.45 * s), (0.04, 2.55 * s)], (x, y, z), 12, T.trim, wob=lambda i, q, zz: (q * (1 + 0.05 * (i % 2)), zz + 0.1 * (i % 2) * (q > r)))
        for i in range(6): m = self.mark(); self.prism([(-0.3 * s, 1.5 * s), (0.3 * s, 1.5 * s), (0.22 * s, 2.1 * s), (0, 2.45 * s), (-0.22 * s, 2.1 * s)], -r * 1.08, -r * 0.5, T.trim); self.prism([(-0.16 * s, 1.62 * s), (0.16 * s, 1.62 * s), (0.12 * s, 2.0 * s), (0, 2.2 * s), (-0.12 * s, 2.0 * s)], -r * 1.12, -r * 0.6, T.glass); self.at(m, x, y, z, i * 60)
    def curls(self, x, y, h, r, n=7, z0=0.4, turns=0.55, paint=None, wide=0.09, T=LIVE):
        """Painted scrolls winding up a tower."""
        for j in range(n): a = j / n * math.tau; self.tube([(x + math.cos(a + turns * t) * r(z0 + h * t) , y + math.sin(a + turns * t) * r(z0 + h * t), z0 + h * t) for t in (0, 0.2, 0.4, 0.6, 0.8, 1.0)], [wide * 0.5, wide, wide, wide, wide * 0.7, 0.02], paint or T.curl, n=4)
    def post(self, x, y, h=2.6, turn=0, T=LIVE):
        """A red standard: a turned post, a curled head, a strip of cloth."""
        m = self.mark(); self.cyl(0.14, 0.11, 0.3, (0, 0, 0), n=7, paint=T.trim); self.tube([(0, 0, 0.2), (0, 0, h)], 0.06, T.trim, n=6); self.box((0.72, 0.09, 0.09), (0, 0, h - 0.22), paint=T.gold); self.prism([(-0.3, h - 0.22), (0.3, h - 0.22), (0.3, h * 0.42), (0, h * 0.3), (-0.3, h * 0.42)], -0.09, -0.03, REDD); self.star(0, -0.09, h * 0.66, 0.17, T.gold, 5, 0.04); [self.fin([(q * 0.06, 0, h - 0.1), (q * 0.26, 0, h + 0.15), (q * 0.14, 0, h + 0.5)], [0.14, 0.13, 0.02], [0.08, 0.07, 0.02], REDD) for q in (-1, 1)]; self.at(m, x, y, 0, turn)
    def creeper(self, spots, paint=None):
        """Ivy and weed gathered at a wall's foot and hung on it: x, y, z, how big, how tall."""
        for x, y, z, r, t in spots: self.ball(r, (x, y, z), scale=(1.1, 1.0, t), paint=paint or IVY, sub=2, jitter=r * 0.22)
    def pool(self, x, y, rx, ry, paint, rim, seed=0, n=48):
        """Still water with an uneven shore."""
        def edge(q, i): a = i / n * math.tau; w = q * (1 + 0.06 * math.sin(a * 3 + seed) + 0.035 * math.sin(a * 5 + seed * 2)); return x + math.cos(a) * rx * w, y + math.sin(a) * ry * w
        for q, z, p in ((1.0, 0.04, rim), (0.93, 0.08, paint)): self.mesh([(*edge(q, i), h) for h in (z - 0.3, z) for i in range(n)], [list(range(n))[::-1], list(range(n, 2 * n)), *([i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n))], p)  # (closed, so its face is sure to look up)
    def rubble(self, spots, T):
        for x, y, r in spots: self.rock(r, (x, y, r * 0.3), scale=(1.1, 0.9, 0.7), paint=T.foot, sub=1, rough=0.3)
    def flagged(self, r, x=0, y=0, paint=None, n=18, z=0.05, rim=None):
        self.lathe([(r, 0), (r * 0.985, z + 0.05)], (x, y, 0), n, paint or FOOT)
        if rim: self.basin([(r * 1.02, 0), (r * 1.02, z + 0.1), (r * 0.94, z + 0.1), (r * 0.94, 0)], (x, y, 0), n, rim)
    def tent(self, x, y, s=1.0, turn=0, cloth=None, dark=None, horn=None):
        """A night elf's tall narrow tent: violet cloth over poles drawn to a crescent head."""
        C, D, H = cloth or P('#3a2470', '#553a98', 0.62, 0.25, var='#2e1c5a'), dark or P('#231a3a', '#33284e', 0.7, 0.2), horn or P('#9aa8bc', '#bccade', 0.75, 0.15); m = self.mark()
        self.lathe([(1.15, 0), (0.92, 0.9), (0.7, 1.9), (0.62, 2.4), (0.16, 3.2)], (0, 0, 0), 8, C, turn=0.5, wob=lambda i, r, z: (r * (1.06 if i % 2 else 0.97), z)); self.lathe([(0.8, 1.72), (0.82, 1.86), (0.72, 2.02)], (0, 0, 0), 8, D, turn=0.5); self.prism([(-0.36, 0), (0.36, 0), (0.12, 1.7), (-0.12, 1.7)], -1.12, -0.5, VOID)
        for q in (-1, 1): self.fin([(q * 0.5, -1.08, 0), (q * 0.34, -0.86, 1.0), (q * 0.12, -0.72, 1.8)], [0.3, 0.24, 0.1], [0.1, 0.1, 0.08], D)
        self.tube([(0, 0, 3.0), (0, 0, 3.6)], 0.06, D, n=5); [self.tube(spline([(0, 0, 3.55), (q * 0.3, 0, 3.62), (q * 0.42, 0, 3.95), (q * 0.22, 0, 4.2)], 3), [0.07, 0.08, 0.06, 0.01], H, n=5) for q in (-1, 1)]; self.at(m, x, y, 0, turn, s)

def run(all_, prefix='lm_'):
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]; out, want = args[0], args[1:]
    for n, f in all_.items():
        if not want or n in want: f(prefix + n).export(out)
