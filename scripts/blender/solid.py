# What's solid in a landmark: its GLB seen from above between knee and head height, holes nothing could walk into filled, covered by
# circles. Prints each one's row for src/engine/landmarkSolids.ts ([x, z toward its front, radius]).
#
#   python scripts/blender/solid.py <glb> ...
import sys, os, json, struct
import numpy as np
from scipy import ndimage as nd

LOW, HIGH, STEP, HALF = 0.55, 2.0, 0.2, 18.0

def triangles(path):
    b = open(path, 'rb').read(); n = struct.unpack('<I', b[12:16])[0]; g = json.loads(b[20:20 + n]); bin_ = b[28 + n:]
    def read(i):
        a = g['accessors'][i]; v = g['bufferViews'][a['bufferView']]; t = {5126: 'f4', 5125: 'u4', 5123: 'u2'}[a['componentType']]; w = {'SCALAR': 1, 'VEC3': 3}[a['type']]
        at, size = v.get('byteOffset', 0) + a.get('byteOffset', 0), np.dtype(t).itemsize; step = v.get('byteStride', w * size) # (a file the game's scripts have written has its corners' numbers side by side)
        if step == w * size: return np.frombuffer(bin_, t, a['count'] * w, at).reshape(-1, w)
        return np.stack([np.frombuffer(bin_[at + i * step:at + i * step + w * size], t) for i in range(a['count'])])
    for node in g['nodes']:
        if 'mesh' not in node: continue
        s, t = np.array(node.get('scale', [1, 1, 1])), np.array(node.get('translation', [0, 0, 0]))
        for p in g['meshes'][node['mesh']]['primitives']: yield (read(p['attributes']['POSITION']) * s + t)[read(p['indices'])[:, 0].reshape(-1, 3)]

def solid(path):
    N = int(2 * HALF / STEP); hit = np.zeros((N, N), bool)
    for tri in triangles(path):
        for a, b, c in tri:
            if min(a[1], b[1], c[1]) > HIGH or max(a[1], b[1], c[1]) < LOW: continue
            m = int(max(np.linalg.norm(b - a), np.linalg.norm(c - a), np.linalg.norm(c - b)) / (STEP * 0.7)) + 2
            u, v = np.meshgrid(np.linspace(0, 1, m), np.linspace(0, 1, m)); k = u + v <= 1.0001; p = a + u[k][:, None] * (b - a) + v[k][:, None] * (c - a)
            p = p[(p[:, 1] > LOW) & (p[:, 1] < HIGH)]; i = ((p[:, [0, 2]] + HALF) / STEP).astype(int); i = i[((i >= 0) & (i < N)).all(1)]; hit[i[:, 0], i[:, 1]] = True
    if not hit.any(): return [] # (all of it under your knees or over your head)
    # Whatever a body 0.45 m round can't get to from outside is as good as solid.
    wide = nd.distance_transform_edt(~hit) * STEP > 0.45; lab, _ = nd.label(wide); free = nd.distance_transform_edt(lab != lab[0, 0]) * STEP <= 0.45
    full = ~free; left = full.copy(); deep = nd.distance_transform_edt(full) * STEP; X, Z = np.meshgrid(np.arange(N), np.arange(N), indexing='ij'); out = []
    for _ in range(40):
        gain = np.where(left, deep, 0); r = gain.max()
        if left.sum() * STEP ** 2 < 0.25 or r <= 0: break
        i, j = np.unravel_index(gain.argmax(), gain.shape); r = max(0.4, min(r, 4.0)); out.append((round((i + 0.5) * STEP - HALF, 1), round((j + 0.5) * STEP - HALF, 1), round(float(r), 1))); left &= np.hypot(X - i, Z - j) * STEP > r + 0.3
    return out

for f in sys.argv[1:]: print(f"  {os.path.splitext(os.path.basename(f))[0]}: {json.dumps(solid(f)).replace('.0,', ',').replace('.0]', ']')},")
