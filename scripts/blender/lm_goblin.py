# The goblins' towns (Steve 2026-12-30: "Build goblin style buildings for booty bay, ratchet, K2 etc"), after WoW's pictures and the
# sizes of its own buildings (docs/goblin-towns.md names each one's). Here: the clay domes of Gadgetzan, Everlook's and K3's ice, Area 52's pink
# clay under steel, their walls and plated gates, and what goblins leave about; the planked and plastered ones are in lm_goblin2.py.
# Fronts toward -Y, in metres; a wall is 4 m long, along x.
#
#   python scripts/blender/lm_goblin.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_named2
from lm_named2 import *
from lm_named import OUT, WANT

GSTEEL = P('#566874', '#80929c', 0.62, 0.3, var='#48565f'); GSTEEL_D = P('#343e46', '#4c5860', 0.7, 0.25); GCOPPER = P('#7e4c30', '#a66c46', 0.66, 0.3, var='#644638'); GCOPPER_D = P('#5a3020', '#7a4630', 0.7, 0.25)
GPLANK = P('#9a5a22', '#c07c34', 0.72, 0.35, var='#7c4418', freq=2.2); GPOST_TIMBER = P('#a45c1c', '#cc7c2c', 0.65, 0.35, var='#8a4814', freq=2.0); GROPE = P('#b09058', '#d0b078', 0.75, 0.2); GPLANK_D = P('#6a3e1c', '#865226', 0.72, 0.3)
GBRICK = P('#a4644a', '#bc7c5c', 0.72, 0.3, var='#8c4430', freq=2.4); GNET_IRON = P('#4a4a4e', '#6a6a70', 0.7, 0.25); GBRASS = P('#a87a2c', '#d8a848', 0.7, 0.2); GTANK_PAINT = P('#a03420', '#c04c30', 0.65, 0.3, var='#7c2c20'); GTANK_G = P('#3e6a3c', '#5a8a54', 0.65, 0.3, var='#325432')
CLOTH_R = P('#9c2820', '#be3e30', 0.75, 0.2); CLOTH_B = P('#2e5a94', '#447ab8', 0.75, 0.2); CLOTH_Y = P('#c09028', '#deb044', 0.78, 0.2); CLOTH_G = P('#4a7c34', '#68a048', 0.75, 0.2); CLOTH_P = P('#5c2c74', '#7c4498', 0.72, 0.25); CLOTH_O = P('#a85a20', '#d08038', 0.7, 0.3, var='#8c4418'); CLOTH_PINK = P('#c48c84', '#dcaca0', 0.78, 0.2)
DARKIN = Paint('#1c1412', dark=0.9, blotch=0.05); GFIRE = Paint('#ff9a34', dark=1.0, glow=('#ff7a18', 0.5)); GSPOT = Paint('#fff0b0', dark=1.0, glow=('#ffe080', 0.5)); SNOWW = Paint('#ccd8e8', top='#f4f8ff', dark=0.75, blotch=0.12, smooth=True)

class Clay:
    """What one town's goblins build of."""
    def __init__(self, wall, foot, trim, brim, hem, cap, log, blocks=None, frieze=None, snow=False, patch=GBRICK, mark=GCOPPER): self.wall, self.foot, self.trim, self.brim, self.hem, self.cap, self.log, self.blocks, self.frieze, self.snow, self.patch, self.mark = wall, foot, trim, brim, hem, cap, log, blocks, frieze, snow, patch, mark
SAND_C = Clay(P('#d0b48c', '#e8d2ac', 0.72, 0.25, var='#c0a078'), P('#b4926a', '#cdb088', 0.7, 0.3), P('#c4a47c', '#ddc49c', 0.75, 0.2), CLOTH_O, P('#d8a858', '#ecc478', 0.8, 0.2), GSTEEL, GPOST_TIMBER)
ICE_ST = Stone('#b4c4d4', '#a4b6c8', '#c4d2de', '#dce6ee', '#8a9eb2', '#647a90')
ICE_C = Clay(P('#b0c0d2', '#dbe6f0', 0.7, 0.2, var='#9cb0c6'), P('#98a8bc', '#c8d6e4', 0.7, 0.25), P('#c4d2e0', '#eaf2fa', 0.75, 0.15), CLOTH_P, P('#a884b8', '#c8a8d4', 0.8, 0.2), GSTEEL, GPLANK_D, ICE_ST, P('#5c7288', '#7a90a4', 0.75, 0.2), True)
NETH_C = Clay(P('#a08078', '#c2a498', 0.66, 0.25, var='#8e6e6a'), P('#806664', '#9a807a', 0.66, 0.3), P('#947672', '#b4988e', 0.75, 0.2), GSTEEL, GSTEEL_D, GSTEEL, GCOPPER, patch=P('#94605c', '#ac7870', 0.72, 0.3))

