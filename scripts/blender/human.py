# The Alliance's building kit: the parts WoW's human buildings share (great pale blocks laid in courses, flared rims with huge
# merlons, lapped tile and shingle roofs, timbered upper storeys, round-arched doors with stone steps), for the landmarks in
# lm_human.py. In metres, the front toward -Y, as propkit's.
import math
from propkit import Kit, Paint
import bmesh
from mathutils import Vector

def P(base, top, dark=0.72, blotch=0.22, **kw): return Paint(base, top=top, dark=dark, blotch=blotch, refine=False, **kw)
class Stone:
    """A stone in three tones for its blocks, its trim, and the blue-grey footing WoW's human stonework stands on."""
    def __init__(self, a, b, c, trim, foot, joint):
        self.tones = [P(a, None, var=b), P(b, None, var=a), P(c, None, var=b)]
        self.trim, self.foot, self.joint = P(trim, None, 0.75, 0.15), P(foot, None, 0.7, 0.3), P(joint, None, 0.7, 0.1)
WHITE = Stone('#b9b8b2', '#a3a5a6', '#c9c6bc', '#cfccc2', '#78899a', '#6c6c6c')
GREY = Stone('#969a9f', '#83898f', '#a4a6a8', '#aeb1b2', '#66788c', '#55595e')
COLD = Stone('#74828a', '#65747e', '#80908f', '#8c9a9c', '#4c6070', '#3c474e')
FIELD = Stone('#7a6a5c', '#695c52', '#8a7a6a', '#a09a90', '#5c544c', '#40382f')
class Roof:
    def __init__(self, a, b, ridge): self.rows, self.ridge = [P(a, None, 0.8, 0.3, var=b), P(b, None, 0.8, 0.3, var=a)], P(ridge, None, 0.7)
BLUE_R = Roof('#2f62c8', '#2450a8', '#1c3c80')
RED_R = Roof('#97291f', '#7c2019', '#5a1914')
SHINGLE = Roof('#7a7a5c', '#66684e', '#4c4c3a')
BROWN_R = Roof('#6e5236', '#5a422c', '#40301f')
THATCH_R = Roof('#96691a', '#7e5612', '#6a480e')
DARK_R = Roof('#565260', '#474450', '#35323c')
TIMBER = P('#6e4c2e', '#7e5a38', 0.75, 0.3, var='#5e4026'); TIMBER_D = P('#4a3322', '#5a402c', 0.75, 0.3)
OLDWOOD = P('#7a6a58', '#8a7a66', 0.75, 0.35, var='#665848'); PLANK = P('#94795a', '#a68a68', 0.75, 0.3, var='#80684c')
PLASTER = P('#cfc0a2', '#dccfb2', 0.8, 0.12); IRON = P('#33333a', '#4a4a52'); VOID = P('#16151a', '#1c1b20', 0.9, 0.05)
PANE = P('#c08a28', '#dca43a', 0.95, 0.15); LEAF = Paint('#5c7a22', top='#a4a83a', dark=0.55, blotch=0.4, smooth=True)
BUSH = Paint('#33551e', top='#5c7c2c', dark=0.55, blotch=0.4, smooth=True); EARTH = Paint('#5c4630', top='#7a603e', dark=0.75, blotch=0.35)
ROCK = Paint('#77726a', top='#a09a8c', dark=0.55, blotch=0.35, var='#686860'); GOLD = P('#c89a34', '#e4bc50')
REDCLOTH = P('#a3201c', '#c23028'); LOGEND = P('#c9a066', '#d8b47c')

