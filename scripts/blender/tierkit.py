# What Tiers 2, 2.5 and 3 (tiers.py, tier2.py, tier25.py, tier3.py) are built from: one set of builders that work on any
# of the three heroes' bodies (the Knight's, the Rogue's, the Mage's), over armourkit, platekit, leatherkit and tier1kit,
# and more patterns for their atlases. A set paints the swatches it wants by name (Set.paint) and lays its parts with a Kit.
import math
import numpy as np
from contextlib import contextmanager
from gnollkit import Part, V, tube, ball, blade_geo, ss
from armourkit import *
from platekit import Form, Sheet, chest_form, face_helm, patch, ribbon, sheet, worn, edged, engraved, rolled, value, tone
from leatherkit import *
from tier1kit import *

UP, FRONT, BACK = (0, 0, 1), (0, -1, 0), (0, 1, 0)
SPINE = {'spine': 0.6, 'chest': 0.4}
LX = 0.171
Q = V(0.44, 0, 1.13)      # where a shoulder piece stands (tier1kit.SHO), and the way it leans
AX = V(0.42, 0, 1).normalized()


class Swatches:
    """A set's swatches by name, given places on the 8 x 4 atlas in turn (names ending _g, the glowing ones, kept off its side columns)."""
    def __init__(self, names):
        free = [(r, c) for r in range(4) for c in range(8)]; inner = [s for s in free if 0 < s[1] < 7]
        for n in sorted(names, key=lambda n: not n.endswith('_g')):
            s = inner[0] if n.endswith('_g') else free[0]
            free.remove(s); inner = [x for x in inner if x != s]; setattr(self, n, s)