class Gob(Town):
    def around(self, n, at, f, off=0.0, skip=()):
        """The same thing `n` times round a middle, made at its front; `skip`: turns (degrees from the front) left bare."""
        for i in range(n):
            a = off + 360 * i / n
            if any(abs((a - s + 180) % 360 - 180) < w for s, w in skip): continue
            m = self.mark(); f(i); self.group(m, rot=(0, 0, a)); self.group(m, loc=(*at, 0))
    def cakes(self, prof, at, st, n=14, proud=0.05):
        """A round wall or dome of cut blocks, following an outline (radius, height)."""
        self.lathe(prof, at, n * 2, st.joint); spots = []
        for i in range(len(prof) - 1):
            (r0, z0), (r1, z1) = prof[i], prof[i + 1]; m = max(5, round(n * max(r0, r1) / max(r for r, _ in prof))); up = (r0 - r1) / max(0.05, math.hypot(z1 - z0, r0 - r1))
            for j in range(m):
                e = lambda u, r, z: Vector((at[0] + math.sin(u) * r, at[1] - math.cos(u) * r, at[2] + z)); a, b = (j + 0.5 * (i % 2)) / m * math.tau, (j + 1 + 0.5 * (i % 2)) / m * math.tau; c = (a + b) / 2
                spots.append(([e(a, r0, z0), e(b, r0, z0), e(b, r1, z1), e(a, r1, z1)], Vector((math.sin(c), -math.cos(c), up)).normalized(), proud + self.r.uniform(0, 0.05)))
        self._blocks(spots, st.tones)
    def logs_out(self, r, z, n, at, M, L=0.55, th=0.15, tilt=24, skip=((0, 20),), off=0.0):
        """Beam ends poking out of a wall all round, each bound with rope."""
        def one(i):
            t = math.radians(tilt + (i % 3) * 5); d = (0, -math.cos(t), math.sin(t)); p = [(0, -r + 0.25 + d[1] * q, z + d[2] * q) for q in (0, L + 0.2, L + 0.32)]
            self.tube(p, [th, th * 1.08, th * 0.6], M.log, n=6); self.tube([(0, -r + 0.25 + d[1] * q, z + d[2] * q) for q in (L * 0.62, L * 0.62 + 0.11)], th * 1.28, GROPE if M.log is not GCOPPER else GSTEEL_D, n=6)
        self.around(n, at, one, off, skip)
    def gearcap(self, r, h, at, M, teeth=8, drop=0.55):
        """The cog of blued steel bolted over a dome's crown, its teeth bent down the sides, a hatch in its middle."""
        x, y, z = at; self.lathe([(r * 1.0, 0), (r * 0.98, h * 0.3), (r * 0.62, h * 0.8), (r * 0.6, h * 0.8), (r * 0.34, h * 0.92), (r * 0.34, h * 1.25), (0.01, h * 1.35)], at, 16, M.cap)
        up = 0.1 if M.blocks else 0.0
        def tooth(i): self.box((r * 0.42, r * 0.5, 0.12), (0, -r * 1.05, z + h * 0.02 - 0.05 + up), rot=(math.degrees(math.atan(drop)), 0, 0), paint=M.cap); self.ball(0.055, (0, -r * 1.05, z + h * 0.02 + 0.08 + up), paint=GSTEEL_D)
        self.around(teeth, (x, y), tooth, 180 / teeth); self.ring(r * 0.66, z + h * 0.72, 0.07, (x, y), n=14, paint=GSTEEL_D)
    def patches(self, spots, M):
        """Plaster fallen off in patches down to brick: (centre, outward way, size)."""
        for (x, y, z), a, s, lean in spots:
            m = self.mark(); n = 7; q = [(math.cos(i / n * math.tau) * s * self.r.uniform(0.7, 1.15), math.sin(i / n * math.tau) * s * 0.7 * self.r.uniform(0.7, 1.15)) for i in range(n)]; self.prism(q, -0.05, 0.12, M.patch)
            [self.box((s * 0.42, 0.05, s * 0.2), (u * s * 0.45, -0.07, w * s * 0.3 - 0.05), paint=GBRICK if M.patch is not GBRICK else P('#b47858', '#c88c6c', 0.8, 0.2)) for u, w in ((-0.6, 0.6), (0.4, 0.5), (-0.1, -0.3), (0.7, -0.5))]
            self.group(m, rot=(-lean, 0, 0)); self.group(m, rot=(0, 0, a)); self.group(m, loc=(x, y, z))
    def zigzag(self, r, z, n, at, M, h=0.34, skip=((0, 18),)):
        """The painted band of teeth round Everlook's walls."""
        w = math.tau * r / n; self.around(n, at, lambda i: self.prism([(-w * 0.5, z), (w * 0.5, z), (0, z + h)], -r - 0.07, -r + 0.2, M.frieze), 0, skip); self.ring(r + 0.05, z - 0.14, 0.1, at, n=24, paint=M.frieze)
    def zigline(self, w, y, z, n, M, h=0.34):
        """The same along a flat face."""
        [self.prism([(-w / 2 + w * i / n, z), (-w / 2 + w * (i + 1) / n, z), (-w / 2 + w * (i + 0.5) / n, z + h)], y - 0.08, y + 0.2, M.frieze) for i in range(n)]
    def archway(self, y, w, h, M, x=0.0, z=0.0, t=0.26, deep=0.6):
        """A round-headed way in, thick-lipped, dark within."""
        s = w / 2; arc = [(math.cos(math.pi * i / 8), math.sin(math.pi * i / 8)) for i in range(9)]; q = lambda g: [(x - s * g, z), (x + s * g, z)] + [(x + c * s * g, z + h - s + b * s * g) for c, b in arc]
        self.prism(q((s + t) / s), y - 0.18, y + deep, M.trim); self.prism(q(1), y - 0.24, y + deep - 0.1, DARKIN)
    def porch(self, y, M, w=1.15, h=1.9, x=0.0, out=1.15):
        """Their front door: an arch between two tall piers with stepped shoulders and peaked, roped caps, low splayed walls running out."""
        m = self.mark(); H = h + 0.95; self.box((w + 1.0, out, h + 0.5), (0, 0, 0), paint=M.wall, taper=0.94); self.archway(-out / 2, w, h, M, deep=0.5); self.box((w + 1.1, out + 0.06, 0.16), (0, 0, h + 0.42), paint=M.trim)
        for s in (-1, 1):
            X = s * (w / 2 + 0.55); self.box((0.72, out + 0.3, H * 0.62), (X, -0.08, 0), paint=M.wall, taper=0.88); self.box((0.56, 0.62, H * 0.42), (X, -0.22, H * 0.6), paint=M.wall, taper=0.86); self.box((0.68, 0.72, 0.12), (X, -0.22, H * 0.6), paint=M.trim)
            self.cyl(0.36, 0.36, 0.14, (X, -0.22, H * 1.02), n=8, paint=GROPE if M.log is not GCOPPER else GCOPPER_D); self.cyl(0.33, 0.03, 0.62, (X, -0.22, H * 1.02 + 0.13), n=8, paint=M.mark); self.ball(0.07, (X, -0.22, H * 1.02 + 0.76), paint=GSTEEL_D)
            self.loft(4, [(0.42, 0), (0.3, 0.75)], M.foot, (X + s * 0.18, -out / 2 - 0.62)); self.torch_on(X, -out / 2 - 0.12, 1.35)
        self.box((w + 0.5, 0.9, 0.12), (0, -out / 2 - 0.45, 0), paint=M.foot); self.group(m, loc=(x, y, 0)); return m
    def torch_on(self, x, y, z): self.tube([(x, y + 0.06, z - 0.3), (x, y - 0.16, z)], 0.05, GPLANK_D, n=5); self.cyl(0.07, 0.11, 0.14, (x, y - 0.17, z), n=6, paint=GSTEEL_D); self.ball(0.12, (x, y - 0.17, z + 0.22), scale=(1, 1, 1.5), paint=GFIRE, sub=1)
    def drifts(self, spots): self.snow([(x, y, z, r, h) for x, y, z, r, h in spots])
    # ---- the four houses ----
    def dome_a(self, M, r=3.0, at=(0.0, 0.0)):
        """The big low dome (Kl_Tanaris_Goblinbld_A): beam ends all round its waist, a steel cog over its crown, a pillared porch."""
        x, y = at; H = r * 0.86; prof = [(r * 1.0, 0), (r * 1.03, H * 0.2), (r * 0.99, H * 0.4), (r * 0.87, H * 0.63), (r * 0.66, H * 0.83), (r * 0.4, H * 0.96), (r * 0.2, H)]
        self.lathe([(r * 1.1, 0), (r * 1.06, 0.3), (r * 0.98, 0.42)], (x, y, 0), 22, M.foot)
        if M.blocks: self.cakes(prof, (x, y, 0), M.blocks, 15); self.zigzag(r * 1.03, 0.55, 20, at, M)
        else: self.lathe(prof, (x, y, 0), 26, M.wall); self.patches([((x + math.sin(math.radians(a)) * r * q, y - math.cos(math.radians(a)) * r * q, H * z), a, s, l) for a, q, z, s, l in ((52, 0.9, 0.62, 0.5, 48), (-64, 0.99, 0.42, 0.44, 24), (130, 0.88, 0.62, 0.5, 48), (-140, 0.97, 0.45, 0.45, 28), (-28, 0.72, 0.8, 0.36, 62))], M)
        self.logs_out(r * 1.0, H * 0.34, 14, at, M, skip=((0, 24),)); self.gearcap(r * 0.42, 0.36, (x, y, H * 0.93), M); self.porch(y - r * 0.98, M, x=x)
        if M.snow: self.drifts([(x - r * 1.1, y - 0.8, 0, 0.6, 0.35), (x + r * 1.08, y + 0.5, 0, 0.7, 0.35)])
    def block_b(self, M, w=5.4, at=(0.0, 0.0), dome=1.55, h=2.35, porch=True):
        """The square one (Goblinbld_B; the inn): a battered block with a dark flat roof behind its rim, a small dome on it, beams out of every side."""
        x, y = at; W1 = w * 0.84
        if M.blocks: self.batter(w, W1, 0, h, 4, 6, M.blocks, at)
        else: self.loft(4, [(w / R2, 0), (W1 / R2, h)], M.wall, at)
        self.loft(4, [((w + 0.3) / R2, 0), ((w + 0.12) / R2, 0.3)], M.foot, at); self.loft(4, [((W1 + 0.1) / R2, h - 0.12), ((W1 + 0.34) / R2, h + 0.02), ((W1 + 0.3) / R2, h + 0.26)], M.trim, at); self.box((W1 - 0.25, W1 - 0.25, 0.06), (x, y, h + 0.24), paint=M.cap if not M.snow else SNOWW)
        for a in range(4):
            m = self.mark(); d = (w + W1) / 4
            for i, u in enumerate((-0.36, -0.12, 0.12, 0.36)):
                if a == 0 and porch and abs(u) < 0.2: continue
                self.tube([(u * W1, -d + 0.3, h * 0.7), (u * W1, -d - 0.42, h * 0.7 + 0.2 + 0.06 * (i % 2)), (u * W1, -d - 0.54, h * 0.7 + 0.24 + 0.06 * (i % 2))], [0.15, 0.16, 0.09], M.log, n=6); self.tube([(u * W1, -d - 0.12, h * 0.7 + 0.11), (u * W1, -d - 0.23, h * 0.7 + 0.14)], 0.2, GROPE if M.log is not GCOPPER else GSTEEL_D, n=6)
            if M.frieze:
                k2 = self.mark(); self.zigline(W1 * 0.98, 0, 0, 9, M, 0.3); self.box((W1, 0.1, 0.08), (0, -0.04, -0.1), paint=M.frieze); self.group(k2, rot=(-math.degrees(math.atan((w - W1) / 2 / h)), 0, 0)); self.group(k2, loc=(0, -(w / 2 - (w - W1) / 2 * 0.34), h * 0.34))
            elif a: self.patches([((0.24 * w * (1 if a % 2 else -1), -(w / 2 - (w - W1) / 2 * 0.45), h * 0.42), 0, 0.5, 9)], M)
            self.group(m, rot=(0, 0, 90 * a)); self.group(m, loc=(x, y, 0))
        z = h + 0.2; r = dome; p = [(r, 0), (r * 0.98, r * 0.28), (r * 0.8, r * 0.56), (r * 0.5, r * 0.76), (r * 0.25, r * 0.82)]
        self.cakes(p, (x, y, z), M.blocks, 11) if M.blocks else self.lathe(p, (x, y, z), 20, M.wall); self.ring(r * 1.05, z, 0.16, at, n=20, paint=M.trim); self.gearcap(r * 0.5, 0.28, (x, y, z + r * 0.72), M)
        if porch: self.porch(y - w / 2 + 0.12, M, x=x)
        if M.snow: self.drifts([(x - W1 * 0.38, y - W1 * 0.36, h + 0.2, 0.6, 0.35), (x + W1 * 0.38, y + W1 * 0.3, h + 0.2, 0.6, 0.35), (x + w * 0.55, y - 1.0, 0, 0.7, 0.4), (x - w * 0.55, y + 0.8, 0, 0.7, 0.4)])
    def hut_c(self, M, r=1.75, at=(0.0, 0.0), turn=0, door=True):
        """The little round one (Goblinbld_C): a drum on a mounded foot under a wide fringed brim, a dome and cog on that."""
        m = self.mark(); H = r * 1.02 + 0.22
        self.lathe([(r * 1.32, 0), (r * 1.26, r * 0.16), (r * 1.06, r * 0.36), (r * 0.98, r * 0.42)], (0, 0, 0), 20, M.foot if not M.snow else SNOWW)
        if M.blocks: self.cakes([(r * 0.98, r * 0.3), (r * 0.96, r * 0.62), (r * 0.98, H * 1.0)], (0, 0, 0), M.blocks, 9); self.zigzag(r * 0.99, r * 0.58, 15, (0, 0), M, 0.26, ((0, 30),))
        else: self.lathe([(r * 0.99, r * 0.3), (r * 0.94, r * 0.6), (r * 0.98, H * 1.08)], (0, 0, 0), 20, M.wall); self.patches([((math.sin(math.radians(a)) * r * 0.95, -math.cos(math.radians(a)) * r * 0.95, r * 0.66), a, 0.34, 0) for a in (68, -112)], M)
        # (The brim: cloth stitched in gores over a hoop, or blued plates; its hem hanging in tongues.)
        N = 16; wob = lambda i, rr, z: (rr * (1.035 if i % 2 else 0.975), z - (0.07 if i % 2 else 0)); self.lathe([(r * 1.46, H * 0.88), (r * 1.48, H * 0.95), (r * 1.2, H * 1.2), (r * 0.8, H * 1.36), (r * 0.8, H * 1.2), (r * 1.2, H * 1.05)], (0, 0, 0), N * 2, M.brim, wob=wob)
        def tongue(i): self.prism([(-r * 0.27, H * 0.99), (r * 0.27, H * 0.99), (r * 0.22, H * 0.84), (0, H * 0.76), (-r * 0.22, H * 0.84)], -r * 1.53, -r * 1.46, M.hem if i % 2 else M.brim); self.tube([(0, -r * 1.53, H * 0.97), (0, -r * 1.21, H * 1.215), (0, -r * 0.8, H * 1.385)], 0.035, M.hem, n=4)
        self.around(N, (0, 0), tongue, 360 / N / 2); self.ring(r * 0.83, H * 1.31, 0.13, (0, 0), n=20, paint=M.trim)
        p = [(r * 0.8, 0), (r * 0.78, r * 0.2), (r * 0.6, r * 0.43), (r * 0.34, r * 0.57), (r * 0.18, r * 0.6)]; self.cakes(p, (0, 0, H * 1.34), M.blocks, 8, 0.03) if M.blocks else self.lathe(p, (0, 0, H * 1.34), 18, M.wall)
        self.gearcap(r * 0.36, 0.2, (0, 0, H * 1.34 + r * 0.52), M, 7); self.logs_out(r * 1.02, H * 0.66, 9, (0, 0), M, 0.3, 0.1, 12, ((0, 32),), 20)
        if door: self.archway(-r * 1.06, 0.95, 1.5, M, deep=0.5); self.box((1.5, 0.8, 0.14), (0, -r * 1.3, 0), paint=M.foot)
        if M.snow: self.drifts([(r * 1.25, 0.3, 0, 0.5, 0.35)])
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(*at, 0)); return m
    def vault_d(self, M):
        """The bank (Goblinbld_D): a way down between splayed walls under two tall peaked cones, the strongroom's plated back behind."""
        self.box((3.9, 2.9, 1.5), (0, 1.35, 0), paint=M.wall, taper=0.93); self.box((3.5, 2.5, 0.35), (0, 1.35, 1.45), paint=M.wall, taper=0.85)
        for y in (0.45, 1.35, 2.25): self.box((3.95, 0.3, 1.62), (0, y, 0), paint=M.cap, taper=0.93); self.box((3.3, 0.3, 0.12), (0, y, 1.78), paint=M.cap); [self.ball(0.07, (x, y - 0.0, 1.92), paint=GSTEEL_D) for x in (-1.2, -0.4, 0.4, 1.2)]
        self.box((3.5, 1.1, 2.2), (0, -0.4, 0), paint=M.wall, taper=0.92); self.box((3.7, 1.25, 0.18), (0, -0.4, 2.16), paint=M.trim); self.box((2.0, 0.3, 1.75), (0, -1.0, 0), paint=GSTEEL_D); self.box((1.6, 0.34, 1.55), (0, -1.04, 0), paint=DARKIN)
        self.box((0.12, 0.4, 1.55), (0, -1.05, 0), paint=M.cap); [self.box((2.1, 0.12, 0.12), (0, -1.2, z), paint=M.cap) for z in (1.62,)]; [self.ball(0.07, (x, -1.28, 1.68), paint=GBRASS) for x in (-0.8, -0.4, 0, 0.4, 0.8)]
        for s in (-1, 1):
            self.box((0.5, 2.0, 0.95), (s * 1.45, -1.85, 0), paint=M.wall, taper=0.9); self.box((0.6, 2.1, 0.14), (s * 1.45, -1.85, 0.92), paint=M.trim); self.cyl(0.52, 0.46, 0.7, (s * 1.3, -0.4, 2.3), n=10, paint=M.wall); self.ring(0.56, 2.92, 0.14, (s * 1.3, -0.4), n=10, paint=GROPE if M.log is not GCOPPER else GCOPPER_D); self.cyl(0.54, 0.05, 1.35, (s * 1.3, -0.4, 3.05), n=10, paint=M.wall); self.cyl(0.2, 0.02, 0.45, (s * 1.3, -0.4, 4.02), n=10, paint=M.mark); [self.ring(0.52 * (1 - q) + 0.05, 3.05 + 1.35 * q, 0.06, (s * 1.3, -0.4), n=10, paint=GSTEEL_D) for q in (0.3, 0.62)]
            self.torch_on(s * 1.3, -1.02, 1.45)
        for i in range(4): self.box((2.2, 0.42, 0.1 + 0.02 * i), (0, -1.4 - i * 0.42, 0), paint=M.foot if i % 2 else M.trim)
        # (Its sign: a strongbox on a plate.)
        self.box((1.0, 0.1, 0.62), (0, -1.02, 2.4), paint=GPLANK); [self.box((0.14, 0.14, 0.7), (s * 0.5, -1.04, 2.36), paint=GSTEEL) for s in (-1, 1)]; self.box((0.5, 0.08, 0.26), (0, -1.1, 2.52), paint=GBRASS); self.box((0.5, 0.1, 0.1), (0, -1.1, 2.78), paint=GBRASS)
    # ---- their gear ----
    def drum(self, *a, **k): return super().drum(*a, **k)
    def oil(self, x, y, s=0.36, p=GTANK_PAINT, lie=None):
        m = self.mark(); self.lathe([(s, 0), (s * 1.06, 0.03), (s, 0.08), (s, s * 0.85), (s * 1.08, s * 0.92), (s, s), (s, s * 1.75), (s * 1.08, s * 1.83), (s, s * 1.91), (s, s * 2.6), (s * 1.06, s * 2.68), (s * 0.94, s * 2.72), (s * 0.94, s * 2.62)], (0, 0, 0), 14, p); self.cyl(0.07, 0.07, 0.06, (s * 0.5, 0, s * 2.62), n=6, paint=GSTEEL_D); self.box((s * 1.1, 0.05, s * 0.5), (0, -s * 1.0, s * 1.15), paint=CLOTH_Y)
        if lie is not None: self.group(m, rot=(90, 0, 0)); self.group(m, loc=(0, s * 1.3, s)); self.group(m, rot=(0, 0, lie))
        self.group(m, loc=(x, y, 0))
    def cog(self, x, y, z, r, th=0.22, teeth=8, paint=GSTEEL, face=0, spin=0):
        """A gear wheel facing -Y (turned `face`)."""
        m = self.mark(); q = []
        for i in range(teeth):
            for d, rr in ((-0.3, 0.8), (-0.2, 1.0), (0.2, 1.0), (0.3, 0.8)): a = (i + d) / teeth * math.tau + math.radians(spin); q.append((math.cos(a) * r * rr, math.sin(a) * r * rr))
        self.prism(q, -th / 2, th / 2, paint); self.cyl(r * 0.5, r * 0.46, th * 0.5, (0, -th / 2, 0), rot=(90, 0, 0), n=12, paint=GSTEEL_D); self.cyl(r * 0.22, r * 0.18, th * 1.0, (0, -th / 2, 0), rot=(90, 0, 0), n=8, paint=GBRASS); self.group(m, rot=(0, 0, face)); self.group(m, loc=(x, y, z))
    def awning(self, x, y, w, d, h, c, turn=0, hem=GROPE, drop=0.55, sag=0.45):
        """A goblin's tent (Goblintent01 to 07): one sagging cloth tied between leaning branches, guyed down."""
        m = self.mark(); N = 8; g = lambda a, b: Vector((a * w / 2 * (1 - 0.08 * (1 - b * b)), b * d / 2 * (1 - 0.1 * (1 - a * a)), h - drop * (1 - b) / 2 - sag * (1 - a * a) * (1 - 0.35 * b * b) + 0.12 * a)); v = []
        for t in (0, 0.06): v += [g(i / N * 2 - 1, j / N * 2 - 1) + Vector((0, 0, t)) for j in range(N + 1) for i in range(N + 1)]
        M = N + 1; K = M * M; f = [[j * M + i, j * M + i + 1, j * M + M + i + 1, j * M + M + i] for j in range(N) for i in range(N)]; f += [[K + q for q in reversed(z)] for z in f]; rim = list(range(M)) + [j * M + N for j in range(1, M)] + [N * M + i for i in range(N - 1, -1, -1)] + [j * M for j in range(N - 1, 0, -1)]; f += [[a, K + a, K + b, b] for a, b in zip(rim, rim[1:] + rim[:1])]; self.mesh(v, f, c)
        self.tube([g(i / N * 2 - 1, -1) + Vector((0, 0, 0.03)) for i in range(M)], 0.05, hem, n=4); self.tube([g(i / N * 2 - 1, 1) + Vector((0, 0, 0.03)) for i in range(M)], 0.05, hem, n=4); [self.mesh([g(u, v0) + Vector((0, 0, 0.075)) for u, v0 in q], [[0, 1, 2, 3]], hem) for q in ([(-0.3, -0.4), (0.0, -0.45), (0.02, -0.05), (-0.28, 0.0)], [(0.35, 0.2), (0.62, 0.15), (0.6, 0.5), (0.33, 0.55)])]
        for a in (-1, 1):
            for b in (-1, 1): p = g(a, b); self.tube([(p.x * 1.16, p.y * 1.2, 0), (p.x * 1.02, p.y * 1.02, p.z * 0.6), (p.x * 0.99, p.y, p.z + 0.38)], [0.1, 0.08, 0.06], GPLANK_D, n=6); self.tube([(p.x, p.y, p.z - 0.07), (p.x, p.y, p.z + 0.11)], 0.11, GROPE, n=6); self.tube([(p.x, p.y, p.z), (p.x * 1.5, p.y * 1.45, 0.02)], 0.022, GROPE, n=3)
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0))
    def roped(self, x, y, h, r=0.24, lean=(0, 0), z=0.0, bands=(0.35, 0.8)):
        """One of their fat orange piles: rounded over, bound with rope."""
        t = Vector((lean[0], lean[1], h)); p = lambda q: (x + t.x * q, y + t.y * q, z + h * q); self.tube([p(0), p(0.5), p(0.93), p(1)], [r * 1.1, r, r * 0.92, r * 0.5], GPOST_TIMBER, n=9); [self.tube([p(b - 0.07 / h), p(b + 0.07 / h)], r * 1.16, GROPE, n=9) for b in bands]; [self.tube([p(b + 0.1 / h), p(b + 0.15 / h)], r * 1.1, GROPE, n=9) for b in bands]

