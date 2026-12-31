# The Harborage in the Swamp of Sorrows (Steve 2026-12-30: "what else could be missing still?"): the Broken's huts of mossy hide over a frame
# on four clawed feet, a curled peak leaning off the top and a broad flight of steps up to the door, after WoW's own (Outland_Draeni_Hut_1 and
# Draenihuthooded01) and the picture The_Harborage: docs/human-towns.md. Each fronts toward -Y.
#
#   python scripts/blender/lm_harborage.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_elftowns, lm_telaar
from lm_telaar import *

HIDEM = P('#4c5236', '#6a7048', 0.6, 0.35, var='#3e462e'); HIDEN = P('#565638', '#767650', 0.6, 0.35, var='#484a30'); HIDEU = P('#5e5a3c', '#827c54', 0.62, 0.35, var='#4e4c34')
HIDELIP = P('#9a8a64', '#baa87c', 0.75, 0.25, var='#86785a'); HIDESEAM = P('#2e3020', '#3c3e2a', 0.7, 0.2); CLAWBONE = P('#8a7c5c', '#a89872', 0.6, 0.25, var='#786c50'); STEPWOOD = P('#5c4632', '#765c42', 0.7, 0.3, var='#4c3a2a'); STEPWOOD_D = P('#42321f', '#54402a', 0.7, 0.25)
HEARTH = Paint('#c88850', top='#f0b470', dark=0.9, glow=('#a05c28', 0.35)); FLAMEG = Paint('#ffa838', dark=1.0, glow=('#f07818', 0.6)); FURLIP = P('#6e6448', '#8c805e', 0.6, 0.3)

