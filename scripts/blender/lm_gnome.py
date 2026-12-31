# The gnomes' buildings (Steve 2026-12-30: "Have you got gnome ones?"), after WoW's pictures and the sizes of its own (Gnomehut, Gnomehuttwostory,
# Radiotower, Kz_Gnomeragon; docs/gnome-buildings.md): blue-grey plate and copper, hexagon doors, hats for roofs. One hut, one house and one
# control tower, each a model of its own and set out together at Toshley's Station, Fizzcrank Airstrip and Gnomeregan's door.
# Fronts toward -Y, in metres.
#
#   python scripts/blender/lm_gnome.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lm_goblin import *

GNPLATE_STEEL = P('#62777a', '#8fa5a4', 0.6, 0.38, var='#7a7a6c'); GNPLATE_D_STEEL = P('#36444e', '#54666f', 0.68, 0.25); GNCREAM_STEEL = P('#b09a78', '#d6c4a0', 0.68, 0.28, var='#9c8868')
GN_COPPER = P('#a4571c', '#d67e30', 0.62, 0.32, var='#8c4816'); GN_COPPER_D = P('#74380f', '#a05420', 0.7, 0.25); GNGREEN_STEEL = P('#3e6448', '#5c8860', 0.62, 0.35, var='#335540'); GNRED_STEEL = P('#8e2a20', '#b8402e', 0.62, 0.3, var='#6e221c')
GNGREY_STEEL = P('#5c5c62', '#82828a', 0.65, 0.3, var='#4c4c54'); GN_TANPLATE = P('#a87444', '#d09c64', 0.68, 0.3, var='#946238'); GNYELLOW_PAINT = P('#c8a01c', '#ecc834', 0.7, 0.2); GNBLACK_IRON = P('#1c1c20', '#34343a', 0.8, 0.15); GNPURPLE_CLOTH = P('#3c2a6c', '#5a4494', 0.72, 0.2)
AMBERG = Paint('#ffc848', dark=1.0, glow=('#ffa824', 0.5)); VIOLETG = Paint('#b48cff', dark=1.0, glow=('#8a4cff', 0.6)); GREENG = Paint('#7cf07c', dark=1.0, glow=('#38d048', 0.45)); LAMPG = Paint('#fff2c0', dark=1.0, glow=('#ffe48c', 0.6))
GNROCK = Paint('#7c8088', top='#a4a8b0', dark=0.5, blotch=0.4); TARMACG = P('#2e2e32', '#46464c', 0.8, 0.3)

def hexa(w, h, z=0.0, waist=0.47, top=0.56, foot=0.62): return [(-w * foot, z), (w * foot, z), (w, z + h * waist), (w * top, z + h), (-w * top, z + h), (-w, z + h * waist)]