class Kit:
    def __init__(self, who, rig, mats, sw):
        self.who, self.rig, self.mats, self.w = who, rig, mats, sw
        self.objs = {s: [] for s in SLOTS}; self.head, self.helmed, self.hooded = [], False, False  # (a helm's parts, shaped and laid together once all are made: `finish`)
        self.hc = (0.0, -0.04) if who == 'Knight' else (0.0, -0.03)

    # ── Parts ──
    @contextmanager
    def on(self, slot, m='matte', mirror=False, stand=False):
        """A part being built in `slot` (metal, matte or glow), laid on both sides with mirror; `stand`: a shoulder piece placed
        by the shoulder but moving mostly with the chest."""
        p = Part(f'Tier_{slot}_{len(self.objs[slot])}', self.mats[m])
        if stand: p.anchor = 'upperarm.l'
        yield p
        if slot == 'head': self.head.append((p, mirror)); return
        lay(self.objs, slot, p, mirror, trunk_form if self.who == 'Knight' and slot in ('chest', 'waist') and not stand else None)
    def finish(self):
        """The helm's parts bent to a head's shape if it is a helm or a hood (not a band, or a mantle), and laid."""
        form = helm_form if self.helmed else hood_form if self.hooded else None
        for p, mirror in self.head: lay(self.objs, 'head', p, mirror, None if getattr(p, 'loose', False) else form)
        self.head = []
    def shell(self, slot, src, keep, off, sw, axis='z', m='matte'):
        self.objs[slot].append(shell(src, keep, off, sw, self.mats[m], f'Tier_{slot}_{len(self.objs[slot])}', axis=axis))
    def body(self, sw, off=0.02, lo=0.36, hi=1.27, m='matte', pouch=None):
        """His body's own shape (the Mage's: none low behind, where the cape hangs close, and the pouches at the belt in `pouch`)."""
        mage = self.who == 'Mage'; low = lambda q: mage and q.z < 0.62 and q.y > 0.15; bag = lambda q: mage and 0.5 < q.z < 0.88 and q.y < -0.215 and abs(q.x) > 0.09
        self.shell('chest', f'{self.who}_Body', lambda q: lo <= q.z <= hi and not low(q) and not bag(q), off, sw, m=m)
        if mage: self.shell('chest', f'{self.who}_Body', bag, off, pouch or sw, m=m)
    def arm(self, slot, sw, off=0.012, lo=None, hi=None, m='matte'):
        lo, hi = lo if lo is not None else (0.0 if slot == 'shoulders' else 0.5), hi if hi is not None else (0.55 if slot == 'shoulders' else 0.98)
        for s in ('Left', 'Right'): self.shell(slot, f'{self.who}_Arm{s}', lambda q: lo <= abs(q.x) <= hi, off, sw, axis='x', m=m)
    def leg(self, slot, sw, off=0.013, lo=None, hi=None, m='matte'):
        lo, hi = lo if lo is not None else (0.2 if slot == 'legs' else -1), hi if hi is not None else (0.53 if slot == 'legs' else 0.25)
        for s in ('Left', 'Right'): self.shell(slot, f'{self.who}_Leg{s}', lambda q: lo <= q.z <= hi, off, sw, m=m)
    def cape(self, sw):
        own_cape(self.objs, 'chest', f'{self.who}_Cape', sw, self.rig, self.mats['matte'], f'Tier_chest_{len(self.objs["chest"])}', off=0.12 if self.who == 'Mage' else 0.075)
    def gem(self, slot, sw, at, r, bones, mirror=False, stand=False, m='glow', rings=4, sides=8):
        with self.on(slot, m, mirror, stand) as p: ball(p, sw, at, r, bones, rings=rings, sides=sides)

    # ── Sheets round him ──
    def HD(self, rx, ry, rows, a0=0, a1=360, **k): return Sheet((*self.hc, 0), UP, FRONT, rx, ry, rows, a0, a1, **k)
    def BD(self, rx, ry, rows, a0=0, a1=360, front=FRONT, **k): return Sheet((0, 0, 0), UP, front, rx, ry, rows, a0, a1, **k)
    def ARM(self, x, r, rows, a=180, front=UP): return Sheet((x, 0, 1.107), (-1, 0, 0), front, r, r, rows, -a, a)
    def LEG(self, rx, ry, rows, a=180, front=FRONT, **k): return Sheet((LX, 0, 0), UP, front, rx, ry, rows, -a, a, **k)

    # ── The head ──
    def skullcap(self, p, sw, rx=0.43, ry=0.475, top=2.16, rim=None, keel=0.0, low=1.8, a=180, k=1.0):
        self.helmed = True; s = self.HD(rx, ry, [(top - 0.012, 0.17 * k), (top - 0.045, 0.37 * k), (top - 0.105, 0.63 * k), (top - 0.19, 0.84), (top - 0.27, 0.94), (low, 1.0)], -a, a, keel=keel); sheet(p, sw, HEAD, s, ns=18, cap=top, rim=rim, rim_w=0.025); return s
    def sides(self, p, sw, a=76, rim=None, rows=((1.86, 0.98), (1.65, 1.03), (1.42, 1.04), (1.22, 1.15)), rx=0.44, ry=0.46, **k):
        """The back and sides of a helm, open in front from a degrees either side."""
        self.helmed = True; rows = [(rows[0][0], rows[0][1] * 0.93, *rows[0][2:]), *rows[1:]]; full = rows[:1]
        for r, q in zip(rows, rows[1:]):
            if r[0] - q[0] > 0.14 and len(r) == len(q): full.append(tuple((u + v) / 2 for u, v in zip(r, q)))   # a corner between, so it bends round the head and not across it
            full.append(q)
        s = self.HD(rx, ry, full, a, 360 - a); sheet(p, sw, HEAD, s, ns=14, rim=rim, rim_w=0.03, **k); return s
    def inside(self, sw, a=98, rows=((1.88, 1.0), (1.74, 1.02), (1.6, 1.03), (1.46, 0.99), (1.33, 0.93), (1.2, 0.86)), ry=0.485, rx=0.42):
        with self.on('head') as p: sheet(p, sw, HEAD, self.HD(rx, ry, list(rows), -a, a), ns=8)
    def hood(self, sw, hem, top=2.06, tip=(0, 0.2), wide=1.0, deep=0.0, a=1.0, r=0.024):
        """A deep hood open round the face (a: how wide, 1 as the shared one), its edge rolled, drawn back to `tip`."""
        b = 0.6 if self.who == 'Mage' else 0.46; self.hooded = True
        with self.on('head') as p:
            cowl(p, sw, hem, self.hc, [(1.2, 0.38 * wide, 0.37, max(0.44, b), 30 * a), (1.36, 0.43 * wide, 0.45 + deep * 0.6, b, 40 * a), (1.54, 0.45 * wide, 0.5 + deep, max(0.46, b - 0.1), 42 * a), (1.72, 0.45 * wide, 0.52 + deep, 0.45, 35 * a),
                                 (1.86, 0.415 * wide, 0.53 + deep, 0.42, 20 * a), (1.95, 0.35, 0.48 + deep * 0.6, 0.36, 0), (top - 0.03, 0.2, 0.26, 0.24, 0)], HEAD, cap=top + 0.03, tip=tip, r=r)
    def mantle(self, sw, rim, a=24, rows=((1.32, 0.94), (1.2, 1.05), (1.06, 1.22)), slot='head'):
        with self.on(slot) as p: p.loose = True; sheet(p, sw, HEAD, self.HD(0.41, 0.42, list(rows), a, 360 - a), ns=16, rim=rim, rim_w=0.022)
    def curtain(self, sw, rim, a=74, rows=((1.8, 1.0), (1.55, 1.03), (1.35, 1.05), (1.16, 1.18))):
        with self.on('head') as p: sheet(p, sw, HEAD, Sheet((*self.hc, 0), UP, BACK, 0.42, 0.43, [(z, s, max(0.0, min(0.14, (1.62 - z) * 0.5)) if self.who == 'Mage' else 0.0) for z, s in rows], a - 180, 180 - a, kw=75), ns=13, rim=rim, rim_w=0.022)
    def band(self, sw, rim, z=1.77, h=0.045, m='metal', a=180, keel=0.015):
        s = self.HD(0.41, 0.45, [(z + h, 0.97), (z, 1.02), (z - h, 1.0)], -a, a, keel=keel)
        with self.on('head', m) as p: sheet(p, sw, HEAD, s, ns=18, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.01)
        return s

    # ── Shoulders ──
    def lames(self, n, r, sw, rim, sleeve=None, m='matte'):
        if sleeve: self.arm('shoulders', sleeve)
        with self.on('shoulders', m, True) as p:
            for i in range(n, 0, -1): sheet(p, sw, ua(), Sheet((SHOULDER.x + 0.05 + 0.05 * i, 0, 1.1), (-1, 0, 0.12), UP, r - 0.012 * i, r * 0.92 - 0.012 * i, [(0.085, 0.92), (0.03, 1.0), (-0.035, 1.07)], -116, 116), ns=9, rim=rim, rim_w=0.022, rim_h=0.011)
    def cap(self, sw, rim, r=0.23, q=Q, ax=AX, m='matte', h=0.62, ns=16, deep=0.2, rim_w=0.035):
        """A stiff cap standing on the shoulder; returns its Sheet, to stud and spike."""
        s = Sheet(q, ax, FRONT, r, r * 1.03, [(r * h, 0.3), (r * h * 0.87, 0.6), (r * h * 0.55, 0.87), (r * 0.06, 1.03), (-r * deep, 1.09)], 0, 360)
        with self.on('shoulders', m, True, True) as p: sheet(p, sw, SHO, s, ns=ns, rim=rim, rim_w=rim_w, rim_h=0.016, cap=r * h * 1.06)
        return s

    # ── The body ──
    def breast(self, sw, back, rim, rows=((1.2, 0.8), (1.13, 0.98), (1.04, 1.08), (0.95, 1.07), (0.84, 0.98)), a=84, keel=0.03, m='matte', collar=None):
        if m == 'metal':  # (beaten to the shape of a chest, as the shared suits' are; cloth and hide lie flat)
            mid = [tuple((p + q) / 2 for p, q in zip(r, s)) for r, s in zip(rows, rows[1:])]; rows = [r for pair in zip(rows, mid) for r in pair] + [rows[-1]]
            F = Form((0, 0, 0), UP, FRONT, 0.29, 0.29, rows, -a, a, keel=keel, kw=50, bump=chest_form(soft=0.75).bump)
        else: F = self.BD(0.29, 0.29, list(rows), -a, a, keel=keel, kw=50)
        with self.on('chest', m) as p:
            sheet(p, sw, CHEST, F, ns=20 if m == 'metal' else 14, rim=rim, top_rim=True, rim_w=0.024)
            sheet(p, back, CHEST, self.BD(0.29, 0.22, [(1.14, 0.86), (1.03, 0.98), (0.84, 1.05)], -86, 86, front=BACK), ns=8, rim=rim, rim_h=0.008)
            if collar: sheet(p, collar, CHEST, self.BD(0.24, 0.235, [(1.3, 0.93), (1.23, 1.0), (1.165, 1.17)]), ns=16, rim=rim, rim_w=0.02)
        return F
    def front(self): return self.BD(0.305, 0.325, [(1.18, 0.82), (1.06, 0.95), (0.95, 1.01), (0.72, 1.01)], -90, 90)
    def waist(self, sw, rim=None, n=3, m='matte'):
        with self.on('chest', m) as p:
            for i in range(n):
                z = 0.9 - 0.065 * i
                sheet(p, sw, {'spine': 0.7, 'hips': 0.3} if i else {'chest': 0.4, 'spine': 0.6}, self.BD(0.292, 0.3, [(z, 0.95 + 0.02 * i), (z - 0.095, 1.03 + 0.025 * i)], keel=0.02, back=0.232 + 0.004 * i), ns=16, thick=0.02, rim=rim, rim_w=0.016)
    def belt(self, sw, rim, h=0.08, z=0.68, m='matte'):
        s = self.BD(0.328, 0.338, [(z + h / 2, 0.99), (z, 1.02), (z - h / 2, 1.0)], keel=0.01, back=0.252)
        with self.on('waist', m) as p: sheet(p, sw, HIPS, s, ns=20, thick=0.035, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.011)
        return s
    def tassets(self, sw, rim, seg=((8, 50), (54, 108), (112, 168)), L=0.24, step=0.88, k=1.0, m='matte', z=0.68, taper=False):
        with self.on('chest', m) as p:
            for q in (-1, 1):
                for i, (a0, a1) in enumerate(seg):
                    l = L * step ** i; sheet(p, sw[i % len(sw)] if isinstance(sw, list) else sw, HIPS, self.BD(0.315 * k, 0.325 * k, [(z, 1.0), (z - l * 0.45, 1.08), (z - l, 1.18)], *sorted((q * a0, q * a1)), back=0.246), ns=4, rim=rim, rim_w=0.02)
    def hang(self, sw, rim, pts, at=(0, -0.36, 0.68), tilt=0.16, bones=HIPS, slot='chest', mirror=False, X=(1, 0, 0), thick=0.018, rim_w=0.02, m='matte', warp=None):
        """A stiff cut-out panel hanging down from `at`, its outline (x, down from it), leaning out by tilt."""
        with self.on(slot, m, mirror) as p: plaque(p, sw, rim, [(x, -y) for x, y in pts], at, X, (0, tilt, 1), bones, thick=thick, rim_w=rim_w, rim_h=0.009, warp=warp)
    def robe(self, over, under=None, hem=None, bottom=0.14, flare=(0.39, 0.37), gap=22, rim=None, hem_h=0.14, top=0.72, fold=0.05, ns=30):
        with self.on('chest') as p:
            if under: skirt(p, under, top=0.7, bottom=bottom + 0.02, r_top=(0.288, 0.29), r_bot=(flare[0] - 0.035, flare[1] - 0.03), rings=3, ns=20, back=0.22)
            skirt(p, over, top=top, bottom=bottom, r_top=(0.3, 0.315), r_bot=flare, hem=hem, open_=gap if under else 0, edge=rim, hem_h=hem_h, fold=fold, ns=ns)
    def panel(self, sw, rim, w=20, bottom=0.2, top=0.68, k=1.0, at=0, m='matte', out=0.0, ns=5):
        """A panel down the robe's front (at: degrees round), following it."""
        with self.on('chest', m) as p: sheet(p, sw, HIPS, self.BD(0.336 * k + out, 0.348 * k + out, [(top, 0.985), (0.5, 1.06), (bottom, 1.16)], at - w, at + w), ns=ns, thick=0.014, rim=rim, rim_w=0.022, rim_h=0.01)

    # ── Arms ──
    def bracer(self, sw, rim, x=0.6, r=0.125, w=0.1, flare=1.25, m='matte', top=True, rim_w=0.022):
        """A bracer round the forearm, flared to the elbow; returns its Sheet."""
        s = self.ARM(x, r, [(-w * 0.9, 0.94), (0.0, 1.0), (w, flare)])
        with self.on('hands', m, True) as p: sheet(p, sw, la(), s, ns=14, thick=0.02, rim=rim, top_rim=top, rim_w=rim_w, rim_h=0.013)
        return s
    def cuff(self, sw, rim, x=0.515, r=0.142, m='matte'):
        """A robe's bracer: a stiff band clasped round a wide sleeve above where it falls open."""
        with self.on('wrists', m, True) as p: sheet(p, sw, la(), self.ARM(x, r, [(-0.05, 1.06), (0.0, 1.0), (0.05, 0.97)]), ns=14, thick=0.022, rim=rim, top_rim=True, rim_w=0.022, rim_h=0.013)
    def glove(self, sw, back, rim, m='matte'):
        self.arm('hands', sw, m=m, off=0.02 if self.who == 'Mage' else 0.012)
        with self.on('hands', m, True) as p:
            sheet(p, back, hand(), self.ARM(0.785, 0.12, [(0.06, 0.9), (0.0, 1.0), (-0.05, 0.98)], 90), ns=8, rim=rim, rim_w=0.018, rim_h=0.01)
            sheet(p, back, hand(), self.ARM(0.875, 0.122, [(0.04, 0.96), (-0.035, 0.98)], 78), ns=8, thick=0.022)
    def sleeve(self, sw, lining, rim, wide=0.19, drop=0.055, x=0.6):
        """A wide sleeve falling open at the wrist."""
        with self.on('hands', 'matte', True) as p:
            p.whole = True
            sheet(p, sw, la(), Sheet((x, 0, 1.107), (-1, 0, 0), (0, 0, -1), wide, wide, [(0.13, 0.56), (0.04, 0.74), (-0.05, 0.88, drop * 0.4), (-0.13, 1.0, drop)], 0, 360, kw=110), ns=14, thick=0.014, rim=rim, rim_w=0.028, rim_h=0.011)
            sheet(p, lining, la(), Sheet((x, 0, 1.107), (-1, 0, 0), (0, 0, -1), wide - 0.02, wide - 0.02, [(0.1, 0.6), (-0.115, 0.97, drop * 0.9)], 0, 360, kw=110), ns=14, thick=0.004)

    # ── Legs ──
    def thigh(self, sw, rim, m='matte'):
        with self.on('legs', m, True) as p: sheet(p, sw, ul(), self.LEG(0.098, 0.102, [(0.5, 0.92), (0.42, 1.05), (0.33, 1.0)], 112, keel=0.015), ns=8, rim=rim, rim_w=0.018)
    def knee(self, sw, rim, k=1.0, m='matte', slot='legs'):
        s = self.LEG(0.104 * k, 0.112 * k, [(0.365, 0.8), (0.325, 1.06, 0.02), (0.27, 1.08, 0.03), (0.225, 0.92)], 95, keel=0.03, kw=60)
        with self.on(slot, m, True) as p: sheet(p, sw, ll(), s, ns=9, rim=rim, top_rim=True, rim_w=0.018)
        return s
    def boot(self, under, greave, rim, flare=1.25, plates=None, cuff=None, sole=None, toe=None, m='matte', top=0.225, tip=0.0):
        """A boot: a greave flared at the knee, then sabatons of lapping `plates` or a sole and toe cap (tip: its toe drawn to a point, turned up)."""
        self.leg('feet', under)
        G = self.LEG(0.108, 0.115, [(top, flare), (0.17, 1.0), (0.1, 1.0), (0.075, 1.05)], 180 if self.who != 'Knight' else 125, keel=0.02, kw=50)
        with self.on('feet', m, True) as p:
            if greave: sheet(p, greave, ll(), G, ns=12, rim=rim, top_rim=True, rim_w=0.018)
            if cuff: sheet(p, cuff, ll(), self.LEG(0.126, 0.13, [(top + 0.03, 1.16), (top - 0.01, 1.05), (top - 0.055, 1.02)], 180, keel=0.012), ns=14, thick=0.022, rim=rim, top_rim=True, rim_w=0.016, rim_h=0.011)
            if plates:
                for y, k, h in ((-0.29, 0.86, 0.085), (-0.235, 1.0, 0.105), (-0.17, 1.06, 0.13), (-0.1, 1.08, 0.16)):
                    sheet(p, plates, {'toes.l': 1.0} if y < -0.2 else ft(), Sheet((LX, y, 0.02), BACK, UP, 0.108 * k, h, [(0.05, 1.0), (-0.035, 1.05)], -94, 94), ns=7, thick=0.016)
                tube(p, plates, [(LX, -0.3, 0.035), (LX, -0.36, 0.035), (LX, -0.41, 0.025 + tip)], [0.07, 0.05, 0.0], {'toes.l': 1.0}, sides=6, squash=(1.1, 0.7))
            else:
                welt(p, sole, LX)
                if toe:
                    sheet(p, toe, {'toes.l': 1.0}, Sheet((LX, -0.19, 0.025), BACK, UP, 0.12, 0.114, [(-0.082, 0.62), (-0.055, 0.88), (0.0, 1.02), (0.035, 1.05)], -92, 92), ns=8, thick=0.01, rim=rim, rim_w=0.014, rim_h=0.007)
                    if tip: tube(p, toe, [(LX, -0.22, 0.05), (LX, -0.3, 0.05), (LX, -0.36, 0.075), (LX, -0.375, 0.08 + tip), (LX, -0.35, 0.09 + tip * 1.7)], [0.08, 0.055, 0.035, 0.022, 0.0], {'toes.l': 1.0}, sides=7, squash=(1, 0.7))
        return G


