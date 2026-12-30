# The Alliance's and the neutral towns' own landmarks (Steve 2026-12-27: "Sentinel hill is missing its iconic watch tower ... figure
# out a way to identify other missing landmarks, then build them"): the one building each town is known by, after WoW's pictures
# (docs/landmark-census.md names each one's). The human, dwarven and neutral towns here; the elves', goblins', Outland's and
# Northrend's in lm_towns2.py. Each stands within 4.4 m of its middle, its front toward -Y, so a town has room for it
# (`own`, src/engine/settlements.ts).
#
#   python scripts/blender/lm_towns.py <out> [name ...]      then      node scripts/landmarks.mjs <out>
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
import lm_northrend2
from lm_northrend2 import *
from human import BLUE_R, RED_R, BROWN_R, DARK_R, GREY, WHITE, COLD, FIELD, PANE
from lm_human import watchtower, curtain_tower, curtain, lookout, rubble
from lm_dwarven import Dwarf

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
TEAL_R = Roof('#3c7484', '#326474', '#2a5462'); SLATE = Roof('#4a5560', '#3e4852', '#323a44'); OLD_R = Roof('#6e6656', '#5c5648', '#484438'); ORANGE_R = Roof('#a84a22', '#90401e', '#743418')
BRICKP = [P('#8e3e2a', None, 0.85, 0.25), P('#7a3424', None, 0.85, 0.25), P('#9c4830', None, 0.85, 0.25)]; WALLP = P('#c8baa0', '#d6c8ac', 0.8, 0.14); GLOOMW = P('#7c8088', '#8e929a', 0.76, 0.2)
GLASSG = Paint('#d8f0c8', dark=1.0, glow=('#98c890', 0.28)); GLASSW = Paint('#ffc050', dark=1.0, glow=('#e09020', 0.28)); GREYB = P('#8a8a80', '#9c9c90', 0.72, 0.35, var='#74746c'); GREYB_D = P('#5c5a54', '#6e6c64', 0.72, 0.35)
SLAB = Stone('#8c8f94', '#7c7f86', '#9a9da0', '#a8aaac', '#666a72', '#464a50'); PALEST = Stone('#a8a294', '#989284', '#b6b0a2', '#beb8aa', '#7c786c', '#565248'); BLACKI = P('#2c2a2c', '#403c3c', 0.65, 0.3, var='#242224'); RUST = P('#5c3e2c', '#745038', 0.68, 0.3)
NETHER = Stone('#94848c', '#84757e', '#a29299', '#aea0a4', '#6c5e68', '#4a4048'); SCORCHED = Stone('#948672', '#847764', '#a49682', '#b0a28e', '#6c6152', '#4a4238'); CREAMW = P('#cdb890', '#dcc8a0', 0.78, 0.18); TILE_R = Roof('#a4401e', '#8c3618', '#6e2a12')

class Town(North2, Dwarf):
    def stretch(self, start, by):
        """Everything made since `start`, that much taller."""
        for bm, _, _ in self.parts[start:]:
            for v in bm.verts: v.co.z *= by
    def course(self, r, a0, a1, z, h, at=(0, 0), thick=0.7):
        """A course of a round wall of great blocks, seen from both sides."""
        n = max(1, round(math.radians(a1 - a0) * r / 1.05))
        for i in range(n): a = a0 + (i + 0.5) * (a1 - a0) / n; t = math.radians(a); self.box((thick * self.r.uniform(0.9, 1.1), math.radians(a1 - a0) / n * r * 1.06, h * 1.02), (at[0] + math.cos(t) * r, at[1] + math.sin(t) * r, z), rot=(0, 0, a), paint=self.st.tones[self.r.randrange(3)], bevel=0.05)
    def lamp(self, x, y, h=1.3, light=GLASSW):
        """A stone lamp-post: a squat pillar, its light under a pointed cap."""
        self.box((0.34, 0.34, h * 0.6), (x, y, 0), paint=self.st.foot, taper=0.85); self.box((0.26, 0.26, 0.26), (x, y, h * 0.6), paint=light); self.cyl(0.3, 0.02, 0.3, (x, y, h * 0.6 + 0.26), n=4, rot=(0, 0, 45), paint=self.st.trim)
    def cask(self, x, y, z, r, L, turn=0, lie=False, tap=True):
        """A great barrel bound in iron, on its end or (`lie`) its side with its head toward -Y."""
        m = self.mark(); self.lathe([(r * 0.8, 0), (r * 0.96, L * 0.25), (r, L * 0.5), (r * 0.96, L * 0.75), (r * 0.8, L)], (0, 0, 0), 14, TIMBER)
        for t, q in ((0.08, 0.9), (0.32, 1.02), (0.68, 1.02), (0.92, 0.9)): self.cyl(r * q, r * q, L * 0.07, (0, 0, L * t - L * 0.035), n=14, paint=IRON)
        self.cyl(r * 0.68, r * 0.68, 0.06, (0, 0, L), n=14, paint=PLANK)
        if tap: self.cyl(r * 0.16, r * 0.12, 0.3, (0, 0, L), n=7, paint=IRON); self.box((r * 0.7, r * 0.12, 0.08), (0, 0, L + 0.28), paint=IRON)
        if lie: self.group(m, rot=(90, 0, 0))
        self.group(m, rot=(0, 0, turn)); self.group(m, loc=(x, y, z))
    def bigwindow(self, x, y, z, w=1.0, h=1.4, glass=GLASSW, frame=TIMBER):
        """A round-headed leaded window in a heavy frame, facing -Y."""
        s = w / 2; arc = [(math.cos(math.pi * i / 8) * s, h - s + math.sin(math.pi * i / 8) * s) for i in range(9)]; f = 1 + 0.32 / w
        self.prism([(x + a * f, z + b * f - 0.1) for a, b in [(-s, 0), (s, 0)] + arc], y - 0.06, y + 0.2, frame); self.prism([(x + a, z + b) for a, b in [(-s, 0.06), (s, 0.06)] + arc], y - 0.12, y + 0.1, glass)
        self.box((0.07, 0.08, h - 0.1), (x, y - 0.13, z + 0.05), paint=TIMBER_D); [self.box((w, 0.08, 0.06), (x, y - 0.13, z + h * t), paint=TIMBER_D) for t in (0.33, 0.62)]
    def clock(self, z, d, r, face, a=0, at=(0, 0)):
        """A clock's face `d` out from the middle, on the side turned `a`."""
        m = self.mark(); self.cyl(r * 1.18, r * 1.18, 0.12, (0, -d, z), rot=(90, 0, 0), n=18, paint=TIMBER_D); self.cyl(r, r, 0.18, (0, -d, z), rot=(90, 0, 0), n=18, paint=face)
        for h in range(12): self.box((0.05, 0.04, r * 0.2), (math.sin(h / 12 * math.tau) * r * 0.8, -d - 0.2, z + math.cos(h / 12 * math.tau) * r * 0.8 - r * 0.1), rot=(0, 0, 0), paint=VOID)
        self.box((0.07, 0.04, r * 0.66), (0, -d - 0.22, z), paint=VOID); self.box((r * 0.5, 0.04, 0.08), (r * 0.22, -d - 0.22, z - 0.04), paint=VOID); self.group(m, rot=(0, 0, a)); self.group(m, loc=(*at, 0))