class Gnome(Gob):
    def rim(self, pts, y, r, paint, n=5):
        """A frame of plate round an outline standing at y."""
        q = [(x, y, z) for x, z in pts]; [self.tube([a, b], r, paint, n=n) for a, b in zip(q, q[1:] + q[:1])]; [self.ball(r * 1.12, a, paint=paint, sub=1) for a in q]
    def rivets(self, r, z, n, at=(0, 0), s=0.06, paint=GNPLATE_D_STEEL, off=0.0): [self.ball(s, (at[0] + math.sin(a) * r, at[1] - math.cos(a) * r, z), paint=paint, sub=1) for a in ((i + off) / n * math.tau for i in range(n))]
    def seams(self, prof, n, w=0.035, paint=GNPLATE_D_STEEL, off=0.5, skip=()):
        for i in range(n):
            a = (i + off) / n * math.tau
            if any(abs((math.degrees(a) - s + 180) % 360 - 180) < q for s, q in skip): continue
            self.tube([(math.sin(a) * (r + 0.01), -math.cos(a) * (r + 0.01), z) for r, z in prof], w, paint, n=4)
    def pod(self, r):
        """A hexagon window standing out of the wall in a copper hood, a skirt of copper under it."""
        o = hexa(0.72, 1.25, 0.75); self.prism(o, -r - 0.62, -r + 0.5, GNPLATE_STEEL); self.rim(o, -r - 0.62, 0.15, GN_COPPER); i = hexa(0.42, 0.78, 0.98); self.prism(i, -r - 0.67, -r - 0.5, AMBERG); self.rim(i, -r - 0.67, 0.06, GN_COPPER_D, 4)
        self.tube([(0, -r - 0.71, 1.0), (0, -r - 0.71, 1.74)], 0.035, GNBLACK_IRON, n=4); self.tube([(-0.38, -r - 0.71, 1.36), (0.38, -r - 0.71, 1.36)], 0.035, GNBLACK_IRON, n=4)
        self.box((1.7, 1.15, 0.5), (0, -r - 0.15, 0), paint=GN_COPPER, taper=0.8); [self.ball(0.06, (x, -r - 0.72, 0.24), paint=GN_COPPER_D, sub=1) for x in (-0.6, 0, 0.6)]
    def hut(self):
        """Gnomehut: a round-bellied hut of plate, its hexagon door in thick copper, a wide copper brim and a tall leaning stack for a hat."""
        body = [(1.62, 0), (1.95, 0.6), (2.08, 1.3), (1.92, 2.05), (1.7, 2.5)]; self.lathe(body, (0, 0, 0), 12, GNPLATE_STEEL); self.seams(body[:4], 12, skip=((0, 34), (118, 22), (242, 22))); self.rivets(2.06, 1.62, 24, off=0.5, s=0.045)
        self.lathe([(1.85, 0), (1.95, 0.12), (1.8, 0.34)], (0, 0, 0), 12, GN_COPPER_D)
        self.around(18, (0, 0), lambda i: self.prism([(-0.36, 2.4), (0.36, 2.4), (0.3, 1.98 - 0.12 * (i % 3)), (0.1, 1.72 - 0.16 * ((i * 7) % 4) / 3), (-0.1, 2.0 - 0.1 * (i % 2)), (-0.3, 1.86 - 0.1 * ((i * 5) % 3))], -2.04, -1.84, GNPLATE_D_STEEL))
        self.lathe([(1.7, 2.2), (2.72, 2.12), (2.8, 2.24), (2.05, 2.62), (1.25, 3.0), (0.9, 3.1)], (0, 0, 0), 12, GN_COPPER)
        self.around(12, (0, 0), lambda i: self.tube([(0, -2.78, 2.24), (0, -2.05, 2.66), (0, -1.25, 3.04)], 0.055, GN_COPPER_D, n=4), off=15); self.rivets(2.5, 2.42, 12, s=0.07, paint=GN_COPPER_D)
        p = [(0, 0.1, 2.8), (0.0, 0.12, 3.4), (0.05, 0.2, 4.1), (0.12, 0.36, 4.8), (0.16, 0.5, 5.35)]; R = [1.18, 0.86, 0.62, 0.64, 0.84]; self.tube(p, R, GN_COPPER, n=10); self.ring(0.88, 5.28, 0.18, (0.16, 0.5), n=10, paint=GNPLATE_D_STEEL); self.cyl(0.66, 0.66, 0.05, (0.16, 0.5, 5.45), n=10, paint=DARKIN)
        for i in range(5):
            a = i / 5 * math.tau + 0.3; self.tube([(q[0] + math.sin(a) * r * 1.0, q[1] - math.cos(a) * r * 1.0, q[2]) for q, r in zip(p[:4], R)] + [(0.15 + math.sin(a) * 0.74, 0.46 - math.cos(a) * 0.74, 5.1)], 0.16, GNPLATE_STEEL, n=5)
        for s in (-1, 1): self.tube([(s * 1.45, 0.3, 2.4), (s * 1.62, 0.36, 3.0), (s * 1.86, 0.42, 3.55)], [0.22, 0.2, 0.22], GNPLATE_STEEL, n=8); m = self.mark(); self.box((0.62, 0.62, 0.2), (0, 0, 0), paint=GN_COPPER, taper=1.12); self.box((0.4, 0.4, 0.05), (0, 0, 0.19), paint=DARKIN); self.group(m, rot=(0, s * 18, 0)); self.group(m, loc=(s * 1.88, 0.42, 3.5))
        o = hexa(1.08, 2.15, 0.12); self.prism(o, -2.75, -1.3, GNPLATE_STEEL); self.prism(hexa(0.86, 1.86, 0.14), -2.79, -2.6, DARKIN); self.rim(o, -2.78, 0.29, GN_COPPER, 6); self.box((0.95, 0.4, 0.42), (0, -2.72, 2.1), paint=GN_COPPER, taper=0.85)
        for s in (-1, 1): self.tube([(s * 0.62, -2.95, 0.3), (s * 0.93, -2.95, 1.12), (s * 0.55, -2.95, 2.0)], 0.07, GNPLATE_STEEL, n=4)
        self.box((2.3, 1.1, 0.2), (0, -2.75, 0), paint=GN_COPPER, taper=0.86); [self.ball(0.07, (x, -3.24, 0.12), paint=GN_COPPER_D, sub=1) for x in (-0.85, -0.3, 0.3, 0.85)]
        self.around(1, (0, 0), lambda i: self.pod(1.7), off=118); self.around(1, (0, 0), lambda i: self.pod(1.7), off=242)
    def housed(self):
        """Gnomehuttwostory: a skirt of copper, a waisted shaft of plate between copper ribs and a great riveted dome on a cream bowl, a vaulted door."""
        self.lathe([(3.0, 0), (3.12, 0.5), (2.7, 1.3), (2.05, 1.75), (1.8, 1.8)], (0, 0, 0), 12, GN_COPPER); self.rivets(3.12, 0.55, 24, s=0.07, paint=GN_COPPER_D, off=0.5); self.around(12, (0, 0), lambda i: self.tube([(0, -3.1, 0.1), (0, -3.14, 0.5), (0, -2.72, 1.3), (0, -2.05, 1.77)], 0.05, GN_COPPER_D, n=4), off=15, skip=((0, 30),))
        self.lathe([(1.95, 1.6), (1.66, 2.6), (1.62, 3.4), (2.0, 4.2)], (0, 0, 0), 12, GNPLATE_STEEL); self.around(8, (0, 0), lambda i: self.tube([(0, -2.05, 1.65), (0, -1.76, 2.6), (0, -1.72, 3.4), (0, -2.1, 4.15)], 0.15, GN_COPPER, n=6), off=22.5)
        self.lathe([(1.9, 3.85), (2.55, 4.3), (2.85, 4.85), (2.86, 5.1)], (0, 0, 0), 12, GNCREAM_STEEL); self.lathe([(2.84, 5.02), (2.98, 5.06), (2.98, 5.24), (2.84, 5.28)], (0, 0, 0), 12, GN_COPPER)
        up = [(2.86, 5.2), (2.72, 5.85), (2.25, 6.5), (1.45, 6.98), (0.8, 7.12)]; self.lathe(up, (0, 0, 0), 12, GNPLATE_STEEL); self.seams(up, 12); [self.rivets(r, z, 24, s=0.05, off=0.5) for r, z in ((2.84, 5.5), (2.36, 6.42))]
        self.lathe([(0.86, 7.0), (0.9, 7.12), (0.72, 7.36), (0.3, 7.46)], (0, 0, 0), 8, GN_COPPER); self.rivets(0.86, 7.16, 8, s=0.06, paint=GN_COPPER_D)
        def pane(i): self.prism([(0, 4.3), (0.66, 5.1), (0, 5.95), (-0.66, 5.1)], -3.08, -2.6, GN_COPPER); self.prism([(0, 4.55), (0.46, 5.1), (0, 5.7), (-0.46, 5.1)], -3.13, -2.9, AMBERG); self.tube([(0, -3.16, 4.55), (0, -3.16, 5.7)], 0.04, GN_COPPER_D, n=4); self.tube([(-0.44, -3.16, 5.1), (0.44, -3.16, 5.1)], 0.04, GN_COPPER_D, n=4)
        self.around(3, (0, 0), pane, off=-38)
        arc = lambda w, h: [(-w, 0), (w, 0)] + [(math.cos(t) * w, h + math.sin(t) * w) for t in (math.pi * i / 8 for i in range(9))]
        self.prism(arc(1.05, 1.0), -3.75, -1.8, GNPLATE_STEEL); self.prism(arc(0.76, 0.98), -3.79, -3.6, DARKIN); q = arc(0.98, 1.0); self.rim(q[1:] + q[:1], -3.76, 0.15, GN_COPPER); [self.tube([(x, y, z) for x, z in arc(1.07, 1.0)[2:]], 0.06, GNPLATE_D_STEEL, n=4) for y in (-3.3, -2.8)]
        self.box((2.5, 0.8, 0.16), (0, -3.95, 0), paint=GN_COPPER_D, taper=0.9)
    def radio(self):
        """Radiotower: four jointed legs of cream pipe, a plate bowl with a copper rail, open between copper posts under a ribbed hat, and on it a
        windsock, a lamp and a great periscope."""
        for a in (-1, 1):
            for b in (-1, 1):
                f = lambda t: (a * (1.5 - 0.62 * t), b * (1.5 - 0.62 * t), 6.6 * t); self.tube([f(0), f(1)], [0.26, 0.2], GNCREAM_STEEL, n=8)
                for t in (0.05, 0.36, 0.68, 0.96): self.tube([f(t - 0.045), f(t + 0.045)], 0.38 - 0.08 * t, GNCREAM_STEEL if t != 0.05 else GN_COPPER, n=8); [self.tube([f(t + d - 0.008), f(t + d + 0.008)], 0.41 - 0.08 * t, GN_COPPER, n=8) for d in (-0.05, 0.05)]
        for t in (0.36, 0.68): r = 1.5 - 0.62 * t; z = 6.6 * t; [self.tube([(p[0] * r, p[1] * r, z), (q[0] * r, q[1] * r, z)], 0.1, GNPLATE_STEEL, n=6) for p, q in zip(((-1, -1), (1, -1), (1, 1), (-1, 1)), ((1, -1), (1, 1), (-1, 1), (-1, -1)))]
        self.lathe([(0.8, 6.3), (1.3, 6.7), (1.9, 7.2), (2.1, 7.75), (2.0, 7.8), (0.2, 7.7)], (0, 0, 0), 10, GNPLATE_STEEL); self.lathe([(2.05, 7.66), (2.24, 7.72), (2.24, 7.9), (2.0, 7.94)], (0, 0, 0), 10, GN_COPPER); self.rivets(2.02, 7.4, 20, s=0.05); self.seams([(1.3, 6.7), (1.9, 7.2), (2.1, 7.68)], 10, off=0.0)
        self.around(3, (0, 0), lambda i: (self.cyl(0.4, 0.4, 0.14, (0, -1.9, 7.25), rot=(66, 0, 0), n=6, paint=GN_COPPER), self.cyl(0.26, 0.26, 0.17, (0, -1.92, 7.25), rot=(66, 0, 0), n=6, paint=AMBERG)), off=-30)
        self.around(6, (0, 0), lambda i: self.tube([(0, -1.95, 7.85), (0, -1.66, 8.3), (0, -1.62, 8.8), (0, -1.9, 9.3)], [0.17, 0.12, 0.12, 0.18], GN_COPPER, n=6), off=30)
        self.lathe([(0.5, 7.7), (0.42, 8.2), (0.62, 8.4), (0.5, 8.55)], (0, 0, 0), 8, GNPLATE_D_STEEL); self.ball(0.42, (0.3, -0.5, 8.6), paint=GNPLATE_STEEL, sub=2); self.ball(0.2, (0.36, -0.86, 8.6), paint=AMBERG, sub=1)
        self.lathe([(1.2, 9.2), (2.3, 9.02), (2.36, 9.16), (1.75, 9.75), (1.2, 10.15), (0.6, 10.3), (0.2, 10.32)], (0, 0, 0), 10, GNPLATE_STEEL)
        def panel(i): m = self.mark(); v = [(-0.52, -2.24, 9.24), (0.52, -2.24, 9.24), (0.3, -1.24, 10.17), (-0.3, -1.24, 10.17), (-0.42, -1.76, 9.84), (0.42, -1.76, 9.84)]; self.mesh([(x, y * 0.955, z + 0.07) for x, y, z in v], [[0, 1, 5, 4], [4, 5, 2, 3]], GN_COPPER)
        self.around(5, (0, 0), panel, off=36); self.rivets(2.3, 9.12, 20, s=0.055, paint=GN_COPPER_D)
        self.tube([(-0.4, 0.2, 10.2), (-0.42, 0.2, 12.6)], 0.05, GNBLACK_IRON, n=5); self.ball(0.13, (-0.42, 0.2, 12.65), paint=LAMPG, sub=1)
        self.tube([(-0.5, 0.2, 12.2), (-1.2, 0.2, 12.12), (-2.1, 0.2, 11.95)], [0.22, 0.19, 0.12], GNPURPLE_CLOTH, n=8); self.tube([(-0.98, 0.2, 12.14), (-1.3, 0.2, 12.1)], [0.215, 0.195], P('#d8d8dc', '#f0f0f4', 0.8, 0.1), n=8)
        self.tube([(0.7, 0, 10.0), (0.72, 0, 10.7), (0.95, 0, 11.2), (1.4, -0.3, 11.42)], [0.3, 0.28, 0.32, 0.46], GNCREAM_STEEL, n=8); m = self.mark(); self.cyl(0.52, 0.52, 0.14, (0, 0, 0), n=10, paint=GN_COPPER); self.cyl(0.38, 0.4, 0.17, (0, 0, 0), n=10, paint=GNPLATE_STEEL); self.group(m, rot=(64, 0, 57)); self.group(m, loc=(1.42, -0.32, 11.42))
    def plate(self, x, y, z, w, h, rot, paint=GN_TANPLATE):
        """A bolted sheet of scrap."""
        m = self.mark(); self.box((w, 0.1, h), (0, 0, 0), paint=paint); [self.ball(0.055, (a * (w / 2 - 0.12), -0.07, b), paint=GNPLATE_STEEL, sub=1) for a in (-1, 1) for b in (0.14, h - 0.14)]; self.group(m, rot=rot); self.group(m, loc=(x, y, z))
    def pylon(self, x, y, s=1.0, g=VIOLETG):
        """One of Toshley's engines: a riveted drum, lightning shut in glass, a black neck and a yellow cap with a skull on it."""
        m = self.mark(); self.lathe([(0.72, 0), (0.86, 0.35), (0.8, 0.85), (0.62, 1.0)], (0, 0, 0), 12, GNPLATE_D_STEEL); [self.ring(r, z, 0.12, (0, 0), n=12, paint=GN_COPPER) for r, z in ((0.86, 0.12), (0.74, 0.92), (0.72, 1.86))]; self.rivets(0.88, 0.52, 10, s=0.06, paint=GN_COPPER)
        self.cyl(0.5, 0.5, 0.88, (0, 0, 1.0), n=12, paint=g); self.around(5, (0, 0), lambda i: self.tube([(0, -0.6, 1.0), (0, -0.6, 1.9)], 0.05, GN_COPPER, n=4)); self.lathe([(0.6, 1.95), (0.46, 2.1), (0.5, 2.75)], (0, 0, 0), 10, GNBLACK_IRON); self.lathe([(0.56, 2.65), (0.6, 2.7), (0.6, 3.2), (0.4, 3.36)], (0, 0, 0), 12, GNYELLOW_PAINT); self.lathe([(0.42, 3.32), (0.36, 3.5), (0.12, 3.56)], (0, 0, 0), 10, GNGREY_STEEL)
        for t in (0, 120, 240): q = self.mark(); self.ball(0.14, (0, -0.6, 3.02), (1, 0.35, 0.9), paint=GNBLACK_IRON, sub=1); self.box((0.15, 0.06, 0.1), (0, -0.61, 2.84), paint=GNBLACK_IRON); [self.tube([(-0.24 * d, -0.6, 2.8), (0.24 * d, -0.6, 2.95)], 0.03, GNBLACK_IRON, n=4) for d in (-1, 1)]; [self.ball(0.04, (d * 0.055, -0.66, 3.03), paint=GNYELLOW_PAINT, sub=1) for d in (-1, 1)]; self.group(q, rot=(0, 0, t))
        self.group(m, loc=(x, y, 0), scale=s)
    def vat(self, x, y, s=1.0): m = self.mark(); self.cyl(0.5, 0.5, 1.0, (0, 0, 0.12), n=8, paint=GREENG); [self.cyl(0.6, 0.6, 0.16, (0, 0, z), n=8, paint=GNGREY_STEEL) for z in (0, 1.08)]; self.around(4, (0, 0), lambda i: self.tube([(0, -0.55, 0), (0, -0.55, 1.2)], 0.045, GNGREY_STEEL, n=4)); self.group(m, loc=(x, y, 0), scale=s)
    def deck(self, w, d, z, stair=1):
        """A plank platform railed in iron on stout legs, a ladder of steps up to it."""
        [self.box((w / 7 - 0.04, d, 0.12), (-w / 2 + (i + 0.5) * w / 7, 0, z), paint=GPLANK_D if i % 3 else GPLANK) for i in range(7)]; [self.box((w + 0.16, 0.14, 0.2), (0, s * d / 2, z - 0.06), paint=GPOST_TIMBER) for s in (-1, 1)]
        for a in (-1, 1):
            for b in (-1, 1): self.cyl(0.2, 0.15, z, (a * (w / 2 - 0.2), b * (d / 2 - 0.2), 0), n=6, paint=GPOST_TIMBER); self.cyl(0.05, 0.05, 0.75, (a * (w / 2 - 0.05), b * (d / 2 - 0.05), z + 0.1), n=5, paint=GNGREY_STEEL)
        self.tube([(-w / 2, d / 2, z + 0.82), (w / 2, d / 2, z + 0.82)], 0.045, GNGREY_STEEL, n=5); [self.tube([(a * w / 2, -d / 2, z + 0.82), (a * w / 2, d / 2, z + 0.82)], 0.045, GNGREY_STEEL, n=5) for a in (-1, 1)]
        m = self.mark(); L = z * 1.35; [self.box((0.1, L * 1.08, 0.12), (x, 0, 0), paint=GPOST_TIMBER) for x in (-0.5, 0.5)]; [self.box((0.95, 0.2, 0.06), (0, -L * 0.48 + i * L / 7, 0.1), paint=GPLANK) for i in range(8)]; self.group(m, rot=(42, 0, 0)); self.group(m, loc=(stair * w * 0.2, -d / 2 - L * 0.4, z * 0.44))
    def redscrap(self, x, y, s, turn):
        """Half of one of the red fighting machines: hexagon plates, a shoulder cone and an arm of pipe."""
        m = self.mark(); h = [(math.cos(a) * 1.0, 0.9 + math.sin(a) * 1.0) for a in (i / 6 * math.tau for i in range(6))]; self.prism(h, -0.4, 0.4, GNGREY_STEEL); self.prism([(p * 0.6, 0.9 + (q - 0.9) * 0.6) for p, q in h], -0.56, -0.38, GNRED_STEEL); self.ball(0.2, (0, -0.6, 0.9), paint=GNGREY_STEEL, sub=1); [self.ball(0.08, (p * 0.86, -0.42, 0.9 + (q - 0.9) * 0.86), paint=GNPLATE_D_STEEL, sub=1) for p, q in h]
        self.lathe([(1.0, 0), (1.05, 0.25), (0.62, 0.75), (0.3, 0.9)], (1.9, -0.5, 0), 6, GNRED_STEEL); self.ring(1.04, 0.2, 0.12, (1.9, -0.5), n=6, paint=GNGREY_STEEL); self.tube([(1.9, -0.5, 0.85), (1.6, -0.2, 1.5), (0.8, 0.1, 1.7)], 0.2, GNGREY_STEEL, n=6); [self.ball(0.26, p, paint=GNRED_STEEL, sub=1) for p in ((1.6, -0.2, 1.5),)]
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, 0), scale=s)
    def at(self, f, loc, turn=0, scale=1.0): m = self.mark(); f(); self.group(m, rot=(0, 0, turn)); self.group(m, loc=(*loc, 0), scale=scale)