R2 = math.sqrt(2)
KIND = {'gz': SAND_C, 'ev': ICE_C, 'k3': ICE_C, 'a5': NETH_C}

def dome(p, seed):
    k = Gob(f'lm_pt_{p}dome', seed, SCORCHED); k.dome_a(KIND[p], 3.0, (0, 0.65)); k.oil(2.95, -2.2) if p != 'ev' else k.crate(2.9, -2.3, 0.6, 14); k.barrel(-2.9, -2.2, 0.36); return k
def ginn(p, seed):
    """The inn: the square block; Area 52's with an orange tent at each front corner."""
    k = Gob(f'lm_pt_{p}inn', seed, SCORCHED); k.block_b(KIND[p], 5.4, (0, 0.6))
    if p == 'a5':
        for s in (-1, 1): k.awning(s * 2.75, -2.35, 1.5, 1.3, 1.75, CLOTH_O, s * 12)
    else: k.oil(2.5, -2.65, lie=20); k.crate(-2.4, -2.7, 0.65, 12); k.crate(-3.1, -2.5, 0.5, -14)
    # (A tankard on a bracket for the inn's sign.)
    x = 1.35; k.box((0.1, 0.9, 0.1), (x + 0.12, -2.9, 2.62), paint=GPLANK_D); [k.tube([(x + 0.12, -2.9 - q, 2.62), (x + 0.12, -2.9 - q, 2.4)], 0.02, GSTEEL_D, n=3) for q in (0.05, 0.35)]; k.box((0.08, 0.62, 0.5), (x + 0.12, -3.1, 1.92), paint=GPLANK); k.cyl(0.14, 0.12, 0.3, (x + 0.12, -3.1, 2.0), n=8, paint=GBRASS); return k