def lump(p, sw, c, r, bones, X, rings=5, sides=9):
    """An ellipsoid in a frame X (a function from its own x, y, z), radii r along them."""
    q = Part('_'); ball(q, sw, (0, 0, 0), r, bones, rings=rings, sides=sides)
    p.add([X(c[0] + v.x, c[1] + v.y, c[2] + v.z) for v in q.verts], q.faces, q.uvs, bones)


def beast(k, slot, at, n, u, s, skin, jaw, eye, tooth, mouth, bones, snout=1.0, open_=0.5, horns=(), ears=None, brow=None, teeth=4, mirror=True, stand=True, width=1.0, m='matte', eyes_m='glow', horn_at=(0.1, 0.1, 0.12)):
    """A beast's head facing n (u up), s its size: a skull, a snout (its length), a dropped lower jaw with teeth in both, glowing eyes
    under a heavy brow (jaw None: only its upper half), and horns ((x, up, back) direction, length, radius, curl) or pointed ears. Returns its frame."""
    n = V(*n).normalized(); u = V(*u); u = (u - n * u.dot(n)).normalized(); r = u.cross(n)
    X = lambda x, y, z: V(*at) + (r * x * width + u * z + n * y) * s
    L = 0.24 * snout; o = open_
    with k.on(slot, m, mirror, stand) as p:
        lump(p, skin, (0, -0.02, 0.02), (0.16, 0.18, 0.14), bones, X, 6, 10)
        up = [X(0, 0.06, 0.06), X(0, 0.14 + L * 0.2, 0.05), X(0, 0.14 + L * 0.65, 0.025), X(0, 0.14 + L, 0.01), X(0, 0.17 + L, -0.015)]
        spine_tube(p, skin, up, [0.14 * s, 0.115 * s, 0.085 * s, 0.075 * s, 0.03 * s], bones, sides=9)
        if jaw: lo = [X(0, -0.02, -0.08), X(0, 0.08, -0.1 - 0.1 * o), X(0, 0.12 + L * 0.5, -0.11 - 0.2 * o), X(0, 0.12 + L * 0.9, -0.1 - 0.24 * o)]
        if jaw: spine_tube(p, jaw, lo, [0.1 * s, 0.085 * s, 0.062 * s, 0.024 * s], bones, sides=8)
        if mouth and o: spine_tube(p, mouth, [X(0, 0.02, -0.04 - 0.03 * o), X(0, 0.1 + L * 0.4, -0.05 - 0.09 * o), X(0, 0.1 + L * 0.75, -0.05 - 0.12 * o)], [0.08 * s, 0.062 * s, 0.03 * s], bones, sides=7)
        for q in (-1, 1):
            spine_tube(p, brow or skin, [X(0.05 * q, 0.2, 0.1), X(0.1 * q, 0.13, 0.13), X(0.15 * q, 0.0, 0.12)], [0.02 * s, 0.036 * s, 0.012 * s], bones, sides=6)
            for i in range(teeth):
                y = 0.15 + L * (0.98 - 0.72 * i / max(1, teeth - 1)); big = 1.5 if i == 0 else 1.0
                great_horn(p, tooth, X((0.03 + 0.05 * i / teeth) * q, y, -0.035), X(0.1 * q, 0, -1) - X(0, 0, 0), 0.075 * s * big, 0.016 * s * big, bones, sides=5, n=2)
                if o: great_horn(p, tooth, X((0.025 + 0.045 * i / teeth) * q, y - 0.05, -0.08 - 0.2 * o + 0.05 * i * o), X(0.1 * q, 0, 1) - X(0, 0, 0), 0.06 * s * big, 0.013 * s * big, bones, sides=5, n=2)
            for (d, l, rad, curl, sw) in horns:
                e = X(horn_at[0] * q, -horn_at[1], horn_at[2])
                great_horn(p, sw, e, X(d[0] * q, -d[2], d[1]) - X(0, 0, 0), l * s, rad * s, bones, curl=X(curl[0] * q, -curl[2], curl[1]) - X(0, 0, 0), sides=7, n=6)
            if ears: blade_geo(p, ears, X(0.1 * q, -0.06, 0.1), X(0.45 * q, -0.5, 1) - X(0, 0, 0), X(1, 0, -0.3 * q) - X(0, 0, 0), 0.17 * s, 0.1 * s, t=0.03 * s, bones=bones)
    with k.on(slot, eyes_m, mirror, stand) as p:
        for q in (-1, 1): lump(p, eye, (0.098 * q, 0.13, 0.085), (0.026, 0.034, 0.02), bones, X, 4, 7)
    return X