# ---- the human towns ----
def senttower():
    """Sentinel Tower: a pale drum of huge blocks narrowing to a belt of slit windows, eight great flared teeth, and the broad flagged
    ramp up to its door between stepped kerbs."""
    k = Town('lm_pt_senttower', 801); st = k.st; watchtower(k, (0, 0.95), 1.12); k.stretch(0, 1.28)
    for i in range(5):
        for j in range(4): k.box((0.82, 0.66, 0.42 - i * 0.075 + k.r.random() * 0.05), ((j - 1.5) * 0.8 * (1 + 0.05 * i), -2.35 - i * 0.6, 0), rot=(0, 0, k.r.uniform(-4, 4)), paint=FIELD.tones[(i + j) % 3])
    for q in (-1, 1):
        for i, h in enumerate((1.75, 0.95, 0.75, 0.55)): k.box((0.62, 0.82 if i else 1.0, h), (q * (1.95 + 0.09 * i), -2.0 - i * 0.78, 0), paint=st.tones[i % 3], bevel=0.05); 
        k.box((0.72, 1.1, 0.16), (q * 1.95, -2.0, 1.7), paint=st.trim); k.wall((q * 2.6, -1.5), (q * 4.0, 0.1), 0, 1.0, 2, 3, thick=0.5, paints=FIELD.tones, top=FIELD.trim); k.box((0.66, 0.66, 1.4), (q * 4.0, 0.15, 0), paint=st.trim, taper=0.88)
    k.cart(-3.3, -2.9, 24); k.box((0.09, 0.09, 1.9), (3.1, -3.4, 0), paint=TIMBER_D); k.box((0.75, 0.06, 0.95), (3.1, -3.44, 0.9), paint=BLUECLOTH); k.box((0.3, 0.08, 0.34), (3.1, -3.46, 1.2), paint=GOLD); return k
BLUECLOTH = P('#24408c', '#3658ac', 0.75, 0.2)

def lionspride():
    """The Lion's Pride Inn: plaster and heavy timber under one long blue roof that sags like a saddle between its two high gables, the
    red brick chimney up its face, a big arched window beside it, a tiled porch."""
    k = Town('lm_pt_lionspride', 802, FIELD); W, D, H = 6.6, 3.6, 2.5; y = 0.9; F = y - D / 2
    k.box((W + 0.3, D + 0.3, 0.4), (0, y, 0), paint=k.st.foot); k.box((W, D, H), (0, y, 0.1), paint=WALLP)
    m = k.mark(); k.pitched(D / 2, H, 2.7, -W / 2 - 0.45, W / 2 + 0.45, TEAL_R, rows=7, ends=None, sag=1.15, lift=0.5, over=0.6); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, y, 0))
    m = k.mark(); [k.prism([(-D / 2, H), (D / 2, H), (0, H + 2.25)], q * (W / 2 - 0.1) - 0.1, q * (W / 2 - 0.1) + 0.1, WALLP) for q in (-1, 1)]; k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, y, 0))
    for x in (-W / 2, -0.75, 0.9, W / 2): k.box((0.42, 0.5, H + 0.2), (x, F - 0.12, 0), rot=(-3, 0, 0), paint=TIMBER, taper=0.8)
    k.box((W + 0.2, 0.3, 0.26), (0, F, 1.05), paint=TIMBER); k.box((W + 0.2, 0.3, 0.26), (0, F, H - 0.1), paint=TIMBER)
    # (The cross gable at the right, standing forward; the chimney at the left.)
    k.box((2.5, 1.5, 3.3), (2.1, F - 0.1, 0.1), paint=WALLP); m = k.mark(); k.pitched(1.25, 3.2, 1.9, -0.95, 2.6, TEAL_R, rows=5, ends=WALLP, sag=0.2, lift=0.35, over=0.45); k.group(m, loc=(2.1, F - 0.1, 0)); G = F - 0.87
    for x in (0.9, 3.3): k.box((0.32, 0.36, 3.3), (x, G, 0), paint=TIMBER)
    for z in (1.6, 3.1): k.box((2.7, 0.3, 0.22), (2.1, G, z), paint=TIMBER)
    k.bigwindow(2.1, G - 0.08, 2.0, 1.0, 1.35); [k.box((0.16, 0.24, 1.1), (2.1 + q * 0.95, G - 0.02, 1.9), rot=(0, q * 24, 0), paint=TIMBER) for q in (-1, 1)]
    x = -2.05
    for i in range(16): t = i / 15; w = 1.2 - 0.45 * min(1, t * 1.6); [k.box((w / 2 * 0.96, 0.78 - 0.2 * t, 0.34), (x + s * w / 4, F - 0.32 + 0.2 * t, i * 0.345), paint=BRICKP[(i + (s > 0)) % 3]) for s in (-1, 1)]
    k.box((1.0, 0.85, 0.2), (x, F - 0.12, 5.5), paint=BRICKP[1]); k.box((0.6, 0.45, 0.12), (x, F - 0.12, 5.68), paint=VOID)
    k.bigwindow(-0.02, F - 0.1, 1.35, 1.05, 1.3); k.window(-2.95, F - 0.08, 0.5, 0.5, 0.5, glass=GLASSW)
    # (The porch over the door, on posts.)
    k.box((1.0, 0.2, 1.75), (0.05, F - 0.06, 0), paint=TIMBER_D)
    for s in (-1, 1): k.box((0.2, 0.2, 1.7), (0.05 + s * 0.8, F - 1.25, 0), paint=TIMBER)
    m = k.mark(); k.pitched(0.85, 1.55, 0.75, -1.45, 0.1, TEAL_R, rows=3, ends=None, sag=0.05, over=0.25); k.group(m, loc=(0.05, F, 0))
    k.box((0.09, 0.09, 2.4), (-3.6, -2.4, 0), paint=TIMBER_D); k.box((0.09, 0.9, 0.09), (-3.6, -2.75, 2.2), paint=TIMBER_D); k.box((0.08, 0.6, 0.6), (-3.6, -2.85, 1.55), paint=PLANK); k.box((0.12, 0.36, 0.36), (-3.6, -2.85, 1.67), paint=GOLD)
    k.barrel(3.9, -2.4, 0.36); k.barrel(4.0, -1.6, 0.36); k.bush(-3.9, -0.8, 0.5); return k