def hut(p, seed):
    k = Gob(f'lm_pt_{p}hut', seed, SCORCHED); k.hut_c(KIND[p], 1.8, (0, 0.2)); k.barrel(-2.0, -1.75, 0.34) if p != 'k3' else k.oil(-2.0, -1.8, 0.34, GTANK_G); k.crate(2.0, -1.7, 0.55, 18); return k
def vault(p, seed): k = Gob(f'lm_pt_{p}vault', seed, SCORCHED); k.vault_d(KIND[p]); return k

def gwall(p, seed, post=True):
    """Four metres of the towns' wall: thick clay worn smooth, its foot run out in drips, a post on it under a peaked, roped cap."""
    M = KIND[p]; k = Gob(f'lm_pt_{p}wall' + ('' if post else '2'), seed, SCORCHED); N = 10; prof = [(-0.52, 0), (-0.44, 0.35), (-0.34, 1.0), (-0.3, 1.7), (-0.16, 1.95), (0.16, 1.95), (0.3, 1.7), (0.34, 1.0), (0.44, 0.35), (0.52, 0)]
    v, f = [], []
    for i in range(N + 1):
        x = -2.0 + 4.0 * i / N; e = 0 if i in (0, N) else 1
        for y, z in prof: v.append((x, y * (1 + e * k.r.uniform(-0.05, 0.16) * (1 if z < 0.5 else 0.5)), z + (e * 0.07 * math.sin(i * 1.9) if z > 1.5 else 0)))
    m = len(prof)
    for i in range(N): f += [[i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1] for j in range(m - 1)]
    f += [[j for j in range(m)][::-1], [N * m + j for j in range(m)]]; k.mesh(v, f, M.wall)
    if post: k.lathe([(0.66, 0), (0.6, 0.4), (0.5, 1.4), (0.42, 2.25), (0.36, 2.35)], (0, 0, 0), 10, M.wall); k.lathe([(0.4, 0), (0.44, 0.07), (0.4, 0.14), (0.44, 0.21), (0.4, 0.28)], (0, 0, 2.3), 10, GROPE if p != 'a5' else GCOPPER); k.lathe([(0.46, 0), (0.4, 0.2), (0.2, 0.42), (0.1, 0.52), (0.1, 0.62), (0.01, 0.68)], (0, 0, 2.56), 10, M.mark if p != 'k3' else M.frieze)
    for x, s in ((-1.4, -1), (1.1, -1), (-0.9, 1), (1.5, 1)): k.loft(5, [(0.34, 0), (0.24, 0.35), (0.06, 0.8)], M.foot, (x, s * 0.4))
    if M.snow: k.box((4.0, 0.5, 0.16), (0, 0, 1.9), paint=SNOWW, bevel=0.07); k.drifts([(-1.5, 0, 1.96, 0.35, 0.3), (1.3, 0, 1.96, 0.4, 0.3), (-1.2, -0.5, 0, 0.55, 0.35), (1.6, 0.5, 0, 0.5, 0.35), *([(0, 0, 3.05, 0.22, 0.5)] if post else [])])
    elif not post: k.patches([((-0.4, -0.4, 1.05), 0, 0.34, 6), ((0.7, 0.4, 0.9), 180, 0.36, 6)], M)
    return k