def chain(p, sw, a, b, sag, n, bones, r=0.022):
    """Links hung from a to b."""
    a, b = V(*a), V(*b)
    for i in range(n):
        t = (i + 0.5) / n; c = a + (b - a) * t - V(0, 0, sag * 4 * t * (1 - t)); d = ((b - a) / n - V(0, 0, sag * 4 * (1 - 2 * t) / n)).normalized()
        nrm = V(0, -1, 0) if i % 2 else V(0, -0.2, 1); s = d.cross(nrm).normalized()
        pts = [c + (d * math.cos(x) * 1.35 + s * math.sin(x)) * r for x in np.linspace(0, 2 * math.pi, 9)]; tube(p, sw, pts, [r * 0.34] * 9, bones, sides=4)


# ── Paint ─────────────────────────────────────────────────────────────────────────────────────────────────────────
def flat(c, lo=0.6, hi=1.15): return lambda u, v: tone(hexc(c), lo + (hi - lo) * v)
def bright(c): return lambda u, v: hexc(c)[None, None] ** 1.3 * (0.6 + 0.5 * v)
def sym(fn): return lambda u, v: fn(np.abs(u - 0.5) * 2, v)  # (mirrored about the middle: a front's pattern)
def bone(c=0xe6dcc0, seed=21): return lambda u, v: warm(hexc(c), (0.55 + 0.55 * v) * (1 + (value(u, v, 14, 3, seed) - 0.5) * 0.45))
def ringed(c, dark, n=11, seed=23):
    """A horn ringed along its length."""
    b = bone(c, seed); d = hexc(dark)
    def fn(u, v):
        k = np.exp(-((((v * n) % 1) - 0.12) / 0.12) ** 2) * 0.75; return b(u, v) * (1 - k) + d[None, None] * k
    return fn
