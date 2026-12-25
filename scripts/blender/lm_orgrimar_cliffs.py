# Orgrimmar's canyon: the red rock its valleys are cut into, in terraces of strata as WoW's, hides slung on tusks along the
# rims. Cut from the game's own plan (src/engine/orgrimar.plan.json), so the rock stands exactly where you can't walk. The game's
# camera looks north from 45 degrees up, so rock is only as high as the ground behind it (to the north) lets it be: sheer faces
# north of every valley, low shelves south of them. In 32 m tiles, `lm_org_cliff_<n>`, each about its own middle.
#
#   python scripts/blender/lm_orgrimar_cliffs.py <out dir>        (needs shapely)
import sys, os, math, json, random
sys.path.insert(0, os.path.dirname(__file__))
from lm_horde import *
from shapely.geometry import Point, LineString, Polygon, box, MultiPolygon
from shapely.ops import unary_union
from shapely.affinity import translate
import shapely
from mathutils import noise

PLAN = json.load(open(os.path.join(os.path.dirname(__file__), '../../src/engine/orgrimar.plan.json')))
W, D, T = PLAN['wide'], PLAN['deep'], PLAN['tile']
HX, HY = PLAN['rock']         # (the rock's own half width and depth: as far as the camera sees past the open ground)
# (Blender's y is the plan's north: -z.)
OPEN = unary_union([LineString([(a, -b), (c, -d)]).buffer(r, 12) if (a, b) != (c, d) else Point(a, -b).buffer(r, 12) for a, b, c, d, r in PLAN['open']])
ROAD = box(-5, -HY - 1, 5, -36)      # (the way out past the gate)
OPEN = OPEN.union(ROAD).union(Polygon([(-5, -44), (5, -44), (16, -80), (-16, -80)]))
ALL = box(-HX, -HY, HX, HY)
STEP, LEVELS = 1.7, 8          # (each stratum's height, and how many)
INSET = [0.0, 0.35, 0.9, 1.5, 2.6, 3.6, 7.0, 9.5]
SEEN = 1.0                     # (metres it may rise for each metre of rock to its north)
R = random.Random(5)

_n = random.Random(11)
KNOLLS = unary_union([Point(_n.uniform(-HX, HX), _n.uniform(-HY, HY)).buffer(_n.uniform(4, 11), 6) for _ in range(75)])
def sweep(p, d):
    """Everything within d m south of p: rock there would stand between it and the camera."""
    n = max(1, int(d / 0.7)); return unary_union([translate(p, 0, -d * i / n) for i in range(n + 1)])
def polys(g): return [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > 1.2]
def rough(ring, k):
    """A ring drawn again in short lengths, each point pushed in and out by the rock's own grain, with clefts."""
    L = LineString(ring); n = max(5, round(L.length / 1.5)); pts = []
    for i in range(n):
        p = L.interpolate(i / n, normalized=True); q = L.interpolate(((i + 0.4) / n) % 1, normalized=True); t = Vector((q.x - p.x, q.y - p.y)); t = t.normalized() if t.length else Vector((1, 0)); out = Vector((-t.y, t.x))
        f = 0.55 * noise.noise((p.x * 0.33, p.y * 0.33, k * 0.35)) + 0.3 * noise.noise((p.x * 0.9, p.y * 0.9, k * 0.8 + 7)); f = min(f, 0.12) if k == 0 else f
        pts.append((p.x + out.x * f, p.y + out.y * f))
    return pts
def shape(k):
    g = ALL.difference(OPEN.buffer(0.15 + INSET[k], 8))
    if k >= 2: g = g.difference(sweep(OPEN, (k + 1) * STEP / SEEN - 2.4))
    if k >= 6: g = g.intersection(KNOLLS.buffer(-(k - 6) * 1.6))     # (above the rim, only here and there)
    g = g.buffer(-0.7).buffer(0.7).simplify(0.25); out = []
    for q in polys(g):
        if q.area < (6 if k else 3): continue
        r = Polygon(rough(q.exterior.coords, k), [rough(h.coords, k) for h in q.interiors if Polygon(h).area > 1.5]); r = r if r.is_valid else r.buffer(0); out += polys(r)
    return unary_union(out)