def ggate(p, seed):
    """The gate (Tanarisgoblinwallgatebig): two fat clay posts, a roped log across them, and hung from it two leaning blued plates, jagged on the
    inside, set with rusted planks."""
    M = KIND[p]; k = Gob(f'lm_pt_{p}gate', seed, SCORCHED)
    for s in (-1, 1):
        k.lathe([(1.02, 0), (0.92, 0.5), (0.8, 2.0), (0.7, 3.3), (0.5, 3.7), (0.2, 3.85)], (s * 2.95, 0, 0), 12, M.wall); k.box((1.5, 0.85, 1.85), (s * 3.75, 0, 0), paint=M.wall, taper=0.85); k.patches([((s * 2.95, -0.86, 1.3), 0, 0.42, 8)], M) if not M.snow else k.drifts([(s * 2.95, 0, 3.7, 0.5, 0.3), (s * 3.6, 0, 1.8, 0.5, 0.3), (s * 3.3, -0.9, 0, 0.6, 0.4)])
        # (The plate, hung aslant.)
        m = k.mark(); out = [(-0.75, 0), (0.45, 0), (0.62, 0.5), (0.4, 0.8), (0.66, 1.25), (0.42, 1.6), (0.7, 2.1), (0.45, 2.5), (0.66, 2.95), (0.35, 3.5), (-0.75, 3.5)]; k.prism([(-s * a, b) for a, b in out][::s], -0.12, 0.12, M.cap)
        for z in (0.35, 1.35, 2.35): k.box((0.82, 0.34, 0.78), (s * 0.12, 0, z), paint=GCOPPER_D); [k.box((0.8, 0.4, 0.2), (s * 0.12, 0, z + 0.04 + 0.25 * i), rot=(0, k.r.uniform(-4, 4), 0), paint=GCOPPER if i % 2 else GPLANK) for i in range(3)]
        [k.ball(0.075, (s * a, y, z), paint=GSTEEL_D) for y in (-0.13, 0.13) for a, z in ((0.65, 0.15), (0.65, 1.2), (0.65, 2.2), (0.65, 3.3), (-0.3, 0.18), (-0.32, 1.2), (-0.3, 3.3))]; k.group(m, rot=(0, s * -24, 0)); k.group(m, loc=(s * 2.4, -0.62, 0.12))
        k.torch_on(s * 3.0, -0.95, 1.7)
    k.tube([(-4.3, 0, 3.95), (-4.0, 0, 3.95), (0, 0, 3.86), (4.0, 0, 4.02), (4.35, 0, 4.03)], [0.12, 0.3, 0.34, 0.3, 0.12], GPOST_TIMBER, n=8); [k.tube([(x - 0.12, 0, 3.92), (x + 0.12, 0, 3.92)], 0.4, GROPE, n=8) for x in (-2.95, -0.8, 0.8, 2.95)]; [k.tube([(x, -0.62, 3.2), (x, -0.4, 3.75), (x, 0, 4.25)], 0.05, GSTEEL_D, n=4) for x in (-0.8, 0.8)]
    if M.snow: [k.tube([(a, 0, 4.06), ((a + b) / 2, 0, 4.09), (b, 0, 4.09)], [0.12, 0.27, 0.12], SNOWW, n=8) for a, b in ((-2.7, -1.4), (-1.0, 1.0), (1.4, 2.7))]; k.icicles((-2.4, -0.25, 3.66), (2.4, -0.25, 3.72), 9, 0.4)
    return k

def cage():
    """Gadgetzan's cage, the Thunderdrome: a ring of stout orange posts and rails strung with iron net, more of it domed overhead on five
    broad ribs, a spike where they meet."""
    k = Gob('lm_pt_gzcage', 1221, SCORCHED); R = 3.55; Y = 0.3; H = 1.75; T = 1.35; n = 10; pt = lambda a, r, z: (math.sin(a) * r, Y - math.cos(a) * r, z)
    for i in range(n):
        a, b = (i - 0.5) / n * math.tau, (i + 0.5) / n * math.tau; m = k.mark(); k.box((0.36, 0.36, H + 0.6), (0, -R, 0), paint=GPOST_TIMBER, taper=0.92); k.box((0.44, 0.44, 0.16), (0, -R, H - 0.2), paint=GSTEEL_D); k.box((0.42, 0.42, 0.14), (0, -R, 0.25), paint=GSTEEL_D); k.cyl(0.2, 0.05, 0.16, (0, -R, H + 0.6), n=6, paint=GPOST_TIMBER); k.group(m, rot=(0, 0, math.degrees(a))); k.group(m, loc=(0, Y, 0))
        zs = (0.28, H) if i else (H,)
        for z in zs: k.tube([pt(a, R, z), pt(b, R, z)], 0.13, GPOST_TIMBER, n=4)
        if i:
            for z in (0.55, 0.82, 1.1, 1.38): k.tube([Vector(pt(a, R, z)).lerp(Vector(pt(b, R, z)), q) + Vector((0, 0, k.r.uniform(-0.07, 0.07))) for q in (0, 0.33, 0.66, 1)], 0.045, GNET_IRON, n=3, cap=False)
            for q in range(1, 8): p0, p1 = Vector(pt(a, R, 0.3)).lerp(Vector(pt(b, R, 0.3)), q / 8), Vector(pt(a, R, H)).lerp(Vector(pt(b, R, H)), q / 8); k.tube([p0, p1], 0.045, GNET_IRON, n=3, cap=False)
    dz = lambda r: H + T * (1 - (r / R) ** 2)
    for r in (3.05, 2.6, 2.15, 1.7, 1.25, 0.8, 0.4): N = max(8, round(r * 7)); k.tube([pt(j / N * math.tau, r, dz(r) + k.r.uniform(-0.06, 0.04)) for j in range(N + 1)], 0.045, GNET_IRON, n=3, cap=False)
    for j in range(40):
        a = (j + 0.5) / 40 * math.tau; k.tube([pt(a, r, dz(r)) for r in ((3.5, 2.6, 1.7, 0.8) if j % 2 else (3.5, 2.6, 1.9))], 0.042, GNET_IRON, n=3, cap=False)
    for i in range(5): a = (i + 0.5) / 5 * math.tau; m = k.mark(); [k.tube([(0, -r0, dz(r0) + 0.05), (0, -r1, dz(r1) + 0.05)], 0.17, GPOST_TIMBER, n=4) for r0, r1 in ((3.5, 2.7), (2.7, 1.85), (1.85, 0.95), (0.95, 0.0))]; [k.box((0.42, 0.2, 0.12), (0, -r, dz(r) + 0.14), paint=GSTEEL_D) for r in (2.7, 1.85, 0.95)]; k.tube([(0, -2.75, dz(2.75)), (0, -2.8, dz(2.75) + 0.45), (0, -2.9, dz(2.75) + 0.95)], [0.12, 0.07, 0.01], GCOPPER_D, n=5); k.group(m, rot=(0, 0, math.degrees(a))); k.group(m, loc=(0, Y, 0))
    k.cyl(0.42, 0.34, 0.22, (0, Y, dz(0)), n=8, paint=GSTEEL_D); k.tube([(0, Y, dz(0)), (0, Y, dz(0) + 0.8), (0, Y, dz(0) + 1.5)], [0.14, 0.08, 0.01], GCOPPER_D, n=6)
    k.crate(2.6, -3.4, 0.6, 20); k.crate(3.2, -2.9, 0.5, -8); return k