def fade(base, tip, at=0.7, soft=0.25):
    """`base` passing into `tip` along its length (towards a horn's or a blade's point)."""
    t = hexc(tip)
    return lambda u, v: base(u, v) * (1 - ss(at - soft, at + soft, v)) + t[None, None] * ss(at - soft, at + soft, v) * (0.85 + 0.2 * v)


def framed(base, trim, w=0.07, inner=0.0, aspect=1.0):
    """`base` inside a border in the trim's metal, all the way round (inner: a second, thinner line inside it)."""
    t = hexc(trim)
    def fn(u, v):
        e = np.minimum(np.minimum(u, 1 - u) * aspect, np.minimum(v, 1 - v)); m = e < w
        if inner: m = m | (np.abs(e - w * 1.9) < inner)
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32) * (1 - 0.6 * np.exp(-((e - w * 1.2) / (w * 0.3)) ** 2))
        return np.where(m, t[None, None] * (0.7 + 0.5 * v + 0.35 * (1 - np.abs(e / w * 2 - 1))), out)
    return fn


def flow(base, c, n=5, seed=3, w=0.1, cu=3, cv=3, halo=0.5, stretch=1.0, mirror=True):
    """`base` with lines flowing over it, as if lit from within: the contours of a smooth field."""
    t = hexc(c)
    def fn(u, v):
        x = np.abs(u - 0.5) * 2 if mirror else u
        f = value(x * 0.999, v, cu, cv, seed) + v * stretch + 0.35 * x; d = np.abs(((f * n) % 1) - 0.5)
        ln = np.clip(1 - d / w, 0, 1); ha = np.exp(-(d / (w * 2.4)) ** 2)
        out = base(u, v); out = out * (1 - 0.35 * np.exp(-((d - w * 1.6) / w) ** 2)) + t[None, None] * ha * halo * 0.55
        core = np.clip(ln * 2, 0, 1); return out * (1 - core) + (t[None, None] * (1 - 0.35 * ln) + 0.35 * ln ** 2) * core
    return fn