class Human(Kit):
    def __init__(self, name, seed=1, stone=WHITE):
        super().__init__(name, seed); self.st = stone; self.fine = 1.6

    def mesh(self, verts, faces, paint):
        bm = bmesh.new(); vs = [bm.verts.new(v) for v in verts]
        for f in faces: bm.faces.new([vs[i] for i in f])
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); return self._add(bm, paint)

    def prism(self, outline, y0, y1, paint):
        """An outline in x and z run back from y0 to y1."""
        n = len(outline)
        return self.mesh([(x, y0, z) for x, z in outline] + [(x, y1, z) for x, z in outline],
            [list(range(n)), list(range(n, 2 * n))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], paint)

    # ---- stonework ----
    def _blocks(self, spots, paints):
        """Blocks bulging out of a wall: each a face of four corners, their outward way, and how far proud."""
        bms = [bmesh.new() for _ in paints]
        for quad, out, proud in spots:
            bm = self.r.choice(bms); mid = sum(quad, Vector()) / 4
            a = [bm.verts.new(p) for p in quad]; b = [bm.verts.new(mid + (p - mid) * 0.86 + out * proud) for p in quad]
            bm.faces.new(b)
            for i in range(4): bm.faces.new((a[i], a[(i + 1) % 4], b[(i + 1) % 4], b[i]))
        for bm, p in zip(bms, paints):
            if len(bm.faces): self._add(bm, p)
            else: bm.free()

    def drum(self, r0, r1, z0, z1, rows, n=14, at=(0, 0), arc=(0, 360), proud=0.1, paints=None, core=True):
        """A round wall in courses, from radius r0 at its foot to r1 at its head (or part of the way round it)."""
        full = arc[1] - arc[0] >= 359.9
        if core: self.cyl(r0 - 0.03, r1 - 0.03, z1 - z0, (at[0], at[1], z0), n=n * 2 if full else n, paint=self.st.joint)
        spots = []; da = math.radians(arc[1] - arc[0]) / n
        for i in range(rows):
            za, zb = z0 + (z1 - z0) * i / rows, z0 + (z1 - z0) * (i + 1) / rows
            ra, rb = r0 + (r1 - r0) * i / rows, r0 + (r1 - r0) * (i + 1) / rows
            for j in range(n):
                a = math.radians(arc[0]) + (j + (0.5 if i % 2 and full else 0)) * da; b = a + da
                q = [Vector((at[0] + math.cos(t) * r, at[1] + math.sin(t) * r, z)) for t, r, z in ((a, ra, za), (b, ra, za), (b, rb, zb), (a, rb, zb))]
                m = (a + b) / 2; spots.append((q, Vector((math.cos(m), math.sin(m), 0)), proud * self.r.uniform(0.7, 1.3)))
        self._blocks(spots, paints or self.st.tones)

    def wall(self, p, q, z0, z1, rows, n, thick=0.6, both=True, paints=None, proud=0.08, top=None):
        """A straight wall in courses from p to q (x, y), blocks on the side to the right of the way it runs (and the other)."""
        p, q = Vector((*p, 0)), Vector((*q, 0)); d = q - p; L = d.length; d.normalize(); out = Vector((d.y, -d.x, 0))
        self.box((L, thick, z1 - z0), (*((p + q) / 2).xy, z0), rot=(0, 0, math.degrees(math.atan2(d.y, d.x))), paint=self.st.joint)
        spots = []
        for s in ((1, -1) if both else (1,)):
            for i in range(rows):
                za, zb = z0 + (z1 - z0) * i / rows, z0 + (z1 - z0) * (i + 1) / rows; j = -0.5 if i % 2 else 0.0
                while j < n:
                    a, b = max(0.0, j) / n * L, min(n, j + 1) / n * L; j += 1
                    base = out * s * thick / 2
                    spots.append(([p + d * a + base + Vector((0, 0, za)), p + d * b + base + Vector((0, 0, za)), p + d * b + base + Vector((0, 0, zb)), p + d * a + base + Vector((0, 0, zb))], out * s, proud * self.r.uniform(0.7, 1.3)))
        self._blocks(spots, paints or self.st.tones)
        if top: self.box((L + 0.1, thick + 0.25, 0.22), (*((p + q) / 2).xy, z1 - 0.02), rot=(0, 0, math.degrees(math.atan2(d.y, d.x))), paint=top)

    def house(self, w, d, z0, z1, rows, at=(0, 0), nw=5, nd=4, corners=True):
        """A square block of masonry, w across by d deep, its corners in long and short stones."""
        x, y = at; a = [(x - w / 2, y - d / 2), (x + w / 2, y - d / 2), (x + w / 2, y + d / 2), (x - w / 2, y + d / 2)]
        self.box((w - 0.04, d - 0.04, z1 - z0), (x, y, z0), paint=self.st.joint)
        for i in range(4):
            p, q = Vector((*a[i], 0)), Vector((*a[(i + 1) % 4], 0)); dv = q - p; L = dv.length; dv.normalize(); out = Vector((dv.y, -dv.x, 0)); n = nd if i % 2 else nw; spots = []
            for r in range(rows):
                za, zb = z0 + (z1 - z0) * r / rows, z0 + (z1 - z0) * (r + 1) / rows; j = -0.5 if r % 2 else 0.0
                while j < n:
                    s, e = max(0.0, j) / n * L, min(n, j + 1) / n * L; j += 1
                    spots.append(([p + dv * s + Vector((0, 0, za)), p + dv * e + Vector((0, 0, za)), p + dv * e + Vector((0, 0, zb)), p + dv * s + Vector((0, 0, zb))], out, 0.07 * self.r.uniform(0.7, 1.3)))
            self._blocks(spots, self.st.tones)
        if corners:
            h = (z1 - z0) / max(2, round((z1 - z0) / 0.55)); i = 0
            while z0 + i * h < z1 - 0.01:
                for cx, cy in a: self.box((0.62 if i % 2 else 0.46, 0.46 if i % 2 else 0.62, h * 0.94), (cx - math.copysign(0.14, cx - x), cy - math.copysign(0.14, cy - y), z0 + i * h), paint=self.st.trim)
                i += 1

    def ring(self, r, z, h, at=(0, 0), n=24, paint=None, r2=None): self.cyl(r, r2 or r, h, (*at, z), n=n, paint=paint or self.st.trim)

    def corbels(self, r, z, n, at=(0, 0), size=(0.3, 0.28, 0.36), paint=None):
        for i in range(n):
            a = i / n * 360; self.box(size, (at[0] + math.cos(math.radians(a)) * r, at[1] + math.sin(math.radians(a)) * r, z), rot=(0, 0, a), paint=paint or self.st.trim)

    def merlons(self, r, z, n, at=(0, 0), h=1.0, flare=1.18, thick=0.55, fill=0.56, skip=(), turn=0.0):
        """The great flared teeth round a tower's head."""
        for i in range(n):
            if i in skip: continue
            m = math.tau * (i + turn) / n; da = math.pi * fill / n; hh = h * self.r.uniform(0.94, 1.06); v = []
            for zz, rr in ((z, r), (z + hh * 0.55, r * (1 + (flare - 1) * 0.55)), (z + hh, r * flare - 0.02)):
                for a in (m - da, m, m + da): v += [(at[0] + math.cos(a) * rr, at[1] + math.sin(a) * rr, zz)]
                for a in (m + da, m, m - da): v += [(at[0] + math.cos(a) * (rr - thick), at[1] + math.sin(a) * (rr - thick), zz + (0.12 if zz > z else 0))]
            f = [[0, 1, 2, 3, 4, 5], [12, 13, 14, 15, 16, 17]] + [[l + j, l + (j + 1) % 6, l + 6 + (j + 1) % 6, l + 6 + j] for l in (0, 6) for j in range(6)]
            self.mesh(v, f, self.st.tones[i % 3])

    def round_door(self, y, w=1.3, h=2.2, z=0.0, x=0.0, wood=True, portal=None, deep=0.5):
        """A round-headed doorway in a ring of long stones on a face at y, dark within (or a `portal` of light)."""
        s = w / 2; hh = h - s; arc = [(math.cos(t) * s, hh + math.sin(t) * s) for t in [math.pi * i / 8 for i in range(9)]]
        self.prism([(x + a, z + b) for a, b in [(-s, 0), (s, 0)] + arc], y - 0.06, y + deep, portal or VOID)
        for i in range(3):
            for q in (-1, 1): self.box((0.42, 0.42, hh / 3 * 0.95), (x + q * (s + 0.18 + 0.05 * (i % 2)), y - 0.06, z + hh * i / 3), paint=self.st.trim if i % 2 else self.st.foot)
        for i in range(7):
            t = math.pi * (i + 0.5) / 7; m = self.mark(); self.box((w * 0.29, 0.48, 0.42 + (0.12 if i == 3 else 0)), (0, 0, s - 0.02), paint=self.st.trim if i % 2 else self.st.foot)
            self.group(m, rot=(0, math.degrees(math.pi / 2 - t), 0)); self.group(m, loc=(x, y - 0.06, z + hh))
        if wood:
            for q in (-1, 1): self.box((s * 0.9, 0.1, hh + 0.1), (x + q * (s + 0.05), y - 0.5, z), rot=(0, 0, q * 62), paint=TIMBER)

    def steps(self, y, n, w, rise=0.17, run=0.34, x=0.0, sides=True):
        """Steps up to a sill at y, n of them, coming down toward -Y between low stone kerbs."""
        for i in range(n): self.box((w, run + 0.06, rise * (n - i)), (x, y - run * (i + 0.5), 0), paint=self.st.tones[i % 2])
        if sides:
            L = run * n
            for q in (-1, 1):
                X = x + q * (w / 2 + 0.2)
                self.mesh([(X - 0.18, y, 0), (X + 0.18, y, 0), (X + 0.18, y - L - 0.2, 0), (X - 0.18, y - L - 0.2, 0), (X - 0.18, y, rise * n + 0.4), (X + 0.18, y, rise * n + 0.4), (X + 0.18, y - L - 0.2, 0.42), (X - 0.18, y - L - 0.2, 0.42)],
                    [[0, 1, 2, 3], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], self.st.trim)
                self.box((0.5, 0.5, 0.75), (X, y - L - 0.25, 0), paint=self.st.foot); self.cyl(0.3, 0.05, 0.3, (X, y - L - 0.25, 0.75), n=6, paint=self.st.trim)

    # ---- roofs ----
    def pitched(self, half, z, rise, y0, y1, tiles, rows=5, sag=0.0, bow=0.0, over=0.35, ends=None, n=None, lift=0.0):
        """A roof along y over walls `half` either side of the middle, in lapped courses of separate tiles; `sag` dips its ridge
        in the middle, `lift` kicks up its ends, `bow` rounds its sides out (a barn's), `ends` fills its gables."""
        w = half + over; L = y1 - y0; n = n or max(4, round(L / 0.62))
        def pt(s, t, u, off=0.0):  # (t: 0 at the eaves to 1 at the ridge; u along it)
            c = 4 * u * (1 - u); zz = z - (over * rise / w) * 0.6 + (rise + over * rise / w * 0.6) * (max(0.0, t) ** (1 / (1 + bow)) if bow else t) - sag * c * (0.4 + 0.6 * t) + lift * (1 - c) * 0.5
            return Vector((s * w * (1 - t), y0 + L * u, zz + off))
        for s in (-1, 1):
            bms = [bmesh.new(), bmesh.new()]
            for i in range(rows):
                t0, t1 = i / rows - (0.03 if i else 0), (i + 1) / rows
                for j in range(-1 if i % 2 else 0, n):
                    a, b = (j + (0.5 if i % 2 else 0)) / n, (j + 1 + (0.5 if i % 2 else 0)) / n; a, b = max(0, a), min(1, b)
                    if b - a < 1e-3: continue
                    e = self.r.uniform(-0.02, 0.05); g = 0.025 / L; dt = self.r.uniform(-0.025, 0.02); bm = bms[(i + (self.r.random() < 0.25)) % 2]
                    v = [bm.verts.new(p) for p in (pt(s, max(-0.02, t0 + dt), a + g, 0.17 + e), pt(s, max(-0.02, t0 + dt), b - g, 0.17 + e), pt(s, t1, b - g, 0.05), pt(s, t1, a + g, 0.05), pt(s, max(-0.02, t0 + dt), a + g, 0), pt(s, max(-0.02, t0 + dt), b - g, 0))]
                    bm.faces.new((v[0], v[1], v[2], v[3])); bm.faces.new((v[4], v[5], v[1], v[0])); bm.faces.new((v[4], v[0], v[3])); bm.faces.new((v[1], v[5], v[2]))
            for bm, p in zip(bms, tiles.rows): bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); self._up(bm); self._add(bm, p)
        # (The boards beneath, the ridge, and the gable ends.)
        k = 8; under = bmesh.new()
        for s in (-1, 1):
            g = [[under.verts.new(pt(s, t / 6, u / k, -0.03)) for t in range(7)] for u in range(k + 1)]
            for u in range(k):
                for t in range(6): under.faces.new((g[u][t], g[u + 1][t], g[u + 1][t + 1], g[u][t + 1])); 
        self._add(under, TIMBER_D)
        lo = bmesh.new()  # (seen from below too)
        for s in (-1, 1):
            g = [[lo.verts.new(pt(s, t / 6, u / k, -0.06)) for t in range(7)] for u in range(k + 1)]
            for u in range(k):
                for t in range(6): f = lo.faces.new((g[u][t], g[u][t + 1], g[u + 1][t + 1], g[u + 1][t]))
        self._add(lo, TIMBER_D)
        for u in range(k): self.tube([pt(1, 1, u / k, 0.1), pt(1, 1, (u + 1) / k, 0.1)], 0.16, tiles.ridge, n=6)
        if ends:
            for u, q in ((0.0, 1), (1.0, -1)):
                Y = y0 + L * u + q * (0.35 if L > 1.5 else 0.12); v = (Y + q * 0.15 - y0) / L; pts = [min((pt(-1, t / 6, e, -0.08) for e in (u, v)), key=lambda p: p.z) for t in range(7)] + [min((pt(1, t / 6, e, -0.08) for e in (u, v)), key=lambda p: p.z) for t in range(5, -1, -1)]
                self.prism([(p.x * 0.97, p.z) for p in pts], Y, Y + q * 0.15, ends)
                for s in (-1, 1): self.tube([pt(s, t / 4, u, 0.0) for t in range(5)], 0.13, getattr(self, 'barge', TIMBER), n=4)

    @staticmethod
    def _up(bm):
        for f in bm.faces:
            if f.normal.z < -0.05: f.normal_flip()

    def hip(self, w, d, z, rise, tiles, at=(0, 0), rows=5, curve=0.0, tip=0.0, over=0.3, turn=0, n=4):
        """A pointed roof over a w by d block (or, `n` sides of a polygon w across), in lapped courses, its sides hollowed by `curve`."""
        ps = [(-1, -1), (1, -1), (1, 1), (-1, 1)] if n == 4 else [(math.cos(math.tau * (i + 0.5) / n) * 1.0, math.sin(math.tau * (i + 0.5) / n) * 1.0) for i in range(n)]
        W, D = w / 2 + over, d / 2 + over; m = self.mark()
        def pt(i, t, off=0.0): s = tip + (1 - tip) * (1 - t); x, y = ps[i % n]; return Vector((x * W * s, y * D * s, z + rise * (t - curve * math.sin(t * math.pi) * 0.5) + off))
        bms = [bmesh.new(), bmesh.new()]
        for i in range(n):
            for r in range(rows):
                t0, t1 = max(0, r / rows - 0.03), (r + 1) / rows; a0, b0, a1, b1 = pt(i, t0, 0.17), pt(i + 1, t0, 0.17), pt(i, t1, 0.05), pt(i + 1, t1, 0.05); c = max(1, round((b0 - a0).length / 0.6))
                for j in range(c):
                    bm = bms[(r + (self.r.random() < 0.3)) % 2]; e = Vector((0, 0, self.r.uniform(-0.03, 0.05))); u, v = j / c, (j + 1) / c
                    q = [a0.lerp(b0, u) + e, a0.lerp(b0, v - 0.02) + e, a1.lerp(b1, v), a1.lerp(b1, u)]; low = [q[0] - Vector((0, 0, 0.17)), q[1] - Vector((0, 0, 0.17))]
                    vs = [bm.verts.new(p) for p in q + low]; bm.faces.new(vs[:4]); bm.faces.new((vs[4], vs[5], vs[1], vs[0]))
        for bm, p in zip(bms, tiles.rows): self._out(bm); self._add(bm, p)
        self.mesh([pt(i, 0, 0.02) for i in range(n)], [list(range(n))], TIMBER_D)
        self.mesh([pt(i, 0, -0.02) for i in range(n)] + [Vector((0, 0, z + 0.2))], [[i, (i + 1) % n, n] for i in range(n)] + [list(range(n))], TIMBER_D)
        for i in range(n): self.tube([pt(i, t / 4, 0.12) for t in range(5)], 0.09, tiles.ridge, n=5)
        self.group(m, loc=(*at, 0), rot=(0, 0, turn)) if not turn else self._turned(m, at, turn)

    def _turned(self, m, at, turn): self.group(m, rot=(0, 0, turn)); self.group(m, loc=(*at, 0))
    @staticmethod
    def _out(bm):
        for f in bm.faces:
            f.normal_update(); c = f.calc_center_median()
            if f.normal.dot(Vector((c.x, c.y, 0.6))) < 0: f.normal_flip()

    # ---- timber and dressing ----
    def window(self, x, y, z, w=0.8, h=1.0, frame=TIMBER, glass=PANE, out=-1, side=False):
        """A leaded window in a heavy frame on a face at y looking toward -Y (or, `side`, on one at x looking along x)."""
        def b(sx, sz, dx, dz, o, p):
            if side: self.box((o, sx, sz), (x, y + dx, z + dz), paint=p)
            else: self.box((sx, o, sz), (x + dx, y, z + dz), paint=p)
        b(w + 0.26, h + 0.26, 0, -0.13, 0.16, frame); b(w, h, 0, 0, 0.24, glass); b(0.07, h, 0, 0, 0.3, TIMBER_D); b(w, 0.07, 0, h * 0.5, 0.3, TIMBER_D); b(w + 0.5, 0.14, 0, -0.18, 0.4, frame)

    def fence(self, pts, paint=OLDWOOD, h=0.85):
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            L = math.hypot(bx - ax, by - ay); n = max(1, round(L / 1.7)); a = math.degrees(math.atan2(by - ay, bx - ax))
            for i in range(n):
                p = (ax + (bx - ax) * i / n, ay + (by - ay) * i / n); q = (ax + (bx - ax) * (i + 1) / n, ay + (by - ay) * (i + 1) / n)
                self.box((0.17, 0.17, h + 0.15), (*p, 0), rot=(self.r.uniform(-4, 4), self.r.uniform(-4, 4), a), paint=paint)
                for z in (0.36, 0.7): self.tube([(*p, z + self.r.uniform(-0.05, 0.05)), (*q, z + self.r.uniform(-0.05, 0.05))], 0.06, paint, n=4)
            self.box((0.17, 0.17, h + 0.15), (bx, by, 0), rot=(0, 0, a), paint=paint)

    def cypress(self, x, y, h=2.0):
        self.cyl(0.08, 0.08, 0.4, (x, y, 0), n=5, paint=TIMBER_D); self.ball(0.5, (x, y, h * 0.54), scale=(0.8, 0.8, h * 0.98), paint=LEAF, sub=2, jitter=0.06)
    def bush(self, x, y, s=0.6):
        for i in range(3): self.ball(s * self.r.uniform(0.6, 0.9), (x + self.r.uniform(-s, s) * 0.6, y + self.r.uniform(-s, s) * 0.6, s * 0.45), scale=(1, 1, 0.8), paint=BUSH, sub=1, jitter=0.12)
    def logs(self, x, y, n=3, L=2.6, r=0.27, turn=0):
        m = self.mark()
        for row in range(n):
            for i in range(n - row):
                X, Z = (i - (n - row - 1) / 2) * r * 2.05, r + row * r * 1.75
                self.cyl(r, r, L, (X, L / 2, Z), rot=(90, 0, 0), n=8, paint=TIMBER)
                for q in (-1, 1): self.cyl(r * 0.8, r * 0.8, 0.05, (X, q * L / 2 + 0.025, Z), rot=(90, 0, 0), n=8, paint=LOGEND)
        self._turned(m, (x, y), turn)
    def stump(self, x, y, r=0.7, h=0.8):
        self.cyl(r * 1.25, r, h, (x, y, 0), n=9, paint=TIMBER, jitter=0.08); self.cyl(r * 0.88, r * 0.88, 0.05, (x, y, h - 0.02), n=9, paint=LOGEND)
        for i in range(5):
            a = i / 5 * math.tau + self.r.random(); self.tube([(x + math.cos(a) * r * 0.8, y + math.sin(a) * r * 0.8, h * 0.4), (x + math.cos(a) * r * 1.5, y + math.sin(a) * r * 1.5, 0.1), (x + math.cos(a) * r * 2.1, y + math.sin(a) * r * 2.1, -0.08)], [r * 0.3, r * 0.2, 0.03], TIMBER, n=5)
    def cart(self, x, y, turn=0, load=None):
        m = self.mark(); self.box((1.2, 2.0, 0.14), (0, 0, 0.6), paint=OLDWOOD)
        for q in (-1, 1):
            self.box((0.1, 2.0, 0.42), (q * 0.6, 0, 0.7), paint=OLDWOOD); self.box((0.09, 1.5, 0.09), (q * 0.4, -1.65, 0.55), rot=(-14, 0, 0), paint=TIMBER_D)
            for w in (-0.62, 0.62): self.cyl(0.46, 0.46, 0.13, (q * 0.72 - 0.065, w, 0.46), rot=(0, 90, 0), n=10, paint=TIMBER_D); self.cyl(0.14, 0.14, 0.2, (q * 0.72 - 0.1, w, 0.46), rot=(0, 90, 0), n=6, paint=IRON)
        if load: load(self)
        self._turned(m, (x, y), turn)

    # ---- farm buildings ----
    def cottage(self, w=4.4, d=3.2, h=2.1, tiles=BLUE_R, wall=PLASTER, stone=None, rise=1.7, dormer=True, chimney=True, glass=PANE, sag=0.12):
        """The human cottage: a fieldstone footing, timbered walls, a big roof with its ridge across, a dormer over the door."""
        st, self.st = self.st, stone or self.st
        self.house(w + 0.1, d + 0.1, 0, 0.65, 1, nw=6, nd=4, corners=False); self.box((w - 0.05, d - 0.05, h), (0, 0, 0.05), paint=wall)
        for x in (-w / 2, -w / 6, w / 6, w / 2):
            for y in (-d / 2, d / 2): self.box((0.24, 0.24, h), (x, y, 0.05), paint=TIMBER)
        for y in (-d / 2, d / 2): self.box((w + 0.3, 0.26, 0.22), (0, y, h - 0.15), paint=TIMBER); self.box((w, 0.2, 0.16), (0, y, 0.62), paint=TIMBER_D)
        for x in (-w / 2, w / 2):
            self.box((0.26, d + 0.3, 0.22), (x, 0, h - 0.15), paint=TIMBER); self.box((0.2, 0.22, h), (x, 0, 0.05), paint=TIMBER)
            for q in (-1, 1): self.box((0.18, d * 0.5, 0.18), (x, q * d * 0.25, h * 0.6), rot=(q * 38, 0, 0), paint=TIMBER)
        m = self.mark(); self.pitched(d / 2, h, rise, -w / 2 - 0.35, w / 2 + 0.35, tiles, rows=5, ends=wall, sag=sag, lift=0.15, over=0.45); self.group(m, rot=(0, 0, 90))
        self.box((1.15, 0.3, 1.75), (0, -d / 2 - 0.02, 0.05), paint=TIMBER_D); self.box((0.85, 0.36, 1.55), (0, -d / 2 - 0.04, 0.05), paint=TIMBER); self.box((1.5, 0.7, 0.16), (0, -d / 2 - 0.4, 0), paint=self.st.trim)
        for x in (-w / 3, w / 3): self.window(x, -d / 2 - 0.02, 1.0, 0.62, 0.62, glass=glass)
        if dormer:
            m = self.mark(); self.box((1.1, 1.1, 0.85), (0, 0, 0), paint=wall); self.window(0, -0.56, 0.18, 0.55, 0.5, glass=glass); self.pitched(0.55, 0.8, 0.6, -0.8, 0.9, tiles, rows=2, ends=wall, over=0.22); self.group(m, loc=(0, -d / 2 + 0.55, h + 0.35))
        if chimney:
            self.box((0.75, 0.75, h + rise + 0.45), (w / 2 - 0.55, d / 4, 0.1), paint=self.st.joint, taper=0.86)
            for i in range(7): self.box((0.8 - i * 0.012, 0.8 - i * 0.012, 0.32), (w / 2 - 0.55, d / 4, h + 0.1 + i * 0.36) if h + i * 0.36 < h + rise + 0.2 else (w / 2 - 0.55, d / 4, h), paint=self.st.tones[i % 3])
            self.box((1.0, 1.0, 0.2), (w / 2 - 0.55, d / 4, h + rise + 0.5), paint=self.st.trim)
        self.st = st

    def barn(self, w=4.6, d=5.4, tiles=BLUE_R, wood=OLDWOOD, h=1.9, rise=3.0, holes=0):
        """The great barn: weathered planks under a round-shouldered roof, its gable end to the front: a loft door over tall leaves."""
        for s in (-1, 1): self.box((0.2, d, h), (s * w / 2, 0, 0), paint=wood)
        self.box((w + 0.3, d + 0.2, 0.35), (0, 0, 0), paint=self.st.foot)
        m = self.mark(); self.pitched(w / 2, h, rise, -d / 2 - 0.35, d / 2 + 0.35, tiles, rows=8, bow=0.75, over=0.25, ends=wood); 
        F = -d / 2 - 0.02
        for y in (F, d / 2):
            n = 9
            for i in range(n):
                x = -w / 2 + w * (i + 0.5) / n; self.box((w / n * 0.93, 0.2, h + 0.25), (x, y, 0), rot=(0, self.r.uniform(-1.3, 1.3), 0), paint=wood if i % 2 else PLANK)
            for x in (-w / 2, w / 2): self.box((0.36, 0.36, h + 0.3), (x, y, 0), paint=TIMBER_D)
            self.box((w + 0.35, 0.34, 0.28), (0, y, h + 0.05), paint=TIMBER_D); self.box((w * 0.82, 0.3, 0.22), (0, y, h + 1.45), paint=TIMBER_D)
        for s in (-1, 1):
            self.box((1.0, 0.16, 1.75), (s * 0.52, F - 0.1, 0.1), paint=TIMBER); self.box((0.14, 0.2, 2.0), (s * 0.52, F - 0.12, 0.12), rot=(0, s * 28, 0), paint=TIMBER_D); self.box((1.0, 0.2, 0.14), (s * 0.52, F - 0.12, 1.6), paint=TIMBER_D)
            for q in (0, 1): self.box((0.16, 0.24, 1.35), (s * (0.75 + q * 0.75), F, h + 0.25), rot=(0, s * 14 * q, 0), paint=TIMBER_D)
        self.box((1.0, 0.36, 1.0), (0, F - 0.2, h + 0.35), paint=VOID); self.box((1.25, 0.4, 0.16), (0, F - 0.2, h + 1.32), paint=TIMBER_D); self.box((0.2, 1.1, 0.2), (0, F - 0.4, h + rise - 0.35), paint=TIMBER_D); self.tube([(0, F - 0.8, h + rise - 0.3), (0, F - 0.8, h + 1.5)], 0.035, IRON, n=4)

    def field(self, x0, x1, y0, y1, rows, crop='pumpkin', soil=EARTH, leaf=BUSH, n=5):
        """Ploughed ridges run across, planted, pumpkins (or tall dead stalks) among the vines."""
        w = (y1 - y0) / rows
        for i in range(rows):
            y = y0 + (i + 0.5) * w; e = self.r.uniform(0, 0.5); L = x1 - x0 - e; k = 7
            v = [(x0 + e / 2 + L * j / k, y + q * w * 0.46 + self.r.uniform(-0.05, 0.05), 0.02 if q else self.r.uniform(0.17, 0.27)) for j in range(k + 1) for q in (-1, 0, 1)]
            self.mesh(v, [[j * 3 + q, j * 3 + 3 + q, j * 3 + 4 + q, j * 3 + 1 + q] for j in range(k) for q in (0, 1)], soil)
            for j in range(int(L / 0.85)):
                x = x0 + e / 2 + 0.4 + j * 0.85 + self.r.uniform(-0.2, 0.2)
                if self.r.random() < 0.25: continue
                if crop == 'dead': 
                    for q in range(2): a = self.r.uniform(-0.25, 0.25); self.tube([(x, y, 0.1), (x + a, y + a * 0.5, 0.75 + self.r.random() * 0.4)], [0.06, 0.015], leaf, n=4); 
                    self.ball(0.14, (x, y, 0.55), scale=(1, 1, 1.8), paint=leaf, sub=0)
                else: self.ball(0.24, (x, y, 0.27), scale=(1.25, 0.9, 0.6), paint=leaf, sub=1, jitter=0.1)
        for _ in range(n if crop != 'dead' else 0): self.pumpkin(self.r.uniform(x0 + 0.6, x1 - 0.6), self.r.uniform(y0 + 0.5, y1 - 0.5), self.r.uniform(0.28, 0.46))
    def pumpkin(self, x, y, r=0.36):
        for i in range(6): a = i / 6 * math.tau; self.ball(r * 0.62, (x + math.cos(a) * r * 0.5, y + math.sin(a) * r * 0.5, r * 0.66 + 0.1), scale=(1, 1, 1.1), paint=PUMPKIN, sub=1)
        self.tube([(x, y, r * 1.3), (x + 0.05, y, r * 1.75 + 0.05)], [0.07, 0.05], BUSH, n=5)
PUMPKIN = Paint('#b04e10', top='#d8781c', dark=0.7, blotch=0.15, smooth=True)