def wrenchwork():
    """Gadgetzan's great machine: a steel arch full of gears on riveted legs, a spanner as long as a house laid over it, its red pennant behind."""
    k = Gob('lm_pt_gzwrench', 1222, SCORCHED)
    for s in (-1, 1):
        k.box((0.8, 1.15, 0.3), (s * 1.15, 0.1, 0), paint=GSTEEL_D); k.box((0.62, 0.95, 1.9), (s * 1.12, 0.1, 0.25), paint=GSTEEL, taper=0.88); [k.box((0.7, 1.02, 0.14), (s * 1.12, 0.1, z), paint=GSTEEL_D) for z in (0.75, 1.5)]; [k.ball(0.06, (s * 1.12 + q, -0.42, z), paint=GBRASS) for q in (-0.2, 0.2) for z in (0.82, 1.57)]
        k.tube([(s * 1.35, -0.45, 0.35), (s * 1.6, -0.5, 1.2), (s * 1.3, -0.35, 2.2)], 0.09, GCOPPER, n=6)
    arc = [(math.cos(math.radians(a)) * r, 2.0 + math.sin(math.radians(a)) * r) for r, q in ((1.65, range(0, 181, 15)), (0.75, range(180, -1, -20))) for a in q]; k.prism(arc, -0.45, 0.65, GSTEEL); k.prism([(x * 1.05, 2.0 + (z - 2.0) * 1.05) for x, z in arc[:13]] + [(x * 0.94, 2.0 + (z - 2.0) * 0.94) for x, z in reversed(arc[:13])], -0.55, 0.75, GSTEEL_D)
    k.box((1.9, 0.8, 0.5), (0, 0.1, 1.9), paint=GSTEEL_D); k.cog(-0.55, -0.62, 2.75, 0.62, spin=10); k.cog(0.42, -0.66, 3.05, 0.5, teeth=7, paint=GCOPPER, spin=4); k.cog(0.62, -0.6, 2.2, 0.36, teeth=7, paint=GBRASS, spin=12); k.box((0.7, 0.12, 0.5), (0, -0.5, 1.9), paint=GCOPPER); [k.box((0.62, 0.16, 0.05), (0, -0.52, 1.97 + 0.1 * i), paint=GSTEEL_D) for i in range(4)]
    # (The spanner: open jaws at one end, a ring at the other, holes down its shank.)
    m = k.mark(); k.box((0.74, 0.36, 3.3), (0, 0, -1.6), paint=GSTEEL, bevel=0.05); k.box((0.42, 0.44, 2.7), (0, 0, -1.3), paint=GSTEEL_D); [k.cyl(0.13, 0.13, 0.5, (0, 0.25, -1.0 + 0.5 * i), rot=(90, 0, 0), n=8, paint=GBRASS) for i in range(5)]
    jaw = [(-0.38, 1.5), (0.38, 1.5), (0.86, 1.95), (0.95, 2.5), (0.72, 3.0), (0.4, 2.95), (0.42, 2.45), (0.14, 2.2), (-0.14, 2.2), (-0.42, 2.45), (-0.4, 2.95), (-0.72, 3.0), (-0.95, 2.5), (-0.86, 1.95)]; k.prism(jaw[::-1], -0.26, 0.26, GSTEEL); ring = [(math.cos(i / 6 * math.tau) * 0.85, -2.1 + math.sin(i / 6 * math.tau) * 0.85) for i in range(6)]; k.prism(ring, -0.26, 0.26, GSTEEL); k.cyl(0.42, 0.42, 0.6, (0, 0.3, -2.1), rot=(90, 0, 0), n=6, paint=DARKIN)
    k.group(m, rot=(0, 62, 0)); k.group(m, loc=(0.1, 0.3, 3.85))
    k.tube([(-1.0, 0.75, 1.8), (-1.45, 0.8, 3.6), (-1.85, 0.8, 4.9)], [0.12, 0.1, 0.07], GPLANK_D, n=6); k.prism([(-1.8, 4.9), (-1.5, 3.9), (-2.7, 3.6), (-2.5, 4.1), (-3.0, 4.5)], 0.74, 0.82, CLOTH_R)
    k.cyl(0.15, 0.2, 1.0, (0.7, 0.6, 3.3), n=8, paint=GCOPPER); k.cyl(0.24, 0.2, 0.14, (0.7, 0.6, 4.25), n=8, paint=GSTEEL_D); k.oil(-2.0, -0.6, 0.3); return k

def observatory():
    """Everlook's great house (Kl_Goblin_Ice_Observatory): the square block banded with teeth, a big dome of cut ice in a steel ring on it, a round hut
    at each front corner, and a jointed pipe reared up behind to a six-sided copper horn."""
    M = ICE_C; k = Gob('lm_pt_evobs', 1223, SCORCHED); k.block_b(M, 5.2, (0, 1.2), dome=1.0, h=2.2); r = 2.05; z = 2.4
    k.cakes([(r, 0), (r * 1.0, r * 0.26), (r * 0.92, r * 0.5), (r * 0.74, r * 0.72), (r * 0.48, r * 0.88), (r * 0.24, r * 0.94)], (0, 1.2, z), M.blocks, 11); k.ring(r * 1.06, z, 0.3, (0, 1.2), n=24, paint=GSTEEL); k.around(12, (0, 1.2), lambda i: k.ball(0.07, (0, -r * 1.07, z + 0.16), paint=GSTEEL_D)); k.gearcap(r * 0.46, 0.36, (0, 1.2, z + r * 0.84), M)
    k.box((0.8, 0.4, 0.6), (0.9, -0.55, z + 0.35), paint=GSTEEL); k.box((0.56, 0.46, 0.36), (0.9, -0.57, z + 0.46), paint=DARKIN)
    for s in (-1, 1): k.hut_c(M, 1.25, (s * 2.75, -1.35), door=False)
    p = [(-1.7, 2.7, 2.2), (-1.9, 2.8, 3.6), (-2.25, 2.7, 4.7), (-1.75, 2.35, 5.9), (-1.2, 1.7, 6.7)]; k.tube(p[:3], [0.5, 0.46, 0.42], GCOPPER, n=10); k.tube(p[2:], [0.4, 0.38, 0.44], GSTEEL, n=10)
    for i, rr in ((1, 0.56), (2, 0.6), (3, 0.55)): k.ball(rr, p[i], paint=GCOPPER_D if i != 2 else GSTEEL_D, sub=2)
    # (The horn: flat-sided, flaring, its mouth turned out over the front.)
    m = k.mark(); k.lathe([(0.45, 0), (0.55, 0.35), (1.05, 1.5), (1.2, 1.62), (1.2, 1.85), (1.04, 1.85), (0.6, 0.95), (0.02, 0.9)], (0, 0, 0), 6, GCOPPER); k.hoop(1.16, 1.84, 0.1, n=6, paint=GCOPPER_D); [k.tube([(math.cos(a) * 0.58, math.sin(a) * 0.58, 0.35), (math.cos(a) * 1.1, math.sin(a) * 1.1, 1.55)], 0.05, GCOPPER_D, n=4) for a in (i / 6 * math.tau for i in range(6))]; k.ball(0.32, (0, 0, 1.05), paint=GSPOT, sub=2); k.group(m, rot=(58, 0, 0)); k.group(m, rot=(0, 0, 25)); k.group(m, loc=p[-1])
    return k

def bottlehut():
    """K3's hut with the smoke-stack: a purple-brimmed round house of ice, and out of its crown a green-black flue shaped like a bottle with a
    yellow band and a skull on it."""
    M = ICE_C; k = Gob('lm_pt_k3stack', 1224, SCORCHED); k.hut_c(M, 2.25, (0, 0.2)); z = 4.1; FL = P('#2c4640', '#446a5e', 0.65, 0.25); k.lathe([(0.78, 0), (0.7, 0.18), (0.6, 0.22), (0.6, 0.7), (0.7, 0.78), (0.72, 1.6), (0.62, 1.7), (0.6, 1.95), (0.36, 2.2), (0.33, 2.6), (0.44, 2.66), (0.44, 2.85), (0.3, 2.85), (0.28, 2.6)], (0, 0.2, z), 14, FL); k.lathe([(0.735, 0.0), (0.76, 0.05), (0.78, 0.72), (0.735, 0.78)], (0, 0.2, z + 0.82), 14, CLOTH_Y)
    [k.ring(0.74, z + q, 0.08, (0, 0.2), n=14, paint=GSTEEL_D) for q in (0.74, 1.62)]; Y = 0.2 - 0.79; k.ball(0.2, (0, Y + 0.03, z + 1.3), scale=(1.1, 0.35, 0.95), paint=DARKIN, sub=2); k.box((0.22, 0.09, 0.14), (0, Y - 0.02, z + 1.05), paint=DARKIN); [k.ball(0.055, (s * 0.08, Y - 0.07, z + 1.28), paint=CLOTH_Y, sub=1) for s in (-1, 1)]; [k.box((0.62, 0.06, 0.07), (0, Y - 0.0, z + 0.98), rot=(0, s * 28, 0), paint=DARKIN) for s in (-1, 1)]
    k.barrel(-2.6, -1.8, 0.36); k.oil(2.5, -1.9, 0.34, GTANK_G); k.crate(2.9, -1.1, 0.5, 12); return k