ROCKS = [P('#c1603c', None, 0.9, 0.3, var='#a24e32'), P('#e77e50', None, 0.9, 0.28, var='#c76943'), P('#ae5738', None, 0.9, 0.3, var='#d06f49'), P('#f99362', None, 0.92, 0.25, var='#d6754c'), P('#cd6948', None, 0.9, 0.3, var='#b15a3b'), P('#ffa16e', None, 0.92, 0.25, var='#e18051')]
TOPS = [P('#a2502c', None, 0.95, 0.3, var='#8c4224'), P('#b05c34', None, 0.95, 0.3, var='#9a4c2a')]
# (The Cleft of Shadow's: the same rock in its violet gloom.)
DUSK = [P('#77455d', None, 0.88, 0.3, var='#623959'), P('#90556f', None, 0.88, 0.28, var='#744565'), P('#6e425c', None, 0.88, 0.3, var='#844e6f'), P('#9c6479', None, 0.9, 0.25, var='#805169'), P('#a76458', None, 0.9, 0.3, var='#8c5269'), P('#de7d5c', None, 0.92, 0.25, var='#bf6a58')]
_c = PLAN['cleft']; CLEFT = LineString([(_c[0], -_c[1]), (_c[2], -_c[3])]).buffer(_c[4] + 3.4)
SKIN = P('#a8814e', '#b99360', 0.85, 0.3, var='#8c6638')