class Hut(Shell):
    def loft(self, rings, paint, hem=0.0, seams=True, thick=0.1, n=8, off=22.5):
        """Hide stretched over a frame: rings (cx, cy, z, rx, ry) from the foot up, each panel its own shade, seams raised along the poles,
        a jagged fur hem `hem` deep at the foot."""
        def pt(R, i, o=0.0):
            cx, cy, z, rx, ry = R; a = math.radians(off + 360 / n * i); return Vector((cx + math.cos(a) * (rx + o), cy + math.sin(a) * (ry + o), z))
        for i in range(n):
            a, b = [pt(R, i) for R in rings], [pt(R, i + 1) for R in rings]; c, d = [pt(R, i, -thick) for R in rings], [pt(R, i + 1, -thick) for R in rings]; L = len(rings); mid = [(p + q) / 2 for p, q in zip(a, b)]
            mid = [m + (Vector((rings[j][0], rings[j][1], m.z)) - m) * 0.06 for j, m in enumerate(mid)]  # (sagging in between its poles)
            if hem: mid[0] = mid[0] + Vector((0, 0, -hem))
            v = a + mid + b + c + d; f = []
            for j in range(L - 1): f += [[j, L + j, L + j + 1, j + 1], [L + j, 2 * L + j, 2 * L + j + 1, L + j + 1], [3 * L + j, 3 * L + j + 1, 4 * L + j + 1, 4 * L + j]]
            f += [[0, 3 * L, 4 * L, 2 * L, L]]; self.sheet(v, f, paint[i % len(paint)])
            if hem: self.tube([a[0], mid[0], b[0]], 0.07, FURLIP, n=4)
            if seams: self.tube([p + (p - Vector((rings[j][0], rings[j][1], p.z))) * 0.02 for j, p in enumerate(a)], [0.085] * (L - 1) + [0.04], HIDESEAM if i % 2 else FURLIP, n=4)
    def whorl(self, a, z, s, R):
        """A pale whorl painted on the hide, round at angle a, R how far out at that height."""
        A = math.radians(a); o = Vector((R[0], R[1], 0)); out = Vector((math.cos(A), math.sin(A), 0)); side = Vector((-math.sin(A), math.cos(A), 0)); p = []
        for i in range(13): t = i / 12; q = t * 4.2 * math.pi / 1.4; r = s * (0.2 + 0.8 * t); p.append(o + out * R[2](z + math.sin(q) * r) + side * math.cos(q) * r + Vector((0, 0, z + math.sin(q) * r)))
        self.tube(p, 0.045, HIDELIP, n=4)
    def feet(self, R, z):
        """Four clawed feet the frame stands on, splayed to its corners."""
        for a in (45, 135, 225, 315):
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); g = lambda r, h: (c * r, s * r, h); self.tube([g(R - 0.25, z + 0.75), g(R + 0.25, z + 0.45), g(R + 0.62, 0.3), g(R + 0.95, 0.02)], [0.3, 0.27, 0.17, 0.05], CLAWBONE, n=6); self.tube([g(R - 0.1, z + 0.72), g(R + 0.12, z + 0.56)], 0.31, HIDESEAM, n=6)
    def steps(self, y0, y1, z, w=0.62, W=1.02, n=6):
        """A flight of planks from the door's sill down, a swept beam of bone and hide to either side."""
        for i in range(n):
            t = (i + 0.5) / n; ww = w + (W - w) * t; h = z * (1 - t) + 0.03; self.box((ww * 2, (y0 - y1) / n * 1.12, 0.1), (0, y0 + (y1 - y0) * t, h), rot=(0, 0, self.r.uniform(-1.5, 1.5)), paint=STEPWOOD if i % 2 else STEPWOOD_D)
            self.box((ww * 1.7, 0.07, max(0.05, h - 0.02)), (0, y0 + (y1 - y0) * t, 0), paint=STEPWOOD_D)
        for s in (-1, 1): self.fin([(s * (w - 0.02), y0 + 0.35, z + 0.35), (s * (w + 0.12), y0 - 0.45, z * 0.92 + 0.12), (s * (W - 0.02), (y0 + y1) / 2 - 0.15, z * 0.52), (s * (W + 0.28), y1 - 0.12, 0.12)], [0.2, 0.26, 0.3, 0.26], [0.34, 0.4, 0.34, 0.2], HIDEU, side=(1, 0, 0)); self.tube([(s * (w - 0.02), y0 + 0.3, z + 0.56), (s * (w + 0.12), y0 - 0.45, z * 0.92 + 0.36), (s * (W - 0.02), (y0 + y1) / 2 - 0.15, z * 0.52 + 0.22), (s * (W + 0.3), y1 - 0.18, 0.26)], 0.07, HIDELIP, n=5)
    def mouth(self, y, z, w=0.52, h=1.25):
        """The door: a tall round-topped mouth, firelit, in two lips of pale hide drawn back and pegged."""
        O = [(-w, 0), (w, 0), (w * 1.02, h * 0.55), (w * 0.72, h * 0.88), (0, h), (-w * 0.72, h * 0.88), (-w * 1.02, h * 0.55)]; m = self.mark()
        self.prism([(a * 1.2, b * 1.08 + (0 if b else -0.05)) for a, b in O], -0.02, 0.7, HIDESEAM); self.prism(O, -0.07, 0.4, HEARTH); self.prism([(a * 0.62, b * 0.8) for a, b in O], -0.1, 0.2, VOID)
        self.tube([(a * 1.13, -0.1, b * 1.05) for a, b in O[1:] + O[:1]], [0.13, 0.12, 0.11, 0.1, 0.11, 0.12, 0.13], HIDELIP, n=6)
        for s in (-1, 1): self.fin([(s * w * 0.55, -0.2, h * 0.93), (s * w * 0.98, -0.22, h * 0.55), (s * w * 1.12, -0.2, 0.02)], [0.16, 0.2, 0.3], [0.06, 0.07, 0.09], HIDELIP); self.tube([(s * w * 1.2, -0.12, h * 0.55), (s * w * 1.5, -0.12, h * 0.6)], 0.04, CLAWBONE, n=4)
        self.group(m, loc=(0, y, z))
    def torch(self, x, y):
        self.tube([(x, y, 0), (x * 1.02, y, 1.25)], 0.05, STEPWOOD_D, n=5); self.cyl(0.08, 0.15, 0.2, (x * 1.02, y, 1.2), n=6, paint=HIDESEAM); self.cyl(0.11, 0.0, 0.32, (x * 1.02, y, 1.38), n=5, paint=FLAMEG)

BODY = [(0, 0.55, 0.62, 2.05, 2.05), (0, 0.55, 1.05, 1.95, 1.95), (0, 0.55, 1.9, 1.62, 1.62), (0, 0.55, 2.75, 1.36, 1.36)]
RAD = lambda z: 2.0 - (z - 0.8) * 0.36 if z > 0.8 else 2.0
def shell(k):
    k.feet(1.95, 0.35); k.loft(BODY, [HIDEM, HIDEN], hem=0.12); k.cyl(1.95, 2.0, 0.2, (0, 0.55, 0.52), n=8, paint=HIDESEAM); k.steps(-1.35, -3.35, 0.95); k.mouth(-1.42, 0.98)
    [k.whorl(a, 1.7, 0.34, (0, 0.55, RAD)) for a in (-22, 202)]; [k.whorl(a, 1.55, 0.42, (0, 0.55, RAD)) for a in (68, 112)]
    k.torch(1.62, -2.5); k.torch(-1.62, -2.5)