def leaves(c, tip, across=5, down=7, seed=33):
    """Pointed leaves lapping down it, each with a pale midrib."""
    a, b = hexc(c), hexc(tip)
    def fn(u, v):
        out = np.broadcast_to(a[None, None] * 0.35, u.shape[:2] + (3,)).copy()
        for off in (1, 0):  # (the row behind, then the one over it)
            y = v * down + off * 0.5; n = np.floor(y); fy = y - n; x = ((u * across + 0.5 * (n % 2) + 0.25 * off) % 1) - 0.5
            half = 0.52 * np.sin(np.clip(fy, 0, 1) * math.pi * 0.86 + 0.06) ** 0.8 * (0.55 + 0.45 * np.minimum(fy * 2.2, 1)); on = np.abs(x) < half
            rib = np.exp(-(x / 0.035) ** 2); vein = np.clip(1 - np.abs((((fy - np.abs(x) * 0.8) * 5) % 1) - 0.5) * 7, 0, 1) * 0.3; h = np.modf(np.sin(n * 12.9 + np.floor(u * across + 0.5 * (n % 2)) * 78.2) * 43758.5)[0]
            k = (0.55 + 0.75 * (1 - fy)) * (0.88 + 0.24 * np.abs(h)) * (0.8 + 0.25 * v)
            col = a[None, None] * k * (1 - 0.5 * rib) + b[None, None] * (rib * 0.55 + vein * 0.4 + 0.25 * (1 - fy) ** 3)
            edge = np.exp(-((np.abs(x) - half) / 0.05) ** 2); out = np.where(on, col * (1 - 0.6 * edge), out)
        return out
    return fn