def townhall(name, tiles, wall, seed, glass=GLASSW, face=P('#d8d2c0', '#e6e0cc', 0.95, 0.08), belfry=False, wood=TIMBER, stone=GREY):
    """WoW's town hall: a steep-roofed hall across the back, a tall gabled porch with a stone arch up a flight of steps, and at its side a
    timbered tower narrowing up to a square head: a clock on every face, or (`belfry`) an open belfry."""
    k = Town(name, seed, stone); st = k.st; W, D, H = 7.0, 3.5, 2.0; y = 1.2; F = y - D / 2; dk = TIMBER_D
    k.box((W + 0.3, D + 0.3, 0.55), (0, y, 0), paint=st.tones[0]); k.box((W, D, H), (0, y, 0.4), paint=wall)
    m = k.mark(); k.pitched(D / 2, H + 0.4, 2.5, -W / 2 - 0.4, W / 2 + 0.4, tiles, rows=6, ends=wall, sag=0.15, lift=0.35, over=0.6); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(0, y, 0))
    for x in (-W / 2, -W / 2 + 1.3, W / 2 - 1.3, W / 2): k.box((0.26, 0.3, H), (x, F, 0.4), paint=wood)
    k.box((W + 0.2, 0.3, 0.24), (0, F, H + 0.2), paint=wood); k.box((W, 0.26, 0.2), (0, F, 0.5), paint=dk); k.bigwindow(2.85, F - 0.06, 0.95, 0.62, 1.1, glass, wood); k.bigwindow(-3.02, F - 0.06, 0.95, 0.5, 1.0, glass, wood)
    # (The porch, its gable steep and swept.)
    X = 0.95; k.box((2.5, 1.9, 2.5), (X, F - 0.5, 0.35), paint=wall); m = k.mark(); k.pitched(1.25, 2.7, 2.5, -1.75, 1.9, tiles, rows=6, ends=wall, sag=0.1, lift=0.25, bow=-0.3, over=0.55); k.group(m, loc=(X, F, 0)); P0 = F - 1.45
    for s in (-1, 1): k.box((0.3, 0.32, 2.5), (X + s * 1.2, P0, 0.35), paint=wood); k.box((0.2, 0.26, 1.6), (X + s * 0.55, P0 - 0.02, 2.95), rot=(0, -s * 26, 0), paint=wood)
    k.box((2.7, 0.32, 0.26), (X, P0, 2.75), paint=wood); k.bigwindow(X, P0 - 0.1, 3.15, 0.62, 0.8, glass, wood); k.round_door(P0 - 0.05, 1.15, 1.95, 0.7, x=X, wood=False)
    k.steps(P0 - 0.1, 4, 1.7, x=X, rise=0.175, run=0.3)
    # (The tower.)
    T = -1.55; Z = 6.6; ty = F - 0.3; k.box((2.5, 2.5, 0.6), (T, ty, 0), paint=st.tones[1]); k.box((2.3, 2.3, Z), (T, ty, 0), paint=wall if not belfry else GREYB_D, taper=0.62)
    q = k.mark()
    for a in range(4):
        m = k.mark(); g = lambda z: 1.15 * (1 - 0.38 * z / Z)
        for s in (-1, 1): k.tube([(s * g(0), -g(0), 0), (s * g(Z), -g(Z), Z)], 0.16, wood, n=4)
        if belfry: [k.box((2 * g(z) + 0.1, 0.14, Z / 11 * 0.86), (0, -g(z) - 0.03, z), rot=(-3, k.r.uniform(-2, 2), 0), paint=GREYB if i % 2 else GREYB_D) for i, z in enumerate(Z * j / 11 for j in range(11))]
        else:
            for i in range(3):
                z0, z1 = 0.3 + i * Z / 3, 0.3 + (i + 1) * Z / 3 - 0.3; k.box((2 * g(z1) + 0.3, 0.24, 0.2), (0, -g(z1) - 0.03, z1 + 0.1), paint=wood)
                for s in (-1, 1): k.tube([(s * g(z0), -g(z0) - 0.06, z0), (-s * g(z1), -g(z1) - 0.06, z1)], 0.1, wood, n=4)
        k.group(m, rot=(0, 0, 90 * a))
    k.box((2.3, 2.3, 0.22), (0, 0, Z - 0.05), paint=dk); [k.box((0.22, 0.75, 0.22), (x, 0, Z - 0.35), paint=wood) for x in ()]
    if belfry:
        k.hip(2.3, 2.3, Z + 0.05, 0.75, tiles, rows=2, over=0.4, tip=0.55)
        for sx in (-1, 1):
            for sy in (-1, 1): k.box((0.26, 0.26, 1.7), (sx * 0.6, sy * 0.6, Z + 0.6), paint=GREYB)
        for a in range(4): m = k.mark(); [k.box((0.14, 0.2, 0.7), (s * 0.36, -0.62, Z + 1.7), rot=(0, s * 40, 0), paint=GREYB) for s in (-1, 1)]; k.group(m, rot=(0, 0, 90 * a))
        k.lathe([(0.34, 0), (0.24, 0.2), (0.18, 0.45), (0.05, 0.55)], (0, 0, Z + 1.3), 10, GOLD); k.hip(1.5, 1.5, Z + 2.3, 1.5, tiles, rows=4, over=0.3, curve=0.1)
    else:
        k.box((1.95, 1.95, 1.9), (0, 0, Z + 0.1), paint=wood); [k.box((0.2, 0.2, 1.9), (sx * 0.98, sy * 0.98, Z + 0.1), paint=dk) for sx in (-1, 1) for sy in (-1, 1)]; [k.clock(Z + 1.08, 0.94, 0.7, face, 90 * a) for a in range(4)]
        k.box((2.5, 2.5, 0.2), (0, 0, Z + 1.95), paint=dk); k.hip(2.2, 2.2, Z + 2.1, 1.7, tiles, rows=4, over=0.5, curve=0.12); k.cyl(0.06, 0.02, 0.6, (0, 0, Z + 3.8), n=5, paint=IRON)
    k.group(q, loc=(T, ty, 0)); k.lamp(X - 1.6, P0 - 1.4); k.lamp(X + 1.6, P0 - 1.4); k.bush(3.3, F - 1.0, 0.5); k.bush(-3.4, F - 0.9, 0.45); return k

