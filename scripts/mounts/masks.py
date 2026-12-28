"""Which texels of a mount's atlas are its horns, tusks, beak, claws and the like, where colour alone can't tell (a white talbuk's horns are
dark, an ice mammoth's tusks ivory): scripts/mounts/masks/<kind>-<part>.png, for coats.py. After rebuilding a body:

    python3 scripts/mounts/masks.py <questfall-models>/mobs [kind ...]     (needs bpy)
"""
import sys
from pathlib import Path
import bpy
from mathutils import Vector
from PIL import Image, ImageDraw, ImageFilter
OUT, PX = Path(__file__).resolve().parent / 'masks', 1024
FINE = ('bands',)   # (parts whose edges run across the faces: each is cut up small)

# kind: {part: f(c, n, p)}: c, a face's middle; n, the way it faces; p, the loose piece it's part of (lo, hi: its corners, count: how many points)
PARTS = {
    'talbuk': dict(horns=lambda c, n, p: p.hi.z > 5, feet=lambda c, n, p: c.z < 0.85 - 0.12 * abs(c.x), stripe=lambda c, n, p: c.y < -1.72 and c.z > 3.1 and abs(c.x) < 0.13 and n.z > -0.2),
    'mammoth': dict(tusks=lambda c, n, p: p.lo.y < -5.5 and p.lo.x * p.hi.x > -0.3 and p.hi.x - p.lo.x > 1),
    'zhevra': dict(shins=lambda c, n, p: 0.3 < c.z < 2.0 and p.count > 1000, body=lambda c, n, p: p.count > 1000 and c.y > -3.0, horn=lambda c, n, p: p.lo.y < -3.7 and p.count > 100,
                   bands=lambda c, n, p: 0.3 < c.z < 1.95 and p.count > 1000 and (c.z * 5.2 + 0.25 * n.y) % 1 < 0.42),
    'ram': dict(horns=lambda c, n, p: 300 < p.count < 500),
    'raptor': dict(legs=lambda c, n, p: p.count > 2000 and abs(c.x) > 0.07 and c.z < 0.86 + 0.25 * abs(c.x) and c.y < 0.45),
    'strider': dict(toes=lambda c, n, p: p.hi.z < 0.34),
    'turtle': dict(rim=lambda c, n, p: p.hi.x > 1.4),
    'protodrake': dict(sail=lambda c, n, p: p.count > 60 and max(abs(p.lo.x), p.hi.x) > 1.4 and p.lo.z > 0.25, plates=lambda c, n, p: p.count < 34),
    'frostwyrm': dict(curl=lambda c, n, p: 120 < p.count < 140 and p.lo.z > 2 and p.lo.y > -1.75),
    'gryphon': dict(beak=lambda c, n, p: p.lo.z > 1.65 and p.hi.y < -0.7 and p.count > 150 and p.hi.x < 0.14, claws=lambda c, n, p: p.hi.z < 0.62 and p.count < 90),
    'sabre': dict(claws=lambda c, n, p: p.hi.z < 0.4 and p.count < 90),
    'hippogryph': dict(face=lambda c, n, p: c.y < -0.72 and c.z > 1.8),
    'wyvern': dict(face=lambda c, n, p: c.y < -1.08 and c.z > 1.3),
}

class Piece: pass
def pieces(me, M):
    par = list(range(len(me.vertices)))
    def f(a):
        while par[a] != a: par[a] = par[par[a]]; a = par[a]
        return a
    at = {}
    for v in me.vertices: par[f(v.index)] = f(at.setdefault(tuple(round(c, 4) for c in v.co), v.index))
    for q in me.polygons:
        for i in q.vertices[1:]: par[f(i)] = f(q.vertices[0])
    groups = {}
    for v in me.vertices: groups.setdefault(f(v.index), []).append(M @ v.co)
    out = {}
    for k, g in groups.items(): p = out[k] = Piece(); p.lo, p.hi = (Vector([fn(v[i] for v in g) for i in range(3)]) for fn in (min, max)); p.count = len(g)
    return [out[f(q.vertices[0])] for q in me.polygons]

if __name__ == '__main__':
    mobs, names = Path(sys.argv[1]), sys.argv[2:] or list(PARTS); OUT.mkdir(exist_ok=True)
    for kind in names:
        bpy.ops.wm.open_mainfile(filepath=str(mobs / f'mount_{kind}' / f'mount_{kind}.blend'))
        ims = {k: Image.new('L', (PX, PX)) for k in PARTS[kind]}; pens = {k: ImageDraw.Draw(im) for k, im in ims.items()}; tally = dict.fromkeys(ims, 0)
        for o in [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith('coat')]:
            me, M = o.data, o.matrix_world; uv = me.uv_layers[0].data
            for q, p in zip(me.polygons, pieces(me, M)):
                c, n = M @ q.center, (M.to_3x3() @ q.normal).normalized()
                for k, f in PARTS[kind].items():
                    if k in FINE:
                        if c.z > 2.6: continue
                        L = [(M @ me.vertices[me.loops[l].vertex_index].co, uv[l].uv) for l in q.loop_indices]; N = 9
                        for t in range(1, len(L) - 1):
                            (a, ua), (b, ub), (d, ud) = L[0], L[t], L[t + 1]
                            for i in range(N):
                                for j in range(N - i):
                                    for e in ((0, 1) if i + j < N - 1 else (0,)):
                                        x, y = (i + (1 + e) / 3) / N, (j + (1 + e) / 3) / N; m = a + (b - a) * x + (d - a) * y
                                        if not f(m, n, p): continue
                                        tri = ((i, j), (i + 1, j), (i, j + 1)) if not e else ((i + 1, j), (i + 1, j + 1), (i, j + 1)); tally[k] += 1
                                        pens[k].polygon([((ua + (ub - ua) * (g / N) + (ud - ua) * (h / N)).x * PX, (1 - (ua + (ub - ua) * (g / N) + (ud - ua) * (h / N)).y) * PX) for g, h in tri], fill=255)
                    elif f(c, n, p): tally[k] += 1; pens[k].polygon([(uv[l].uv[0] * PX, (1 - uv[l].uv[1]) * PX) for l in q.loop_indices], fill=255)
        for k, im in ims.items(): im.filter(ImageFilter.MaxFilter(3 if k in FINE else 5)).point(lambda v: 255 * (v > 0)).convert('1').save(OUT / f'{kind}-{k}.png')
        print('MASK', kind, tally)