def one(name, seed, f): k = Gnome(name, seed, SCORCHED); f(k); return k

def toshley():
    """Toshley's Station: the hut and the two-storey house at the back of a yard walled with bolted scrap and great cogs, a railed platform with
    its ladder, engines with skulls on their caps shut round lightning, green vats, and red fighting machines in pieces."""
    k = Gnome('lm_toshley', 1402, SCORCHED); k.at(k.hut, (-4.3, 3.3), 16, 0.95); k.at(k.housed, (2.6, 4.4), -14, 0.9)
    k.at(lambda: k.deck(3.6, 2.6, 1.7), (6.0, -0.6), -62)
    k.pylon(-1.0, -0.6, 0.8); k.pylon(3.0, -3.2, 0.8); k.pylon(-6.6, -1.6, 0.8); k.vat(0.6, -0.2, 0.8); k.vat(4.4, -4.0, 0.7)
    for x, y, w, h, r in ((-6.2, -4.4, 1.3, 1.9, (4, -8, 12)), (-5.0, -4.9, 1.0, 1.6, (-6, 10, 4)), (-3.9, -5.2, 0.9, 1.9, (4, 34, 2)), (-3.7, -5.35, 0.8, 1.9, (4, -36, 2)), (3.6, -5.4, 0.9, 1.9, (4, 38, -6)), (3.9, -5.55, 0.8, 1.8, (4, -34, -6)), (5.4, -4.8, 1.4, 1.5, (-5, 6, -24)), (7.4, -3.6, 1.1, 1.9, (4, -8, -50))): k.plate(x, y, 0.05, w, h, r)
    k.cog(-2.4, -5.5, 0.95, 1.05, 0.24, 10, GNPLATE_STEEL, 4); k.cog(2.2, -5.6, 0.75, 0.8, 0.2, 9, GNGREY_STEEL, -4); m = k.mark(); k.cog(0, 0, 0, 0.8, 0.16, 10, GNGREY_STEEL); k.group(m, rot=(-90, 0, 0)); k.group(m, loc=(0.2, -4.0, 0.1))
    k.redscrap(-7.0, 1.0, 0.72, 40); k.redscrap(6.8, 3.4, 0.7, -30)
    for x, y, z, r in ((-1.2, 2.3, 1.5, 20), (5.4, 1.8, 1.3, -26)): m = k.mark(); k.cyl(0.13, 0.13, z, (0, 0, 0.2), n=8, paint=GN_TANPLATE); [k.cyl(0.3, 0.3, 0.26, (0, 0, q), n=8, paint=GN_COPPER) for q in (0, z + 0.2)]; k.group(m, rot=(0, r, 0)); k.group(m, loc=(x, y, 0))
    k.barrel(-2.6, 0.7, 0.36); k.barrel(-3.3, 0.3, 0.34); [k.rock(s, (x, y, 0), paint=GNROCK) for x, y, s in ((-7.6, -3.0, 0.5), (7.8, -1.9, 0.5))]; return k