def slabinn(name, st, top, seed, snow=False, cloth=None):
    """The dwarves' inn (Thunderbrew's, the Stoutlager): a battered block of pale slabs under a thick flat roof with a plaited frieze, three
    man-high casks along its open front, a stair at the side, and on the roof the giant keg with its copper pipes, by the mound the upper
    storey stands out of."""
    k = Town(name, seed, st); y = 0.8; W, D, H = 6.8, 4.4, 2.35; F = y - D / 2
    k.prism([(-W / 2 - 0.25, 0), (W / 2 + 0.25, 0), (W / 2 - 0.05, H), (-W / 2 + 0.05, H)], F + 0.65, y + D / 2, st.tones[0]); [k.box((1.0, 1.1, H), (x, F + 0.3, 0), paint=st.tones[2], taper=0.88) for x in (-W / 2 + 0.35, W / 2 - 0.35)]
    k.box((1.1, 0.4, H), (-0.75, F + 0.5, 0), paint=st.tones[1]); k.box((W + 0.5, D + 0.5, 0.5), (0, y, H), paint=st.tones[1]); k.knot(W + 0.4, 0, F - 0.3, H + 0.02, 0.44); k.box((W + 0.9, D + 0.9, 0.16), (0, y, H + 0.48), paint=st.trim)
    k.box((W - 1.4, 0.2, 0.35), (0.6, F + 0.35, 0), paint=st.foot); k.box((3.8, 0.12, H - 0.4), (1.3, F + 0.6, 0.35), paint=VOID)
    for i in range(3): k.cask(0.42 + i * 1.12, F + 0.15, 0.32, 0.5, 1.5)
    k.box((0.85, 0.14, 1.6), (-1.95, F + 0.6, 0.45), paint=TIMBER); k.box((1.1, 0.2, 0.2), (-1.95, F + 0.56, 2.0), paint=st.trim); [k.box((1.3, 0.34, 0.48 - i * 0.12), (-1.95, F + 0.3 - i * 0.32, 0), paint=st.tones[i % 3]) for i in range(4)]
    if cloth: k.box((0.7, 0.07, 1.35), (-0.75, F + 0.26, 0.75), paint=cloth); k.cyl(0.24, 0.24, 0.09, (-0.75, F + 0.26, 1.5), rot=(90, 0, 0), n=10, paint=GOLD); k.box((0.09, 0.1, 0.5), (-0.75, F + 0.2, 0.95), paint=GOLD)
    Z = H + 0.62; k.ball(2.0, (1.6, y + 0.7, Z - 0.35), scale=(1.15, 0.85, 0.75), paint=top, sub=3, jitter=0.12); k.lathe([(1.75, 0), (1.7, 0.7), (1.9, 0.8), (1.9, 1.05), (1.5, 1.2)], (1.75, y + 1.0, Z + 0.35), 12, st.tones[2]); k.box((0.7, 0.2, 0.4), (2.0, y - 0.72, Z + 0.55), paint=GLASSW); k.box((0.9, 0.16, 0.6), (2.0, y - 0.68, Z + 0.45), paint=IRON)
    if snow: k.ball(1.75, (1.75, y + 1.0, Z + 1.4), scale=(1.0, 1.0, 0.25), paint=SNOW, sub=2, jitter=0.05)
    # (The keg: on its side, its head to the front, in its cradle.)
    m = k.mark(); k.cask(0, 0, 0, 0.98, 2.3, lie=True); k.group(m, rot=(0, 0, -12)); k.group(m, loc=(-1.75, y + 1.0, Z + 0.95)); [k.box((2.0, 0.3, 0.42), (-1.75 + 0.1 * q, y - 0.1 + q * 0.7, Z - 0.05), rot=(0, 0, -12), paint=TIMBER_D) for q in (-1, 1)]
    for s in (-1, 1): k.tube([(-1.95 + s * 0.8, F + 0.9, Z + 0.9), (-1.95 + s * 1.1, F + 0.45, Z + 0.75), (-1.95 + s * 1.1, F + 0.4, Z - 0.1)], 0.13, COPPER, n=7)
    for x, yy in ((-3.3, F - 1.5), (3.3, F - 1.3)): k.lamp(x, yy, 1.4)
    if snow: k.snow([(-3.6, y + 0.8, 0, 0.8, 0.45), (3.8, y - 0.4, 0, 0.7, 0.4), (-0.4, F - 1.1, 0, 0.5, 0.2)]); k.ball(1.0, (-1.3, y - 1.4, Z), scale=(1.6, 0.6, 0.22), paint=SNOW, sub=2)
    else: k.wall((2.2, F - 1.4), (3.9, F - 0.8), 0, 0.42, 1, 4, thick=0.3); k.bush(-3.9, F + 0.2, 0.45)
    return k
COPPER = P('#8a5a34', '#a87448', 0.72, 0.25)