def drhut(n):
    """The plain one: the upper hide laid over like a cowl, its peak drawn up and over to one side in a long claw."""
    k = Hut(n, 1240, SHELL); shell(k)
    k.loft([(0, 0.6, 2.45, 1.62, 1.62), (0, 0.65, 3.05, 1.36, 1.34), (-0.12, 0.72, 3.7, 1.02, 1.0), (-0.32, 0.75, 4.3, 0.76, 0.7)], [HIDEU, HIDEN], hem=0.28)
    k.tube([(-0.2, 0.74, 4.0), (-0.42, 0.75, 4.5), (-0.85, 0.72, 4.88), (-1.4, 0.68, 4.85), (-1.78, 0.62, 4.45), (-1.92, 0.58, 3.95)], [0.84, 0.7, 0.52, 0.36, 0.2, 0.04], HIDEU, n=8)
    return k
def drhood(n):
    """The hooded one: its peak curls forward over the door like a hook, and four pointed ribs of hide make a tunnel down over the steps."""
    k = Hut(n, 1241, SHELL); shell(k)
    k.loft([(0, 0.6, 2.4, 1.68, 1.68), (0, 0.7, 3.1, 1.42, 1.4), (0, 0.8, 3.8, 1.02, 1.0), (0, 0.8, 4.4, 0.62, 0.6)], [HIDEU, HIDEM], hem=0.3)
    C = [(0, 0.8, 3.95), (0, 0.72, 4.8), (0, 0.3, 5.3), (0, -0.35, 5.45), (0, -0.95, 5.2), (0, -1.25, 4.72), (0, -1.1, 4.3), (0, -0.82, 4.22)]; k.tube(C, [0.98, 0.82, 0.62, 0.45, 0.32, 0.22, 0.13, 0.03], HIDEU, n=8); k.tube([(x, y - 0.03, z + r) for (x, y, z), r in zip(C[1:5], (0.62, 0.55, 0.42, 0.3))], [0.1, 0.09, 0.08, 0.04], FURLIP, n=4)
    for i in range(4):  # (the tunnel: each rib a pointed band, lower and wider than the last)
        y = -1.25 - 0.5 * i; z = 0.95 - 0.95 * max(0, (-1.35 - y) / 2.0); w = 0.78 + 0.07 * i; H = 2.05 - 0.1 * i; arc = [(-w * 1.05, 0.05), (-w * 1.12, H * 0.4), (-w * 0.82, H * 0.74), (-0.16, H * 0.95), (0, H * 1.28), (0.16, H * 0.95), (w * 0.82, H * 0.74), (w * 1.12, H * 0.4), (w * 1.05, 0.05)]; m = k.mark(); N = len(arc); v = [(a, 0.0, b) for a, b in arc] + [(a * 0.92, -0.62, b * (0.92 if j != 4 else 0.86) - 0.1) for j, (a, b) in enumerate(arc)] + [(a * 0.86, 0.0, b * 0.92) for a, b in arc] + [(a * 0.8, -0.6, b * 0.84 - 0.1) for a, b in arc]
        f = [[j, j + 1, N + j + 1, N + j] for j in range(N - 1)] + [[2 * N + j, 3 * N + j, 3 * N + j + 1, 2 * N + j + 1] for j in range(N - 1)] + [[N + j, N + j + 1, 3 * N + j + 1, 3 * N + j] for j in range(N - 1)] + [[j, 2 * N + j, 2 * N + j + 1, j + 1] for j in range(N - 1)]; k.sheet(v, f, HIDEU if i % 2 else HIDEN); k.tube([(a * 1.02, 0.0, b) for a, b in arc], [0.07, 0.08, 0.09, 0.09, 0.05, 0.09, 0.09, 0.08, 0.07], HIDELIP if i % 2 else CLAWBONE, n=5); k.group(m, loc=(0, y, z))
    return k
ALL = {f.__name__: f for f in (drhut, drhood)}
if __name__ == '__main__': lm_elftowns.WANT, lm_elftowns.OUT = WANT, OUT; main(ALL)