def airstrip():
    """Fizzcrank Airstrip: the tarmac with its dashes and its number, the control tower over it, the two-storey house by that, planes drawn up and
    one broken, red lamps along the edge."""
    k = Gnome('lm_fizzcrank_strip', 1403, SCORCHED); m = k.mark(); k.box((4.4, 16.4, 0.12), (0, 0, -0.02), paint=TARMACG); [k.box((0.3, 1.1, 0.05), (0, -4.0 + 2.1 * i, 0.08), paint=GNCREAM_STEEL) for i in range(6)]; [k.box((0.1, 15.8, 0.05), (s * 2.0, 0, 0.08), paint=GNCREAM_STEEL) for s in (-1, 1)]
    k.box((0.24, 1.3, 0.05), (0.75, -6.3, 0.08), paint=GNCREAM_STEEL); [k.box((0.9, 0.22, 0.05), (-0.6, y, 0.08), paint=GNCREAM_STEEL) for y in (-6.85, -6.3, -5.75)]; k.box((0.22, 0.55, 0.05), (-0.26, -6.58, 0.08), paint=GNCREAM_STEEL); k.box((0.22, 0.55, 0.05), (-0.94, -6.0, 0.08), paint=GNCREAM_STEEL)
    for s in (-1, 1):
        for y in (-7.6, -3.6, 0.4, 4.4): k.cyl(0.09, 0.07, 0.3, (s * 2.45, y, 0), n=6, paint=GNGREY_STEEL); k.ball(0.13, (s * 2.45, y, 0.36), paint=Paint('#ff5a48', dark=1.0, glow=('#ff2818', 0.5)), sub=1)
    k.group(m, rot=(0, 0, -30)); k.group(m, loc=(3.2, 0.0, 0)); k.at(k.radio, (-1.6, 3.4), 20, 0.82); k.at(k.housed, (-6.0, 1.6), 24, 0.86)
    def plane(x, y, t, tip, c):
        m = k.mark(); k.lathe([(0.12, -1.9), (0.5, -0.8), (0.62, 0.4), (0.5, 1.2), (0.3, 1.4)], (0, 0, 0), 9, c); k.group(m, rot=(90, 0, 0)); [k.box((2.2, 0.8, 0.1), (s * 1.3, -0.4, 0.05), rot=(0, s * -8, s * 6), paint=GNCREAM_STEEL if s > 0 else c) for s in (-1, 1)]; [k.cyl(0.34, 0.34, 0.5, (s * 1.5, -0.5, 0.0), rot=(90, 0, 0), n=8, paint=GNYELLOW_PAINT) for s in (-1, 1)]
        k.box((0.1, 0.6, 0.7), (0, 1.6, 0.1), paint=c); k.box((1.4, 0.4, 0.08), (0, 1.7, 0.1), paint=GNCREAM_STEEL); [k.box((1.5, 0.07, 0.2), (0, -1.5, -0.1), rot=(0, q, 0), paint=GNGREY_STEEL) for q in (20, 110)]; k.cyl(0.36, 0.3, 0.3, (0, 0.0, 0.42), n=8, paint=GNBLACK_IRON); k.ball(0.3, (0, -0.1, 0.62), paint=GNPLATE_STEEL, sub=1); k.group(m, rot=(tip, 0, t)); k.group(m, loc=(x, y, 0.75))
    plane(-3.4, -3.2, 30, 4, GNCREAM_STEEL); plane(-6.6, -3.8, 12, 4, GNRED_STEEL); plane(6.6, 4.6, -120, 20, GNYELLOW_PAINT); k.redscrap(6.4, -4.4, 0.7, 30)
    for x, y, s in ((-1.6, -5.6, 0.6), (7.6, 1.0, 0.5)): m = k.mark(); k.cog(0, 0, 0, s, 0.16, 9, GNGREY_STEEL); k.group(m, rot=(-80, 0, 0)); k.group(m, loc=(x, y, 0.12))
    k.oil(-3.4, -0.4, 0.3); k.oil(-2.7, -0.7, 0.3, GTANK_G); k.oil(-4.0, -1.0, 0.28, lie=30); return k