def grocket():
    """Area 52's rocket: tall and silver, banded, a long pointed shroud, four spread feet with round pads, a little scaffold beside it."""
    k = Gob('lm_pt_a5rocket', 1225, SCORCHED); S = P('#8a98aa', '#c0ccd8', 0.6, 0.25, var='#748498'); Y = 0.2; k.cyl(2.5, 2.6, 0.16, (0, Y, 0), n=20, paint=GSTEEL_D); k.ring(2.35, 0.16, 0.05, (0, Y), n=20, paint=GSTEEL); k.around(8, (0, Y), lambda i: k.box((0.5, 0.3, 0.02), (0, -2.12, 0.21), paint=CLOTH_Y if i % 2 else GSTEEL_D))
    k.lathe([(0.55, 0.5), (0.85, 0.75), (0.7, 1.15), (0.9, 1.3), (1.0, 1.9), (0.86, 2.0), (0.86, 3.6), (1.0, 3.7), (1.0, 3.95), (0.9, 4.05), (0.9, 4.7), (1.02, 4.8), (0.98, 5.7), (0.75, 6.6), (0.4, 7.4), (0.12, 7.95), (0.1, 8.05)], (0, Y, 0), 18, S); k.lathe([(0.7, 0.36), (0.84, 0.36), (0.72, 0.75)], (0, Y, 0), 14, GCOPPER_D)
    [k.lathe([(r, 0), (r + 0.05, 0.06), (r, 0.14)], (0, Y, z), 18, p) for r, z, p in ((0.9, 2.05, GCOPPER), (0.9, 3.45, GCOPPER), (0.94, 4.6, GSTEEL_D), (0.84, 6.25, GSTEEL_D), (1.0, 5.55, GCOPPER))]; k.tube([(0, Y, 7.95), (0, Y, 8.7)], [0.07, 0.03], GSTEEL_D, n=5); k.ball(0.15, (0, Y, 8.8), paint=GSPOT, sub=2)
    k.cyl(0.36, 0.36, 0.2, (0, Y - 0.8, 4.35), rot=(90, 0, 0), n=12, paint=GCOPPER); k.cyl(0.25, 0.25, 0.26, (0, Y - 0.8, 4.35), rot=(90, 0, 0), n=12, paint=GSPOT); k.prism([(-0.36, 2.15), (0.36, 2.15), (0.36, 3.1), (0, 3.35), (-0.36, 3.1)], Y - 0.98, Y - 0.6, GSTEEL_D); k.box((0.08, 0.1, 0.8), (0, Y - 1.0, 2.25), paint=GCOPPER); [k.box((0.62, 0.05, 0.16), (0, Y - 0.92, 1.45), paint=CLOTH_R)]
    def leg(i): k.fin([(0, -0.85, 2.3), (0, -1.25, 1.75), (0, -1.7, 0.95), (0, -1.95, 0.3)], [1.0, 0.95, 0.7, 0.4], [0.2] * 4, S, side=(0, 1, 0)); k.tube([(0, -0.95, 2.75), (0, -1.6, 1.7), (0, -2.05, 0.6)], [0.09, 0.1, 0.1], GSTEEL_D, n=5); k.lathe([(0.42, 0), (0.42, 0.12), (0.2, 0.24), (0.14, 0.4)], (0, -2.0, 0.14), 10, GSTEEL); k.ball(0.13, (0, -2.0, 0.62), paint=GCOPPER, sub=1)
    k.around(4, (0, Y), leg, 45); X = 1.75
    for a in (-1, 1):
        for b in (-1, 1): k.box((0.12, 0.12, 3.6), (X + a * 0.42, Y + 0.1 + b * 0.42, 0.1), paint=GPLANK_D)
    for z in (1.3, 2.6, 3.6): k.box((1.1, 1.1, 0.09), (X, Y + 0.1, z), paint=GPLANK)
    for i, z in enumerate((0.15, 1.35, 2.65)): k.tube([(X - 0.42, Y - 0.34, z), (X + 0.42, Y - 0.34, z + 1.1)][::1 if i % 2 else -1], 0.05, GPLANK_D, n=4)
    k.box((0.9, 0.6, 0.07), (X - 0.75, Y + 0.1, 2.62), paint=GPLANK); k.oil(-1.9, -2.1, 0.32); k.oil(-2.4, -1.5, 0.32, lie=70); return k

def tent(name, c, seed, hem, goods):
    """The market: a sagging cloth on branches over a plank counter."""
    k = Gob(f'lm_pt_{name}', seed, SCORCHED); k.awning(0, 0, 3.6, 2.6, 2.65, c, 0, hem); k.awning(2.55, 0.85, 1.7, 1.5, 2.1, CLOTH_G if c is not CLOTH_G else CLOTH_Y, -16, GROPE); m = k.mark(); [k.box((0.5, 0.6, 0.72), (x, 0, 0), paint=GPLANK_D) for x in (-0.95, 0.95)]; [k.box((2.7, 0.24, 0.09), (0, -0.28 + 0.27 * i, 0.72), rot=(0, 0, k.r.uniform(-1.5, 1.5)), paint=GPLANK if i % 2 else GPLANK_D) for i in range(3)]
    k.pots([(-0.9, 0.05, 0.13)]); k.cog(0.0, 0.0, 0.98, 0.18, 0.08, paint=GBRASS); k.lathe([(0.12, 0), (0.13, 0.22), (0.05, 0.32), (0.05, 0.42)], (0.45, 0, 0.8), 8, P('#3a7a4a', '#5aa468', 0.8, 0.2)); k.lathe([(0.1, 0), (0.11, 0.16), (0.05, 0.24), (0.05, 0.34)], (0.75, 0.1, 0.8), 8, CLOTH_R); k.box((0.34, 0.26, 0.2), (1.05, 0, 0.8), rot=(0, 0, 14), paint=GSTEEL); k.group(m, loc=(0, -0.65, 0))
    k.crate(-1.3, 0.75, 0.7, 10); k.crate(-0.6, 0.95, 0.5, -12); goods(k); k.oil(1.0, 0.8, 0.32); return k

def gtower(p, seed):
    """Their water tower: a hooped wooden tank with a peaked lid on cross-braced legs, a ladder, a pipe down."""
    k = Gob(f'lm_pt_{p}', seed, SCORCHED); H = 2.9
    for a in (-1, 1):
        for b in (-1, 1): k.tube([(a * 1.15, b * 1.15, 0), (a * 0.72, b * 0.72, H)], 0.13, GPLANK_D, n=5); k.box((0.42, 0.42, 0.16), (a * 1.15, b * 1.15, 0), paint=GSTEEL_D)
    def side(i): k.tube([(-1.02, -1.02, 0.7), (0.82, -0.82, 2.2)], 0.06, GPLANK_D, n=4); k.tube([(1.02, -1.02, 0.7), (-0.82, -0.82, 2.2)], 0.06, GPLANK_D, n=4); k.box((1.9, 0.12, 0.14), (0, -0.9, 1.5), paint=GPLANK)
    k.around(4, (0, 0), side); k.box((2.1, 2.1, 0.14), (0, 0, H - 0.04), paint=GPLANK); k.lathe([(1.0, 0), (1.06, 0.7), (1.0, 1.45)], (0, 0, H + 0.1), 14, GPLANK); [k.ring(1.09, H + z, 0.09, n=14, paint=GSTEEL_D) for z in (0.22, 0.78, 1.32)]; k.around(14, (0, 0), lambda i: k.box((0.05, 0.05, 1.42), (0, -1.05, H + 0.12), paint=GPLANK_D)); k.lathe([(1.25, 0), (1.28, 0.06), (0.65, 0.5), (0.1, 0.85), (0.1, 1.05), (0.01, 1.1)], (0, 0, H + 1.52), 12, GCOPPER); k.around(6, (0, 0), lambda i: k.tube([(0, -1.26, H + 1.58), (0, -0.66, H + 2.05), (0, -0.12, H + 2.4)], 0.05, GCOPPER_D, n=4))
    k.tube([(0.5, -1.0, H + 0.4), (0.5, -1.3, H + 0.3), (0.5, -1.32, 0.9)], 0.08, GCOPPER, n=6); k.cyl(0.14, 0.14, 0.06, (0.5, -1.4, 1.2), rot=(90, 0, 0), n=8, paint=CLOTH_R); [k.box((0.07, 0.07, H + 0.6), (x, -1.18, 0), rot=(-5, 0, 0), paint=GPLANK_D) for x in (-0.75, -0.35)]; [k.box((0.44, 0.07, 0.06), (-0.55, -1.2 + 0.03 * i, 0.35 + 0.36 * i), paint=GPLANK_D) for i in range(8)]
    if p == 'gobtanksnow': k.drifts([(0.2, 0.1, H + 2.1, 0.75, 0.2), (-0.5, -0.4, H + 1.85, 0.5, 0.25)]); k.icicles((-1.0, -1.05, H + 1.55), (1.0, -1.05, H + 1.55), 7, 0.35)
    return k