def foothold(name='lm_pt_foothold', st=WHITE, tiles=BLUE_R, wood=TIMBER, seed=814, door=P('#a04a28', '#b85e38', 0.85, 0.2)):
    """Theramore's Foothold Citadel: two square towers of smooth pale stone, drawn in as they rise, the right one the taller, timber up every
    corner and round their waists, under low blue roofs on brackets; between them a pedimented hall with a deep arch over a red door."""
    k = Town(name, seed, st); y = 1.2; F = y - 1.5
    def tower(X, h, w0=3.0, w1=2.2):
        q = k.mark(); W = lambda z: (w0 + (w1 - w0) * (1 - (1 - min(1, z / (h * 0.8))) ** 1.5)) / 2; zs = [0.4 + (h - 0.4) * i / 5 for i in range(6)]; k.box((w0 + 0.3, w0 + 0.3, 0.42), (0, 0, 0), paint=st.trim)
        k.mesh([(sx * W(z), sy * W(z), z) for z in zs for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [[4 * i + j, 4 * i + (j + 1) % 4, 4 * i + 4 + (j + 1) % 4, 4 * i + 4 + j] for i in range(5) for j in range(4)] + [[20, 21, 22, 23]], st.tones[2])
        for a in range(4):   # a few blocks standing proud of the smooth face, and the timbers
            m = k.mark(); [k.box((bw, 0.08, 0.5), (bx * W(z) , -W(z + 0.25) - 0.0, z), paint=st.tones[k.r.randrange(2)]) for z, bx, bw in ((0.75, -0.45, 0.8), (1.5, 0.4, 0.95), (h * 0.5, -0.3, 0.8), (h * 0.64, 0.35, 0.7), (h * 0.79, -0.2, 0.6))]
            k.tube([(-W(z), -W(z), z) for z in zs], [0.17, 0.16, 0.15, 0.14, 0.14, 0.14], wood, n=4); z = h * 0.38; k.box((W(z) * 2 + 0.34, 0.2, 0.2), (0, -W(z) - 0.08, z), paint=wood)
            [k.box((0.18, 0.2, 0.55), (dx * W(z), -W(z) - 0.12, z - 0.5), rot=(18, 0, 0), paint=wood) for dx in (-0.55, 0.55)]; [k.box((0.17, 0.85, 0.2), (dx, -w1 / 2 - 0.3, h - 0.55), rot=(-36, 0, 0), paint=wood) for dx in (-0.8, -0.27, 0.27, 0.8)]; k.group(m, rot=(0, 0, 90 * a))
        k.box((w1 + 1.0, w1 + 1.0, 0.2), (0, 0, h), paint=TIMBER_D); k.hip(w1 + 1.0, w1 + 1.0, h + 0.18, 1.15, tiles, rows=4, over=0.12); k.group(q, loc=(X, y - 0.1, 0))
    tower(-3.05, 5.7); tower(3.05, 6.9)
    k.house(3.4, 3.0, 0, 3.6, 5, at=(0, y), nw=5, nd=3, corners=False); k.box((3.5, 0.5, 0.22), (0, F, 3.45), paint=st.trim); [k.box((0.2, 0.3, 0.24), (-1.45 + i * 0.36, F - 0.12, 3.22), paint=st.foot) for i in range(9)]
    k.prism([(-1.75, 3.65), (1.75, 3.65), (0, 4.85)], F - 0.12, F + 0.3, st.tones[2]); m = k.mark(); k.pitched(1.65, 3.8, 1.2, -1.6, 1.5, tiles, rows=4, over=0.3); k.group(m, loc=(0, y, 0)); [k.box((0.17, 0.2, 0.2), (s * (0.3 + 0.32 * i), F - 0.2, 4.45 - i * 0.23), paint=st.foot) for s in (-1, 1) for i in range(4)]; k.box((0.34, 0.16, 0.42), (0, F - 0.16, 3.82), paint=st.foot)
    for s in (-1, 1):
        for z in (0.75, 2.35): k.box((0.28, 0.2, 0.42), (s * 1.38, F - 0.02, z), paint=VOID); k.ball(0.14, (s * 1.38, F - 0.05, z + 0.42), scale=(1, 0.5, 1), paint=VOID, sub=1); k.box((0.42, 0.26, 0.12), (s * 1.38, F - 0.04, z + 0.55), paint=st.trim)
    for r, d, p in ((1.02, 0.55, st.trim), (0.78, 0.3, st.foot)):
        for i in range(9): t = math.pi * (i + 0.5) / 9; m = k.mark(); k.box((r * 0.4, d, 0.26), (0, 0, r - 0.02), paint=p); k.group(m, rot=(0, math.degrees(math.pi / 2 - t), 0)); k.group(m, loc=(0, F - d / 2 + 0.1, 1.55))
        for s in (-1, 1): k.box((0.26, d, 1.6), (s * (r + 0.11), F - d / 2 + 0.1, 0), paint=p)
    k.prism([(math.cos(math.pi * i / 10) * 0.78, 1.55 + math.sin(math.pi * i / 10) * 0.78) for i in range(11)] + [(-0.78, 0), (0.78, 0)], F - 0.08, F + 0.1, st.tones[1]); k.box((0.95, 0.16, 1.85), (0, F - 0.12, 0.15), paint=door); k.box((0.05, 0.2, 1.85), (0, F - 0.13, 0.15), paint=IRON); [k.box((0.95, 0.2, 0.07), (0, F - 0.13, 0.15 + z), paint=IRON) for z in (0.4, 1.4)]
    k.box((2.4, 1.6, 0.16), (0, F - 0.9, 0), paint=st.tones[0]); k.box((1.9, 0.5, 0.08), (0, F - 1.9, 0), paint=st.foot)
    for s in (-1, 1):   # the low wall before it, its posts, the city's shields and the cypresses
        k.box((2.7, 0.3, 0.5), (s * 2.6, F - 1.25, 0), paint=st.tones[1]); k.box((2.8, 0.38, 0.12), (s * 2.6, F - 1.25, 0.5), paint=st.trim); [k.box((0.36, 0.42, 0.78), (s * x, F - 1.25, 0), paint=st.tones[2]) for x in (1.3, 4.0)]
        [k.cypress(s * x, F - 0.7, h) for x, h in ((1.75, 1.7), (4.35, 1.5))]
    return k

def citadel(name, st, tiles, seed, flat=False, door=P('#a04a38', '#b85e48', 0.85, 0.2)):
    """The great keep of Menethil, Theramore and Westbrook: two huge swollen towers under tiled caps on timber brackets, and between them a
    gabled front with a deep arch keyed with a stone skull over a red door."""
    k = Town(name, seed, st); y = 1.2
    for s in (-1, 1):
        X = s * 2.75; h = 6.3 if (s > 0 and not flat) else 5.4; prof = ((0, 1.5), (0.7, 1.42), (h * 0.35, 1.45), (h * 0.62, 1.3), (h * 0.85, 1.08), (h, 1.02)); q = k.mark()
        for a, b in zip(prof, prof[1:]):
            rows = max(1, round((b[0] - a[0]) / 0.8)); k.drum(a[1] * 1.12, b[1] * 1.12, a[0], b[0], rows, n=12, at=(0, 0), proud=0.07)
        for a in range(8): t = (a + 0.5) / 8 * 360; m = k.mark(); k.tube([(0, -r * 1.12 - 0.02, z) for z, r in prof], [0.17, 0.15, 0.13, 0.13, 0.12, 0.12], st.trim, n=4); k.group(m, rot=(0, 0, t))
        k.ring(1.62, h * 0.36, 0.24, n=8, paint=TIMBER)
        for a in range(8): m = k.mark(); k.box((0.2, 1.0, 0.22), (0, -1.35, h - 0.55), rot=(-38, 0, 0), paint=TIMBER); k.box((0.18, 0.3, 0.5), (0, -1.55, h * 0.36 - 0.4), rot=(30, 0, 0), paint=TIMBER); k.group(m, rot=(0, 0, 45 * a))
        k.cyl(1.55, 1.62, 0.3, (0, 0, h), n=8, paint=TIMBER_D); k.hip(3.1, 3.1, h + 0.28, 0.6 if flat else 1.35, tiles, rows=3, n=8, over=0.2); k.group(q, loc=(X, y - 0.15, 0))
    k.house(3.2, 3.0, 0, 3.6, 5, at=(0, y), nw=5, nd=3, corners=False); F = y - 1.5; k.box((3.5, 0.5, 0.24), (0, F, 3.5), paint=st.trim); [k.box((0.2, 0.3, 0.26), (-1.45 + i * 0.36, F - 0.12, 3.26), paint=st.foot) for i in range(9)]
    k.prism([(-1.75, 3.7), (1.75, 3.7), (0, 4.95)], F - 0.12, F + 0.3, st.tones[2]); m = k.mark(); k.pitched(1.65, 3.8, 1.25, -1.6, 1.5, tiles, rows=4, over=0.3); k.group(m, loc=(0, y, 0)); [k.box((0.17, 0.2, 0.2), (s * (0.3 + 0.32 * i), F - 0.2, 4.55 - i * 0.235), paint=st.foot) for s in (-1, 1) for i in range(4)]
    for s in (-1, 1): [(k.box((0.3, 0.2, 0.55), (s * 1.28, F - 0.02, z), paint=VOID), k.box((0.5, 0.26, 0.14), (s * 1.28, F - 0.04, z + 0.52), paint=st.trim)) for z in (1.2, 2.5)]
    # (The arch.)
    for r, d, p in ((1.12, 0.55, st.trim), (0.86, 0.3, st.foot)):
        for i in range(9): t = math.pi * (i + 0.5) / 9; m = k.mark(); k.box((r * 0.4, d, 0.26), (0, 0, r - 0.02), paint=p); k.group(m, rot=(0, math.degrees(math.pi / 2 - t), 0)); k.group(m, loc=(0, F - d / 2 + 0.1, 1.55))
        for s in (-1, 1): k.box((0.28, d, 1.6), (s * (r + 0.12), F - d / 2 + 0.1, 0), paint=p)
    k.prism([(math.cos(math.pi * i / 10) * 0.86, 1.55 + math.sin(math.pi * i / 10) * 0.86) for i in range(11)] + [(-0.86, 0), (0.86, 0)], F - 0.08, F + 0.1, st.tones[1]); k.box((1.0, 0.16, 1.95), (0, F - 0.12, 0.15), paint=door); [k.box((1.0, 0.2, 0.07), (0, F - 0.13, 0.15 + z), paint=IRON) for z in (0.4, 1.0, 1.6)]
    k.ball(0.27, (0, F - 0.52, 2.85), scale=(1, 0.9, 1.1), paint=st.trim, sub=2); [k.ball(0.07, (s * 0.1, F - 0.76, 2.86), paint=VOID, sub=1) for s in (-1, 1)]; k.box((0.26, 0.2, 0.16), (0, F - 0.6, 2.52), paint=st.trim)
    k.box((2.6, 1.5, 0.16), (0, F - 0.85, 0), paint=st.tones[0]); k.box((2.0, 0.5, 0.08), (0, F - 1.8, 0), paint=st.foot)
    for s in (-1, 1): k.box((0.26, 1.5, 0.62), (s * 1.35, F - 0.9, 0), paint=st.trim); [k.box((0.36, 0.36, 0.85), (s * 1.35, F - 0.35 - 1.3 * i, 0), paint=st.tones[2]) for i in range(2)]; k.cypress(s * 1.95, F - 0.95, 1.7)
    return k

def nethergarde():
    """Nethergarde Keep: dusty violet stone, square piers each under a wide overhanging slab, a toothed gatehouse slitted over its arch, and
    the keep's small shingled lookout behind."""
    k = Town('lm_pt_nethergarde', 807, NETHER); st = k.st; S = Roof('#7c5a42', '#6a4c38', '#54402e')
    def pier(x, y, w, h): k.house(w, w, 0, h, max(2, round(h / 0.75)), at=(x, y), nw=2, nd=2, corners=False); k.box((w * 1.24, w * 1.24, 0.5), (x, y, 0), paint=st.foot, taper=0.86); k.box((w * 1.1, w * 1.1, 0.3), (x, y, h - 0.75), paint=st.trim); k.box((w * 1.28, w * 1.28, 0.34), (x, y, h), paint=st.tones[2], taper=1.08); k.box((w * 1.38, w * 1.38, 0.14), (x, y, h + 0.34), paint=st.foot)
    for s in (-1, 1): pier(s * 1.75, -1.1, 1.35, 3.6); pier(s * 3.45, 0.7, 1.25, 3.0); pier(s * 3.0, 3.1, 1.2, 2.8); k.wall((s * 2.2, -0.8), (s * 3.2, 0.2), 0, 1.9, 3, 2, thick=0.6, top=st.trim); k.wall((s * 3.4, 1.2), (s * 3.05, 2.6), 0, 1.9, 3, 2, thick=0.6, top=st.trim)
    k.house(2.5, 1.4, 0, 4.1, 6, at=(0, -0.7), nw=4, nd=2, corners=False); k.box((2.7, 1.6, 0.24), (0, -0.7, 4.0), paint=st.trim); [k.box((0.42, 0.34, 0.55), (-1.05 + i * 0.7, -1.35, 4.2), paint=st.tones[i % 3]) for i in range(4)]
    k.round_door(-1.42, 1.15, 2.0, 0, wood=False); [k.box((0.18, 0.2, 0.5), (-0.75 + i * 0.5, -1.45, 2.95), paint=VOID) for i in range(4)]; [k.box((0.07, 0.1, 1.5), (-0.36 + i * 0.24, -1.4, 0.5), paint=IRON) for i in range(4)]
    for s in (-1, 1): lookout(k, s * 1.0, 0.4, 1.0, 4.0, S, 0.9)
    k.house(2.8, 2.6, 0, 4.4, 6, at=(0, 2.3), nw=4, nd=4, corners=False); k.cyl(1.5, 1.95, 0.7, (0, 2.3, 4.3), n=8, paint=st.trim); k.cyl(1.75, 1.75, 1.0, (0, 2.3, 5.0), n=8, paint=st.tones[1])
    for a in range(8): m = k.mark(); k.box((0.42, 0.14, 0.62), (0, -1.68, 5.2), paint=GLASSW if a % 2 == 0 else VOID); k.group(m, rot=(0, 0, 45 * a + 22.5)); k.group(m, loc=(0, 2.3, 0))
    k.hip(3.7, 3.7, 6.0, 1.5, S, at=(0, 2.3), rows=4, n=8, over=0.2, curve=0.1); [k.box((0.8, 0.6, 0.08), (0.7 * (i % 3 - 1), -2.2 - 0.55 * (i // 3), 0), rot=(0, 0, k.r.uniform(-6, 6)), paint=st.foot) for i in range(9)]
    for s in (-1, 1): k.torch(s * 1.05, -2.3, 1.5)
    return k

def lhchapel():
    """Light's Hope Chapel: whitewashed boards on fieldstone, a square bell tower with an orange tiled cap and a white spire, the nave
    running back under the same tiles."""
    k = Town('lm_pt_lhchapel', 808, FIELD); m = k.mark(); W = P('#a8a898', '#bcbcaa', 0.78, 0.2, var='#969688'); k.belfry(2.1, 5.2, W, ORANGE_R, (3.2, 4.4)); k.cyl(0.2, 0.0, 1.9, (0, 0, 7.3), n=8, paint=W); k.group(m, loc=(0, -1.5, 0))
    m = k.mark(); k.pitched(0.7, 1.8, 0.6, -0.8, 0.1, ORANGE_R, rows=2, over=0.2); k.group(m, loc=(0, -2.55, 0)); [k.box((0.14, 0.14, 1.75), (s * 0.7, -3.25, 0), paint=TIMBER_D) for s in (-1, 1)]
    for s in (-1, 1): k.low_wall([(s * 1.5, -3.6), (s * 3.2, -3.1)], 0.6); k.cypress(s * 2.6, -1.6, 2.4)
    k.graves([(2.5, 0.2), (3.1, 1.2), (-2.7, 0.6)]); k.torch(-1.4, -2.9, 1.4); return k

def irontower_t():
    """Thorium Point's tower: a black-iron pyramid panelled and riveted between raking ribs, a railed gallery half-way up, a hipped block
    of an upper storey with lit shutters, a chimney at its peak."""
    k = Town('lm_pt_thoriumtower', 809, Stone('#5c4c44', '#50423c', '#68574e', '#74625a', '#443832', '#2c2422')); st = k.st; Y = 0.5; H = 5.4; g = lambda z: 3.0 - 1.75 * z / H
    k.box((6.6, 6.6, 0.4), (0, Y, 0), paint=st.foot, taper=0.97); q = k.mark(); k.box((6.0, 6.0, H), (0, 0, 0.1), paint=BLACKI, taper=g(H) / g(0))
    for a in range(4):
        m = k.mark(); [k.tube([(x * g(0), -g(0) - 0.05, 0.1), (x * g(H), -g(H) - 0.05, H)], 0.17 if abs(x) > 0.9 else 0.12, RUST, n=4) for x in (-1, -0.33, 0.33, 1)]
        for z0, z1 in ((0.7, 2.3), (3.2, 4.8)):
            for c in (-0.66, 0, 0.66):
                if c == 0 and z0 < 1 and a == 0: continue
                u, v = g(z0), g(z1); k.mesh([((c + d * 0.2) * (u if j == 0 else v), -(u if j == 0 else v) - e, z0 if j == 0 else z1) for e in (0.0, 0.09) for j, d in ((0, -1), (0, 1), (1, 1), (1, -1))], [[0, 1, 2, 3], [4, 5, 6, 7]] + [[i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i] for i in range(4)], STEELD)
        for z in (0.4, 2.55, 5.1): k.box((2 * g(z) + 0.2, 0.2, 0.2), (0, -g(z) - 0.03, z), paint=RUST)
        k.group(m, rot=(0, 0, 90 * a))
    k.box((5.6, 5.6, 0.2), (0, 0, 2.75), paint=BLACKI)
    for a in range(4): m = k.mark(); [k.box((0.12, 0.12, 0.6), (-2.7 + i * 0.9, -2.72, 2.9), paint=RUST) for i in range(7)]; k.box((5.5, 0.1, 0.1), (0, -2.72, 3.42), paint=RUST); k.box((0.24, 1.2, 0.2), (0, -2.2, 2.3), rot=(-30, 0, 0), paint=RUST); k.group(m, rot=(0, 0, 90 * a))
    k.box((3.5, 3.5, 0.3), (0, 0, H - 0.05), paint=RUST); k.box((3.1, 3.1, 1.3), (0, 0, H + 0.2), paint=BLACKI, taper=0.86)
    for a in range(4): m = k.mark(); [(k.box((0.55, 0.16, 0.55), (x, -1.5, H + 0.5), rot=(-8, 0, 0), paint=LITF), k.box((0.07, 0.22, 0.6), (x, -1.5, H + 0.5), rot=(-8, 0, 0), paint=IRON)) for x in (-0.75, 0.75)]; k.box((0.3, 0.14, 0.9), (0, -1.48, H + 0.35), rot=(-8, 0, 0), paint=RUST); k.group(m, rot=(0, 0, 90 * a))
    k.hip(2.9, 2.9, H + 1.45, 1.0, Roof('#3a3230', '#302a28', '#4c3a30'), rows=3, over=0.35, tip=0.3); k.box((0.75, 0.75, 1.3), (0.3, 0.2, H + 1.9), paint=st.tones[1]); k.box((0.95, 0.95, 0.2), (0.3, 0.2, H + 3.1), paint=RUST); k.group(q, loc=(0, Y, 0))
    F = Y - 3.0; k.prism([(-0.75, 0.1), (0.75, 0.1), (0.75, 1.5), (0.35, 1.95), (-0.35, 1.95), (-0.75, 1.5)], F - 0.22, F + 0.5, RUST); k.prism([(-0.52, 0.1), (0.52, 0.1), (0.52, 1.4), (0.25, 1.7), (-0.25, 1.7), (-0.52, 1.4)], F - 0.3, F + 0.3, VOID); k.box((1.8, 0.9, 0.2), (0, F - 0.6, 0), paint=st.tones[1])
    for s in (-1, 1): k.torch(s * 1.35, F - 0.75, 1.5)
    k.keg(3.1, F - 0.5, 0.4); k.crates([(-3.0, F - 0.5, 0.7, 12)]); return k
STEELD = P('#4a4240', '#5e5450', 0.68, 0.3, var='#3e3836'); LITF = Paint('#ff9030', dark=1.0, glow=('#e06818', 0.3))

def morganruin():
    """Morgan's Vigil's old tower: a drum of scorched blocks broken off slantwise, its stair choked with its own rubble."""
    k = Town('lm_pt_morganruin', 810, SCORCHED); st = k.st; k.drum(2.75, 2.35, 0, 2.6, 4, n=12, at=(0, 0.8), proud=0.14); k.ring(2.5, 2.5, 0.24, (0, 0.8)); k.cyl(1.9, 1.9, 0.1, (0, 0.8, 2.6), n=12, paint=EARTH)
    for z, a0, a1 in ((2.7, -48, 226), (3.45, -30, 205), (4.2, 0, 190), (4.95, 25, 170), (5.7, 40, 120), (6.4, 55, 88)): k.course(2.05 - (z - 2.7) * 0.05, a0, a1, z, 0.75, (0, 0.8))
    k.round_door(-1.75, 1.1, 1.8, 0, wood=False)
    for i in range(26): a = math.radians(k.r.uniform(150, 390)); d = k.r.uniform(2.4, 4.0); s = k.r.uniform(0.35, 0.85) * (1.35 - d * 0.2); x, y = math.cos(a) * d, 0.8 + math.sin(a) * d; k.box((s * 1.4, s, s), (x, y, -0.06), rot=(k.r.uniform(-20, 20), k.r.uniform(-20, 20), k.r.uniform(0, 180)), paint=st.tones[i % 3]) if abs(x) > 0.9 or y > -1.2 else None
    for s in (-1, 1): k.box((0.8, 0.8, 1.5), (s * 3.0, -2.2, 0), paint=st.tones[1]); k.box((1.0, 1.0, 0.24), (s * 3.0, -2.2, 1.5), paint=st.trim); k.cyl(0.42, 0.55, 0.3, (s * 3.0, -2.2, 1.74), n=8, paint=st.foot)
    k.fire(-1.9, -3.0, 0.8); return k

def bootybay():
    """Booty Bay: a cream-washed house under red tiles with a stumpy lighthouse rising out of it, all up on piles, and at its side the
    ship's hull they made a home of."""
    k = Town('lm_pt_bootybay', 811, SCORCHED); Z = 1.1; W = 5.4
    for x in (-3.9, -2.3, -0.7, 0.9, 2.5, 3.9):
        for y in (-1.5, 0.4, 2.4): k.cyl(0.17, 0.15, Z + (0.9 if y == -1.5 and abs(x) > 3 else 0), (x, y, 0), n=7, paint=TIMBER, rot=(k.r.uniform(-3, 3), k.r.uniform(-3, 3), 0))
    for i in range(21): k.box((0.38, 4.6, 0.12), (-4.0 + i * 0.4, 0.5, Z + k.r.uniform(-0.02, 0.03)), paint=PLANK if i % 3 else OLDWOOD)
    k.box((3.6, 2.6, 1.9), (-1.9, 1.3, Z + 0.1), paint=CREAMW); m = k.mark(); k.pitched(1.3, Z + 1.95, 1.3, -2.1, 2.1, TILE_R, rows=5, ends=CREAMW, over=0.4); k.group(m, rot=(0, 0, 90)); k.group(m, loc=(-1.9, 1.3, 0))
    k.bigwindow(-2.9, -0.04, Z + 0.55, 0.6, 0.95); k.round_door(-0.02, 0.85, 1.55, Z + 0.08, x=-1.5, wood=False, deep=0.3); k.box((3.7, 0.16, 0.18), (-1.9, -0.02, Z + 0.1), paint=TIMBER)
    X = 0.35; k.lathe([(1.05, 0), (0.85, 2.0), (0.75, 4.1), (1.05, 4.35), (1.05, 4.55)], (X, 1.5, Z + 0.05), 10, CREAMW); k.ring(0.94, Z + 2.0, 0.2, (X, 1.5), n=10, paint=TILE_R.rows[0]); k.cyl(0.6, 0.6, 0.85, (X, 1.5, Z + 4.6), n=8, paint=GLASSW)
    for i in range(8): a = i / 8 * math.tau; k.box((0.1, 0.1, 0.9), (X + math.cos(a) * 0.68, 1.5 + math.sin(a) * 0.68, Z + 4.58), paint=TIMBER); k.box((0.08, 0.08, 0.4), (X + math.cos(a) * 1.0, 1.5 + math.sin(a) * 1.0, Z + 4.58), paint=TIMBER)
    k.hip(1.6, 1.6, Z + 5.45, 0.95, TILE_R, at=(X, 1.5), rows=3, n=8, over=0.3); k.window(X, 0.62, Z + 2.6, 0.4, 0.6, glass=GLASSW)
    # (The hull, stern on.)
    m = k.mark(); prof = [(-1.15, 2.9), (-1.35, 1.9), (-1.25, 0.9), (-0.7, 0.15), (0, -0.1), (0.7, 0.15), (1.25, 0.9), (1.35, 1.9), (1.15, 2.9)]; k.prism(prof, -1.7, 2.0, REDPLANK); k.prism([(x * 1.06, z * 1.02 + 0.02) for x, z in prof], -1.8, -1.6, TIMBER)
    for z in (0.95, 1.95): k.box((2.7, 0.16, 0.16), (0, -1.86, z), paint=TIMBER_D)
    [k.window(x, -1.84, 2.1, 0.45, 0.5, glass=GLASSW) for x in (-0.6, 0.6)]; k.window(0, -1.84, 1.15, 0.5, 0.45, glass=GLASSW); k.box((2.7, 4.0, 0.18), (0, 0.15, 2.85), paint=PLANK); k.hip(2.3, 2.6, 3.0, 0.9, TILE_R, at=(0, 0.4), rows=3, over=0.2); k.group(m, rot=(0, 7, 14)); k.group(m, loc=(2.7, 0.7, Z - 0.3))
    for i in range(6): k.box((1.5, 0.36, 0.1), (-1.5, -2.0 - i * 0.32, Z - 0.08 - i * 0.18), paint=OLDWOOD if i % 2 else PLANK)
    k.tube([(-3.9, -1.5, Z + 0.8), (-3.0, -1.6, Z + 0.55), (-2.3, -1.6, Z + 0.7)], 0.05, ROPE, n=4); k.barrel(-3.5, -2.6, 0.38); k.barrel(-2.9, -3.0, 0.38); k.crate(1.2, -2.4, 0.7, 20); return k

ALL = { 'senttower': senttower, 'lionspride': lionspride, 'lakehall': lambda: townhall('lm_pt_lakehall', Roof('#702018', '#5e1a14', '#461410'), WALLP, 803), 'darkhall': lambda: townhall('lm_pt_darkhall', DARK_R, GLOOMW, 804, GLASSG, GLASSG, wood=P('#4a4650', '#5c5862', 0.72, 0.3), stone=COLD),
    'southhall': lambda: townhall('lm_pt_southhall', OLD_R, GREYB, 805, belfry=True, wood=P('#665e54', '#786e62', 0.72, 0.3)),
    'thunderbrew': lambda: slabinn('lm_pt_thunderbrew', SLAB, SNOW, 806, True), 'stoutlager': lambda: slabinn('lm_pt_stoutlager', PALEST, Paint('#4c6a2a', top='#6e8a3a', dark=0.65, blotch=0.35), 812, cloth=REDCLOTH),
    'menethilkeep': lambda: citadel('lm_pt_menethilkeep', PALEST, SLATE_B, 813, True), 'foothold': foothold, 'nethergarde': nethergarde, 'lhchapel': lhchapel, 'thoriumtower': irontower_t, 'morganruin': morganruin, 'bootybay': bootybay }
SLATE_B = Roof('#3c5a78', '#324c68', '#2a4058')
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