def carapace(c, line, rows=4, ridge=0.0, seed=41, bow=0.5):
    """An insect's shell: curved segments lapping down it, glossy along each, edged in `line`."""
    b, t = hexc(c), hexc(line)
    def fn(u, v):
        x = np.abs(u - 0.5) * 2; y = v * rows + bow * x ** 2; f = y - np.floor(y)
        k = 0.5 + 0.6 * f + 0.45 * np.exp(-((f - 0.72) / 0.12) ** 2) * (1 - 0.6 * x) + (value(u, v, 6, 8, seed) - 0.5) * 0.22
        out = tone(b, k); ln = np.exp(-((f - 0.06) / 0.05) ** 2); out = out * (1 - 0.7 * np.exp(-((f - 0.97) / 0.05) ** 2))
        if ridge: ln = np.maximum(ln, np.exp(-(x / ridge) ** 2))
        return out * (1 - ln) + t[None, None] * ln * (0.75 + 0.4 * v)
    return fn


def flames(base, cols, reps=3, h=0.75, seed=5):
    """Tongues of fire licking up from the foot of it, each colour inside the last."""
    cs = [hexc(c) for c in cols]
    def fn(u, v):
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        for i, c in enumerate(cs):
            x = u * reps + 0.12 * np.sin(v * 9 + i) ; n = np.floor(x); f = np.abs(x - n - 0.5) * 2
            top = h * (0.65 + 0.35 * np.abs(np.sin(n * 2.4 + 1))) * (1 - 0.3 * i); on = v < top * (1 - f ** 1.4) + 0.06 * (len(cs) - i)
            out = np.where(on, c[None, None] * (0.75 + 0.35 * v), out)
        return out
    return fn