def machine():
    """The tanks and boiler goblins leave running about their camps (Goblinmachinery): two tall barrels piped to a block with a hood and flue."""
    k = Gob('lm_pt_gobmachine', 1230, SCORCHED)
    for x in (-1.15, -0.35): k.lathe([(0.38, 0), (0.4, 0.1), (0.4, 1.45), (0.3, 1.65), (0.1, 1.72)], (x, 0.25, 0), 12, GTANK_G if x < -0.5 else GTANK_PAINT); [k.ring(0.42, z, 0.08, (x, 0.25), n=12, paint=GBRASS) for z in (0.3, 1.2)]; k.cyl(0.13, 0.13, 0.05, (x, -0.18, 0.85), rot=(90, 0, 0), n=8, paint=GSPOT)
    k.tube([(-1.15, 0.25, 1.6), (-1.1, 0.25, 2.05), (-0.4, 0.25, 2.1), (-0.35, 0.25, 1.65)], 0.09, GCOPPER, n=7); k.tube([(-0.35, 0.25, 0.9), (0.3, 0.25, 0.95)], 0.11, GCOPPER, n=7); k.box((1.15, 1.0, 0.95), (0.85, 0.15, 0), paint=GSTEEL, bevel=0.05); k.box((1.25, 1.1, 0.14), (0.85, 0.15, 0.9), paint=GSTEEL_D); k.box((0.6, 0.12, 0.45), (0.85, -0.36, 0.2), paint=GSTEEL_D); k.box((0.42, 0.14, 0.28), (0.85, -0.38, 0.28), paint=GFIRE); [k.box((0.04, 0.17, 0.3), (0.85 + q, -0.39, 0.27), paint=GSTEEL_D) for q in (-0.1, 0.1)]
    k.loft(4, [(0.72, 1.35), (0.25, 1.85)], GCOPPER, (0.85, 0.2)); [k.box((0.07, 0.07, 0.45), (0.85 + a * 0.45, 0.2 + b * 0.45, 1.0), paint=GSTEEL_D) for a in (-1, 1) for b in (-1, 1)]; k.tube([(0.85, 0.2, 1.8), (0.85, 0.2, 2.3), (1.05, 0.2, 2.6)], 0.14, GSTEEL_D, n=7); k.cog(1.45, 0.1, 0.55, 0.3, 0.1, face=90, paint=GBRASS); return k
def cans():
    k = Gob('lm_pt_gobcans', 1231, SCORCHED); k.oil(-0.35, 0.15); k.oil(0.42, 0.25, 0.34, GTANK_G); k.oil(0.15, -0.75, 0.32, lie=62); return k
def goods():
    k = Gob('lm_pt_gobcrates', 1232, SCORCHED); k.crate(-0.45, 0.1, 0.85, 8); k.crate(0.45, 0.25, 0.7, -10); m = k.mark(); k.crate(0, 0, 0.5, 24); k.group(m, loc=(-0.35, 0.1, 0.86)); k.barrel(0.35, -0.6, 0.33); k.cog(-0.75, -0.55, 0.4, 0.38, 0.12, face=-20); k.box((0.12, 0.12, 0.9), (0.85, -0.3, 0), rot=(0, 18, 0), paint=GSTEEL); return k
def flagpost():
    """What stands by their ways in: a roped post, a lantern hung off it, the cartel's coin on a rag."""
    k = Gob('lm_pt_gobflag', 1233, SCORCHED); k.roped(0, 0, 2.7, 0.17, (0.12, 0), bands=(0.3, 0.72)); k.tube([(0.02, 0, 2.3), (0.55, 0, 2.62), (0.95, 0, 2.6)], 0.06, GPLANK_D, n=5); k.tube([(0.85, 0, 2.6), (0.85, 0, 2.3)], 0.02, GSTEEL_D, n=3); k.box((0.26, 0.26, 0.34), (0.85, 0, 1.95), paint=GSPOT); k.box((0.34, 0.34, 0.06), (0.85, 0, 1.9), paint=GSTEEL_D); k.cyl(0.26, 0.04, 0.2, (0.85, 0, 2.28), n=4, rot=(0, 0, 45), paint=GSTEEL_D); [k.box((0.04, 0.04, 0.36), (0.85 + a * 0.13, b * 0.13, 1.93), paint=GSTEEL_D) for a in (-1, 1) for b in (-1, 1)]
    k.prism([(-0.05, 2.25), (-0.75, 2.15), (-0.72, 1.3), (-0.5, 1.12), (-0.3, 1.32), (-0.08, 1.15)], -0.06, -0.02, CLOTH_R); k.cyl(0.21, 0.21, 0.05, (-0.42, -0.06, 1.75), rot=(90, 0, 0), n=12, paint=GBRASS); k.cyl(0.13, 0.13, 0.07, (-0.42, -0.06, 1.75), rot=(90, 0, 0), n=10, paint=CLOTH_Y); return k
def spotlight():
    """K3's searchlight: a copper drum of light tipped up on a tripod."""
    k = Gob('lm_pt_gobspot', 1234, SCORCHED); [k.tube([(math.cos(a) * 0.55, math.sin(a) * 0.55, 0), (0, 0, 1.15)], 0.07, GPLANK_D, n=5) for a in (0.5, 2.6, 4.7)]; k.box((0.3, 0.3, 0.25), (0, 0, 1.05), paint=GSTEEL_D); m = k.mark(); k.lathe([(0.2, -0.45), (0.4, -0.3), (0.45, 0.25), (0.52, 0.3), (0.5, 0.4), (0.42, 0.4)], (0, 0, 0), 14, GCOPPER); k.cyl(0.41, 0.41, 0.05, (0, 0, 0.38), n=14, paint=GSPOT); [k.ring(0.45, z, 0.05, n=14, paint=GSTEEL_D) for z in (-0.15, 0.1)]; k.group(m, rot=(62, 0, 0)); k.group(m, rot=(0, 0, 22)); k.group(m, loc=(0, 0, 1.65)); k.oil(0.75, 0.4, 0.24, GTANK_G); k.tube([(0.7, 0.35, 0.6), (0.4, 0.3, 0.9), (0, 0.15, 1.2)], 0.04, GCOPPER, n=5); return k

PM = {f'{p}{n}': (lambda p=p, f=f, s=s: f(p, s)) for i, p in enumerate(('gz', 'ev', 'k3', 'a5')) for j, (n, f) in enumerate((('dome', dome), ('inn', ginn), ('hut', hut), ('vault', vault), ('wall', gwall), ('gate', ggate))) for s in (1200 + i * 6 + j,) if not (n == 'vault' and p in ('ev', 'k3'))}
ALL = {**PM, **{f'{p}wall2': (lambda p=p, i=i: gwall(p, 1250 + i, False)) for i, p in enumerate(('gz', 'ev', 'k3', 'a5'))}, 'gzcage': cage, 'gzwrench': wrenchwork, 'evobs': observatory, 'k3stack': bottlehut, 'a5rocket': grocket,
    'gzstall': lambda: tent('gzstall', CLOTH_R, 1240, GROPE, lambda k: None), 'evstall': lambda: tent('evstall', CLOTH_B, 1241, P('#c8d4e0', '#e8f0f8', 0.85, 0.1), lambda k: k.drifts([(-2.1, -1.2, 0, 0.5, 0.3), (2.0, -0.9, 0, 0.5, 0.3)])), 'k3stall': lambda: tent('k3stall', CLOTH_G, 1242, CLOTH_Y, lambda k: k.drifts([(-2.1, -1.2, 0, 0.5, 0.3), (2.0, -0.9, 0, 0.5, 0.3)])), 'a5stall': lambda: tent('a5stall', CLOTH_PINK, 1243, GCOPPER, lambda k: None),
    'gobtank': lambda: gtower('gobtank', 1244), 'gobtanksnow': lambda: gtower('gobtanksnow', 1245), 'gobmachine': machine, 'gobcans': cans, 'gobcrates': goods, 'gobflag': flagpost, 'gobspot': spotlight}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT); print('made', n, flush=True)