def door():
    """Gnomeregan: the great door in the cliff, a green plate wall under an arch of steel toothed like a cog, a copper ring and a round window in it;
    before it a small toothed porch with three lamps and the round door rolled aside. Two huts and a two-storey house stand by, snow on it all."""
    k = Gnome('lm_gnomeregan', 1404, SCORCHED); Y = 3.4
    half = lambda r0, r1, a0=0, a1=180, n=18: [(math.cos(math.radians(a0 + (a1 - a0) * i / n)) * r1, math.sin(math.radians(a0 + (a1 - a0) * i / n)) * r1) for i in range(n + 1)] + [(math.cos(math.radians(a1 - (a1 - a0) * i / n)) * r0, math.sin(math.radians(a1 - (a1 - a0) * i / n)) * r0) for i in range(n + 1)]
    def arch(y, z, r, R, d, ring, teeth, tw, th):  # (blocks of the ring, so each is a clean piece)
        for i in range(9):
            q = half(r, R, i * 20, i * 20 + 20, 3); k.prism([(x, z + w) for x, w in q], y, y + d, GNPLATE_STEEL)
        for i in range(teeth): a = 180 * (i + 0.5) / teeth; m = k.mark(); k.box((tw, d * 0.8, th), (0, d * 0.45, R - 0.12), paint=GNPLATE_STEEL, taper=1.12); [k.ball(0.07, (s * tw * 0.3, d * 0.04, R + th * 0.45), paint=GNPLATE_D_STEEL, sub=1) for s in (-1, 1)]; k.group(m, rot=(0, a - 90, 0)); k.group(m, loc=(0, y, z))
        for i in range(ring): a = math.radians(180 * (i + 0.5) / ring); m = k.mark(); k.cyl(0.3, 0.26, 0.12, (0, 0, 0), rot=(90, 0, 0), n=10, paint=GN_COPPER); k.cyl(0.15, 0.1, 0.2, (0, 0, 0), rot=(90, 0, 0), n=8, paint=GN_COPPER_D); k.group(m, loc=(math.cos(a) * (r + R) / 2, y + 0.03, z + math.sin(a) * (r + R) / 2))
    # The wall.
    k.prism([(-6.4, 0), (6.4, 0), (5.7, 3.5), (-5.7, 3.5)], Y, Y + 2.2, GNGREEN_STEEL); [k.box((13.2 - i * 1.2, 0.22, 0.26), (0, Y - 0.02, z), paint=GN_COPPER) for i, z in ((0, 0.55), (1.5, 3.0))]
    for x in (-4.6, -3.2, 3.2, 4.6): k.tube([(x * 1.06, Y - 0.02, 0.1), (x * 0.97, Y - 0.02, 3.4)], 0.05, GNPLATE_D_STEEL, n=4)
    for x, z in ((-4.7, 2.0), (4.4, 2.2), (-3.0, 1.5)): o = [(x + math.cos(a) * 0.55, z + math.sin(a) * 0.55) for a in (i / 6 * math.tau for i in range(6))]; k.prism([(x + (p - x) * 0.75, z + (q - z) * 0.75) for p, q in o], Y - 0.06, Y + 0.1, GNPLATE_STEEL); k.rim(o, Y - 0.05, 0.11, GN_COPPER)
    for s in (-1, 1): k.box((1.5, 2.6, 4.1), (s * 6.4, Y + 1.0, 0), rot=(0, s * -6, 0), paint=GNPLATE_STEEL, taper=0.86); [k.ball(0.1, (s * (6.45 - 0.1 * z) + d, Y - 0.32 + 0.045 * z, z), paint=GNPLATE_D_STEEL, sub=1) for z in (0.5, 1.6, 2.7, 3.6) for d in (-0.4, 0.4)]; k.cyl(0.34, 0.34, 0.5, (s * 7.0, Y + 0.5, 2.7), rot=(0, s * 90, 0), n=8, paint=GN_COPPER)
    # The great arch over it.
    arch(Y + 0.5, 3.4, 2.7, 4.3, 1.5, 3, 5, 1.7, 0.95); q = half(2.05, 2.75, 0, 180, 14); k.prism([(x, 3.4 + z) for x, z in q[:15]] , Y + 0.75, Y + 1.8, GN_COPPER); k.prism([(x * 0.72, 3.4 + z * 0.72) for x, z in q[:15]], Y + 0.62, Y + 0.9, GNPLATE_D_STEEL); k.prism([(x * 0.42, 3.4 + z * 0.42) for x, z in q[:15]], Y + 0.55, Y + 0.8, GNPLATE_STEEL)
    for a in (45, 90, 135): k.tube([(0, Y + 0.56, 3.5), (math.cos(math.radians(a)) * 1.9, Y + 0.56, 3.4 + math.sin(math.radians(a)) * 1.9)], 0.09, GNPLATE_STEEL, n=5)
    # The porch.
    y = Y - 2.3; arch(y, 1.1, 1.35, 2.3, 2.5, 3, 5, 0.95, 0.55); [k.box((0.95, 2.5, 1.15), (s * 1.83, y + 1.25, 0), paint=GNPLATE_STEEL) for s in (-1, 1)]; [k.box((1.0, 1.7, 0.9), (s * 2.7, y + 1.5, 0), paint=GNPLATE_D_STEEL, taper=0.8) for s in (-1, 1)]
    k.prism([(-1.35, 0), (1.35, 0)] + [(a, 1.1 + b) for a, b in half(0, 1.35, 0, 180, 10)[:11]], y + 1.5, y + 2.4, DARKIN); k.cyl(1.15, 1.15, 0.34, (-0.75, y + 1.35, 1.15), rot=(90, 0, 0), n=14, paint=GNPLATE_D_STEEL); k.cyl(0.8, 0.8, 0.42, (-0.75, y + 1.35, 1.15), rot=(90, 0, 0), n=14, paint=GN_COPPER_D); k.box((0.3, 0.12, 2.1), (-0.75, y + 0.95, 0.1), rot=(0, 24, 0), paint=GN_COPPER)
    [k.box((0.16, 2.6, 0.12), (s * 1.2, y + 0.1, 0), paint=GNBRASSY) for s in (-1, 1)]
    for a in (35, 90, 145): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); x, z = c * 1.85, 1.1 + s * 1.85; k.tube([(x, y + 0.05, z), (x, y - 0.42, z - 0.12)], [0.16, 0.24], GNBLACK_IRON, n=8); k.ball(0.19, (x, y - 0.44, z - 0.14), paint=LAMPG, sub=1)
    for s in (-1, 1): x = s * 2.5; yy = y - 1.5; k.cyl(0.07, 0.06, 1.7, (x, yy, 0), n=6, paint=GNGREY_STEEL); m = k.mark(); k.cog(0, 0, 0, 0.5, 0.12, 10, GNPLATE_STEEL); k.group(m, loc=(x, yy, 1.8)); k.cyl(0.36, 0.36, 0.05, (x, yy - 0.07, 1.8), rot=(90, 0, 0), n=12, paint=GNPURPLE_CLOTH); k.cyl(0.13, 0.13, 0.05, (x, yy - 0.12, 1.8), rot=(90, 0, 0), n=8, paint=GBRASS); k.ball(0.13, (x, yy, 2.45), paint=GBRASS, sub=1)
    # The cliff it's set in.
    for x, yy, r, h in ((-8.2, 5.8, 2.4, 1.5), (-5.4, 7.4, 2.8, 2.1), (-1.6, 8.0, 3.0, 2.5), (2.4, 8.0, 3.0, 2.4), (5.8, 7.2, 2.7, 2.0), (8.4, 5.8, 2.3, 1.4)): k.rock(r, (x, yy, 0), (1, 0.8, h), paint=GNROCK, sub=2, rough=0.4)
    for s in (-1, 1): k.box((1.0, 1.0, 1.3), (s * 5.6, 6.4, 4.7), rot=(6, s * 6, s * 8), paint=GN_COPPER_D); k.box((1.16, 1.16, 0.2), (s * 5.6, 6.35, 5.9), rot=(6, s * 6, s * 8), paint=GNPLATE_D_STEEL); k.box((0.8, 0.8, 0.06), (s * 5.58, 6.33, 6.1), rot=(6, s * 6, s * 8), paint=DARKIN)
    # What stands by it, and the snow.
    k.at(k.hut, (-8.2, -1.2), 34, 0.8); k.at(k.hut, (4.6, -5.6), -26, 0.76); k.at(k.housed, (8.0, 0.6), -26, 0.8)
    st = [GREYSTONE] * 1; [k.rock(0.32 + 0.1 * (i % 3), ((i % 3 - 1) * 0.75 + 0.15 * ((i * 7) % 5 - 2), y - 0.6 - (i // 3) * 0.62, 0), (1, 1, 0.22), paint=GREYSTONE, sub=1) for i in range(24)]
    k.drifts([(-5.9, Y + 1.1, 3.9, 0.8, 0.3), (5.9, Y + 1.1, 3.9, 0.8, 0.3), (-5.0, 7.6, 5.4, 1.6, 0.5), (-1.6, 8.0, 6.9, 1.8, 0.5), (2.4, 8.0, 6.7, 1.7, 0.5), (5.9, 7.4, 4.8, 1.4, 0.4), (-4.9, Y - 1.0, 0, 1.4, 0.35), (4.9, Y - 1.0, 0, 1.3, 0.3), (-4.6, -4.6, 0, 1.2, 0.2), (0, Y + 2.2, 7.7, 1.0, 0.25)])
    m = k.mark(); [k.prism([(x, 3.62), (x + 0.44, 3.62), (x + 0.34, 3.36 - 0.16 * ((i * 5) % 3)), (x + 0.2, 3.1 - 0.12 * ((i * 7) % 4)), (x + 0.08, 3.4)], Y - 0.16, Y + 0.3, SNOWW) for i, x in enumerate([-5.7 + 0.46 * j for j in range(25)])]; k.box((11.6, 0.9, 0.16), (0, Y + 0.3, 3.5), paint=SNOWW); return k
GNBRASSY = GBRASS; GREYSTONE = Paint('#8a8e98', top='#b0b4bc', dark=0.6, blotch=0.3)

ALL = {'hut': lambda: one('lm_gn_hut', 1400, Gnome.hut), 'house': lambda: one('lm_gn_house', 1401, Gnome.housed), 'tower': lambda: one('lm_gn_tower', 1405, Gnome.radio), 'toshley': toshley, 'fizzcrank': airstrip, 'gnomeregan': door}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT); print('made', n, flush=True)