def loops(base, c, dark=None, n=2, w=0.035, seed=0):
    """A tall figure down the middle: rings on a stem with curls thrown off either side, as if of light."""
    t = hexc(c); d_ = hexc(dark) if dark is not None else None
    def fn(u, v):
        x = np.abs(u - 0.5) * 2; m = np.zeros_like(x)
        y = (v * n) % 1
        r = np.hypot(x / 0.42, (y - 0.5) / 0.3); m = np.maximum(m, np.exp(-((r - 1) / 0.14) ** 2)); m = np.maximum(m, np.exp(-((r - 0.5) / 0.13) ** 2)); m = np.maximum(m, np.exp(-(r / 0.16) ** 2))
        for cy, s in ((0.1, 1), (0.9, -1)):
            a = np.arctan2((y - cy) * s, x - 0.62); q = np.hypot(x - 0.62, (y - cy) * 1.1); m = np.maximum(m, np.exp(-((q - 0.13 - 0.03 * a) / (w * 1.1)) ** 2))
        m = np.maximum(m, np.exp(-(x / 0.05) ** 2) * (r > 1)); m = np.clip(m, 0, 1); b = base(u, v)
        ha = np.clip(np.sqrt(m) - m, 0, 1); out = b * (1 - 0.6 * ha) + (t[None, None] * ha * 0.35)
        return out * (1 - m) + (t[None, None] * 0.95 + 0.15) * m
    return fn


def blocks(c, line, across=2, down=5, seed=51, w=0.06):
    """Stiff padded blocks in rows, framed."""
    b, t = worn(c, seed), hexc(line)
    def fn(u, v):
        y = (v * down) % 1; x = (u * across) % 1; e = np.minimum(np.minimum(x, 1 - x) * 1.3, np.minimum(y, 1 - y))
        k = 0.6 + 0.7 * y; out = b(u, v) * k * (0.7 + 0.5 * np.clip(e * 5, 0, 1)); return np.where(e < w, t[None, None] * (0.75 + 0.35 * v), out)
    return fn


def spots(base, c, n=5, r=0.16, seed=61, core=True):
    """Glowing pustules scattered over it."""
    t = hexc(c); g = np.random.default_rng(seed); P = [(g.random(), g.uniform(0.08, 0.92), g.uniform(0.5, 1.0) * r) for _ in range(n * 3)]
    def fn(u, v):
        out = np.array(np.broadcast_to(base(u, v), u.shape[:2] + (3,)), dtype=np.float32)
        for a, b, q in P:
            d = np.hypot(u - a, (v - b) * 1.0) / q; out = out + t[None, None] * np.exp(-(d / 0.9) ** 2) * 0.35; out = np.where(d < 0.55, t[None, None] * (0.7 + 0.5 * np.clip(1 - d, 0, 1)) + 0.3 * np.clip(0.4 - d, 0, 1), out)
        return out
    return fn


def fields(base, c, line, reps=4, y=0.5, h=0.2, w=0.35, seed=0):
    """A row of lozenges of light across it, each framed."""
    t, l = hexc(c), hexc(line)
    def fn(u, v):
        x = np.abs(((u * reps) % 1) - 0.5) / w; d = x + np.abs(v - y) / h; out = base(u, v) * (1 - 0.5 * np.exp(-((d - 1.35) / 0.2) ** 2))
        out = np.where(d < 1.25, l[None, None] * (0.8 + 0.3 * v), out); return np.where(d < 0.85, t[None, None] * (0.75 + 0.5 * (1 - d)), out)
    return fn