def build(out):
    S = [shape(k) for k in range(LEVELS)]
    tiles = {}
    tile = lambda x, y: (min(int(2 * HX / T) - 1, max(0, int((x + HX) / T))), min(int(2 * HY / T) - 1, max(0, int((y + HY) / T))))
    mid = lambda t: ((t[0] + 0.5) * T - HX, (t[1] + 0.5) * T - HY)
    add = lambda x, y: tiles.setdefault(tile(x, y), dict(walls=[[] for _ in S], dusk=[[] for _ in S], caps=[[] for _ in S], hides=[]))
    for k, g in enumerate(S):
        z0, z1 = k * STEP - (0.4 if k == 0 else 0.15), (k + 1) * STEP
        for q in polys(g):
            for hole, ring in enumerate([q.exterior, *q.interiors]):
                # (Rock always on the left of the way round: the exterior anticlockwise, holes clockwise.)
                c = list(ring.coords)[:-1]; ccw = shapely.is_ccw(ring); c = c if ccw == (not hole) else c[::-1]; n = len(c)
                nrm = []
                for i in range(n):
                    a, b = c[i - 1], c[(i + 1) % n]; t = Vector((b[0] - a[0], b[1] - a[1])); t = t.normalized() if t.length else Vector((1, 0)); nrm.append(Vector((t.y, -t.x)))
                for i in range(n):
                    j = (i + 1) % n; mx, my = (c[i][0] + c[j][0]) / 2, (c[i][1] + c[j][1]) / 2
                    if abs(mx) > HX - 0.5 or abs(my) > HY - 0.5: continue
                    lean = lambda p, m, z, u: (p[0] - m.x * u, p[1] - m.y * u, z)
                    pi = [lean(c[i], nrm[i], z, u) for z, u in ((z0, -0.05), (z0 + (z1 - z0) * 0.6, 0.18), (z1, 0.3))]; pj = [lean(c[j], nrm[j], z, u) for z, u in ((z0, -0.05), (z0 + (z1 - z0) * 0.6, 0.18), (z1, 0.3))]
                    add(mx, my)['dusk' if k < 5 and CLEFT.contains(Point(mx, my)) else 'walls'][k] += [(pi[0], pj[0], pj[1], pi[1]), (pi[1], pj[1], pj[2], pi[2])]
                    # (A hide slung between tusks over the lip, where the face looks out over a valley to the south.)
                    if k == 3 and nrm[i].y < -0.8 and R.random() < 0.17 and all(math.dist((mx, my), h) > 6.5 for v in tiles.values() for h, _ in v['hides']): add(mx, my)['hides'].append(((mx, my), nrm[i].copy()))
        # Its top, in squares so the paint has somewhere to vary, less what the next stratum stands on.
        top = g if k + 1 == LEVELS else g.difference(S[k + 1].buffer(-0.5)); x0, y0, x1, y1 = top.bounds; G = 4
        top = top.buffer(-0.2)
        for i in range(math.floor(x0 / G), math.ceil(x1 / G)):
            for j in range(math.floor(y0 / G), math.ceil(y1 / G)):
                cell = box(i * G, j * G, (i + 1) * G, (j + 1) * G).intersection(top)
                if cell.is_empty: continue
                for q in (cell.geoms if hasattr(cell, 'geoms') else [cell]):
                    if q.geom_type != 'Polygon' or q.area < 0.01: continue
                    for t in shapely.constrained_delaunay_triangles(q).geoms:
                        v = [(x, y, z1 + 0.22 * noise.noise((x * 0.4, y * 0.4, k * 3.0)) * (1 if k else 0.6)) for x, y in list(t.exterior.coords)[:3]]; add((i + 0.5) * G, (j + 0.5) * G)['caps'][k].append(v if shapely.is_ccw(t.exterior) else v[::-1])
    names = []
    for n, (t, parts) in enumerate(sorted(tiles.items())):
        k = Horde(f'lm_org_cliff_{n}', 300 + n); k.fine = 99; mx, my = mid(t)
        def sheet(faces, paint):
            if not faces: return
            bm = bmesh.new(); seen = {}
            def vert(p): key = tuple(round(c, 3) for c in p); seen[key] = seen.get(key) or bm.verts.new((p[0] - mx, p[1] - my, p[2])); return seen[key]
            for f in faces:
                vs = [vert(p) for p in f]
                if len(set(vs)) == len(vs):
                    try: bm.faces.new(vs)
                    except ValueError: pass
            k._add(bm, paint)
        for l in range(LEVELS): sheet(parts['walls'][l], ROCKS[l % 6]); sheet(parts['dusk'][l], DUSK[l % 6]); sheet(parts['caps'][l], TOPS[l % 2])
        for (hx, hy), nn in parts['hides']:
            m = k.mark(); wd = R.uniform(3.6, 5.0); z = 4 * STEP
            for s in (-1, 1): k.tube([(s * wd / 2, 1.2, z - 0.3), (s * wd / 2, -0.4, z + 0.35), (s * (wd / 2 + 0.1), -1.7, z + 1.0), (s * (wd / 2 + 0.1), -2.3, z + 2.1)], [0.2, 0.18, 0.13, 0.02], TUSK, n=6)
            nx = 6; rows = [(1.0, 0.25, 1.0), (-0.3, 0.3, 0.98), (-1.35, 0.35, 0.92), (-1.75, -0.7, 0.8), (-1.7, -1.6, 0.62)]
            v = [((u / nx - 0.5) * wd * wf, y, z + dz - 0.55 * (1 - (2 * u / nx - 1) ** 2) * (0.6 if ri < 3 else 0.2) - (0.35 * (u % 2) if ri == 4 else 0)) for ri, (y, dz, wf) in enumerate(rows) for u in range(nx + 1)]
            k.mesh(v + [(a, b + 0.06, c - 0.06) for a, b, c in v], [[r * (nx + 1) + u, r * (nx + 1) + u + 1, (r + 1) * (nx + 1) + u + 1, (r + 1) * (nx + 1) + u] for r in range(4) for u in range(nx)] + [[35 + r * (nx + 1) + u, 35 + (r + 1) * (nx + 1) + u, 35 + (r + 1) * (nx + 1) + u + 1, 35 + r * (nx + 1) + u + 1] for r in range(4) for u in range(nx)], SKIN)
            k.group(m, rot=(0, 0, math.degrees(math.atan2(nn.y, nn.x)) + 90)); k.group(m, loc=(hx - mx, hy - my, 0))
        k.export(out); names.append((n, round(mx, 1), round(-my, 1)))
    PLAN['cliffs'] = [list(x) for x in names]
    # The Cleft's floor: dark violet earth, its edges tucked under the rock.
    k = Horde('lm_org_cleft', 399); k.fine = 99; c = LineString([(_c[0], -_c[1]), (_c[2], -_c[3])]).buffer(_c[4] + 0.6); ox, oy = (_c[0] + _c[2]) / 2, -_c[1]; tri = []
    for i in range(-8, 9):
        for j in range(-8, 9):
            q = Polygon(rough(c.exterior.coords, 5)).buffer(0).intersection(box(ox + i * 2, oy + j * 2, ox + i * 2 + 2, oy + j * 2 + 2))
            if q.geom_type == 'Polygon' and q.area > 0.01: tri += [[(x - ox, y - oy, 0.05) for x, y in list(t.exterior.coords)[:3]] for t in shapely.constrained_delaunay_triangles(q).geoms]
    v = [p for t in tri for p in t]; k.mesh(v, [[3 * i, 3 * i + 1, 3 * i + 2] for i in range(len(tri))], P('#4a2c3e', None, 1.0, 0.35, var='#5e3a40')); k.export(out)
    print('CLIFFS', json.dumps(PLAN['cliffs']))
if __name__ == '__main__': build(OUT)
